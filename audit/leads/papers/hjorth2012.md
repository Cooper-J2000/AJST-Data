# 文献索引：Hjorth+2012（TOUGH Survey I——样本设计、余辉跟进、巡天目录与观测）

- paper_key: hjorth2012
- paper: Hjorth+2012, ApJ 756, 187（DOI 10.1088/0004-637X/756/2/187；arXiv:1205.3162）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050714B, GRB050820A, GRB050915A, GRB051001, GRB060306, GRB060805A, GRB060923C, GRB050819

## 为什么是文献级卡

TOUGH I（The Optically Unbiased GRB Host survey）覆盖整个 TOUGH 样本：Table 2 逐暴给 XRT 精化位，Table 3「Catalog of Survey Results」给逐暴宿主识别的天体测量位与 R/Ks 测光（正文声明全篇 Vega 系统）。审 GRB050714B（PR #1663）时逐值核对了其 Table 3 行（宿主天测位/R/Ks 已采信入 info）与 Table 2 XRT 位，并确认 Table 3 还覆盖上列其余库内源（≥3 门槛达成）。该文实际覆盖面远不止下表（全 TOUGH 样本数十暴），其余库内命中源待后续审核者按 VoR 扩充；本卡只做索引，不含可采纳数值。

版本状态：IOP VoR 页面实取核对（2026-12-11，GRB050714B 行）；arXiv:1205.3162 v2 TeX 交叉核对。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050714B | Table 2/3 | 无（本 PR #1663 即审该源） | reviewed（本 PR） | 已消化：Table 3 宿主天测位/R/Ks 入 info（pos_ref/host_galaxy），Table 2 XRT 位在 comment 并列备查 |
| GRB050820A | Table 3 | 无（待各源认领） | reviewed | Table 3 巡天目录行（位置/R/Ks，Vega）；接手者比对各自 host_galaxy 是否已覆盖 |
| GRB050915A | Table 3 | 无（待各源认领） | free | 同上 |
| GRB051001 | Table 2/3 | 无（本 PR #2309 即审该源） | reviewed（本 PR） | 已消化：Table 3 宿主位 23:23:48.800/-31:31:23.45、R=24.36±0.13、Ks=21.13±0.35（Vega）经 IOP VoR HTML（2026-12-25 实取）逐格复核，与 host_galaxy 既有原值一致；Table 2 XRT 增强位 23:23:48.72/-31:31:23.4（1.7″）采信入 info 定位（pos_ref/pos_error_confidence=90） |
| GRB060306 | Table 3 | 无（待各源认领） | free | 同上 |
| GRB060805A | Table 3 | 无（待各源认领） | free | 同上 |
| GRB060923C | Table 3 | 无（待各源认领） | reviewed | 同上 |
| GRB050819 | Table 1/2/3 | 无（本 PR #2074 即审该源，2026-12-19 扩充） | reviewed（本 PR） | 已消化：Table 3 宿主位 23:55:01.598/+24:51:38.16、R=24.10±0.09（Vega）逐值复核入 host_galaxy，Table 1 XRT 位 23:55:01.62/+24:51:39.0（1.5″）与 z=2.5043（E，ref 13）核入 info（pos_ref 采 swift_xrt_live 1.7″）；Table 2 行未见特殊口径 |

## 增量门槛判读

- **GRB050714B**：本 PR 已消化（Table 3 天测位/R/Ks 采信、Table 2 XRT 位备查），不开源级卡。
- **其余 6 源**：Table 3 行为「宿主识别 + R/Ks 巡天测光（Vega）」，属宿主属性而非余辉测光；若各自 host_galaxy 尚无该组测光/该文天测位更优，可能构成增量（门槛 1/3），接手时逐源判读，本卡不批量开源级卡。

## 待决

- 无（纯索引卡；全样本覆盖清单留待后续审核者按 VoR 扩充）。
