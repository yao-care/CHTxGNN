"""CH（Swissmedic）許可證下載與狀態對應，給 license_refresh_20261029.py 用（2026-10-30）。

來源：Swissmedic「Zugelassene Packungen」人用藥清單 xlsx（免金鑰；網址沿用站上 process_fda_data.py，兩個備用網址）。
清單只列現行許可的包裝、沒有狀態欄，但有「Gültigkeitsdauer der Zulassung」（許可有效期限，unbegrenzt＝無限期）。
寫回：只在狀態會翻轉時改紀錄的 expiry_date（YYYYMMDD；無限期寫空字串），status 不動（保持空白）。
reviewer 在 status 空白時以 expiry_date 判定：已過期算註銷。
2026-11-17（用戶要求確認查不到的許可證）：另下載「Zugelassene Arzneimittel HAM」（藥品層級的現行許可清單）。
只在藥品清單、不在包裝清單的許可號照藥品清單的有效期限算（2026-11-17 有 20 張）；兩份現行清單都沒有的許可號
＝Swissmedic 已不列為現行許可（2026-03 還在、11 月不在的 71 張：35 張效期已過、36 張效期未到但已撤回／放棄），
preprocess 標 license_status＝cancelled 與 swissmedic_not_listed（第一次發現的日期）；之後又出現在清單就取消標記。
兩份清單任一份下載失敗或筆數過少時不做這個判定（維持原狀態）。
同一許可號多個包裝取最晚的期限。
2026-12-01（用戶決定「改新網址，狀態只看藥品清單」）：Swissmedic 網站改版，舊的 /dam/swissmedic/de/dokumente/internetlisten/… 網址全部 404。
新列表頁 LIST_PAGE（Verzeichnisse Humanarzneimittel）上的檔名帶雜湊（/dam/jcr:<uuid>/<名>.<雜湊>.xlsx），每次從列表頁解析出最新連結
（解析不到才試舊網址）。改版時列表頁上的「Zugelassene Arzneimittel HAM」是 2026-10-31 版，「Zugelassene Packungen」只有 2026-02-28 版：
狀態與現行許可號以藥品清單為準（藥品清單必須下載成功，否則整個 fetch 失敗、排程不改任何頁）；包裝清單的「Stand」比藥品清單舊超過
PACK_MAX_LAG_DAYS 天就不用（不拿舊檔判定），PACK_NOTE 記原因，摘要與 add_current_licenses.py 讀得到。
RAW_FILE 每筆另記 src（prod＝藥品清單、pack＝包裝清單）；validate 改比「不重複許可號數」（藥品清單是劑量層級、包裝清單是包裝層級，列數不能比）。
"""
import io
import re
import time

import openpyxl
import requests

RAW_FILE = "raw/swissmedic_gueltigkeit.json"
LIST_PAGE = "https://www.swissmedic.ch/de/therapeutic-products-lists-data/listen-und-verzeichnisse/verzeichnisse-humanarzneimittel.html"
SITE = "https://www.swissmedic.ch"
# 列表頁上的檔名（不分大小寫；分隔可能是 -、_ 或 %20，2026-11-30 起帶 _ind_日期 後綴）：包裝清單 Zugelassene_Packungen HAM_…；藥品清單 Zugelassene_Arzneimittel HAM_ind_….（排除 oind、Befristet、homant 等其他清單）
PACK_RE = re.compile(r'href="(/dam/[^"]*/zugelassene(?:[-_ ]|%20)packungen(?:[-_ ]|%20)ham[^"/]*\.xlsx)"', re.I)
PROD_RE = re.compile(r'href="(/dam/[^"]*/zugelassene(?:[-_ ]|%20)arzneimittel(?:[-_ ]|%20)ham(?:[-_]de[-_]fr|_ind)?(?:_\d{8})?\.[0-9a-f]{8,}\.xlsx)"', re.I)
# 舊網址（2026-11 以前；改版後 404），列表頁解析失敗時才試
URLS = [
    "https://www.swissmedic.ch/dam/swissmedic/de/dokumente/internetlisten/zugelassene_packungen_human.xlsx.download.xlsx/zugelassene_packungen_ham.xlsx",
    "https://www.swissmedic.ch/dam/swissmedic/de/dokumente/internetlisten/zugelassene_packungen_ham.xlsx.download.xlsx/zugelassene_packungen_ham.xlsx",
]
PRODUCT_URLS = [
    "https://www.swissmedic.ch/dam/swissmedic/de/dokumente/internetlisten/zugelassene_arzneimittel_ham_ind.xlsx.download.xlsx/Zugelassene_Arzneimittel_HAM.xlsx",
]
PACK_MAX_LAG_DAYS = 45   # 包裝清單 Stand 比藥品清單舊超過這個天數＝沒有新版，不用
PACK_NOTE = ""           # fetch()／latest_packungen() 填：包裝清單沒用上的原因（空＝有用上）
CURRENT: set = set()   # fetch() 填：包裝清單＋藥品清單的現行許可號；空的就不做「不在清單」判定
MIN_CURRENT = 5000     # 現行許可號少於這個數＝下載或格式有問題，不判定


def _get(url, binary=True):
    last = None
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=180, headers={"User-Agent": "Mozilla/5.0 (compatible; TxGNN/1.0; research)"})
            r.raise_for_status()
            if not binary:
                return r.text
            if r.content[:2] == b"PK":
                return r.content
            raise RuntimeError(f"{url} 回傳的不是 xlsx")
        except Exception as e:
            last = e
            time.sleep(10 * (attempt + 1))
    raise last


_LINKS = {}


def _links():
    """從列表頁解析包裝清單、藥品清單的現行連結（{'pack': url, 'prod': url}；解析不到的鍵不放）"""
    if not _LINKS:
        try:
            html = _get(LIST_PAGE, binary=False)
        except Exception as e:
            print(f"Swissmedic 列表頁讀不到，改試舊網址：{e}")
            return {}
        for k, rx in (("pack", PACK_RE), ("prod", PROD_RE)):
            m = rx.findall(html)
            if m:
                _LINKS[k] = SITE + m[0]
    return _LINKS


def _download(urls=None, kind="pack"):
    """kind＝pack／prod：先用列表頁解析出的連結，失敗再試 urls（預設舊網址）"""
    cand = ([_links()[kind]] if kind in _links() else []) + list(urls or (URLS if kind == "pack" else PRODUCT_URLS))
    last = None
    for url in cand:
        try:
            return _get(url)
        except Exception as e:
            last = e
    raise last or RuntimeError(f"找不到 {kind} 清單的下載連結")


def stand_of(ws):
    """清單表頭上方的「Stand / Etat au: dd.mm.yyyy」→ YYYYMMDD（找不到回空字串）"""
    for row in ws.iter_rows(values_only=True, max_row=12):
        for x in row or ():
            m = re.search(r"Stand\s*/\s*Etat au:\s*(\d{1,2})\.(\d{1,2})\.(\d{4})", str(x or ""))
            if m:
                return f"{m.group(3)}{int(m.group(2)):02d}{int(m.group(1)):02d}"
    return ""


def _days(a, b):
    import datetime as dt
    f = lambda s: dt.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    return (f(a) - f(b)).days


def latest_packungen(prod_stand=None):
    """包裝清單的 (bytes, stand)；沒有新版（Stand 比藥品清單或今天舊超過 PACK_MAX_LAG_DAYS 天）或下載失敗回 (None, 原因)"""
    global PACK_NOTE
    try:
        data = _download(kind="pack")
    except Exception as e:
        PACK_NOTE = f"包裝清單下載失敗：{e}"
        return None, PACK_NOTE
    st = stand_of(openpyxl.load_workbook(io.BytesIO(data), read_only=True).active)
    ref = prod_stand or time.strftime("%Y%m%d")
    if not st or _days(ref, st) > PACK_MAX_LAG_DAYS:
        PACK_NOTE = (f"Swissmedic 包裝清單（Zugelassene Packungen）沒有新版：Stand {st or '不明'}，"
                     f"比{'藥品清單 Stand ' + ref if prod_stand else '今天'}舊超過 {PACK_MAX_LAG_DAYS} 天，不用舊檔判定")
        return None, PACK_NOTE
    PACK_NOTE = ""
    return data, st


def _day(v):
    if v is None:
        return None
    if hasattr(v, "strftime"):
        return v.strftime("%Y%m%d")
    s = str(v).strip()
    if s.lower().startswith("unbegrenzt"):
        return ""
    m = re.match(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", s) or None
    if m:
        return f"{m.group(3)}{int(m.group(2)):02d}{int(m.group(1)):02d}"
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    return f"{m.group(1)}{m.group(2)}{m.group(3)}" if m else None


def _rows(ws, key_cols):
    head, out = None, []
    for row in ws.iter_rows(values_only=True):
        if head is None:
            if row and row[0] and str(row[0]).startswith("Zulassungs"):
                head = [str(x or "").split("\n")[0].strip().rstrip("*").strip() for x in row]
            continue
        rec = dict(zip(head, row))
        k = next((str(rec.get(c) or "").strip() for c in key_cols if rec.get(c) is not None), "")
        if k.isdigit():
            out.append({"zulassung": k, "gueltig": _day(rec.get("Gültigkeitsdauer der Zulassung"))})
    if head is None or "Gültigkeitsdauer der Zulassung" not in head:
        raise RuntimeError(f"找不到表頭或有效期限欄：{head}")
    return out


def fetch():
    """藥品清單（必要）＋包裝清單（有新版才用）。藥品清單下載或解析失敗就丟例外（排程不改頁）"""
    ws = openpyxl.load_workbook(io.BytesIO(_download(kind="prod")), read_only=True).active
    prod_stand = stand_of(ws)
    out = [dict(r, src="prod") for r in _rows(ws, ("Zulassungs-", "Zulassungs-nummer"))]
    print(f"Zugelassene Arzneimittel HAM：Stand {prod_stand}，{len(out)} 列、{len({r['zulassung'] for r in out})} 個許可號")
    pack, st = latest_packungen(prod_stand)
    if pack:
        pr = [dict(r, src="pack") for r in _rows(openpyxl.load_workbook(io.BytesIO(pack), read_only=True).active,
                                                  ("Zulassungs-nummer", "Zulassungs-"))]
        print(f"Zugelassene Packungen：Stand {st}，{len(pr)} 列")
        out = pr + out
    else:
        print(PACK_NOTE)
    keys = {r["zulassung"] for r in out}
    CURRENT.clear()
    if len(keys) >= MIN_CURRENT:
        CURRENT.update(keys)
    return out


def _fetch_products():
    """（舊介面，保留給其他工具）藥品清單的 [{zulassung, gueltig}]；失敗回空清單"""
    try:
        ws = openpyxl.load_workbook(io.BytesIO(_download(kind="prod")), read_only=True).active
        return _rows(ws, ("Zulassungs-", "Zulassungs-nummer"))
    except Exception as e:
        print(f"Zugelassene Arzneimittel HAM 下載失敗：{e}")
        return []


def confirmed_absent(lid):
    """給 license_refresh：兩份現行清單都沒有（而且清單有成功下載）＝確認已不是現行許可"""
    return bool(CURRENT) and str(lid).strip().isdigit() and str(lid).strip() not in CURRENT


def preprocess(bundle):
    """兩份現行清單都沒有的許可號標 cancelled（swissmedic_not_listed＝第一次發現日）；又出現的取消標記。有改回 True"""
    if not CURRENT:
        return False
    today = time.strftime("%Y-%m-%d")
    ch = False
    for r in (bundle.get("tfda") or {}).get("records") or []:
        lid = str(r.get("license_id") or "").strip()
        if not lid.isdigit():
            continue
        if lid in CURRENT:
            if r.get("swissmedic_not_listed"):
                r.pop("swissmedic_not_listed", None)
                r.pop("license_status", None)
                ch = True
        elif not r.get("swissmedic_not_listed"):
            r["swissmedic_not_listed"] = today
            r["license_status"] = "cancelled"
            ch = True
    return ch


def validate(new, old):
    p = []
    keys = {r["zulassung"] for r in new}
    if len(keys) < MIN_CURRENT:
        p.append(f"只解析出 {len(keys)} 個許可號，疑似格式改變")
    bad = sum(1 for r in new if r["gueltig"] is None)
    if bad > 0.01 * max(1, len(new)):
        p.append(f"{bad} 筆有效期限無法解析")
    if old:
        ok = {r["zulassung"] for r in old}
        if len(keys) < 0.9 * len(ok):
            p.append(f"許可號 {len(keys)} 個比上次 {len(ok)} 個少超過 10%")
    return p


def status_index(new):
    idx = {}
    for r in new:
        g = r["gueltig"]
        if g is None:
            continue
        cur = idx.get(r["zulassung"])
        # 無限期（""）最大；否則取最晚日期
        if cur is None or cur != "" and (g == "" or g > cur):
            idx[r["zulassung"]] = g
    return idx


def record_id(rec):
    return str(rec.get("license_id") or "").strip()


def update(rec, new):
    """只在狀態會翻轉時寫：新期限已過（→註銷），或原本寫了已過期限、現在清單上仍有效（→有效）。
    單純補上未來期限不算變動（意義沒變，也不改證據包）。"""
    today = time.strftime("%Y%m%d")
    old = re.sub(r"[^0-9]", "", str(rec.get("expiry_date") or ""))[:8]
    old_past = len(old) == 8 and old < today
    new_past = bool(new) and new < today
    if old_past == new_past:
        return False
    rec["expiry_date"] = new
    return True


# 2026-11-24（用戶決定「程式產生許可證表」）：每週排程（license_refresh_20261029.py 的 sync_tables 掛鉤）在概覽表同步之後，
# 依證據包把 Marktinformationen 段落的程式許可證表重排（scripts/sync_license_tables.py --bundles；只寫有變的頁）。
# PAGE_NOTE：排程 3b 自我檢查允許的非表格列（程式區塊標記、來源句、部分紀錄句、沒有紀錄的說明句）。
def _slt(site_dir):
    import importlib.util
    from pathlib import Path
    s = importlib.util.spec_from_file_location("sync_license_tables", Path(site_dir) / "scripts" / "sync_license_tables.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def sync_tables(site_dir, bundles):
    """回傳 [(頁, 欄位, 前值, 後值)]；所有有證據包的頁都比對（只寫內容有變的），不只 bundles 列出的藥"""
    import difflib
    from pathlib import Path
    m = _slt(site_dir)
    drugs = Path(site_dir) / "docs" / "_drugs"
    before = {p.name: p.read_text(encoding="utf-8") for p in drugs.glob("*.md")}
    out = []
    for name in m.run(from_bundles=True):
        new = (drugs / name).read_text(encoding="utf-8")
        for l in difflib.unified_diff(before[name].split("\n"), new.split("\n"), lineterm="", n=0):
            if l[:1] in "+-" and not l.startswith(("+++", "---")) and l[1:].startswith("|"):
                out.append((name[:-3], "Zulassungstabelle (programmatisch)", l[1:] if l[0] == "-" else "", l[1:] if l[0] == "+" else ""))
    return out


try:
    import importlib.util as _ilu
    from pathlib import Path as _P
    _s = _ilu.spec_from_file_location("_slt_note", _P(__file__).resolve().parent / "sync_license_tables.py")
    _m = _ilu.module_from_spec(_s)
    _s.loader.exec_module(_m)
    PAGE_NOTE = _m.PAGE_NOTE
except Exception:  # 站上的 license_adapter 被母目錄當模組載入時，路徑一定在 scripts/ 下；這裡只防萬一
    PAGE_NOTE = r"^<!-- licenses:(begin|end) -->$"
