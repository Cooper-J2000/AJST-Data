# 文献级索引卡：Klose+2003（GRB 020819 的极暗 K 波段余辉与暗暴消光假说——表 3「K 波段暗余辉样本」）

- paper_key: klose2003
- paper: Klose+2003, "The Very Faint K-Band Afterglow of GRB 020819 and the Dust Extinction Hypothesis of the Dark Bursts", ApJ 592, 1025（DOI 10.1086/375861；VoR PDF 实取通读）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB000214, GRB000615, GRB001109, GRB010220, GRB011030, GRB020321, GRB020418, GRB020812, GRB991014, GRB991106

## 为什么是文献级卡

GRB 020819B 专属研究文（K′ 波段深限 + 暗暴消光统计），其表 1（5 个 K 波段观测块及限值）是本 PR（GRB020819B，#1830）3 行新 K 块与 2 行 CAHA 限值修订的 VoR 依据，已全部入库；表 3「K-Band Dark GRB Afterglows Ordered According to the Response Time Δt」为多样本汇总表：**11 行**（当时已知全部 K 波段暗暴），其中**库内 10 源**（上 sources 键）触线 §3.11 规则 8（≥3），另含本 PR 自身源 GRB020819B（行 1：E(B−V)=0.07、Δt=0.37 d、K_lim=19.0、GCN 1510——对应 PR #1830 的 CAHA 限值行，本卡不重复承载）。本卡随 GRB020819B 审核（PR #1830）建立：一审通读全文并登记 `articles[]`，2026-12-13 复查（D2，数据级）指出 10 源触线须补文献级卡。

## 涉及源一览

表 3 列定义：l,b=误差框中心（或潜在射电/X 射线余辉位）银道坐标；E(B−V)=Schlegel et al. 1998 银消；Δt=响应时间（天）；K_lim=K 波段限值；GCN Number=对应通告号。**关键口径（表 3 脚注 c 原文）**：「Formally, we have corrected published K-band limits for the Galactic extinction; however, this correction is in all cases rather small and surely completely covered by the reported estimated upper limits」——即 **K_lim 列 = 已发表（GCN）限值经银消改正后的作者自算口径**，不是 GCN 原值；脚注 e/f 两处明示个别源做过额外改平（011030：GCN 1142 报告值改正为 K_lim≈19；000615：GCN 713 改正为 K_lim≈18）。逐源判读时须记住这一口径差。数值**原样转录，未做任何换算/去重**（库内现状 2026-12-13 实查）。

| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB001109 | 表 3 行 2 | 无 | existing（已 reviewed，2026-10-30） | l,b=84.23,24.96；E(B−V)=0.04；Δt=0.40 d；K_lim=19.9（银消改正后口径）；GCN 886。其 lc 已含 `GCN886`（2026-12-13 实查 reference 分布）——GCN 原始限值已入库；本文 K_lim 与之仅差可忽略的 A_K 改正（脚注 c），无独立数值增量。转引型，不开源级卡 |
| GRB020812 | 表 3 行 3 | 无 | existing（未审核，audit=null） | 40.71,−26.29；E(B−V)=0.06；Δt=0.51 d；K_lim=17.0；GCN 1499。其 lc 已含 `GCN1499`（实查）；附录 A 注记：误差框 100″×250″ 矩形（GCN 1468）、K 观测仅覆盖误差框 40%。转引型，不开源级卡 |
| GRB011030 | 表 3 行 4 | 无 | existing（已 reviewed，2026-10-30） | 110.95,20.66；E(B−V)=0.39（本表最高之一）；Δt=0.52 d；K_lim=18.9；GCN 1142（脚注 e：**报告值改正为 K_lim≈19**）。其 lc 已含 `GCN1142`（实查）；附录 A：K 观测覆盖 90% 误差框、含潜在射电/X 射线暂源位（GCN 1136/1143/1268），潜在宿主 z≈3（GCN 1268）。转引型，不开源级卡 |
| GRB020321 | 表 3 行 5 | 无 | existing（已 reviewed，2026-10-30） | 308.18,−23.02；E(B−V)=0.10；Δt=0.61 d；K_lim=18.9；GCN 1314。其 lc 已含 `GCN1314`（实查）；附录 A：低银纬高消光场、R>19 @8.2 h / R>20.5 @0.4 d（GCN 1289）/ R>24 @≈1 d（GCN 1305），多个光学候选，无射电跟进。转引型，不开源级卡 |
| GRB000615 | 表 3 行 6 | 无 | existing（已 reviewed，2026-10-30） | 109.58,38.82；E(B−V)=0.02；Δt=0.71 d；K_lim=18.0；GCN 713（脚注 f：**报告值改正为 K_lim≈18**）。其 lc 已含 `GCN713`（实查）；附录 A：X 射线余辉位状态不明（GCN 707）、R>20 @4.5 h（GCN 706）/ R>21.5 @22 h（GCN 709）、无射电余辉（GCN 721）。转引型，不开源级卡 |
| GRB010220 | 表 3 行 7 | 无 | existing（已 reviewed，2026-10-30） | 135.08,1.41；E(B−V)=0.85（本表最高）；Δt=0.97 d；K_lim=17.2；GCN 979。其 lc 已含 `GCN979`（实查）；附录 A：XMM-Newton NH=1.6×10²² cm⁻²（Watson et al. 2002）→ AV(host)≲25 mag @z=1 的大可能值；潜在射电余辉位（GCN 958）与 X 射线余辉位不重合；R>23.5 @0.35 d（GCN 958）/ R>23 @28 h（GCN 1001）。转引型，不开源级卡 |
| GRB991014 | 表 3 行 8 | 无 | existing（已 reviewed，2026-10-27） | 202.54,5.18；E(B−V)=0.26；Δt=1.24 d；K_lim=19.0；**GCN Number 列=「none」**——本表唯一无 GCN 出处行，其 K 限值出处本文未标（附录 A 仅给 R>23.1 @11.2 h（GCN 423）与 NH≲8.6×10²¹ cm⁻²（in 't Zand et al. 2000））。接手者若需该 K_lim=19.0 的原始出处须回本文/其参考文献链核实（本卡不判断其是否 GCN 可得）。其余均为 GCN 转引 |
| GRB000214 | 表 3 行 9 | 无 | existing（已 reviewed，2026-10-28） | 329.08,−25.00；E(B−V)=0.06；Δt=1.35 d；K_lim=18.1；GCN 564。其 lc 已含 `GCN564`（实查）；附录 A：X 射线余辉误差圆 5′、潜在 Fe Kα 线 → z=0.37±0.47（Antonelli et al. 2000）、NH=0.7(+7.5/−0.7)×10²⁰ cm⁻²、无射电余辉（GCN 562）、无光学跟进报告。转引型，不开源级卡 |
| GRB991106 | 表 3 行 10 | 无 | existing（已 reviewed，2026-10-27） | 102.55,−2.58；E(B−V)=0.71；Δt=1.37 d；K_lim=18.8；GCN 446。**注意**：其 lc reference 分布（2026-12-13 实查）只有 GCN 437/438/440/447——**GCN 446（K 波段观测通告）不在库**，即表 3 该行的原始出处行可能未被收过；本文 K_lim=18.8 为银消改正后口径。接手者审核该源时应循 GCN 446 核对（这属该源常规检索范围，本卡不替其判定增量）。附录 A：未滤光 m>13.4 @3 min（GCN 437）、R>21 @7.7 h（GCN 438）、R>20 @9.2 h（GCN 436）、R>22 @10 h（GCN 440）、I>22 @9.6 h（GCN 447）、潜在射电余辉（GCN 444）、K 观测覆盖该射电位但无 NIR 对应体 |
| GRB020418 | 表 3 行 11 | 无 | existing（未审核，audit=null） | 263.12,−9.69；E(B−V)=0.26；Δt=1.61 d；K_lim=20.9（本表最深）；GCN 1419。其 lc 已含 `GCN1419`（实查）；附录 A：IPN 定位 20 arcmin²（GCN 1376）、K 观测仅覆盖误差框 60%（GCN 1419）、R>21.2 @25.5 h（GCN 1379）、无 X 射线/射电跟进。转引型，不开源级卡 |

（第 11 行 = 本 PR 源 GRB020819B：l,b=88.54,−50.89；E(B−V)=0.07；Δt=0.37 d；K_lim=19.0；GCN 1510。其表 1 的 5 个 K 观测块已按 PR #1830 全部入库/修订，本卡 sources 键不重复登记。表 3 库外源 0 个——11 行中 10 库内 + 1 本 PR 源，2026-12-13 逐一 ls info/ 实查。）

## 增量门槛判读

- **10 源均不过门槛、不开源级卡**：表 3 为 GCN 转引型汇总表（papers/README「明确不开卡」第 1 类；先例 ershhova2020.md/savaglio2009.md 同型在库）；8/10 源的 GCN 原始限值行已在其 lc（实查 reference 分布含对应 GCN 号）。
- **唯一「GCN 拿不到」的口径 = 银消改正后的 K_lim 列**（脚注 c：作者自算、改正「很小且完全被上限估计覆盖」）+ E(B−V) 列（Schlegel+1998 目录可查）——按 §3.11「关键口径（消光）」条款在判读列**逐源注明**（上表已逐行标 GCN 号与改正特例脚注 e/f），不据此开源级卡：改正量小于上限精度、不构成可采纳数值增量。
- **表 4（AV(host) 下限矩阵，11 暴 × 6 参考余辉组合，如 020819 行 20.3/10.1/12.7/3.7/6.5/0.0 mag）**：作者自算派生量（基于表 3 K_lim 与参考余辉 R−K 色），纯理论约束、非测光本体，不入库；接手者如需可回原文表 4（其注记声明「All data are corrected for Galactic extinction (see Table 3)」）。
- **附录 A「Notes on Individual Bursts in Table 3」**：逐暴文献史注记（上表判读列已摘录要点），其中 R/I 限值全部带 GCN 号 = 转引；本卡只作索引，不搬运数值。

## 待决

- ① GRB991106 的 GCN 446（K 波段观测）与其 GCN 444（潜在射电余辉）均不在该源 lc reference 分布（2026-12-13 实查）——是否属该源审核漏收、由其下次审核/维护者复核判定（本卡只登记事实，不判定）。
- ② GRB991014 行的 K_lim=19.0 出处（GCN 列「none」）本文未标注——若维护者认为该行值得溯源，须回本文正文/作者列表核实（本卡不猜测）。
