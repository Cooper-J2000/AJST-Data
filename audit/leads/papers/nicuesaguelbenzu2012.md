# 文献索引：Nicuesa Guelbenzu+2012（GROND 短暴 20 事件多色观测）

- paper_key: nicuesaguelbenzu2012
- paper: Nicuesa Guelbenzu+2012, A&A 548, A101（DOI 10.1051/0004-6361/201219551；arXiv:1206.1806）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB100702A, GRB071112B, GRB080905A, GRB080919, GRB090305, GRB090426, GRB091109B, GRB091117A, GRB100206A, GRB100625A, GRB100628A, GRB101219A

## 为什么是文献级卡

GROND 团队的 20 个短暴多色观测专篇：表 1（tab:coords）为 20 源样本表（坐标/T90/E(B−V)/z），表 2（tab:ULs）给未检出余辉的 14 个事件首历元 GROND g′r′i′z′JHKs 3σ 上限，表 3（Tabgrbs）给检出余辉的 6 个事件光变拟合参数（α1/α2/t_b/β_opt/Θ_jet/E_cor，作者自算）。审 GRB100702A（PR #1685）时实取 arXiv:1206.1806v1 e-print 源（Tab1/Tab2/Tabgrbs.tex）逐值核对，本源 21 行已随该 PR 入库；同表覆盖的其余库内源按 §3.11 规则 8 建本卡随同一 PR 提交。样本 20 源中库内已存在 14 个（本卡 sources 12 个：表 2 上限 9 源 + 表 3 检出 2 源 + 本源；另 GRB081226A、GRB100117A 见「待决」）。

版本状态：VoR（aanda.org）DataDome 反爬未读、CDS VizieR 当日维护未取（`audit/unverified.tsv` 已登记 status=substituted）；表号按 arXiv v1 LaTeX label 标注，正式刊布版（A&A 548, A101）编号可能不同，接手者以 VoR 为准。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB100702A | 表 2 行 18（3 段 stack × 7 波段 21 值）+ 表 1 | 无（本源） | 本 PR #1685 采纳（extra_data.audit=reviewed 随本 PR 写入） | 表 2 stack 限量 GCN/目录拿不到（判据①）：GROND 21 行 3σ 上限已随本 PR 入库 |
| GRB071112B | 表 2 行 2（首历元 GROND 7 波段 3σ 上限） | 无（待各源认领） | reviewed（2026-12-03 Rusty-Harpoon@Zcode(A)） | 过判据①候选：表 2 限量是否已见 GCN 由接手者核对（对 GRB100702A 已实测：仓内 gcn/archive 无对应值） |
| GRB080905A | 表 2 行 4 | 无（待各源认领） | reviewed（2026-11-12 fsy@zcode） | 过判据①候选（同上） |
| GRB080919 | 表 2 行 5（4 个窗口段） | 无（待各源认领） | reviewed（2026-12-09 Rusty-Harpoon@Zcode(R)） | 过判据①候选（同上） |
| GRB090305 | 表 3（光变拟合参数 α1/α2/t_b/β_opt/Θ_jet/E_cor）+ 表 1 | 无（待各源认领） | reviewed（2026-12-03 Rusty-Harpoon@Zcode(A)） | 拟合参数为作者自算（判据①候选）；测光值本身可能已发 GCN，接手时判读 |
| GRB090426 | 表 3 同上（注：wide jet 解）+ 表 1 | 无（待各源认领） | free（无 audit 标记） | 过判据①候选（同上） |
| GRB091109B | 表 2 行 12 | 无（待各源认领） | free（无 audit 标记） | 过判据①候选（同上） |
| GRB091117A | 表 2 行 13 | 无（待各源认领） | free（无 audit 标记） | 过判据①候选（同上） |
| GRB100206A | 表 2 行 15 | 无（待各源认领） | reviewed（2026-11-11 Rusty-Harpoon@zcode） | 过判据①候选（同上） |
| GRB100625A | 表 2 行 16 | 有（`audit/leads/GRB100625A.md`，Fong+2015 表 7/8，PR #400——**他文卡**） | free（无 audit 标记） | 过判据①候选；本卡行与他文卡互不替代，接手时以本表补 GROND 段 |
| GRB100628A | 表 2 行 17 | 有（`audit/leads/GRB100628A.md`，Fong+2015 表 7/8，PR #400——**他文卡**） | free（无 audit 标记） | 过判据①候选（同上） |
| GRB101219A | 表 2 行 20 | 有（`audit/leads/GRB101219A.md`，Fong+2016 表 1，PR #1148——**他文卡**） | free（无 audit 标记） | 过判据①候选（同上） |

## 增量门槛判读

- **表 2 除本源外的 9 个库内源**：GROND g′r′i′z′JHKs AB 3σ 上限为已发表测光表；是否达判据①（GCN/目录检索拿不到）逐源核对——审 GRB100702A 时已实测该源表 2 值无 GCN 出处（GROND 对 100702A 未发通告），其余 9 源由接手者按同一张表逐值提取并自行核对。
- **表 3 的 GRB090305、GRB090426**：光变拟合参数（衰减指数/拐折时标/喷流张角/各向同性能量）为作者自算，GCN 拿不到，判据①候选成立；两源均已 reviewed（各 2026-12-03），是否回看由维护者裁定。
- **表 1**（20 源坐标/T90/E(B−V)/z）与附录 B「Additional observations reported in the literature」逐暴综述：汇总转引，mention-only，不据此开卡。

## 待决

- 表 3 另两个库内源 **GRB081226A**（reviewed 2026-11-03 LHe496@Codex）与 **GRB100117A**（free，另有 Fong+2016 卡）不在本批 11+1 源内、本 PR 未提取其数值，暂未列入 sources；若维护者认可其拟合参数过判据①，可在本卡补列。
- 库外源 6 个（070729、071227、081226B、090510、090927、101129A，见 arXiv v1 表 1/2/3）：本卡未登记 `out_of_repo`（未核 new-source Issue 是否已开），需要时由维护者按新源流程处理。
- 本卡只做索引、不含可采纳数值；接手者仍须自己打开原文逐值核对。
