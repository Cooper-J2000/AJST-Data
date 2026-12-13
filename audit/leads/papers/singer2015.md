# 文献级卡：Singer+2015（iPTF 对 Fermi GBM 暴的搜寻计划）

- paper_key: singer2015
- paper: Singer+2015, ApJ 806, 52（DOI 10.1088/0004-637X/806/1/52，arXiv:1501.00495）「The Needle in the 100 deg² Haystack: Uncovering Afterglows of Fermi GBMs with the Palomar Transient Factory」
- date: 2026-12-12
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB130702A, GRB131011A, GRB131231A, GRB140226A, GRB140508A, GRB140606B, GRB140620A, GRB140623A, GRB140808A
- out_of_repo:

## 为什么是文献级卡

本文是 iPTF 对 Fermi/GBM 定位（数十–百 deg²）做光学对应体搜寻的计划论文：35 次搜寻、8 个余辉发现，逐源专篇叙述（正文 §3.1–3.8）并附多张机读表。库内被覆盖源 ≥9 个（上列 sources，全部存在 `info/`），先建文献级索引卡。本卡建卡缘起：审核 GRB140906A（PR #1736）时检索确认该文不含本源——VoR 表 5「Log of P48 Tilings for Fermi GBM Bursts」止于 2014-08-08（GRB 140808A），GRB 140906A（2014-09-06）不在其 35 次搜寻样本内（arXiv v1 正文与 VizieR J/ApJ/806/52 亦无 140906 字样）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB130702A | VoR 表 4（summary）/表 2（optical，MRT）/表 3（radio）/表 5（tiling） | 无（未开） | mention-only | 专篇（§3.1）；光学机读表已 deposit 于 VizieR J/ApJ/806/52 table2，可复取 |
| GRB131011A | 同上 | 无（未开） | mention-only | 专篇（§3.2）；同上，VizieR table2 可复取 |
| GRB131231A | 同上 | 无（未开） | mention-only | 已 reviewed（Rusty-Harpoon@Zcode(A) 2026-12-06）；该次审核未采用本文数据 |
| GRB140226A | 同上 | 无（未开） | mention-only | 专篇（§3.3，iPTF14yb）；VizieR table2 可复取 |
| GRB140508A | 同上 | 无（未开） | mention-only | 专篇（§3.4，iPTF14aue）；VizieR table2 可复取 |
| GRB140606B | 同上 | 无（未开） | mention-only | 专篇（§3.5，iPTF14bfu，z=0.384、SN Ic-BL）；VizieR table2 可复取 |
| GRB140620A | 同上 | 无（未开） | mention-only | 专篇（§3.6，iPTF14cva）；VizieR table2 可复取 |
| GRB140623A | 同上 | 无（未开） | mention-only | 专篇（§3.7，iPTF14cyb）；VizieR table2 可复取 |
| GRB140808A | 同上 | 无（未开） | mention-only | 专篇（§3.8，iPTF14eag）；VizieR table2 可复取 |

## 增量门槛判读

- 本文的光学测光（VoR 表 2）与射电测光（VoR 表 3）均为机读表且已 deposit 于 VizieR **J/ApJ/806/52**（table2/table3），公开可复取；各源另有大量 GCN 通告——按「库内 GCN/目录检索拿不到」的判据从严执行，本次不为 9 源逐一开源级卡。
- 接手任一上列源时：直接取 VoR 表 2 MRT（https://content.cld.iop.org/journals/0004-637X/806/1/52/revision1/apj511259t2_mrt.txt，2026-12-12 实测可下载、22860 B）或 VizieR J/ApJ/806/52 table2（`asu-tsv` 接口可用、CDS 主站本网络 403、CFA 镜像可用），按本文 §3.2 口径（m_AB−5log₁₀(λ/λr) 归一化）、逐值核对后补录去重。
- 版本状态：VoR（IOP）HTML 全文 + 表 5 内容已实际打开核对（2026-12-12）；arXiv v1（1501.00495）PDF 已下载比对——正文表号在 VoR 有偏移（arXiv 表 3 = VoR 表 5 tilings log），取数以 VoR 表号为准。
- 本源 GRB140906A：不在本文样本（tiling log 止于 2014-08-08），其测光来源为 GCN 16786（P48 候选体 iPTF14etv/14etw，未确证余辉），见 PR #1736。

## 待决

- 无（本文不涉及需要在 #1736 内裁定的数值冲突）。
