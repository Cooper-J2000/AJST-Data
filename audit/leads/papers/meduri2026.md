---
paper_key: meduri2026
paper: Meduri & Desai 2026, arXiv:2610.30722（预印本，Table I 已读）
date: 2027-01-01
helper: Rusty-Harpoon@Zcode(A)
sources: EP240315a, EP240414a, EP240801a, EP240804a, EP240806a, EP241021a, EP241030a, EP241107a, EP241113a, EP241217a, EP241217b, EP250108a, EP250125a, EP250205a, EP250215a, EP250223a, EP250226a, EP250302a, EP250304a, EP250321a, EP250404a, EP250416a, EP250427a, EP250704a, EP250821a, EP250827a, EP260119a
---

# meduri2026 —— Meduri & Desai 2026（IceCube 14 年 μ子径迹对 27 个 EP/FXT 的中微子搜索）

## 为什么是文献级卡

对 Einstein Probe 快 X 射线暂现体 27 源样本的时积分稳态点源中微子搜索（SkyLLH），Table I 逐源给出 TS、ns、γ、plocal、ns90 与 100 TeV 处 E²Φ 90% CL 上限，并同时列出各源采用的 z/RA/Dec（取自各源 GCN/文献）。27 源全部在库内（见 `sources`）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 27 源（`sources` 列表） | Table I | 无 | — | 中微子流量上限与检验统计量，非光学/X 射线测光；z/位置为 GCN 转述 |

## 增量门槛判读

全部 27 个库内源**均不过**源级卡增量门槛：Table I 为中微子积分灵敏度类上限（按仓库口径不入 lc），z/RA/Dec 与原 GCN 同值；全文无数值测光表、无新测光口径。

EP240804a 核对实录（本卡建卡人所审源）：Table I 行 z=3.662、RA=337.644、Dec=−39.121（与 GCN 37034/37039 同值互证）、TS=0.00、ns=0.0、γ=1.75、plocal=1.000、ns90=5.3、E²Φ(90% CL)=2.9e-9 GeV cm-2 s-1 @100 TeV。与 GCN 无冲突、无增量。

## 待决

无。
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
