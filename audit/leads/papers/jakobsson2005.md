# 文献级索引卡：Jakobsson+2005（暗暴 GRB 020819 的射电余辉与宿主——表 3「SXC 定位 HETE-2 GRB 样本」）

- paper_key: jakobsson2005
- paper: Jakobsson+2005, "The Radio Afterglow and Host Galaxy of the Dark GRB 020819", ApJ 629, 45（DOI 10.1086/431359；VoR PDF 实取通读）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB030723, GRB040511, GRB041211

## 为什么是文献级卡

GRB 020819B 专属研究文（射电余辉发现、宿主证认 z=0.41、暗暴统计），其表 1（光学/NIR 9 历元）与表 2（VLA 12 历元）是本 PR（GRB020819B，#1830）光学上限与射电光变的 VoR 依据，已全部入库；表 3「SXC Localized HETE-2 Gamma-Ray Bursts」为多样本汇总表：14 行（SXC 定位 <20″ 且首光学观测 ≲3 h 的全部 HETE-2 暴），其中**库内 3 源**（上 sources 键）恰好触线 §3.11 规则 8（≥3），另含本 PR 自身源 GRB020819B（行 2：Δt1=2.98 h、R>18.9、R(1 day)>22.0、refs 5,6 = Urata et al. 2003=GCN 1516/1859；Levan et al. 2003=GCN 1844——其库内对应行即 PR #1830 的 KISO/JKT 行，本卡不重复承载）。本卡随 GRB020819B 审核（PR #1830）建立：一审通读全文并登记 `articles[]`，2026-12-13 复查（D2，数据级）指出 3 源触线须补文献级卡。

## 涉及源一览

表 3 列定义（原文 Notes）：Δt_SXC=20″ SXC 误差圆首次发布的时刻；Δt_OA=余辉被探测的时刻；Δt1=首次光学观测时刻；Mag 列「CR」= 无滤光片观测；R(1 day)=暴后 1 天 R 波段（预测/上限）；SXC Circle Change? 列记录误差圆是否修订。数值**原样转录，未做任何换算/去重**（2026-12-13 实查库内现状）。

| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB030723 | 表 3 行 11 | 无 | existing（已 reviewed，2026-12-04） | Δt_SXC=7.2 h、Δt_OA=4.17 h、Mag(Δt_OA)=R=20.9、Δt1=0.02 h CR>18.1、R(1 day)=21.1、z 空、SXC Circle Change?=「Yes, OA inside」、refs 22,23（Smith & Quimby 2003；Fynbo et al. 2004）。**转引型**（数值随 refs 的 GCN/文献链）；其 lc 已含 `Fynbo+2004` 行（2026-12-13 实查 reference 分布）——ref 23 链已落地；ref 22（Smith & Quimby 2003）未见对应 reference，接手者如需 CR>18.1/21.1 原始口径可循 refs 回 GCN 核对。不开源级卡（papers/README「明确不开卡」第 1 类：汇总表转引） |
| GRB040511 | 表 3 行 12 | 无 | existing（未审核，audit=null） | Δt_SXC=2.2 h、Δt_OA=12.20 h、Mag(Δt_OA)=J≈19.0（PDF 文本层该格等号/近似号丢失，≈ 号以 PDF 原表为准）、Δt1=2.18 h CR>17.2、R(1 day)/z 空、SXC Circle Change?=「No」、refs 24,25（Smith 2004；Fox et al. 2004）。**转引型**；该源 lc 现仅 GCN2589–2600（2026-12-13 实查），refs 24/25 对应观测是否已收由接手者循 GCN 核对——若未收，属其审核时的常规检索范围（J05 表 3 行本身无数值增量）。不开源级卡 |
| GRB041211 | 表 3 行 13 | 无 | existing（未审核，audit=null） | Δt_SXC=2.4 h、Δt_OA 空（未探测 OA）、Δt1=0.01 h B>11.0、R(1 day)/z 空、SXC Circle Change?=「No」、ref 26（Sasaki et al. 2004）。**转引型**；J05 正文 §4.4 特别讨论其 OA 缺失「predominantly due to the lack of multiwavelength follow-up」并引 Monfardini et al. 2004 的 R>21.5 @3.4 h 深限（refs 之外的补充线索，接手者可循）。该源 lc 现 GCN2842–2852（2026-12-13 实查）。不开源级卡 |

（表 3 其余 11 行库外：GRB020813、GRB021004、GRB021211、GRB030115、GRB030226、GRB030328、GRB030329、GRB030429、GRB030528、GRB050408（2026-12-13 逐一 ls info/ 实查无）+ 本 PR 源 GRB020819B。库外源是否开 new-source Issue 由维护者裁定，本卡不带 `out_of_repo` 键——gh 实查均无 Issue。）

## 增量门槛判读

- **3 源均不过门槛、不开源级卡**：表 3 是 GCN 索引型汇总表（每行数值与 refs 所指 GCN/文献同源，papers/README「明确不开卡」第 1 类；先例 ershhova2020.md/savaglio2009.md 同型在库）。J05 对这 3 源**没有**样本外的独立观测（本文观测部分只针对 020819B：其表 1/2 全部行属本 PR 源，已入库）。
- 无「作者自算口径」列（对比 Klose+2003 表 3 的消光改正 K_lim——见 `klose2003.md`）：表 3 的 Mag/R(1 day) 直接转录自 refs 链文献。
- 规则 3（新正式引用）：不成立——3 源未因本文获得新的首引（本文对它们仅转录 refs 链）。

## 待决

- ① 表 3 覆盖 11 个库外源 + 本卡 3 源触线的事实是否需要维护者层面的样本表处置（如整表不入库），由维护者裁定（papers/README 待决惯例）。
- ② GRB030723 已 reviewed 且其 lc 含 Fynbo+2004：若其审核未对照过本表 CR>18.1/R(1 day)=21.1 行，接手复核时以本卡为索引即可，无需补卡。
