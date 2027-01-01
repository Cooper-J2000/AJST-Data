# 文献索引：Aryan+2025（Lulin 首年 EP-FXT 样本，64 个库内源）

- paper_key: aryan2025
- paper: Aryan, Amar et al. 2025, ApJS 281, 20（doi:10.3847/1538-4365/adfc69；arXiv:2504.21096v2，PDF 全文 52 页实读＋IOP VoR 页元数据实取）
- date: 2027-01-01
- helper: Rusty-Harpoon@Zcode(A)
- sources: EP240315a, EP240331a, EP240408a, EP240413a, EP240414a, EP240416a, EP240417a, EP240420a, EP240426a, EP240426b, EP240506a, EP240518a, EP240617a, EP240618a, EP240625a, EP240626a, EP240702a, EP240703a, EP240703b, EP240703c, EP240708a, EP240801a, EP240802a, EP240804a, EP240806a, EP240807a, EP240816a, EP240816b, EP240820a, EP240908a, EP240913a, EP240918a, EP240918b, EP240919a, EP240930a, EP241021a, EP241025a, EP241026a, EP241026b, EP241030a, EP241101a, EP241103a, EP241107a, EP241109a, EP241113b, EP241115a, EP241119a, EP241125a, EP241126a, EP241201a, EP241202b, EP241206a, EP241208a, EP241213a, EP241217a, EP241217b, EP241223a, EP241231b, EP250101a, EP250108a, EP250109a, EP250226a, EP250304a, EP250315a

## 为什么是文献级卡

Lulin 1m LOT/SLT 对 Einstein Probe FXT 的首年光学后随样本专文（42 FXT 观测、12 对应体检出），
附全样本测光表（正文表 2/3＋附录表 A1/A2，含 Pan-STARRS1 定标的精化上限与 Tstart/Tmid 历元），
一次性覆盖库内 **64 个 EP 源**（跨已审核、在审与待审队列）→ 按 §3.11 第 8 项建文献级索引卡。
后续任何 EP 源审核都应将本文表 A1/A2 与 lc 对账（VoR 机读表优先，三断言防截断）。

**表号双版口径（B95 PR #2715 复查实锤）**：本卡表号按 **arXiv:2504.21096 版**（附录表 A1＝上限源
测光日志、表 A2＝对应体源）；**IOP VoR 版同表编号为表 B1**，而 VoR 版自己的「Table A1」是
REDBACK 结构化喷流后验表（与本卡无关）——跨版引用时务必写明「arXiv 版表 A1＝IOP VoR 版表 B1」，
勿按 VoR 页面表号直接引「表 A1」。

## 已知口径问题（各源审核时必读）

1. **表 3/A1「Tmid−T0」列系统性不可信**（B95 复查实锤：EP240416a 三行 Tmid−Tstart=
   4500/1224/2088 s 互相矛盾、EP240414a 行 mid 早于 start）——历元一律改用 Tstart＋曝光/2
   或表注 MJDstart 重算，不采 Tmid 列。
2. **星注行**（如「Deepest limiting magnitude among the four pointings」）＝四指向宽场口径
   限量，按 2026-12-20 维护者裁定（rule 7b）不入 lc（先例 EP240331a，PR #2707 留证）。
3. 上游正文称 "none of those observations reported any further detection" 曾漏引 GCN 双探测
   （EP240416a 实锤）——「无探测」结论以 GCN 通道为准，§3.10 记异。

## 涉及源处置状态（建卡日）

- **已审核入库**（PR 已合并/在审，逐源处置见各自 PR 与行注）：EP240315a、EP240417a、
  EP240420a、EP240617a（其 SLT 源位上限行已入库）、EP240625a、EP240801a、EP240908a、
  EP241021a、EP241107a、EP241109a、EP241201a、EP241202b、EP250108a、EP250304a 等
  B89-94 已合并源；本批在审 EP240414a/EP240416a/EP240506a/EP240518a/EP240618a/
  EP240702a/EP240703a-c/EP240708a/EP240804a 等。
- **代表性行级判读**：EP240416a SLT i>21.19 3σ 上限（表 3 本源块末行）已入库（PR #2709）；
  EP240331a LOT r>22.3/SLT g>21.3 精化限量系四指向口径不入库（PR #2707）；
  EP240518a 不在其 42 源 Lulin 观测样本（全文恰 1 处附录 D 引用归属句，无自有测光，PR #2712）。

## 增量门槛判读

- 本文对**已审核源**的可执行数值均系 GCN 复述或其表 A1/A2 精化限量——逐源增量已在各自
  审核 PR 对账（入库/7b 撤回/复刊同值判重），不回溯。
- 对**未审源**：审核时必须对账表 A1/A2 本源行（含星注行甄别）；无 Tmid 列直接取值。

## 待决

- 无。
