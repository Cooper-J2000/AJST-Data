# 文献索引：Bošnjak+2014（INTEGRAL IBIS/SPI 联合谱目录）

- paper_key: bosnjak2014
- paper: Bošnjak, Götz, Bouchet, Schanne, Cordier 2014, A&A 561, A25, "The spectral catalogue of INTEGRAL gamma-ray bursts: results of the joint IBIS/SPI spectral analysis"（DOI 10.1051/0004-6361/201322256，bibcode 2014A&A...561A..25B；arXiv:1309.3174v1）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB081003A, GRB081016A, GRB081204, GRB090107B, GRB090625B, GRB090702, GRB090814B, GRB090817, GRB091015, GRB091111, GRB091202, GRB091230, GRB100103A, GRB100518A, GRB100713A, GRB100909A, GRB101112A, GRB110206A, GRB110708A, GRB110903A, GRB120202A

## 为什么是文献级卡

该文是 INTEGRAL/IBAS 触发暴（2002-12 至 2012-02，83 暴样本、59 暴有谱结果）的 IBIS/ISGRI+SPI 联合谱目录：表 1 覆盖 2008-09 至 2012-02 之间 28 个未单独发表的暴，逐暴给 t start（UTC 触发时刻，多数整数秒、少数带亚秒）、IBAS 精化位 RA/Dec/误差（arcmin）、X 射线/光学对应体有无标记（X/O 列）、T90（20-200 keV）与峰流量（遥测受损者为下限）；表 2/3 给时积分/分辨谱参数（Band/CPL/PL）与 fluence。**全部是瞬时辐射（γ 射线）目录级参数，无光学/NIR/射电测光表**；本卡在建卡源 GRB081016A 的审核（PR #2071）中核读 arXiv v1 全文后按 §3.11 登记。建卡时（2026-12-19）aanda.org VoR 为 DataDome 反爬（403），VizieR/CDS 通道亦不可达，数值以 arXiv:1309.3174v1（唯一版本）为准，详见各源审核者自核。

## 涉及源一览

> `status` 全部 `mention-only`：本文只给瞬时谱/时长/触发时刻/IBAS 精化位，无任何测光行可入 `lc/`。表 1 的 t start、T90 与精化 IBAS 位可作各源 T0/定位/t90 的**互证**（INTEGRAL-only 暴尤其有用），接手者须自己打开原文逐值核对，不得从本卡抄值。本文 GRB 标签多数无当日序号字母，同日多暴须按位置+触发时刻确证后再匹配。

| 源 | 本文标签 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB081003A | 081003（无字母行） | 无 | mention-only | 同日另有 081003B（库外）；按位置+触发时刻匹配（须自核），t start 与库内 T0 存在差值待核 |
| GRB081016A | 081016 | 无（本卡随 PR #2071） | mention-only | t start=06:51:32.00 与 GCN 8377 的 06:51:31 差 +1 s；T90=32(+5,−5) s 与 GCN/uvot_grb 的 34 s 同向；已在 GRB081016A 审核 PR #2071 comment/PR 说明报告 |
| GRB081204 | 081204 | 无 | mention-only | INTEGRAL-only 暴：t start/T90/精化 IBAS 位/峰流量均可作互证 |
| GRB090107B | 090107B | 无 | mention-only | 同上 |
| GRB090625B | 090625B | 无 | mention-only | 同上 |
| GRB090702 | 090702 | 无 | mention-only | 源已 reviewed（2026-10-30）；本卡仅存档索引 |
| GRB090814B | 090814B | 无 | mention-only | 源已 reviewed（2026-11-19） |
| GRB090817 | 090817 | 无 | mention-only | 源已 reviewed（2026-12-12） |
| GRB091015 | 091015 | 无 | mention-only | 源已 reviewed（2026-10-28） |
| GRB091111 | 091111 | 无 | mention-only | 源已 reviewed（2026-11-06） |
| GRB091202 | 091202 | 无 | mention-only | INTEGRAL-only 暴：同上互证价值 |
| GRB091230 | 091230 | 无 | mention-only | 源已 reviewed（2026-11-17） |
| GRB100103A | 100103A | 无 | mention-only | INTEGRAL-only 暴：同上互证价值 |
| GRB100518A | 100518A | 无 | mention-only | 同上 |
| GRB100713A | 100713A | 无 | mention-only | 同上 |
| GRB100909A | 100909A | 无 | mention-only | 源已 reviewed（2026-10-31） |
| GRB101112A | 101112A | 无 | mention-only | INTEGRAL-only 暴：同上互证价值 |
| GRB110206A | 110206A | 无 | mention-only | 同上 |
| GRB110708A | 110708A | 无 | mention-only | 源已 reviewed（2026-11-22） |
| GRB110903A | 110903A | 无 | mention-only | 源已 reviewed（2026-12-11） |
| GRB120202A | 120202A | 无 | mention-only | INTEGRAL-only 暴：同上互证价值 |

（表 1 其余行——081003B、081226B、090704、100331A、100703A、100915B、110112B——库内无对应源；库内同名日期源 GRB081226A/GRB100331B/GRB100915A/GRB110112A 与本文对应行的位置、触发时刻均不符，**不是同暴**，未列入 sources。如需入库走 new-source Issue，由维护者裁定。）

## 增量门槛判读

- **无源级卡**：本文不含任何测光表（X 列/ O 列只标对应体有无），不满足增量门槛第 1 条（无可入 lc 的数值）；t start/T90/精化 IBAS 位属目录级参数，多为 GCN 通告已载或可在 `external/` 快照互证，亦非「同一测量不同口径」。
- 已 reviewed 的 9 源（090702/090814B/090817/091015/091111/091230/100909A/110708A/110903A）由其原审核记录覆盖，本卡只作索引。
- 未审 10 源（081204/090107B/090625B/091202/100103A/100518A/100713A/101112A/110206A/120202A）的审核者可从本卡入口自取原文核对 t start/T90/位置（INTEGRAL-only 暴的 T0 互证比 GCN 通告整数秒更细的亚秒值出现在本文表 1 少数行）。

## 待决

- 库外 7 个本文样本暴（081003B、081226B、090704、100331A、100703A、100915B、110112B）是否建源，属维护者权限；建卡审核端未开 new-source Issue（远端写操作由协调者统一执行），建议在合并 PR #2071 时决定。

## 版本状态

A&A VoR（aanda.org）2026-12-19 实测 DataDome 403；CDS/VizieR 目录页与 TAP 通道不可达或 404；按 §3.3 以 arXiv:1309.3174v1（ESO 接收稿、arXiv 唯一版本）全文核读替代，已在 `audit/unverified.tsv` 登记（source_id=GRB081016A 行）。本卡不含从本文抄录的可采纳数值，两版差异风险不影响本卡索引结论。
