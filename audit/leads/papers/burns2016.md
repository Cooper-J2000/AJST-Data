# 文献级索引卡：Burns+2016（GBM 与 BAT 同视角短暴交叉样本）

- paper_key: burns2016
- paper: Burns, E., Connaughton, V., Zhang, B.-B., Lien, A., Briggs, M. S., Goldstein, A., Pelassa, V., & Troja, E. 2016, ApJ 818, 110「Do the Fermi Gamma-Ray Burst Monitor and Swift Burst Alert Telescope see the Same Short Gamma-Ray Bursts?」（DOI 10.3847/0004-637X/818/2/110；arXiv:1512.00923；VoR 机读表已实取：VizieR J/ApJ/818/110/table1，https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/818/110/table1 ）
- date: 2026-11-17
- helper: fsy@zcode
- sources: GRB080905A, GRB080919, GRB081024A, GRB081226A, GRB090426, GRB090515, GRB090531B, GRB090621B, GRB090915, GRB090916, GRB091109B, GRB100117A, GRB100206A, GRB100216A, GRB100625A, GRB100628A, GRB100702A, GRB100724A, GRB101219A, GRB101224A, GRB110112A, GRB110402A, GRB111020A, GRB111117A, GRB111121A, GRB120229A, GRB120305A, GRB120521A, GRB120630A, GRB120804A, GRB121226A, GRB130313A, GRB130515A, GRB130603B, GRB130626A, GRB130716A, GRB130822A, GRB130912A, GRB131004A, GRB131128A, GRB140129B, GRB140209A, GRB140320A, GRB140402A, GRB140414A, GRB140516A, GRB140611A, GRB140622A, GRB140903A, GRB140930B, GRB141205A, GRB141212A, GRB150101B

## 为什么是文献级卡

GBM 与 BAT 双仪器视角的短暴交叉样本（谁是同一暴、EE 候选分类、BAT 视场覆盖）。库内命中 53 源（按 arXiv v1 文本正则普查 + VoR 机读表；**未经逐源原文核对**）。表 1=GBM SGRBs as viewed by BAT（列：Trig/GRB/Area/Flag；Area=GBM 定位轮廓落在 BAT 10% 编码视场内的百分比——作者自算，VoR 机读表已存档）；表 2=GBM 触发而 BAT 未触发事件；表 3=BAT SGRBs as viewed by GBM；表 4=BAT SGRBs untriggered in GBM。正文含 EE 候选分类讨论（090531B、090915、090916、110402A、111121A、140209A 等）。
本源 GRB081024A 的表 1 行已在本源审核（PR #1090，commit 886e6e00）中按 VoR 机读表核对（`081024A | 97.3 | GRB 081024A`；arXiv v1 同表为 59.1——两版不一致，按 §3.3 以 VoR 为准，值未入库）。

## 涉及源一览

以下 53 源为正则普查命中的库内 ID（按文件名精确匹配）；**各源具体表行未经逐源核对**，接手者按原文/VoR 机读表复核：

| 表号 | 内容 | 增量性质 |
|---|---|---|
| 表 1（VoR 机读表 J/ApJ/818/110/table1） | GBM SGRB 的 BAT 视场覆盖 Area% + Flag（Slew/SAA） | 作者自算 →增量 |
| 表 3（BAT SGRBs as viewed by GBM） | BAT 短暴在 GBM 的可观测性 | 作者自算 →增量 |
| 表 2/4 | 单侧触发事件信息 | 作者自算 →增量 |
| 正文 | EE 候选分类讨论 | 定性 |

逐源命中位置示例（arXiv 文本行号）：GRB080905A(L706)、GRB080919(L801)、GRB081024A(L705+VoR table1)、GRB081226A(L695)、GRB090426(L795)、GRB090515(L793)、GRB090531B(L464)、GRB090621B(L680)、GRB090915(L473)、GRB090916(L474)、GRB091109B(L790)、GRB100117A(L670)、GRB100206A(L711)、GRB100216A(L188)、GRB100625A(L703)、GRB100628A(L786)、GRB100702A(L785)、GRB100724A(L784)、GRB101219A(L782)、GRB101224A(L690)、GRB110112A(L447)、GRB110402A(L474)、GRB111020A(L778)、GRB111117A(L673)、GRB111121A(L474)、GRB120229A(L802)、GRB120305A(L801)、GRB120521A(L799)、GRB120630A(L798)、GRB120804A(L797)、GRB121226A(L796)、GRB130313A(L795)、GRB130515A(L674)、GRB130603B(L66)、GRB130626A(L673)、GRB130716A(L496)、GRB130822A(L497)、GRB130912A(L707)、GRB131004A(L706)、GRB131128A(L462)、GRB140129B(L449)、GRB140209A(L464)、GRB140320A(L466)、GRB140402A(L188)、GRB140414A(L786)、GRB140516A(L441)、GRB140611A(L783)、GRB140622A(L782)、GRB140903A(L781)、GRB140930B(L780)、GRB141205A(L188)、GRB141212A(L778)、GRB150101B(L188)。

**GRB131128A 逐字核对注记（2026-12-20，PR #2169，helper Rusty-Harpoon@Zcode(A)）**：§5 原文「Four of the GBM SGRBs that also triggered the BAT were classified as long by BAT. These are GRBs 090927 and 131128A (with BAT T90 values of 2.2 ± 0.4 and 3.0 ± 1.41, respectively), which are consistent with a short classification within the duration measurement error」——该暴在本文属 GBM SGRB 样本（GBM t90=1.984±0.543 s）、被 BAT 归为长暴；与 Anderson+2018 Type=L、Greiner+2024 L/S=L 冲突 → #2169 sub_tag 留空待决（待决①）。关键句与 BAT T90 数值在 arXiv v1（1512.00923）与 IOP VoR HTML（HTTP 200 实读）两版一致。

## 增量门槛判读

- Area%/Flag（表 1）与单侧触发事件信息（表 2/3/4）为作者自算（增量门槛 #1），但其对测光审核无直接动作（GBM 触发号/定位已由 fermi_gbm 快照承载；Area% 仅供触发互证）→ **均不开源级卡**，索引信息即本卡。
- 正文 EE 候选分类（090531B、140209A 等）供 sub_tag=EE 复核参考。

## 待决

1. 正则普查可能有少量误命中；接手者以原文/VoR 机读表为准。
2. arXiv v1 与 VoR 的表 1 Area 值存在版本差异（081024A：59.1→97.3）；接手者一律按 VoR 机读表取值（§3.3）。
