# 文献索引：Steele+2017（RINGO2 偏振与测光样本）

- paper_key: steele2017
- paper: Steele et al. 2017, ApJ 843, 143（DOI 10.3847/1538-4357/aa79a2；arXiv:1706.03974；VoR PDF 与 Table 5 机读表 apjaa79a2t5_mrt.txt 已实取，2026-12-20）
- date: 2026-12-20
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB100802A,GRB100805A,GRB101112A,GRB110106B,GRB110205A,GRB110402A,GRB110520A,GRB110726A,GRB120119A,GRB120305A,GRB120308A,GRB120311A,GRB120324A,GRB120326A,GRB120327A,GRB120514A,GRB120521C,GRB120711B,GRB120805A

## 为什么是文献级卡

LT 2m RINGO2 偏振样本专篇：Table 2（complete sample，19 GRB 的 r′ 两历元幅度）+ Table 5 机读表
（9 GRB 共 397 行 RINGO2/RATCam/UVOT 重归算与汇编测光，tstart[min] 以 γ 射线触发为历元、SDSS r′/AB、
已做银消改正——表注「Magnitudes are corrected for the Galactic extinction」）。该重归算数据只在此处
发布（多数历元未单独发 GCN，或与 GCN 同帧但定标/银消口径不同），属**第 1 类来源**。
本卡随 GRB101112A 数据 PR 提交；GRB101112A 的 Table 5 块（35 行）已在 PR #2182 入库。

关键口径（GRB101112A 实测核对，2026-12-20；VoR §2/§4.2/Table 2 表注）：
- `tstart`（min）为**曝光起点**、以各暴 γ 射线触发（即库内 T0）为历元；`time = tstart×60 + Exp/2`、`time_err = Exp/2`；
  与 Table 2 的 t−T0 窗口端点互核自洽（101112A：Table 2「176–355」= Table 5 首末帧起止 176.4–354.6 s）。
- 星等系统 AB（SDSS 定标）；RINGO2 非标准滤光片按 VoR §2 校准为 SDSS r′（band 记 r）。
- **Gext_corr=y**（原文表注已做银消改正；§4.2 逐暴给 A 值，如 101112A：A_g′=0.50/A_r′=0.35/A_i′=0.26）——
  入库时派生列必须全空（SCHEMA §3）。
- RATCam RINGO2 同帧：GCN 早期值（USNO-B1 定标、无银消改正）与 Table 5 重归算值同帧不同定标，
  审核时按 VoR 版本优先取 Table 5、GCN 版 discard=y 留证（GRB101112A 先例）。

## 涉及源一览

审核状态按 extra_data.audit 程序化读取（2026-12-20，main 基线）。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB101112A | Table 5（35 行）+ Table 2 | 无（随 PR #2182 同批审核） | extracted（35/35 行逐值核对入库，MRT↔arXiv TeX 零失配） | 已入库 |
| GRB100805A | Table 5（28 行）+ Table 2 | 无 | 未审核 | **过增量门槛**：Table 5 重归算块只在本文；接手时按上方口径回 MRT 逐块核对入库 |
| GRB120119A | Table 5（85 行，RINGO/RATCam/PROMPT R、I）+ Table 2 | 无 | 未审核 | **过增量门槛**：同上（PROMPT 数据转引 Morgan+2014，另核其原文） |
| GRB110205A | Table 5（94 行，含 UVOT u/b/v 转引 Cucchiara+2011b）+ Table 2 | 无 | 已审核 | 已审核，接手者无需处理；仅 Table 5 与其 UVOT 块另核 Cucchiara 原文 |
| GRB110726A | Table 5（39 行）+ Table 2 | 无 | 已审核 | 同上（USNO-B1 定标口径，系统误差 ~0.3 mag，Table 2 表注） |
| GRB120308A | Table 5（29 行，Mundell+2013 已发表再核对）+ Table 2 | 无 | 未审核 | **过增量门槛**：回 MRT 逐块核对，并与 Mundell+2013 原文比对 |
| GRB120327A | Table 5（54 行）+ Table 2 | 无 | 未审核 | **过增量门槛**：同上 |
| GRB120311A | Table 5（17 行） | 无 | 已审核 | 已审核 |
| GRB120326A | Table 5（16 行）+ Table 2 | 无 | 未审核 | **过增量门槛**：同上（USNO-B1 定标口径） |
| GRB100802A | Table 2（自有 RINGO r′ 18.79±0.64 @116–295 s，无 GCN 引用） | 无 | 未审核 | 过门槛（本文自有测光 1 历元）：Table 5 无此暴块，仅 Table 2 幅度行；接手时联系 GCN/LT 数据核实后再入库 |
| GRB110106B | Table 2（>22.5 @2620 s，转引 Guidorzi+2011 GCN） | 无 | 已审核 | 转引 GCN，不开源级卡 |
| GRB110402A | Table 2（~20.8，转引 Mundell+2011 GCN） | 无 | 已审核 | 转引 GCN，不开卡 |
| GRB110520A | Table 2（两行，转引 Klotz+2011/Lacluyze+2011 GCN） | 无 | 已审核 | 转引 GCN，不开卡 |
| GRB120305A | Table 2（>21.3，转引 Virgili+2012 GCN） | 无 | 未审核 | 转引 GCN，不开卡 |
| GRB120324A | Table 2（>20.3，转引 Guidorzi & Melandri 2012 GCN） | 无 | 已审核 | 转引 GCN，不开卡 |
| GRB120514A | Table 2（>18.1，转引 Klotz+2012 GCN） | 无 | 未审核 | 转引 GCN，不开卡 |
| GRB120521C | Table 2（>21.5，转引 Berser 2012 GCN） | 无 | 未审核 | 转引 GCN，不开卡 |
| GRB120711B | Table 2（两行 L＝太暗 + Kuroda+2012 GCN） | 无 | 已审核 | 转引/无限值，不开卡 |
| GRB120805A | Table 2（~20.9，转引 Guidorzi & Mundell 2012 GCN） | 无 | 未审核 | 转引 GCN，不开卡 |

## 增量门槛判读

- **过门槛（自有测光、非 GCN 可检索）**：100805A / 120119A / 120308A / 120326A / 120327A（Table 5 块）
  与 100802A（Table 2 自有历元）。按 roming2017 卡同一先例（同质机读表、逐块口径一致），
  **不逐源另开卡**：接手者按上方「关键口径」直接回 `apjaa79a2t5_mrt.txt` 对应块逐值核对入库；
  各块行数见上表。
- **不过门槛**：Table 2 中标了 GCN 引用的行＝汇总表转引 GCN（110106B/110402A/110520A/120305A/
  120324A/120514A/120521C/120711B/120805A），直接检索对应 GCN 即可，不另立数据。

## 待决

- **Table 2 与 Table 5 的内部不一致（≥2 暴）**：GRB101112A（Table 2 15.77±0.03@176–355 s 比该历元
  Table 5 全部 20 点亮 0.4–0.8 mag）与 GRB120327A（Table 2 16.66±0.03@1664–2263 s 比 10 个逐点值
  16.80–17.19 均亮）均现同一病理（Table 2 比机读逐点值系统性更亮且误差更小）。101112A 已按机读
  Table 5 入库并在 PR #2182 待决①报告；建议维护者就 Table 2 整体可靠性向原作者方勘误渠道反馈。
