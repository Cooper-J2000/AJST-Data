# 文献索引：Wigger+2008（RHESSI 强 GRB 时积分/时间分辨谱学，含 GRB 020715 专节）

- paper_key: wigger2008
- paper: Wigger C., Wigger O., Bellm E., Hajdas W. 2008, ApJ, 675, 553（DOI 10.1086/526410；arXiv:0710.2858）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)（GRB020715 审核 PR #2105 顺带建卡）
- sources: GRB020715, GRB021008, GRB021206, GRB030329A, GRB030519B, GRB031111

## 为什么是文献级卡

该文对 8 个强 RHESSI GRB 做时间积分与时间分辨谱学（Band/CPL/BPL/BBPL/BBmPL/CBM 拟合），
其中 GRB 020715 有专节 §4.1；表 1–5 覆盖的另几个源也是库内条目。本 PR 只审核 GRB020715，
其余源的数量压进本卡，供接手者取用。

**VoR 状态**：IOP 出版社页（iopscience.iop.org/article/10.1086/526410 及 /pdf）2026-12-19 实测可
直接取得 VoR 全文 PDF（13 页，Received 2007 July 9 / accepted 2007 November 12），已下载并存
`work/batch59/GRB020715/downloads/wigger2008_apj675_553_vor_iop.pdf`；其表 1–5 与 arXiv 版逐值一致。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB020715 | §4.1、表 1–5 | 无（本 PR #2105 已审核） | extracted | Band Ep=531±24 keV、α=−0.776±0.044、β=−3.14±0.25；谱区间 t0=19:20:56.0 UT+[11.53,15.55] s；fluence 4.37/4.41/3.94/1.93e-5 erg/cm2；已写进本源 info comment |
| GRB021008 | §4.2、表 1–5 | 无 | extracted | 前后段分开拟合（300–2800 / 300–15660 keV），fluence 26.85–48.85e-5 erg/cm2；接手者可作 prompt 参数补充 |
| GRB021206 | §4.3、表 1–5 | 无 | extracted | 4.5 MeV 以上谱变硬的专文（正文主角）；fluence 52–70e-5 erg/cm2；库内该源数据丰富，增量以 β 高能段为主 |
| GRB030329A | §4.4、表 1–5 | 无 | extracted | P1/P2 两段分别拟合；HETE 值转引 Vanderspek+2004/Sakamoto+2005；接手者须回各自 VoR |
| GRB030519B | §4.6、表 1–5 | 无 | extracted | Band/CBM 拟合与 fluence；HETE 值转引 Sakamoto+2005 |
| GRB031111 | §4.8、表 1–5 | 无 | extracted | Band/CBM 拟合与 fluence；HETE 值转引 Pélangeon+2008 |

库外源（未列 `out_of_repo`，因未开 new-source Issue）：GRB030406、GRB031027 亦在表 1–5 中；
如需建源请维护者另开 `new-source` Issue。

## 增量门槛判读

- 各源的时积分 Band 参数（表 4）与 fluence（表 5）是 RHESSI 口径的正式发表值（bibcode
  2008ApJ...675..553W），GCN/官方目录多无此值——接手者可按需补进各自 info comment。
- 表 1 的分析时间区间（t0、Δtburst、本底区间、入射角 θ）为作者自选口径，**不是触发时刻**，
  不得用作 T0；该文表 1 对各暴的定位出处即各自 GCN（020715 → GCN 1456/1454）。
- 时间分辨谱参数（正文图 6–10、各节方程）属图读/拟合细节，本卡不摘录。

## 待决

- 无。
