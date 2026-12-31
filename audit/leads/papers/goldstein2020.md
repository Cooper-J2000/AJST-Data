# 文献索引：Goldstein+2020（Fermi GBM 自动定位 BALROG 的实时表现评估，23 暴定位偏差对照表）

- paper_key: goldstein2020
- paper: Goldstein et al. 2020, ApJ 895, 40（DOI 10.3847/1538-4357/ab8bdb；arXiv:1909.03006；VoR IOP PDF 2027-01-01 实取通读）
- date: 2027-01-01
- helper: fsy@qoder
- sources: GRB190320A,GRB190324A,GRB190422A,GRB190427A,GRB190511A,GRB190515A,GRB190519A,GRB190530A,GRB190531B,GRB190606A,GRB190613A,GRB190719C,GRB190727B,GRB190731A,GRB190821A,GRB190824A,GRB190828B,GRB190829A

## 为什么是文献级卡

该文评估 Fermi/GBM 团队自动定位与 BALROG 机器学习定位的偏差。Table 2（"List of GRBs with Known or Well-constrained Locations for Which the BALROG Localization Has Been Performed in Near-real-time"）共 23 个 GRB（2019-03-20 至 2019-08-29），列 BALROG 与 GBM Team 的角偏差、置信水平及定位仪器/通告号（GCN）。与库内 `info/` 相交 18 个源（见 `sources`），超过 3 个，故建文献级索引卡。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB190824A（本 PR 审核源） | Table 2 第 21 行（BALROG 偏差 2.65°、GBM Team 偏差 5.76°，定位仪器列 Swift XRT） | 无（本 PR 即该源数据审核） | mention-only（仅定位统计，无测光/T0/红移） | 不过门槛 |
| 其余 17 个库内源（GRB190320A … GRB190829A） | 同表逐暴一行 | 无（第 3 项「新正式引用」如接手者需要可据此登记 articles） | mention-only | 不过门槛 |

## 增量门槛判读

- 全部源：**不开源级卡**。Table 2 只给 BALROG 与 GBM 团队定位的角偏差/置信水平，属定位方法评估统计，不含测光数值、不涉及本库 T0/滤光片/星等/消光口径；定位参考均指向相应 GCN 通告（逐暴可由 GCN 检索取得），不满足 §3.11 增量门槛第 1、2 条；第 3 条仅为正式引用登记，可在 `info.articles[]` 直接登记，无需源级卡。
- 无 lc 行入库（原文无光学/UV/IR/射电测光表）。

## 待决

- 无。
