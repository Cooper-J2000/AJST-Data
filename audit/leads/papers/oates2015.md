# 文献索引：Oates+2015（UVOT 多波段余辉 canonical 样本——grbLC「Oates」块 provenance）

- paper_key: oates2015
- paper: Oates, S. R., Racusin, J. L., De Pasquale, M., Page, M. J., Castro-Tirado, A. J., Gorosabel, J., Smith, P. J., Breeveld, A. A., Kuin, N. P. M., 2015, MNRAS 453, 4121（DOI 10.1093/mnras/stv1956；arXiv:1508.06567）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050319A,GRB050525A,GRB050730A,GRB050801A,GRB050802A,GRB050922C,GRB060418A,GRB060510A,GRB060512A,GRB060526A,GRB060605A,GRB060607A,GRB060708A,GRB060729A,GRB060908A,GRB060912A,GRB061007A,GRB061021A,GRB061121A,GRB070318A,GRB071112C,GRB080310A,GRB080319B,GRB080413B,GRB080430A,GRB080721A,GRB080804A,GRB080810A,GRB080916A,GRB080928A,GRB081007A,GRB081008A,GRB081203A,GRB081222A,GRB090401B,GRB090418A,GRB090424A,GRB090618A,GRB090812A,GRB091018A,GRB091020A,GRB091029A,GRB091208B,GRB100316B,GRB100805A,GRB100901A,GRB100906A,GRB101219B

## 为什么是文献级卡

该文的 56 源光学样本（2005-04 至 2010-12，筛选准则承 Oates+2009）的 UVOT 多波段测光**不在本文发表**：
正文 §2 明示样本取自 "the second Swift UVOT GRB afterglow catalogue (Roming et al. in prep.)"——即 Swift UVOT
团队**第二版** GRB 光变库（second catalogue，未出版，后发展为 Roming+2017 ApJS 228,13）。
它解释了 grbLC/Dainotti2024 编译里大量 `source` 键为 **`Oates`** 的 UVOT v 波段行的 provenance：
那些值只能溯源到该未出版库（经 Oates+2015 样本间接背书），无法逐值对照任何已发表逐点表。
GRB100316B 审核时确认此链条（PR #1587），建本卡供后续遇到 `Dainotti2024;Oates` 引用行的审核者使用。

## 版本状态

arXiv:1508.06567v1 PDF 全文实取核对（pdftotext）；VoR（MNRAS 453, 4121，OUP）403（Cloudflare），已登记
`audit/unverified.tsv`（status=substituted）。表 A1（样本参数表）以 arXiv v1 为准。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 48 源（上列 sources） | 表 A1（拟合参数：z、log L200s/O、αX/O、Eiso、Epeak） | 无 | mention-only | 表 A1 为文献汇编/拟合值，非逐点测光；接手者按各自源核对 z 列与 `articles[]` 引用即可 |
| GRB100316B | 表 A1 行 | 无（已随 PR #1587 审核） | extracted | z=1.18039（表 A1，转引性精化值，已入该源 comment 备查）；其 v 波段 18 行测光即上文「Oates」块，provenance 链已写入该源行注 |

## 增量门槛判读

- 对上列 48 源：本文给出的是**样本级拟合参数**与红移汇编（多数源库内已有 GCN 级红移），不构成
  「库内拿不到的测光数值」→ 不开源级卡；唯 provenance 信息（`Oates` 键 = UVOT 团队未出版库）对本卡正文记录即可。
- 若某源的红移尚无正式文献引用，表 A1 的 z 可作 `articles[]` 候选（增量判据 3），届时由该源审核者自行决定。

## 待决

- 无（本卡仅索引与 provenance 记录）。
