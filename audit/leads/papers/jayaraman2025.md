# 文献索引：Jayaraman+2025（TESS GRB 样本续编：prompt 发射阶段宽带谱建模，样本含 GRB241030B/241030A）

- paper_key: jayaraman2025
- paper: Jayaraman R., Fausnaugh M., Ricker G. R., Vanderspek R. 2025, ApJ 991, 2, "Broadband Spectral Modeling of Prompt Emission from Gamma-Ray Bursts Observed by the Transiting Exoplanet Survey Satellite", DOI 10.3847/1538-4357/adea71, arXiv:2507.06285（IOP VoR PDF 已实取核对，2026-12-05/06；表 1 全表 24 源逐行过目）
- date: 2026-12-05
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB180727A, GRB180924A, GRB181022A, GRB190422A, GRB190630C, GRB191016A, GRB200303A, GRB200324A, GRB200412B, GRB200901A, GRB210204A, GRB210419A, GRB210504A, GRB210730A, GRB220319A, GRB220623A, GRB220708A, GRB221120A, GRB230116D, GRB230307A, GRB230903A, GRB231106A, GRB241030A, GRB241030B
- out_of_repo: 无（GRB241030A 已于 2026-12-09 建源；Wang+2025 正式 Tables 1–2 已入库，TESS 数据仍待逐源补录）

## 为什么是文献级卡

Jayaraman+2024（ApJ 972,162，见 `audit/leads/papers/jayaraman2024.md`）样本的续编：对 24 个 TESS 视场内触发的高能定位 GRB 做 gamma-ray–光学 SED 拟合。表 1（24 源：T90、BAT/GBM 覆盖、Estimated Prompt Tmag、Prompt Fν）＝本卡索引；表 2 仅 3 个新源（231106A、241030A、241030B：坐标/BTJD/Sector/3σ 限/E(B−V)/消光改正系数）；表 3 仅 231106A＋241030B（prompt FFI fluence、峰值观测星等、CRM 改正）；附录 A 逐暴备注（含 241030B：CRM 假设下的 15.84/13.16/12.64 等派生估计）。

建卡缘起：审核 `GRB241030B`（PR #1489）时本文为该源 TESS 数据主文献（GCN 38158 同源同值；建卡时 TESS 键尚未落地而暂缓入库，2026-12-09 已按 SVO 配置完成）。本卡为其余 23 个库内源留索引，不含可采纳数值；接手各源审核者须自行打开 VoR 逐值核对并与 GCN/各自既有表去重。

## 涉及源一览

> `status` 全部为 `mention-only`（本卡未提取 GRB241030B 之外任何源的数值）。表号约定：表 1＝样本与 prompt 时段 Tmag/Fν（24 源）；表 2＝新 3 源坐标/Sector/3σ 限/E(B−V)；表 3＝CRM 改正表（仅 231106A、241030B）；附录 A＝逐暴备注。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB180727A | 表 1 | 无 | mention-only | 仅样本行；与 jayaraman2024 卡增量有限（新增 SED 拟合结论）；TESS 键已落地，后续按原表补录 |
| GRB180924A | 表 1 | 无 | mention-only | 同上 |
| GRB181022A | 表 1 | 无 | mention-only | 同上 |
| GRB190422A | 表 1 | 无 | mention-only | 同上 |
| GRB190630C | 表 1 | 无 | mention-only | 同上 |
| GRB191016A | 表 1＋附录 A（Smith+2021 光变引文） | 无 | mention-only | 同上 |
| GRB200303A | 表 1 | 无 | mention-only | 同上 |
| GRB200324A | 表 1 | 无 | mention-only | 仅表 1 样本行；prompt Tmag >18.87 已随 PR #2299 入库（本表 Prompt Flux <0.07 mJy 为 AB 口径，Vega Tmag 以 J24 表 1 为准） |
| GRB200412B | 表 1 | 无 | mention-only | jayaraman2024 卡已列其表 2/3/4/5；本表 1 新增 prompt Fν=6810±6740 mJy 一值 |
| GRB200901A | 表 1 | 无 | mention-only | ⚠ 表 1 本行 Estimated Prompt Tmag/Fν 与 220623A 行完全相同（13.8–15.6 / 4.64±3.15 mJy），疑 VoR 排印串行，须对 J24 表 4 原值复核 |
| GRB210204A | 表 1 | 无 | mention-only | jayaraman2024 卡已列其表 2/3/4 |
| GRB210419A | 表 1 | 无 | mention-only | 仅样本行 |
| GRB210504A | 表 1 | 无 | mention-only | 同上 |
| GRB210730A | 表 1 | 无 | mention-only | 同上 |
| GRB220319A | 表 1 | 无 | mention-only | 同上 |
| GRB220623A | 表 1 | 无 | mention-only | ⚠ 同 200901A 行，疑串行 |
| GRB220708A | 表 1 | 无 | mention-only | 仅样本行 |
| GRB221120A | 表 1＋附录 A | 无 | mention-only | 同上 |
| GRB230116D | 表 1 | 无 | mention-only | 同上 |
| GRB230307A | 表 1 | 无 | mention-only | jayaraman2024 卡已列其表 2/3/4 |
| GRB230903A | 表 1 | 无 | mention-only | 已审（PR #1408，jayaraman2024 卡）；本表 1 与其待决①同机制 |
| GRB231106A | 表 1＋表 2＋表 3＋附录 A | 无（PR #1483 已实取核对） | mention-only | PR #1483 待决②同机制（有值无锚点按 comment 处理；本表 3 峰值 13.84±0.05 Tmag 已记其 comment） |
| GRB241030A | 表 1＋表 2（3σ 限 17.46 Tmag 脚注 c=GCN 38134）＋附录 A | 无 | mention-only | 2026-12-09 已建源并录入 Wang+2025 正式 Tables 1–2；本卡 TESS 数值仍须回 VoR 补录去重；表 2 坐标/限值均脚注引 GCN；BTJD 触发时刻 3613.74442 为本文独有（质心时标） | |
| GRB241030B | 表 1＋表 2＋表 3＋附录 A | 无（本卡随 PR #1489 提交） | mention-only | 本源 TESS 三点探测（GCN 38158 同值同锚点）与表 3 峰值 16.40±0.08 已随 PR #1489 记入 info comment；TESS 键已落地，后续按原表补录去重 |

## 增量门槛判读

- **统一增量判读：TESS 键已落地，后续按原表补录**——本文全部 TESS 数值现可使用 `filters.json` 中已配置的 TESS 键；各接手人按本卡索引回 VoR 补录并去重。
- **暂不开源级卡**：本文对多数源的新增仅为表 1 一行（T90 目录转引＋prompt Tmag 估计），未过源级卡增量门槛；241030B 的数值已随 PR #1489 入 info comment，无需源级卡。
- 附录 A 的 15.84/13.16/12.64 mag（241030B）系 CRM 改正派生估计（假设全部 FFI 流量为 prompt 光学闪），非直接测光，不入库。

## 配置更新与待决

- 2026-12-09：`TESS` 键已按 SVO `TESS/TESS.Red` 落地。本卡所列各源可进入逐源补录流程；仍须回 VoR/MRT 逐值核对并去重，不得直接批量转抄第三方项目。
- 表 1 的 200901A 与 220623A 行数值完全相同（疑排印串行），接手该两源者须对 J24 表 4 原值复核后才能引用。
