# 文献索引：Zhou, Hao+2026（EP241217a 专文：Likely Type II GRB + achromatic bump @ z=4.59）

- paper_key: zhouhao2026
- paper: Zhou, Hao et al. 2026, ApJ 998, 163（DOI 10.3847/1538-4357/ae29b5；arXiv:2512.07233；IOP VoR HTML 与 arXiv PDF/LaTeX 源已实读；注意与 Zhou, Yi+2026 ApJL 1004, L11 磁星平台样本卡 zhou2026.md 非同一作者与文献）
- date: 2027-01-02
- helper: Rusty-Harpoon@Zcode(A)
- sources: EP241217a, EP240315a, EP240414a, EP240801a, EP241113a, EP250108a

## 为什么是文献级卡

EP241217a 单源专文（本源审核主文献，PR #2737 已完成逐行对账入库）：正文 §2 观测汇总 +
表 3（光学测光 21 行，全表银消改正）+ X-ray/GECAM-C 光谱与时序分析 + afterglow 建模。
但 §3.5（Amati relation）Figure 8 将 **5 个其他库内 EP 源**（EP250108a、EP240414a、
EP241113a、EP240801a、EP240315a）作为对比数据点画入 Eγ,iso–EX,p,iso 平面 → 覆盖 ≥3 个
库内源，按 §3.11 第 8 项建本索引卡。

## 涉及源一览

| 源 | 文中位置 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|---|
| EP241217a | 全文 + 表 1/2/3 | 表 3（光学测光 21 行） | 已随 PR #2737 入库（2027-01-02） | 全部光学测光行、T0_offset=−113 s、z=4.59 spec、type II 分类论证均已入库/记 comment |
| EP250108a | Figure 8（Amati 对比点） | 无表（图上数据点） | 无 | 图上读数且无数表 → §3.11 明确不开卡情形 3 |
| EP240414a | Figure 8 | 无表 | 无 | 同上 |
| EP241113a | Figure 8 | 无表 | 无 | 同上 |
| EP240801a | Figure 8 | 无表 | 无 | 同上 |
| EP240315a | Figure 8 | 无表 | 无 | 同上 |

## 增量门槛判读

- 5 个对比源均为 Figure 8 图上数据点，原文无数值表（Amati 图源清单见 §3.5 正文一句
  'from left to the right are EP250108a, EP240414a, EP241113a, EP240801a and EP240315a'），
  其 Eγ,iso 值引自各自已发表文献 → §3.11 三条增量门槛均不过，不开源级卡。
- EP241217a 的全部增量已在 PR #2737 落地（含表 3 消光改正口径 E(B−V)=0.1934 的
  Gext_corr=y 处置与论文 T0=事件起点 Ttrig−114 s 的 T0_offset=−113 s 裁定）。

## 待决

- 无。
