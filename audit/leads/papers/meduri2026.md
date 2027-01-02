- paper_key: meduri2026
- paper: Meduri & Desai 2026, arXiv:2610.30722（"Search for high-energy neutrinos from Einstein Probe detected Fast X-ray Transients using 14 years of IceCube muon track data"；截至 2027-01-02 无期刊卷页/DOI，仅预印本 v1）
- date: 2027-01-02
- helper: Rusty-Harpoon@Zcode(A)
- sources: EP260119a, EP250404a, EP250416a, EP250427a, EP250704a, EP250821a, EP250827a

# 为什么是文献级卡

本文对 27 个 EP 快 X 射线暂现源（FXT）做 IceCube 14 年 muon track 数据的时间积分中微子搜索，
表 I 给出逐源的 z、位置、TS、n̂s、γ̂、p_local、n90_s 与 90% C.L. 中微子通量上限
（E²Φ(E)，GeV cm⁻² s⁻¹，E⁻² 谱假设）。本文涉及 7 个库内已存在源（其余 ~20 个 EP FXT
不在库内、且未开 new-source Issue，故不列入 out_of_repo）。结论行：27 源均无统计显著
超出（正文 "We do not find any statistically significant excess for any FXT"）。

# 涉及源一览

| 源 | 表号（Table I 行） | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| EP260119a | Table I 第 27 行 | —（本 PR 被审源，数值由本 PR 自己开原文核对） | reviewed（#2792） | 过门槛（中微子通量上限为新物理量）；articles[] 已登记本文 |
| EP250404a | Table I 第 21 行 | leads/EP250404a.md | 未 reviewed（建卡时 info 无 audit 标记） | 过门槛 |
| EP250416a | Table I 第 22 行 | 无（已 reviewed，按「reviewed 残卡警告」不开卡） | reviewed | 过门槛但源已 reviewed；如需增量请接手者重读原文表 I |
| EP250427a | Table I 第 23 行 | 无（已 reviewed） | reviewed | 同上 |
| EP250704a | Table I 第 24 行 | 无（已 reviewed） | reviewed | 同上（正文另提及 TS=3.74 为全表次高） |
| EP250821a | Table I 第 25 行 | leads/EP250821a.md | 未 reviewed | 过门槛 |
| EP250827a | Table I 第 26 行 | 无（已 reviewed） | reviewed | 同 EP250416a |

# 增量门槛判读

- 过门槛的量：各源 90% C.L. 中微子通量上限 E²Φ(E)（GeV cm⁻² s⁻¹，E⁻² 谱假设）与
  TS/n̂s/p_local——GCN/目录检索拿不到，属 §3.9「非 SCHEMA 字段物理量写 comment」候选。
- 未对已 reviewed 的 4 源（EP250416a/EP250427a/EP250704a/EP250827a）开源级卡：避免
  「reviewed 残卡」警告；本卡即为索引，接手者（如有复审）按本卡回原文表 I。
- 正文另点名 EP250302a、EP250821a、EP250827a 有 VLT 跟随（引言线索，未给数值）。

# 待决

- 无。本文为中微子上限类样本论文，不提供测光表，不涉及 T0/定标口径。
