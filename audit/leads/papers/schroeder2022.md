# 文献索引：Schroeder+2022（射电选暗暴样本：VLA/CARMA 余辉＋宿主尘埃分布）

- paper_key: schroeder2022
- paper: Schroeder+2022, ApJ 940, 53（DOI 10.3847/1538-4357/ac8feb；arXiv:2205.01124。VoR PDF 自 IOP 实取逐值核，存本批次 work/batch35/GRB130609A/downloads/schroeder2022_vor.pdf；2026-12-20 PR #2204 再次实取 IOP 正文 HTML＋Table 1/2/3/A1/A2/A3/B1 七张机读 ASCII 表逐值核，存 work/batch66/GRB130131A/downloads/）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB130131A, GRB130420B, GRB130609A, GRB131229A, GRB140713A, GRB160509A

## 为什么是文献级卡

VLA Programs 13A-046/13A-541/14A-344（PI Berger）对 5 个暗暴（GRB 130131A/130420B/130609A/131229A/140713A）的厘米波＋毫米波余辉观测与统一建模，另补 3 个文献射电探测暗暴（GRB 110709B/111215A/160509A）为对照样本，并对 6 暴宿主星系建模（A_V,Host ≈ 0.3–4.7 mag）。对本库有增量的表：
- **Table A1**：5 个样本暴的 Swift-XRT enhanced 位最终精化值（引 Evans+2009 目录）与 T90（引 Lien+2016）等样本参数——可作 pos/T90 的正式文献引用（GRB130609A 本 PR 已用作 pos_ref）；
- **Table A2**：VLA/CARMA 射电余辉观测（配置、Mid-time/δt、流量或 3σ 上限）——多数历元未单独发 GCN；
- **Table A3**：6 暴宿主星系测光（HST/Spitzer/Keck/MMT 等，多数未单独发 GCN）。

样本另含的 GRB 110709B/111215A 库内亦有，但本文仅汇编先行文献（Zauderer+2013c、van der Horst+2015）数据重建模＋Table B1 备择环境拟合导出参数，无新观测表行，接手该两源时按 §3.11 自行判读。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB130131A | §A.1.1（MMT/SWIIRC J/H 检测＋余辉位 0.10″＋2MASS 定标）、§A.1.2/§A.1.3、Table A2（VLA 3 频×4 历元＋CARMA 85.5 GHz 3 历元）＋Table A3（宿主测光 12 行）＋Table 3（z_phot=1.55+0.02/−0.04） | 无（本 PR 已采纳，同 GRB130609A 先例不代建他源卡） | extracted（2026-12-20 Rusty-Harpoon@Zcode(A)，PR #2204） | 本 PR 已采纳：Table A2 射电/毫米 15 行入库（VLA 6.0/19.2/24.5 GHz 四历元＋CARMA 85.5 GHz 三历元，Mid-time UT 锚定；CARMA 终值 supercedes GCN 14172 边缘认证、VLA 终值 supercedes GCN 14171，旧行 discard=y 留档）＋§A.1.1 MMT J/H 2 行＋VoR NIR 余辉位作 info pos_ref＋z=1.55 改 phot/Schroeder 引用；Table A3 宿主 12 行入 host_galaxy.photometry；Table A2 的 GRB 110709B/111215A 无新观测行（仅 Table 2/B1 建模参数），接手该两源时按 §3.11 自行判读 |
| GRB130420B | Table A2（VLA/CARMA 非探测）＋Table A3 | 无（待各源认领） | mention-only（未提取） | 同上：lc 0 行本文数据 → 门槛① |
| GRB130609A | Table A1（XRT 位/T90）＋Table A2（VLA/CARMA 3σ 上限 3 行）＋Table A3（宿主搜索） | 无（本 PR 已采纳） | extracted（2026-12-11 Rusty-Harpoon@Zcode(A)，PR #1692） | 本 PR 已采纳 Table A2 3 行（VLA 6.0/21.8 GHz＋CARMA 85.5 GHz 3σ 上限；作者 A.3.2 明言最终归约 supersedes GCN 14863 初报，旧 5.8GHz 行 discard 留档）并以 Table A1 XRT enhanced 最终精化值为 info pos_ref；Table A3 宿主候选 S1/S2 未确证，留档 info comment |
| GRB131229A | Table A2（含 6.0 GHz tentative 探测）＋Table A3 | 无（待各源认领） | mention-only（未提取） | lc 0 行本文数据 → 门槛① |
| GRB140713A | Table A2＋Table A3 | 无（源已 reviewed） | extracted（2026-12-03 Rusty-Harpoon@Zcode(A)，该源审核入库本文 40 行） | 建卡人实查：lc 已有本文 40 行（Table A2 射电为主）；接手复核时仅需对 Table A3 宿主测光增量核对 |
| GRB160509A | Table A3（宿主测光，HST/Spitzer/Keck；余辉建模引 Laskar+2016，本文无新射电表行） | 无（待各源认领） | mention-only（未提取） | lc 0 行本文数据 → 门槛①（宿主测光 GCN 拿不到）；本文首次将其判为暗暴 |

## 增量门槛判读

- **Table A2/A3 过增量门槛（第 1 条）**，审核人 2026-12-11 实查 5 个前序库内源 lc：GRB130131A/130420B/131229A/160509A 均为 0 行本文数据，仅 GRB140713A 已审并入库 40 行——即 Table A2/A3 数值对其余源仍是库内 GCN/目录检索拿不到的未入库增量；
- 源级卡留给各源接手审核时按需建立（本 PR 仅审核 GRB130609A，按 §7 范围例外只建本文献级索引卡，不代建他源卡）；
- Table B1（备择环境拟合参数）与正文建模导出量（E_(B−V)、t_jet 等）非测光行，仅审核备考，不入 lc。

## 待决

- 无（纯索引卡；GRB130609A 的 GCN 14863 → 本文 supersedes 处置见 PR #1692 待决②）。
