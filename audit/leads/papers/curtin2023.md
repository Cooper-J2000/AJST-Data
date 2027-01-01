# 文献索引：Curtin+2023（CHIME/FRB 对 GRB 的 FRB 型射电辐射对应体的上限搜索）

- paper_key: curtin2023
- paper: Curtin et al. 2023, ApJ 954, 154（DOI 10.3847/1538-4357/ace52f；arXiv:2208.00803——本卡依据 ar5iv HTML（arXiv v2 排版）逐表提取，2026-10-25；VoR IOP 页未逐页核对；PR #2673 于 2027-01-01 实读 IOP VoR HTML 核对表 2 的 GRB 180914B 行，与 arXiv v2 TeX `frb_grb_limits.tex` L318 同值）
- date: 2026-10-25
- helper: Rusty-Harpoon@zcode（独立核查 PR #171 时发现漏检，补检索义务）
- sources: GRB180720B, GRB180721A, GRB180805B, GRB180812A, GRB180818B, GRB180823A, GRB180904A, GRB180905A, GRB180914A, GRB180914B, GRB181013A, GRB181023A, GRB181120A, GRB181123B, GRB181213A, GRB181228A, GRB190103B, GRB190109A, GRB190109B, GRB190114A, GRB190202A, GRB190203A, GRB190204A, GRB190211A, GRB190219A, GRB190326A, GRB190427A, GRB190530A, GRB190610A, GRB190613A, GRB190627A, GRB190630B, GRB190701A

## 为什么是文献级卡

该文用 CHIME/FRB 对 39 个 GRB（SGRB 为主，含少量 LGRB）的位置做 **~1–10 ms 时标、400–800 MHz 频段**的 FRB 型射电对应体搜索，全部为**非探测**，给出逐源、带时间锚点（爆发前/时/后各时段终点，如 GRB181120A 为 T_high-energy −3.534 ks）的射电流量上限。这些数值**不在任何 GCN/目录里**（增量门槛条件 1 满足），但入库受两个口径约束（见待决）：10 ms 时长的瞬态限值与本库 lc 语义（曝光中点测光）不匹配；原卡所称「单位 Jy 不在 SCHEMA `flux_density_unit` 受控集」有误（受控值含 `Jy`），且库内同表已有 8 个源入库先例，入库口径以先例为准（见待决①更正）。

表定位（ar5iv 内部锚点与印刷表号**错位**，接手者务必按题注找表）：
- **印刷 Table 1**（ar5iv 锚 `S5.T2.2`）：逐源重合辐射上限，40 暴（本表 33 个库内源）；含各时段终点列与多条色散延迟列。
- **印刷 Table 2**（ar5iv 锚 `S5.T1.5`）：最约束限值汇总（题注 39 SGRBs/LGRBs；HTML 中该表被分页拆散，完整行数以原文为准），库内成员至少含 GRB180721A/180914A/181120A/181213A/190219A/190613A。
- 逐源行存在性：本卡建卡时仅对 **GRB181120A** 做了逐行核验（两表均在）；PR #2673（2027-01-01）另对 **GRB180914B** 逐行核验（印刷 Table 2 末行：`GRB 180914B | L | 43.194 | <100 | <0.006 | <0.2`；印刷 Table 1 七行无本源）；其余 31 源的表归属来自全文名提取（40 名大表 + 分页碎片），**未逐行核验，接手者以原文为准**（fraija2026 卡图版误标判例）。

## 涉及源一览

> `status` 全部为 `mention-only`（数值未提取入库；原文有逐源带时间锚点的上限）。`源级卡` 全部「无」。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB181120A | Table 1 + Table 2（逐行已核：T1 行 "−3.534 −3.534 < 10 < 0.15 < 6"；T2 行 "< 2000 < 50 < 2000"，单位 Jy、400–800 MHz） | 无（其审核 PR #171 已在 comment 抄录两行并交待决） | mention-only | 文献独有数值，过条件 1；入库口径待维护者裁 |
| GRB180914B | Table 2（Most Constraining，逐行已核：L / +43.194 ks / <100 Jy / <0.006 / <0.2；印刷 Table 1 七行无本源） | 无（PR #2673 已审核） | extracted（2027-01-01 fsy@qoder：表 2 行逐值核对后入库 `lc/GRB180914B.csv` 1 行——time=43194 s、time_err 留空、band=600MHz、<100 Jy、flux_density_unit=Jy、upperlimit=y、telescope=CHIME、instrument=CHIME/FRB；IOP VoR HTML 实读＋arXiv:2208.00803v2 TeX L318 同值；`articles` 登记本文） | 文献独有数值，过条件 1；按库内同表先例（GRB180914A 等 8 源口径）入库 |
| 其余 31 源 | 以印刷 Table 1 为主（未逐行核验） | 无 | mention-only | 同上：文献独有 ms 级射电上限；接手者自行开原文核对行与时段锚点 |

## 增量门槛判读

- 全部源过**条件 1**（GCN/目录拿不到的逐源数值），但**不自动开源级卡**：入库本身被单位/时长口径卡住（见待决），等维护者裁定入库规则后，接手者按裁定直接读原文取数，无需源级卡转手。
- 无同测量不同口径（条件 2）、无 T0/定标类信息（该文用各源已发表 T0）。

## 待决

1. **ms 级射电上限是否入 lc**（影响本卡 33+ 源）：10 ms 时长限值与 lc「曝光中点测光」语义不匹配。原卡「单位 Jy 不在受控集」的表述有误——SCHEMA `flux_density_unit` 受控值含 `Jy`；库内同表（Curtin+2023 表 2）已有 8 个源入库先例（GRB180818B、GRB180914A、GRB181013A、GRB181120A、GRB190326A、GRB190427A、GRB190613A、GRB190630B；口径 band=600MHz、flux_density 用 Jy、upperlimit=y、telescope=CHIME、instrument=CHIME/FRB），PR #2673 已按先例为 GRB180914B 补 1 行。其余源接手者照同表先例办理（表注 b：Time 相对 detected high-energy emission、含估计色散延迟；表未给单点时间误差，time_err 留空）。
2. 库外样本暴 7 个（GRB 181027A、181125A、181224A、190331A、190424A、190515B、190613B——190515B 已有 Swift/GCN 通告链，其余多为 GBM/其他触发）是否建 `new-source` Issue，由维护者定（本卡不开 Issues）。
- paper: Curtin et al. 2023, ApJ 954, 154（DOI 10.3847/1538-4357/ace52f；arXiv:2208.00803——本卡依据 ar5iv HTML（arXiv v2 排版）逐表提取，2026-10-25；VoR IOP 页未逐页核对；PR #2676 于 2027-01-01 实读 IOP VoR PDF/HTML 核对表 2 的 GRB 190109A 行，与 arXiv:2208.00803 TeX frb_grb_limits.tex L300 同值）
该文用 CHIME/FRB 对 39 个 GRB（SGRB 为主，含少量 LGRB）的位置做 **~1–10 ms 时标、400–800 MHz 频段**的 FRB 型射电对应体搜索，全部为**非探测**，给出逐源、带时间锚点（爆发前/时/后各时段终点，如 GRB181120A 为 T_high-energy −3.534 ks）的射电流量上限。这些数值**不在任何 GCN/目录里**（增量门槛条件 1 满足），但入库受两个口径约束（见待决）：10 ms 时长的瞬态限值与本库 lc 语义（曝光中点测光）不匹配；原文单位 Jy 不在 SCHEMA `flux_density_unit` 受控集（mJy/uJy/cgs/magnitude）内，换算即违反「数值保持原样」。
- 逐源行存在性：本卡建卡时仅对 **GRB181120A** 做了逐行核验（两表均在）；PR #2676（2027-01-01）另对 **GRB190109A** 逐行核验（印刷表 1 七行无本源；印刷表 2 有 1 行：`GRB 190109A | L | −8.028 | <4 | <0.06 | <3`）；其余 31 源的表归属来自全文名提取（40 名大表 + 分页碎片），**未逐行核验，接手者以原文为准**（fraija2026 卡图版误标判例）。
| GRB190109A | Table 2（Most Constraining，逐行已核：L / −8.028 ks / <4 Jy / <0.06 / <3；印刷 Table 1 七行无本源） | 无（PR #2676 已审核入库） | extracted（2027-01-01 fsy@qoder：表 2 行逐值核对后入库 `lc/GRB190109A.csv` 1 行——time=−8028 s、time_err 留空、band=600MHz、<4 Jy、flux_density_unit=Jy、upperlimit=y、telescope=CHIME、instrument=CHIME/FRB；IOP VoR HTML/PDF 实读＋arXiv:2208.00803 TeX L300 同值；`articles` 登记本文） | 文献独有数值，过条件 1；按库内同表先例（GRB180914A 等 8 源口径）入库 |
1. **ms 级射电上限是否入 lc**（影响本卡 33+ 源）：10 ms 时长限值与 lc「曝光中点测光」语义不匹配；单位 Jy 不在受控集，换算违反「数值保持原样」。建议维护者给出统一口径（例如：仅 comment 留证不入库 / 新增受控单位 / 以 mJy 换算入库并注明）。
- paper: Curtin et al. 2023, ApJ 954, 154（DOI 10.3847/1538-4357/ace52f；arXiv:2208.00803——本卡依据 ar5iv HTML（arXiv v2 排版）逐表提取，2026-10-25；VoR IOP 页未逐页核对）
- 逐源行存在性：本卡建卡时仅对 **GRB181120A** 做了逐行核验（两表均在）；其余 32 源的表归属来自全文名提取（40 名大表 + 分页碎片），**未逐行核验，接手者以原文为准**（fraija2026 卡图版误标判例）。
| GRB190211A | Table 2（VoR IOP HTML 2027-01-01 实读逐行：Type=L，Time=−18.828 ks，Flux <2 Jy，Fluence Ratio <0.3×10^8 Jy ms，η <10×10^-11 erg^-1 cm^2；不在 Table 1 的 7 暴之列） | 无（本 PR #2693 即审该源） | extracted（PR #2693 已入库 1 行：−18828 s/<2 Jy@600MHz） | 过条件 1；按同表库内先例（600MHz/Jy/upperlimit=y）入库 |
