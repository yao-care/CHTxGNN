

## 原適應症取自多成分配方的頁更正（2026-12-01）

用戶 2026-12-01 決定「只改確實錯的那類」：快速總覽原適應症寫的是多成分配方（胺基酸配方、維生素／礦物質複方、感冒或祛痰複方、透析液、心臟停搏液、順勢療法複方等，本藥只是其中一個成分）的適應症或類別原文的頁，逐頁對照證據包全部品項（Release data-20261125-010427）更正：本藥另有自己單方或主成分品項的改成該品項的登記原文，沒有的改成本站「本地資料未記載」寫法。
- 19 頁：threonine、xylitol、thymol、glutamic_acid、cysteine、isoleucine、valine、nitrogen、aspartic_acid、glycine、serine、tryptophan、pantothenic_acid、phenylalanine、histidine、tyrosine、centella_asiatica、pheniramine、benzocaine。紀錄 `ch-lic-20261201y-<藥>-N`：格子 19 筆、description 19 筆（field: description）、正文以配方適應症為前提的推論句加註 6 筆（模型預測與等級不動）。改成本藥自己品項原文的：benzocaine。
- 照留：固定複方（本藥只以該複方上市）、本藥自己品項的類別／ATC 原文、拼法不同的本藥品項、True Test 過敏原貼片 3 頁（第四輪規則）。
- 量測與判讀：母目錄分身以兩支偵測（A：原適應症文字只對得到多成分／診斷用／非本藥品項；B：本藥單方品項找不到支持）全量掃 28 站，A 命中的頁逐頁判讀；更正後同一支偵測重掃，本站剩下的命中都屬照留類。

## 作用機轉紀錄補做（2026-12-01）

- 2026-12-01 補做（用戶要求不留待決事項）：`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，31 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。
