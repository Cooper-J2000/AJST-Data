# 线索：IceCube-250706A

- source_id: IceCube-250706A
- status: extracted
- paper: GCN 41004（DDOTI Optical Upper Limit；主题行误标 IceCube-250416A，正文自证系本源）
- pr: #2210
- helper: Rusty-Harpoon@Zcode(A)
- date: 2026-12-20

## 版本状态

GCN Circular 原文已实读（仓内共享库 `gcn/archive/41004.json` 全文，2026-12-20）。归属判据：GCN 41004 主题行为 IceCube-250416A，但正文首句明确目标为本源——「We observe the field of the IceCube250706A (gold) event (IceCube Collaboration, GCN Circ. 40994)」；观测窗 2025-07-07 06:32–07:43 UTC＝原文 T+17.3–18.5 h，按 GCN 40994 触发时刻 25-07-06 13:14:40.04 UT 反算得 06:32:40–07:44:40，与窗口显示相合；GCN 站事件页 `gcn.nasa.gov/circulars/events/icecube-250416a`（2026-12-20 实取全文）仍把该通告列于本源名下并全文渲染其正文（正文自证 250706A 即该页所示内容），但页面未附「实述 250706A」的更正注记——归属证据以正文自证＋GCN 40994 触发反算为准（2026-12-20 复查核证页面无更正注记）。bot ETL 按主题行把该上限误挂到 IceCube-250416A（其 lc 中该行已置 `discard=y` 留证，见 PR #2210）；**本源 lc 现无此行**（2026-12-20 快照核对：`lc/IceCube-250706A.csv` 仅 COLIBRI/GCN41003、WINTER/GCN41042、ZTF/GCN41040 共 7 行）。

## 原文口径（原样记录，**未做任何换算**）

- 事件：IceCube-250706A（gold）；触发时刻（GCN 40994，供换算用，GCN 41004 只给相对时长）：25-07-06 13:14:40.04 UT
- 观测窗口：2025-07-07 06:32 UTC 至 07:43 UTC（原文 from T+17.3 h to T+18.5 h after the trigger）
- 总曝光：38 min，covering the total error region reported by IceCube
- 波段/单位：w（DDOTI natural w，无滤光片白光成像——Thakur+2020 arXiv:2007.04998 §2.1「DDOTI images are unfiltered」）；limiting AB magnitude
- 上限：w > 20.2（10-sigma，全场单值）；对照 USNO-B1/PanSTARRS PS1 DR2 并做 image subtraction
- 消光：原文「This value is not corrected for the Galactic extinction」→ 未银消改正
- 原文另注：该上限与 COLIBRI 非探测一致（Globus et al., GCN Circ. 41003）

## 已核对 / 未核对

- 已核对：GCN 41004 全文逐句（上限值、窗口、总曝光、波段、消光声明、COLIBRI 交叉引用）；GCN 40994 触发时刻（反算验证窗口归属本源）；本源 lc 2026-12-20 快照无 DDOTI 行。
- 未核对：未查本源的其他文献/更深后续数据；未做去重（本源 lc 已有 COLIBRI GCN 41003 行，本 DDOTI 行为不同仪器独立上限、不同历元，预计不构成重复，但由接手者裁定）；未做任何 T0/时间锚换算（窗口中点/半宽口径按 §3.8 由接手者结合本源 T0 裁定，注意本源 info T0 现为 bot 整秒值 2025-07-06T13:14:40Z，GCN 40994 给 .04 亚秒）；未改本源 `info/lc` 任何字段。

## 原始行（原样）

| 窗口(UTC, 原文) | 相对触发(原文) | 总曝光 | 波段 | 上限 | 备注 |
|---|---|---|---|---|---|
| 2025-07-07 06:32 – 07:43 | T+17.3 – T+18.5 h | 38 min | w（AB，10σ） | w > 20.2 | 未银消改正；image subtraction vs PS1 DR2；覆盖 GCN 40994 全误差区；与 COLIBRI（GCN 41003）非探测一致 |
