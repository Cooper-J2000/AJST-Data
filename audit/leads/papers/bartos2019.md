---
paper_key: bartos2019
paper: Bartos+2019, MNRAS 485, 4150, DOI 10.1093/mnras/stz719 (arXiv:1811.11260, "Radio forensics could unmask nearby off-axis gamma-ray bursts")
date: 2026-12-19
helper: Rusty-Harpoon@Zcode(A)
sources: GRB170524A, GRB170112A, GRB141205A, GRB140414A, GRB130626A, GRB120229A, GRB080121, GRB070923, GRB070406, GRB050925, GRB050906, GRB050202
---

## 为什么是文献级卡

Bartos+2019 Table 1 汇总 20 个「Swift/BAT 探测、无认定余辉」短暴的坐标/fluence/tXRT 摘要行，其 §5 与附录逐暴段落综述光学/射电后续观测（数值全部转引 GCN）；其中 12 个源在库内。该表为 GCN 数值转引型汇总，不满足源级卡增量门槛（§3.11.7），故只建本索引卡、不开源级卡。

**版本状态**：VoR = MNRAS 485, 4150 (2019), DOI 10.1093/mnras/stz719。本次按 arXiv:1811.11260 全文核对 Table 1 样本成员关系与 GRB 170524A 附录段（提及性使用、未采任何数值入 lc）；GRB170524A 的样本成员关系已用于该源审核 PR（#2097）的分类佐证（sgrb）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB170524A | Table 1＋附录段 | 无（已由 PR #2097 审核采纳样本成员关系作 sgrb 佐证） | mention-only | 表行 RA/Dec=319.488/48.603、fγ=3.7e-8 erg/cm²、tXRT=61 s 均 GCN 21135/21143 转引；附录段复述 RATIR/AMI/D50/TSHAO 上限（均已在库/已补） |
| GRB170112A | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB141205A | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB140414A | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB130626A | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB120229A | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB080121 | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB070923 | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB070406 | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB050925 | Table 1 | 无 | mention-only | GCN 转引汇总 |
| GRB050906 | Table 1 | 无 | mention-only | GCN 转引汇总；正文另讨论与 GRB 070810B 的方向成协（库外源） |
| GRB050202 | Table 1 | 无 | mention-only | GCN 转引汇总 |

Table 1 其余 8 源（160726A、151228A、140606A、120403A、111126A、101129A、090417A、051105A）库内不存在，写 `out_of_repo`：均为「Swift 短暴无认定余辉」GCN 转引汇总成员、无独立测光表，未达 `new-source` Issue 门槛（如维护者认为需建源再另行处理）。Figure 3 横轴另含 070810B、081101、140402A 三个 Table 1 之外的库内/库外源（仅作为分析样本轴标出现，正文无逐暴数据行）。

## 未核对

- 未逐值核对 Table 1 各行与对应 GCN 原文的一致性（本卡仅记录样本成员关系与「GCN 转引」判读）；各源接手者如需引用该表数值，必须自行回 GCN/原文核对。
- 未核对附录段中各暴的 GW170817 类比限值推导（非测光数据）。
