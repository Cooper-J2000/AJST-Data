# 文献级索引卡：Barraud+2003（A&A 400, 1021，HETE-2/FREGATE 35 暴谱分析）

- paper_key: barraud2003
- paper: Barraud, C., Olive, J.-F., Lestrade, J. P., Atteia, J.-L., Hurley, K., et al. 2003, A&A 400, 1021（DOI 10.1051/0004-6361:20030074；arXiv:astro-ph/0206380）——Spectral analysis of 35 GRBs/XRFs observed with HETE-2/FREGATE
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB010126, GRB010213, GRB010326A, GRB010326B, GRB010629, GRB010921A, GRB011019, GRB011130, GRB011212, GRB020124A, GRB020127, GRB020305, GRB020317, GRB020331, GRB020418, GRB020531, GRB020801, GRB020812, GRB020813A, GRB020819B, GRB021004A, GRB021016, GRB021104, GRB021112

## 为什么是文献级卡

Table 1 一张 35 行样本表（prompt 谱参数＋触发 SOD），覆盖 24 个库内源（其中 15 个已 reviewed、8 个 free、1 个为本 PR 审核对象 GRB021016）；其余 11 个暴（001225/010225/010612/010613/010923/010928/011216/020113/020201/020214/021014）不在库内（不逐一登记、亦不代开 new-source Issue，接手者可按需自提）。表为 prompt 发射谱/时标参数——**全文无任何光学/NIR/射电测光表**，故本卡是索引而非数据源。

## 版本状态

VoR（A&A）PDF 被 DataDome 人机验证拦截（HTTP 403，2026-12-19 两次尝试）、VizieR 无 J/A+A/400/1021（404）、HAL hal-00008564 无 PDF（404）；arXiv astro-ph/0206380v2（2003-01-13）PDF 实取并通读，Table 1 全表 35 行经 pdftotext -layout 提取。三方交叉，未通读 VoR（见 PR #2052 audit/unverified.tsv substituted 行）。文献级索引见 audit/leads/papers/barraud2003.md。

## 原文口径

列义（Table 1 脚注）：Time＝触发 SOD 秒数（FREGATE 触发，起算日＝GRB 日期）；Duration＝T90（7-400 keV，s）；Angle＝off-axis（deg）；Loc＝W（WXM 定位）/I（IPN 定位）；Emax（keV）；χ2/dof＝reduced chi square；−α 及其误差；E0（keV）及其误差；Ep（keV）；Sx＝7-30 keV 流量积分（10^-7 erg/cm2）；Sγ＝30-400 keV 流量积分（10^-7 erg/cm2）；Sx/Sγ。注：PDF 直提文本中 E0 误差上限「104」为 10^4 的上标排版伪影。

## 涉及源一览

| 源 | Table 1 行要点（Time SOD／T90 s／Ep keV） | 源级卡 | 增量判读 |
|---|---|---|---|
| GRB010126 | 33162／7.7／108 | 无（reviewed） | 转引型（已审，Ep/α 未入其 info，如需回补读原文） |
| GRB010213 | 45332／20.9／<20 | 无（reviewed） | 转引型 |
| GRB010326A | 11701／23.0／287 | 无（reviewed） | 转引型 |
| GRB010326B | 30792／3.2／61 | 无（reviewed） | 转引型 |
| GRB010629 | 44468／15.1／49 | 无（reviewed） | 转引型 |
| GRB010921A | 18950／24.6／105 | leads/GRB010921A.md | 过门槛（①③） |
| GRB011019 | 31370／25.4／22 | 无（reviewed） | 转引型 |
| GRB011130 | 22775／83.2／29 | 无（reviewed） | 转引型 |
| GRB011212 | 14642／84.4／25 | 无（reviewed） | 转引型 |
| GRB020124A | 38475／78.6／120 | 无（reviewed） | 转引型（其 comment 已用 GCN 1220 T0=38475.15 s，本文只给整秒） |
| GRB020127 | 75444／9.3／126 | leads/GRB020127.md（合并卡，另含 Greiner+2016） | 过门槛（①③） |
| GRB020305 | 42925／250／163 | leads/GRB020305.md | 过门槛（①③） |
| GRB020317 | 65731／3.3／44 | leads/GRB020317.md | 过门槛（①③） |
| GRB020331 | 59548／56.5／129 | 无（reviewed） | 转引型 |
| GRB020418 | 63789／7.54／216 | 无（reviewed） | 转引型（其 T0 取自 Hurley+2010 IPN ECT，本文非其 T0 出处） |
| GRB020531 | 1578／1.15／729 | leads/GRB020531.md | 过门槛（①③，T90=1.15 s 分类相关） |
| GRB020801 | 46721／336／79 | leads/GRB020801.md | 过门槛（①③） |
| GRB020812 | 38503／27.5／121 | leads/GRB020812.md | 过门槛（①③） |
| GRB020813A | 9859／90／212 | 无（reviewed） | 转引型 |
| GRB020819B | 53855／33.6／91 | 无（reviewed） | 转引型 |
| GRB021004A | 43573／57.7／1080 | 无（reviewed） | 转引型 |
| GRB021016 | 37740／81.6／135 | 无（＝本 PR 审核对象，数值已入 info.comment 与 articles[]） | 本源 |
| GRB021104 | 25262／19.7／27 | 无（reviewed） | 转引型 |
| GRB021112 | 12495／7.1／99 | leads/GRB021112.md | 过门槛（①③） |

## 增量门槛判读

- **过门槛（源级卡已写）**：8 个 free 源（GRB010921A／GRB020127／GRB020305／GRB020317／GRB020531／GRB020801／GRB020812／GRB021112）——判据①（T90 7-400 keV、Ep、α、Sx、Sγ 为 GCN/库内目录拿不到的研究文献值；GRBCAT 快照只收 t90 与 fluence）＋判据③（2003A&A...400.1021B 为其 `articles[]` 未登记的正式引用）。
- **不开卡**：15 个已 reviewed 源（audit 已完成、articles 已定；本表即索引，接手者按需自提）＋本源 GRB021016（本 PR 直接审核）。Time 列为 SOD 整秒（与各源 GCN 同值，转引性质）。
- Table 1 其余 11 行（001225/010225/010612/010613/010923/010928/011216/020113/020201/020214/021014，均不在库内）不涉及库内文件，不登记。

## 待决

- 无（本卡只做索引；是否为已 reviewed 源回补 Barraud+2003 引用由维护者裁定）。
