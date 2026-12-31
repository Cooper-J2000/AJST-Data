# 文献索引：Hjorth+2012（TOUGH Survey I——样本设计、余辉跟进、巡天目录与观测）

- paper_key: hjorth2012
- paper: Hjorth+2012, ApJ 756, 187（DOI 10.1088/0004-637X/756/2/187；arXiv:1205.3162）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050714B, GRB050819, GRB050820A, GRB050822, GRB050915A, GRB051001, GRB051117B, GRB060306, GRB060805A, GRB060923A, GRB060923C, GRB070103, GRB070129A, GRB070328, GRB070419B, GRB070808

## 为什么是文献级卡

TOUGH I（The Optically Unbiased GRB Host survey）覆盖整个 TOUGH 样本：Table 2 逐暴给 XRT 精化位，Table 3「Catalog of Survey Results」给逐暴宿主识别的天体测量位与 R/Ks 测光（正文声明全篇 Vega 系统）。审 GRB050714B（PR #1663）与 GRB050819（PR #2074）时逐值核对了各自 Table 3 行；2026-12-25 审 GRB070808（PR #2259）时核对其 Table 3 行（候选宿主 R=26.71±0.33、Ks=21.77±0.37，正文 §3.2 确认其为 ERO）并通读 Table 2/3，把覆盖清单从 8 源扩为 16 源（库外尚有 GRB 051006、060719、060814、060908、061021、070306 等，见「待决」）。本卡只做索引，不含可采纳数值。

版本状态：IOP VoR HTML 页面实取核对（2026-12-11 GRB050714B 行；2026-12-25 Table 2/3 全表相关行 + §3.2 ERO 段，随 PR #2259）；arXiv:1205.3162 v2 TeX 交叉核对（2026-12-11）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050714B | Table 2/3 | 无（PR #1663 即审该源） | reviewed | 已消化：Table 3 宿主天测位/R/Ks 入 info（pos_ref/host_galaxy），Table 2 XRT 位在 comment 并列备查 |
| GRB050819 | Table 1/2/3 | 无（PR #2074 即审该源，2026-12-19 扩充） | reviewed | 已消化：Table 3 宿主位/R 逐值复核入 host_galaxy |
| GRB050820A | Table 3 | 无 | reviewed | Table 3 巡天目录行（位置/R/Ks，Vega）；接手者比对各自 host_galaxy 是否已覆盖 |
| GRB050822 | Table 2/3（R 24.19±0.08、Ks 20.78±0.20、z=1.434 E） | 无 | reviewed | 库内 z 一致；宿主 R/Ks 接手时比对 |
| GRB050915A | Table 2/3（R 24.56±0.16、Ks 20.69±0.24、z=2.5273 E） | 无 | free | 同上 |
| GRB051001 | Table 2/3（R 24.36±0.13、Ks 21.13±0.35、z=2.4296 E） | `leads/GRB051001.md`（extracted） | free | 开卡：z 正式引用候选 + 宿主 R/Ks |
| GRB051117B | Table 2/3（R 21.06±0.02、Ks 17.75±0.05、z=0.481 E） | 无 | reviewed | z 已落库；宿主测光接手时比对 |
| GRB060306 | Table 2/3（R 24.09±0.08、Ks 19.95±0.17、z 空；Table 2 XRT 位 02:44:22.88 −02:08:54.7、1.4″） | 无（PR #2689 2027-01-01 fsy@qoder 审毕，源级卡已删） | extracted（PR #2689：IOP VoR HTML+arXiv v2 TeX 逐值核对；host_galaxy 沿用宿主位 02:44:22.930 −02:08:54.55 与 R/Ks（Vega）；z 列空之出处链已裁决=Krühler+2015 z=1.5585/1.5597 确认 z=1.56） | 已消化 |
| GRB060805A | Table 2/3（双候选 A R 23.48±0.03/Ks 20.69±0.15；B R 25.11±0.14/Ks 21.66±0.38，z 空） | `leads/GRB060805A.md`（extracted） | free | 开卡：双候选测光完整转录 |
| GRB060923A | Table 2/3（R 26.07±0.24、Ks >21.25，z 空） | 无 | reviewed | 库内 z=2.6(phot)；宿主仅 R 探测，接手时比对 |
| GRB060923C | Table 2/3（R 25.45±0.18、Ks 21.73±0.34，z 空） | 无 | reviewed | 宿主测光接手时比对 |
| GRB070103 | Table 2/3（R 24.18±0.14、Ks 21.07±0.36、z=2.6208 E） | 无 | reviewed | z 已落库（Krühler+2012）；宿主测光接手时比对 |
| GRB070129A | Table 2/3（R 24.39±0.12、Ks 21.01±0.18、z=2.3384 E） | 无 | reviewed | 同上（Krühler+2012） |
| GRB070328 | Table 2/3（R 24.43±0.13、Ks >20.98、z=2.0627 A） | 无 | reviewed | 同上（Krühler+2015） |
| GRB070419B | Table 2/3（R 25.23±0.20、Ks >21.22、z=1.9591 E） | 无 | reviewed | 同上（Krühler+2015） |
| GRB070808 | Table 2/3 + §3.2（XRT 位 00:27:03.36 +01:10:34.4，1.5″；候选宿主 R 26.71±0.33、Ks 21.77±0.37，z 空） | 无（PR #2259 即审该源） | reviewed（本 PR） | 已消化：候选宿主 R/Ks（ERO，R−Ks≈5）与 25% 混合概率入 comment，host_galaxy 不建立；Table 2 XRT 位与 swift_xrt_live 采值一致 |

## 增量门槛判读

- **开源级卡（3；GRB060306 已随 PR #2689 审毕删卡）**：GRB051001、GRB060306、GRB060805A——宿主 R/Ks 与 z 列状态为库内检索拿不到的数值/口径（门槛 1），且后两者与库内现红移存在待裁决冲突（门槛 2）；卡内含 TOUGH I Table 3 行原样值。
- **不开卡（13）**：两个已消化源（GRB050714B、GRB050819）；GRB070808 本 PR 已审完毕；其余库内源的 z 与库内一致或宿主测光可由接手者按本卡表格逐值比对，不满足增量门槛。

## 待决

- 无新增（纯索引卡；全样本覆盖清单已按 2026-12-25 VoR 通读扩至 16 个库内源）。
- 库外源（GRB 051006、060719、060814、060908、061021、070306 等）是否开 `new-source` Issue 由维护者裁定（PR #2259 审核端无远端写权限，未代开）。
- sources: GRB050714B, GRB050820A, GRB050915A, GRB051001, GRB060306, GRB060805A, GRB060923C, GRB050819
TOUGH I（The Optically Unbiased GRB Host survey）覆盖整个 TOUGH 样本：Table 2 逐暴给 XRT 精化位，Table 3「Catalog of Survey Results」给逐暴宿主识别的天体测量位与 R/Ks 测光（正文声明全篇 Vega 系统）。审 GRB050714B（PR #1663）时逐值核对了其 Table 3 行（宿主天测位/R/Ks 已采信入 info）与 Table 2 XRT 位，并确认 Table 3 还覆盖上列其余库内源（≥3 门槛达成）。该文实际覆盖面远不止下表（全 TOUGH 样本数十暴），其余库内命中源待后续审核者按 VoR 扩充；本卡只做索引，不含可采纳数值。
版本状态：IOP VoR 页面实取核对（2026-12-11，GRB050714B 行）；arXiv:1205.3162 v2 TeX 交叉核对。
| GRB050714B | Table 2/3 | 无（本 PR #1663 即审该源） | reviewed（本 PR） | 已消化：Table 3 宿主天测位/R/Ks 入 info（pos_ref/host_galaxy），Table 2 XRT 位在 comment 并列备查 |
| GRB050820A | Table 3 | 无（待各源认领） | reviewed | Table 3 巡天目录行（位置/R/Ks，Vega）；接手者比对各自 host_galaxy 是否已覆盖 |
| GRB050915A | Table 3 | 无（待各源认领） | free | 同上 |
| GRB051001 | Table 2/3 | 无（本 PR #2309 即审该源） | reviewed（本 PR） | 已消化：Table 3 宿主位 23:23:48.800/-31:31:23.45、R=24.36±0.13、Ks=21.13±0.35（Vega）经 IOP VoR HTML（2026-12-25 实取）逐格复核，与 host_galaxy 既有原值一致；Table 2 XRT 增强位 23:23:48.72/-31:31:23.4（1.7″）采信入 info 定位（pos_ref/pos_error_confidence=90） |
| GRB060306 | Table 3 | 无（PR #2689 2027-01-01 审毕） | extracted（PR #2689：Table 3 宿主位/R/Ks 逐值核；已消化，同前节） | 已消化 |
| GRB060805A | Table 3 | 无（待各源认领） | free | 同上 |
| GRB060923C | Table 3 | 无（待各源认领） | reviewed | 同上 |
| GRB050819 | Table 1/2/3 | 无（本 PR #2074 即审该源，2026-12-19 扩充） | reviewed（本 PR） | 已消化：Table 3 宿主位 23:55:01.598/+24:51:38.16、R=24.10±0.09（Vega）逐值复核入 host_galaxy，Table 1 XRT 位 23:55:01.62/+24:51:39.0（1.5″）与 z=2.5043（E，ref 13）核入 info（pos_ref 采 swift_xrt_live 1.7″）；Table 2 行未见特殊口径 |
- **GRB050714B**：本 PR 已消化（Table 3 天测位/R/Ks 采信、Table 2 XRT 位备查），不开源级卡。
- **其余 6 源**：Table 3 行为「宿主识别 + R/Ks 巡天测光（Vega）」，属宿主属性而非余辉测光；若各自 host_galaxy 尚无该组测光/该文天测位更优，可能构成增量（门槛 1/3），接手时逐源判读，本卡不批量开源级卡。
- 无（纯索引卡；全样本覆盖清单留待后续审核者按 VoR 扩充）。
