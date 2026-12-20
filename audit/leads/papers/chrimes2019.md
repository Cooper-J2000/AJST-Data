# 文献级卡：Chrimes+2019（Chandra/HST 暗暴样本）
- paper_key: chrimes2019
- paper: Chrimes, A. A., Levan, A. J., Malesani, D. B., et al., 2019, MNRAS 486, 3105（DOI 10.1093/mnras/stz1039；arXiv:1904.10549）「Chandra and Hubble Space Telescope observations of dark gamma-ray bursts and their host galaxies」；VoR（OUP）整站 403，取值以 arXiv v1 为准（见正文）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB080207, GRB090404, GRB090417B, GRB100205A, GRB100413A, GRB100615A, GRB110312A, GRB110709B, GRB110915A, GRB111215A, GRB120320A, GRB130131A, GRB130502B, GRB130803A, GRB131229A, GRB140331A, GRB141031A, GRB150616A
- out_of_repo:

## 为什么是文献级卡
本文为 21 个暗暴（dark GRB）的 Chandra/ACIS-S 与 HST/WFC3 观测专篇：表 1 给 β_OX 暗度判据，
表 2 列 HST 观测日志（prop 13117/13949，F160W+F606W），表 3 列 Chandra 观测（ObsID、MJD 中点、
曝光、0.3-8 keV 计数率、**余辉 J2000 天体测量位**），表 4 列候选宿主测光（F160W/F606W，AB，
已银消改正，σtie astrometric tie 不确定度）与 Pchance。全文样本共 21 源（表 4），库内 18 源被覆盖
（另 GRB051022、GRB090113、GRB090407 库外 3 源未建条目、未开 new-source Issue，建源由维护者裁定），
远超文献级卡门槛，建本卡做索引。

## 涉及源一览

| 源 | 表号/节 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 18 源（上列 sources） | 表 4 对应行（15 源另有表 3 Chandra 行；GRB100205A/GRB130131A/GRB130803A 无 CXO 数据、仅表 4） | 无（待各源认领） | mention-only | 表 3 的 Chandra 余辉位为**新正式文献引用**（过增量判据 3）：定位为 XRT enhanced 位的文献级精化候选，接手者可对照自家 pos 采信；表 4 F160W/F606W 为候选宿主测光（host_galaxy 依据，多为 3σ 限或探测） |
| GRB141031A | 表 3、表 4、§3.1 | 无（已随 PR #2098 审核） | extracted | Chandra 位 08:34:26.09 -59:10:05.80 已采为 pos（σtie=0.64 arcsec，置信水平未标注）；HST F160W=22.812±0.032（候选宿主=源 C，Pchance=4.47e-3）记入 comment 未入库；Magacq 类似项不适用；详情见 PR #2098 |

## 增量门槛判读
- 各源的 Chandra 余辉位（表 3）满足增量判据 3（新正式文献引用）：Swift-XRT enhanced 位
  （GCN 级，1.5-4 arcsec）之外的文献级 X 射线余辉位，接手者按 §3.1 优先级自行比对采信。
- 表 4 宿主测光：仅在接手者为其源建立 host_galaxy 时才是可采纳数值（候选宿主需先过 §3.10
  确定宿主判据）；测光为 AB、已银消改正（原文表 4 末列 A_V(Gal)）。
- 表 1 β_OX 极限多为转引 GCN 光学上限推算，不开源级卡。

## 待决
- 库外 3 源（GRB051022、GRB090113、GRB090407，均有 Chandra 余辉位与宿主测光）是否建源，
  由维护者裁定（本卡未开 new-source Issue）。
- VoR（OUP）整站 403（Radware），表 3/表 4 数值取自 arXiv v1；若维护者可通读 VoR 请顺带核对。
