# 文献级索引卡：Gorosabel+2010（CAHA 1.23m GRB 跟踪样本）

- paper_key: gorosabel2010
- paper: Gorosabel+2010, "Recent GRBs observed with the 1.23m CAHA telescope and the status of its upgrade", Advances in Astronomy 2010:701534（DOI 10.1155/2010/701534；arXiv:1001.0593，printed 15 页）；Wiley/Hindawi VoR 侧反爬未通读（audit/unverified.tsv #1766 行），全文经 arXiv:1001.0593 PDF 实取通读（printed 页码 = PDF 页码）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB090313A,GRB090424A,GRB090621B,GRB090628,GRB090727,GRB090813,GRB090814B

## 为什么是文献级卡

本文是 CAHA 1.23m（Calar Alto）GRB 跟踪的样本专篇：正文 §3 按事件逐暴段（**无任何数据表**，数值全部在正文散文与图注），§1–§2 为望远镜与 RTS2 控制系统升级综述，§4 结论计数句 "We acquired images for seven GRBs, detecting the optical afterglows of four of them"。逐暴段共 **7 段，7 个暴全部为库内已存在源**（上 sources 键），无库外源。本卡随 GRB090628 审核（PR #1766）建立：一审只读了本源段即声明「无其他库内源数据需要交接」，2026-12-13 复查指出该文覆盖多个库内源后按 §3.11 补建本卡 + 2 张源级卡。

## 涉及源一览

| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB090313A | §3 "GRB 090313:" 段（printed p.10） | 无 | existing（mention-only） | 正文仅叙述：afterglow（[5] Chornock, GCN 8979）R-band 连续两晚观测 + CAHA 3.5m/Omega2000 K-band 同步，"data ... currently being analyzed"、"will be published in [21]"——该文对本源**无任何数值**；[21] 的后续正式发表 Melandri+2010（ApJ 723, 1331，作者表含 Gorosabel/Kubanek/Jelinek）已登记在该源 articles[]。已 reviewed（audit 2026-11-03；PR #779 merged 2026-11-03，经 gh 实测）。无未吸收增量，不开源级卡 |
| GRB090424A | §3 "GRB 090424:" 段 + Fig. 5 图注（printed p.11） | 无 | existing | 该文给 BV RI @April 24.87 UT、R=19.3±0.1 探测 + 随后 R/I 长期监测（SN 搜索，最终结果引 [15]）。**测量本体已入库**：lc 11 行 telescope=CAHA（10×1.23m+1×2.2m；Rc 19.29、Ic 18.96 等，经 PR #1403 merged 2026-12-04 按 Kann+2010 tabPHOT 改归真实望远镜；audit 2026-12-04）——同一 CAHA 观测族；但 Gorosabel+2010 文献本身未列入该源 articles[]（现登记 Kann+2010、Jin+2013），接手者可按需补引并核对 April 24.87 均值历元与 lc 各行的对应 |
| GRB090621B | §3 "GRB 090621B:" 段（printed p.11）+ Fig. 6 图注（printed p.12） | [GRB090621B.md](../GRB090621B.md) | extracted | 双候选体 I-band 探测（"4.14 - 4.75 hours after the GRB"）+ USNO-A2 目录星天测/测光定标；数值载体为其引 [10] GCN 9561（preliminary results）。**库内未审核**（extra_data.audit=null）、此前无任何该文交接记录（2026-12-13 实查）→ 源级卡已建 |
| GRB090628 | §3 "GRB 090628:" 段（printed p.12）+ Fig. 7 图注（printed p.13） | 无 | existing（本 PR 自身源） | R-band "1.43–3.20 hours after"、no counterpart down to **R = 22**、Fig. 7 注 3120 s / June 28.9486–29.0225 UT——与 GCN 9589 逐值一致，已入本 PR（#1766）lc（reference=GCN9589，发表版佐证在该行 comment）；本卡即随该审核 PR 建立 |
| GRB090727 | §3 "GRB 090727:" 段（printed p.12） | 无 | existing | I-band July 27.9646–28.0063 UT（"0.45-1.45 hours after"）、探测 I ∼ 19.4、定标星 USNO B1.0（I = 18.72，RAJ2000 = 21:03:49.099, DECJ2000 = +64:55:58.23）；已 reviewed（audit 2026-12-05；PR #1475 merged 2026-12-05，comment 明引 "Gorosabel+2010（CAHA 同值复核）"，其引 [11] GCN 9728 行已时间中点化） |
| GRB090813 | §3 "The discovery of the optical afterglow of GRB 090813:" 段（printed p.13） | [GRB090813.md](../GRB090813.md) | extracted | CAHA 1.23m **首个光学 afterglow 发现**：I-band 于 trigger 后 437 s 起测，rough I ∼ 17 与 XRT 位重合；数值载体为其引 [12] GCN 9782。**库内未审核**（extra_data.audit=null）、此前无任何该文交接记录（2026-12-13 实查）→ 源级卡已建 |
| GRB090814B | §3 "GRB 090814B:" 段（printed p.13–14） | 无 | existing | I-band 单曝 180–700 s、总曝光 9520 s、均值历元 Aug 14.1259 UT、co-added 3σ I = 20.6 上限；已 reviewed（audit 2026-11-19；PR #1107 merged 2026-11-27，articles[] 已登记 Gorosabel+2010（source=bot），PR 标题含 "Calar Alto 窗口行改中点+半宽"） |

## 增量门槛判读

- **2 个过门槛、源级卡已建**（GRB090621B/GRB090813）：两源在库内均未审核且从未接触该文，满足第 3 条（新的正式文献引用，DOI/bibcode 级）与第 1/2 条（观测窗口与定标口径——090621B 的 USNO-A2 天测+测光双用定标、090813 的 437 s 响应时刻，均为该文自有表述）。
- **5 个不开源级卡**：GRB090313A（mention-only、无数值）、GRB090424A（测量本体已入库）、GRB090628（本 PR 自身源、数值已入 lc）、GRB090727/GRB090814B（已由既往审核吸收，逐源 PR 号与证据见上表）。
- 库外源：无（7/7 全部在库内，out_of_repo 键留空）。

## 待决

- 无硬性待决。备注两点：① 该文 §3 无数据表，全部数值为正文散文/图注，接手者核对时无表可对、只能对 GCN 通告原文；② VoR（Wiley/Hindawi）侧未通读，本卡与两张源级卡的全部引文以 arXiv:1001.0593 PDF 为准（printed 页码 = PDF 页码，pdftotext 提取逐字核对）。
