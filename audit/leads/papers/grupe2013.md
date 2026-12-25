# 文献索引：Grupe+2013（Swift 9 年 GRB 样本：prompt–afterglow 新关系与聚类分类）

- paper_key: grupe2013
- paper: Grupe+2013, ApJS 209, 20（DOI 10.1088/0067-0049/209/2/20；arXiv:1305.3236。VoR IOP HTML 已实际打开通读 §4.4 分类节，2026-12-25）
- date: 2026-12-25
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB081016B, GRB110726A, GRB051221A, GRB070809, GRB121226A, GRB080426, GRB090426, GRB100724A, GRB050416A, GRB050819, GRB060428B, GRB061218, GRB130608A

## 为什么是文献级卡

该文是 Swift/BAT 9 年（2004-12–2013）GRB 样本的 prompt 性质目录（逐暴 T90 / fluence / peak flux /
谱指数 Γ 等，目录型数值与 `external/swift_bat`、`external/swift_grb` 快照大体同源）＋一项**三维聚类
分类**（T90、15-150 keV fluence、Γ，centroid linkage；建议 cutoff 0.8 s，引 Bromberg+2013）。
目录型表格对库内源无增量（转引型，不开源级卡）；**有系统性增量的只有 §4.4 的分类结论**——
若干暴的 sgrb/lgrb 归属与「按目录 t90>2 s 判 lgrb」的机械判据相反，各源审核 sub_tag 时必须
回 §4.4 原句逐字核对，故建本卡索引。

## 涉及源一览

（仅列 §4.4 正文**点名给出分类结论**的库内源；样表其余 ~900 个 prompt 目录源为转引型，判读见
「增量门槛判读」第 2 条，不逐源列表，接手者按源名在文中检索。）

| 源 | 表号 | 源级卡 | status | 增量判读（Grupe+2013 §4.4 分类 vs 库内现状 2026-12-25） |
|---|---|---|---|---|
| GRB081016B | §4.4 正文 | 无（本 PR #2306 即审核） | extracted（分类原句已 VoR 逐字核对） | **short**（观测 T90=2.6 s 但低注量 ~1e-7 erg cm-2、Γ=0.79）；本 PR 已按此判 sgrb |
| GRB110726A | §4.4 正文 | 无 | mention-only | **short**（T90=5.2 s、Γ=0.64）；库内现状 sub_tag=lgrb（reviewed）→ 冲突，待该源复审 |
| GRB051221A | §4.4 正文 | 无 | mention-only | **long**（"previously considered short bursts GRB 050724 and GRB 051221A … are long GRBs"）；库内现状 sgrb（reviewed）→ 冲突，待复审 |
| GRB070809 | §4.4 正文 | 无 | mention-only | **long**；库内现状 sgrb（reviewed）→ 冲突，待复审 |
| GRB121226A | §4.4 正文 | 无 | mention-only | **long**；库内现状 sgrb（reviewed）→ 冲突，待复审 |
| GRB080426 | §4.4 正文 | 无 | mention-only | **long**；库内现状 lgrb（reviewed）→ 一致 |
| GRB090426 | §4.4 正文 | 无 | mention-only | **long**；库内现状 sub_tag 空（未审） |
| GRB100724A | §4.4 正文 | 无 | mention-only | **long**；库内现状 sub_tag 空（reviewed） |
| GRB050416A | §4.4 正文（第三组） | 无 | mention-only | XRF 组；库内现状 XRF（reviewed）→ 一致 |
| GRB050819 | §4.4 正文（第三组） | 无 | mention-only | XRF 组；库内现状 lgrb（reviewed）→ 待复审 |
| GRB060428B | §4.4 正文（第三组） | 无 | mention-only | XRF 组；库内现状 sub_tag 空 |
| GRB061218 | §4.4 正文（第三组） | 无 | mention-only | XRF 组；库内现状 sub_tag 空（reviewed） |
| GRB130608A | §4.4 正文（第三组） | 无 | mention-only | XRF 组；库内现状 lgrb（reviewed）→ 待复审 |

离群点（§4.4 剔除，不计入两组）：GRB 060202B（15-150 keV 极软谱，Aharonian+2009）、
GRB 060218（低光度 SN-GRB，Soderberg+2006）。§4.4 点名但**库内暂无对应 info/ 的源**：
GRB 050724、071227、080905、081024、120403A（long 组）与 050824、080520（XRF 组）——
分类表述留此备查；out_of_repo 键暂不填（该键要求逐源先开 new-source Issue，分类性点名
不构成建源依据，同 anderson2018 卡先例）。

## 增量门槛判读

1. 上述 13 源过门槛第 2 条（**分类口径与「目录 t90>2 s ⇒ lgrb」机械判据冲突**，换用库内口径
   时会真出错）：接手这些源的 sub_tag 时必须回 §4.4 原句核对。本卡一律 status=mention-only
   （未替接手者提取数值），GRB081016B 除外——其分类原句已在本 PR VoR 逐字核对并入库。
2. 样表其余 ~900 个 prompt 目录源（逐暴 T90/fluence/peak flux/Γ）：目录值转引、与
   `external/swift_bat` / `external/swift_grb` 快照同源 → 纯汇总转引，**不开源级卡**。

## 待决

- 4 个已 reviewed 源的 sub_tag 与本文分类相反（GRB110726A：lgrb ↔ short；GRB051221A /
  GRB070809 / GRB121226A：sgrb ↔ long）：是否回修由各源自审/维护者裁定，本 PR 不代改；
- 本文样表 prompt 目录是否需要逐源与 `external/swift_grb` 快照对账：建议不需要（同源目录值）。
