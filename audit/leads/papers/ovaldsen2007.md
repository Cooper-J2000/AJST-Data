# 文献索引：Ovaldsen+2007（24 个 GRB 的宿主星系搜寻与 OT 候选体监测）

- paper_key: ovaldsen2007
- paper: Ovaldsen+2007, ApJ 662, 294（DOI 10.1086/517962；arXiv:astro-ph/0703388）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050412, GRB050603A, GRB050714B, GRB050826A, GRB051006A, GRB051117B

## 为什么是文献级卡

Ovaldsen+2007 对 24 个 GRB 做 VLT 宿主星系搜寻与 OT 候选体监测：Table 1 逐暴给 XRT 位（GRB 050714B 行转引 Butler+2006），另有逐暴 OT 候选体的测光与变源性判别（GRB 050714B 为 Table 5：四候选源 R/I/V/B 测光均非变、「not considered as OT candidates」，并给叠加深限）。审 GRB050714B（PR #1663）时逐值核对了其 Table 5/Table 1，并确认该文还覆盖上列其余库内源（≥3 门槛达成）。其余 24 暴样本中的库内命中源待后续审核者按 VoR 扩充；本卡只做索引，不含可采纳数值，逐暴所在表号以 VoR 为准。

版本状态：IOP VoR PDF（10 页）实取核对（2026-12-11，GRB050714B 行）；arXiv:astro-ph/0703388 TeX 交叉核对。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050714B | Table 1/5 | 无（本 PR #1663 即审该源） | reviewed（本 PR） | 已消化：Table 5 四候选源非变判别（支撑 R 行 discard=y 与 swiftgrbba host_galaxy 误挂辨析，见 PR 待决②）、Table 1 XRT 位备查 |
| GRB050412 | 候选体监测样本（表号待核） | 无（待各源认领） | free | XRT 位＋OT 候选体测光/变源判别；接手者按增量门槛判读 |
| GRB050603A | 候选体监测样本（表号待核） | 无（待各源认领） | free | 同上 |
| GRB050826A | 候选体监测样本（表号待核） | 无（待各源认领） | free | 同上 |
| GRB051006A | 候选体监测样本（表号待核） | 无（待各源认领） | reviewed | 同上 |
| GRB051117B | 候选体监测样本（表号待核） | 无（待各源认领） | reviewed | 同上 |

## 增量门槛判读

- **GRB050714B**：本 PR 已消化（候选体非变判别与 XRT 位备查均写入 info comment/行 comment/PR 待决②）。
- **其余 6 源**：OT 候选体测光/非变判别若未见于各自库内 lc/host_galaxy，可能构成增量（门槛 1）；Table 1 的 XRT 位为转引 Butler+2006（目录/GCN 可溯源），不单独构成增量。接手时逐源判读。

## 待决

- 无（纯索引卡）。
