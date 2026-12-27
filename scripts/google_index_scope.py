#!/usr/bin/env python3
"""把只擋 Google 的頁移出 sitemap.xml，完整清單另存成 sitemap-bing.xml。

2026-12-27 用戶決定（試行，只有 chtxgnn.yao.care）：只有模型預測的 L5 藥物頁與單則新聞頁帶
<meta name="googlebot" content="noindex">（docs/_includes/head_custom.html），Bing 等照常收錄。
Google 用的 sitemap 不該列不收錄的頁，所以建置後分成兩份：
    sitemap.xml       Google 用（robots.txt 指的就是這份）
    sitemap-bing.xml  完整清單，只在 Bing Webmaster 提交，不寫進 robots.txt（Google 也讀 robots.txt）

判斷依據是建置出來的頁面實際有沒有那個標記，不另外算一次等級。要排在 stamp_sitemap_lastmod.py 之後。
用法：python3 scripts/google_index_scope.py ./_site
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

URL_RE = re.compile(r"[ \t]*<url>.*?</url>\s*", re.S)
LOC_RE = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>")
META_RE = re.compile(r"<meta\b[^>]*>", re.I)
LEVEL_RE = re.compile(r'pageEvidenceLevel:\s*"([^"]*)"')


def has_noindex(html: str, name: str) -> bool:
    return any(
        re.search(rf'name=["\']{name}["\']', m, re.I) and re.search(r"\bnoindex\b", m, re.I)
        for m in META_RE.findall(html)
    )


def main() -> int:
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    sitemap = site / "sitemap.xml"
    full = site / "sitemap-bing.xml"
    # 同一份 _site 重跑時從完整清單重算，不會把 sitemap-bing.xml 越改越少
    xml = (full if full.is_file() else sitemap).read_text(encoding="utf-8")
    drop: set[str] = set()
    levels: dict[str, list[int]] = {}
    news = [0, 0]
    blocks = URL_RE.findall(xml)
    for block in blocks:
        loc = LOC_RE.search(block).group(1)
        path = unquote(urlparse(loc).path)
        page = site / path.lstrip("/") / "index.html"
        if not path.endswith("/") or not page.is_file():
            continue
        html = page.read_text(encoding="utf-8")
        blocked = has_noindex(html, "googlebot")
        if blocked:
            drop.add(loc)
        if path.startswith("/drugs/") and path != "/drugs/":
            level = LEVEL_RE.search(html)
            key = level.group(1) if level else "?"
            levels.setdefault(key, [0, 0])[blocked] += 1
            if blocked != (key == "L5"):
                raise ValueError(f"標記與證據等級不符：{path}（{key}，googlebot noindex={blocked}）")
        if path.startswith("/news/") and path != "/news/":
            news[blocked] += 1
            if not blocked and not has_noindex(html, "robots"):
                raise ValueError(f"新聞頁沒有標記：{path}")
    if len(drop) == len(blocks):
        raise ValueError("所有網址都被擋，不改 sitemap")

    def keep(m: re.Match) -> str:
        return "" if LOC_RE.search(m.group(0)).group(1) in drop else m.group(0)

    google = URL_RE.sub(keep, xml)
    full.write_text(xml, encoding="utf-8")
    sitemap.write_text(google, encoding="utf-8")
    print(f"[google-scope] 完整 {len(blocks)}、Google {len(blocks) - len(drop)}、只擋 Google {len(drop)}")
    print("[google-scope] 藥物頁各等級（給 Google／只擋 Google）："
          + "、".join(f"{k} {a}/{b}" for k, (a, b) in sorted(levels.items()))
          + f"；新聞頁 {news[0]}/{news[1]}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001 —— sitemap 沒分成不該擋住整站部署，但要看得到
        print(f"::warning title=sitemap 沒有分成 Google 與 Bing 兩份::{type(exc).__name__}: {exc}")
        raise SystemExit(0) from None
