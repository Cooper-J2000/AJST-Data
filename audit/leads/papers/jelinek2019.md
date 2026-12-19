# 文献级索引卡：Jelínek+2019（D50 Ondřejov 共加测光）

- paper_key: jelinek2019
- paper: Jelínek M., Kann D.A., Štrobl J., Hudec R. 2019, "Applying weighted image coaddition to observations of GRB optical afterglows at the D50 telescope in Ondřejov", Astronomische Nachrichten 340, 622-628（DOI 10.1002/asna.201913666）
- date: 2026-12-20
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB090715B, GRB120326A, GRB141225A, GRB151027B, GRB160623A, GRB160625B
- out_of_repo: 无

## 为什么是文献级卡

D50（Ondřejov 0.5m）加权共加方法论文，表 1 给出 7 个 GRB 的共加测光（4-13 行/源），其中
GRB080903（本 PR 审核源，5 行已入库）之外还覆盖 6 个库内源。表 1 数值为该文独有发表
（D50 共加测光未单独发 GCN），全部过源级卡增量门槛。

版本状态：Wiley VoR HTTP 403（整站反爬，2026-12-20 实测）；CSIC 机构库记录
（handle 10261/194479）元数据可核但 PDF 受限；数值取自作者站 accepted 版 PDF
（lascaux.asu.cas.cz/~mates/publ/2019AN....340..622J.pdf，HTTP 200，已通读）。
已登记 `audit/unverified.tsv`（GRB080903 行，status=substituted）。
**接手者应先尝试 VoR**（Wiley/CSIC），再按源级卡原样行逐值复核。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB080903（本 PR 审核源） | 表 1 R-band 5 行 | 无需卡 | 已入库（本 PR） | 4 探测 + 1 上限，R 波段，AB 零点 |
| GRB090715B | 表 1 unfiltered 2 行 | 无卡（源已 reviewed 2026-12-05，lc 无本表行） | 已核对原文，未入库 | 2 行共加（19.92±0.17 / >21.1），缺失待维护者裁决 |
| GRB120326A | 表 1 unfiltered 13 行 | leads/GRB120326A.md | extracted | 13 行共加序列（源未审核） |
| GRB141225A | 表 1 unfiltered 1 行 | 无卡（源已 reviewed 2026-12-11，lc 无本表行） | 已核对原文，未入库 | 1 行（20.37±0.13），缺失待维护者裁决 |
| GRB151027B | 表 1 unfiltered 2 行 | leads/GRB151027B.md（与 Ershova+2020 卡合并） | extracted | 2 行共加（源未审核） |
| GRB160623A | 表 1 unfiltered 1 行 | 无卡（源已 reviewed 2026-11-10，lc 无本表行） | 已核对原文，未入库 | 1 行（19.44±0.12），缺失待维护者裁决 |
| GRB160625B | 表 1 I-band 1 行 | 无卡（源已 reviewed 2026-12-04，lc 无本表行） | 已核对原文，未入库 | 1 行 I 波段（19.68±0.13），该行印刷新列序存疑（见待决） |

已 reviewed 的 4 源（GRB090715B/GRB141225A/GRB160623A/GRB160625B）经查 lc 均无本表行
（`grep -c Jelinek lc/<id>.csv` = 0）；按 §3.11「已 reviewed 源的卡属滞留态」不为其开源级卡，
缺失明细转交本 PR 待决事项，由维护者决定是否补录。

## 增量门槛判读

6 个库内源全部过门槛（判据 1：D50 共加测光为该文独有，库内 GCN/目录检索拿不到）。
原文口径统一声明（表 1 表注）：「Start, end and mid times given are relatively to the
respective GRB trigger time.」定标：APASS（Henden et al. 2018）；unfiltered 行色变换
D50 ≃ i′+0.048(r′−i′)、R-band 行 R_D50 ≃ r′+0.013(r′−g′)，原文声明「has AB zeropoints」
（GRB080903 的 R-band 行适用；其余源为 unfiltered 行，适用 i′ 变换）。银消：全文无
extinction/reddening/E(B−V) 字样（pdftotext 检索），未声明银消改正。

## 待决

- GRB160625B 行的三个时刻在 PDF 文本层自相矛盾（start=170313, end=166283 < start,
  mid=173757），疑似排版列序错乱；源级卡按原样记录并标注，接手者须对照 VoR/PDF 版式
  人工复核后再决定是否入库。
- 表 1 各行 mid 为加权共加中点，与 (start+end)/2 普遍有小偏差（加权所致），个别行偏差
  较大（如 GRB080903 末行 mid=3566 vs 4516.5）；本 PR 按原文 mid 录入 GRB080903 并留注，
  其他源接手时同口径处理。
