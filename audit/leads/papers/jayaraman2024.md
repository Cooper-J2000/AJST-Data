# 文献索引：Jayaraman+2024（TESS GRB 样本：Swift-XRT 定位 GRB 的 prompt 光学对应体与余辉）

- paper_key: jayaraman2024
- paper: Jayaraman R., Fausnaugh M., Ricker G. R., Vanderspek R., Mo G. 2024, ApJ 972, 162, "Gamma-Ray Bursts Observed by the Transiting Exoplanet Survey Satellite: Prompt Optical Counterparts and Afterglows of Swift-XRT-localized Gamma-Ray Bursts", DOI 10.3847/1538-4357/ad5e7b（IOP VoR PDF 已实取；在线机读表 2（apjad5e7bt2_mrt.txt）已实取逐行核对）
- date: 2026-12-04
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB180727A, GRB180924A, GRB181022A, GRB190422A, GRB190630C, GRB191016A, GRB200303A, GRB200324A, GRB200412B, GRB200901A, GRB210204A, GRB210222B, GRB210419A, GRB210504A, GRB210730A, GRB220319A, GRB220623A, GRB220708A, GRB221120A, GRB230116D, GRB230307A, GRB230903A

## 为什么是文献级卡

TESS 对触发时刻位于其视场内的 Swift-XRT 定位 GRB 的强制测光样本研究：正文表 1 列出 **22 个**库内已存在源（全部在 AJST-Data `info/` 中有条目，逐一核实）；其中 8 个做了逐点光变分析（表 2，在线 MRT 共 3,698 行：200412B 96 行、200901A 281 行、210204A 288 行、210504A 281 行、220623A 288 行、230116D 736 行、230307A 864 行、230903A 864 行），6 个给出余辉幂律拟合参数（表 3）、prompt 时段流量/fluence/CRM 改正量表 4 实际含 6 行（200412B、200901A、210204A、220623A、230307A、230903A；caption 写 "Five GRBs"，行数以 VoR 表为准）、表 5 仅 200412B（耀发高斯拟合）。

建卡缘起：审核 `GRB230903A`（PR #1408）时本文已是该源主文献（其表 2 本源 864 行已实取核对；建卡时 TESS 键尚未落地而暂缓入库，2026-12-09 已按 SVO 配置完成）。本卡为其余 21 个库内源留索引，不含可采纳数值；接手各源审核者须自行打开 VoR 与 MRT 逐值核对并与 GCN/Fausnaugh+2023 去重。

## 涉及源一览

> `status` 全部为 `mention-only`（本卡未提取 230903A 之外任何源的数值）。表号约定：表 1＝样本与强制测光坐标（22 源）；表 2＝TESS 光变全表（MRT）；表 3＝余辉拟合；表 4＝prompt 流量/fluence/CRM。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB180727A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB180924A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB181022A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB190422A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB190630C | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB191016A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB200303A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB200324A | 表 1 | 无 | mention-only | 仅表 1 样本行（3σ 上限 T=18.87，无逐点测光）；TESS prompt 上限已随 PR #2299 逐值核对入库（J25 表 1 同值交叉核对；J24 表 1 触发 BTJD 1933.19817 已核为触发时刻 barycentric 值，prompt FFI 窗口经 MAST s0023 FFI 时间戳网格锁定） |
| GRB200412B | 表 1＋表 2（MRT 96 行）＋表 3/4＋表 5 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB200901A | 表 1＋表 2（MRT 281 行）＋表 4 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB210204A | 表 1＋表 2（MRT 288 行）＋表 3/4 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB210222B | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB210419A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB210504A | 表 1＋表 2（MRT 281 行）＋表 3 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB210730A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB220319A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB220623A | 表 1＋表 2（MRT 288 行）＋表 4 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB220708A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB221120A | 表 1 | 无 | mention-only | 仅表 1 样本行、无逐点测光；TESS 键已落地，后续按原表补录 |
| GRB230116D | 表 1＋表 2（MRT 736 行）＋表 3 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB230307A | 表 1＋表 2（MRT 864 行）＋表 3/4 | 无 | mention-only | TESS 键已落地，后续按 MRT 补录并去重 |
| GRB230903A | 表 1＋表 2（MRT 864 行）＋表 3/4 | 无（本卡随 PR #1408 提交） | mention-only | 本源 864 行 MRT 已随 PR #1408 实取核对（待决①暂缓入库）；TESS 键已落地，后续按 MRT 补录并去重 |

## 增量门槛判读

- **统一增量判读：TESS 键已落地，后续按 MRT 补录并去重**——表 2 的 8 源逐点光变（含 230903A 唯一光学检出 T=17.20±0.10 mag 与各源上限行）现可使用 `filters.json` 中已配置的 TESS 键；各接手人按同一 MRT 补录即可。
- **暂不开源级卡**：上述判读属「键未落地统一暂缓」的同一情形，不满足单独开卡的增量差异；且本 PR 未提取 230903A 之外任何源的数值，接手者按本卡索引直接取 MRT 即可。
- 14 个仅表 1 的源（180727A/180924A/181022A/190422A/190630C/191016A/200303A/200324A/210222B/210419A/210730A/220319A/220708A/221120A）无逐点测光数值（样本/坐标行），本文对它们的增量仅为正式文献引用级别。
- 表 2 MRT 的非探测行给 3σ 限值 Tmag、流量列留空（VoR 表注原文），补录时按 §3.3 上限行处理；时间锚点为 BTJD（BJD−2457000），换算与本库 T0 口径由接手者完成。

## 配置更新（2026-12-09）

- `TESS` 键已按 SVO `TESS/TESS.Red` 落地（有效波长与 Vega2AB 由响应曲线计算，曲线已入库）。本卡所列各源可进入逐源补录流程；仍须回 VoR/MRT 逐值核对、换算时间锚点并去重，不得直接批量转抄第三方项目。
