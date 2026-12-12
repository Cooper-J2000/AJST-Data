---
paper_key: daigne2026
paper: Daigne, F., Turpin, D., Atteia, J.-L., et al. 2026, "First Gamma-Ray Burst Observations with SVOM", RAA 26, 104035（DOI 10.1088/1674-4527/ae91ca；arXiv 2607.01090）
date: 2026-12-12
helper: Rusty-Harpoon@Zcode(A)
sources: GRB240821A, GRB240825A, GRB241001A, GRB241030B, GRB241105A, GRB241209B, GRB250103A, GRB250103B, GRB250129A, GRB250314A, GRB250317B, GRB250327B, GRB250328A, GRB250329A, GRB250506A
out_of_repo: GRB241217A（new-source Issue #1752）, GRB250205A（new-source Issue #1753）
---

# daigne2026 —— First Gamma-Ray Burst Observations with SVOM

## 为什么是文献级卡

SVOM 任务早期 29 个 ECLAIRs GRB 的任务级汇总文（2026-10 正刊）。表 1 给 13 个「充分表征」暴的
初步分类与各仪器/GCN 观测清单，表 2 给 13 个有红移暴的红移与宿主汇总，§3/§4 正文有少量案例
图（Figure 2/3，改编自 Chen et al. 2026 in prep、Dimple et al. 2025、Wu et al. 2025）。覆盖本库
15 个源，故建一张文献级卡收敛索引。

VoR 状态：出版社 PDF（iopscience.iop.org，经 doi.org 跳转）2026-12-12 实取核对；arXiv 2607.01090
为 RAA 模板预印本。

## 涉及源一览

| 源 | 表号/位置 | 源级卡（本文） | status | 增量判读 |
|---|---|---|---|---|
| GRB240821A | 表 1（SGRB+EE；GBM 37219、XRT 37249、FXT 37316、VT UL 37243、Gemini 37319） | 无 | mention-only | 分类列非 GCN 转引，其余均为 GCN 编号转引；无测光表 |
| GRB240825A | §3.1.1/Figure 3（C-GFT+VT 光变，改编自 Wu et al. 2025） | 无 | mention-only | 图改编自他文，无数表，图上读数不开卡 |
| GRB241001A | 表 1（XRF；XRT 37725、FXT 37809、VT 37695、LCO 37673）/表 2（z=0.573，VLT GCN 37677） | 无 | mention-only | 转引 GCN |
| GRB241030B | 表 1（LGRB）/表 2（z=2.82，GTC GCN 38004） | 无 | mention-only | 转引 GCN |
| GRB241105A | §3.1.1/Figure 2 右（SGRB+EE，VT 光变，Dimple et al. 2025 多波段） | 无 | mention-only | 图改编/转引，无数表 |
| GRB241209B | 表 1（LGRB；Konus 38537、XRT 38525、FXT 38632、VT 38516）/表 2（z=0.575，GTC GCN 38646） | 无 | mention-only | 转引 GCN |
| GRB250103A | 表 1（LGRB；GBM 38806、XRT 38849、VT 38802、C-GFT UL 38791）/表 2（z=4.01，GTC+NOT 38809;38814） | 无 | mention-only | 转引 GCN |
| GRB250103B | 表 1（LGRB；BAT 38796、XRT 38796、VT 38813）/表 2（z=1.416，VLT GCN 38820） | 无 | mention-only | 转引 GCN |
| GRB250129A | §3.1.1/Figure 2 左（LGRB z=2.151，VT 光变，Chen et al. 2026 in prep） | 无 | mention-only | 图改编自待刊文，无数表 |
| GRB250314A | 表 1（LGRB；XRT 39734、FXT 39739、VT UL 39728、NOT 39727）/表 2（z≃7.3，VLT GCN 39732；JWST 宿主+SN 候选 Levan et al. 2025） | 无 | mention-only | 转引 GCN/Levan+2025 |
| GRB250317B | 表 1（XRF；MXT 39752、XRT 39763、VT=Zhao et al. 2026 in prep、COLIBRI 39754）/表 2（z=3.44，GTC GCN 39769） | 无 | mention-only | 转引 GCN |
| GRB250327B | 表 1（LGRB；Konus 39978、XRT 38895、VT 38890、COLIBRI 39897）/表 2（z=3.035，NOT GCN 38893） | 无（另有他文卡 audit/leads/GRB250327B.md，非本文所建） | mention-only | 转引 GCN |
| GRB250328A | 表 1（LGRB；ECLAIRs 39910、XRT 39967、VT 39936、COLIBRI 39920）/表 2（z=1.250，VLT GCN 44399） | 无 | mention-only | 分类/红移为研究文章结论（非逐行 GCN 转引）；本 PR（#1700）已按 §3.9 采信为 sub_tag=lgrb 与 redshift 佐证并登记 articles[] |
| GRB250329A | 表 1（LGRB；XRT 39924、VT 39917、COLIBRI 39915）/表 2（z=2.91，VLT GCN 39918） | 无 | mention-only | 转引 GCN |
| GRB250506A | §4/正文提及（MXT 低能拐折例子，指向 Godet et al. 2026 Figure 13） | 无 | mention-only | 一处转引，无本源数值 |

## 增量门槛判读

- 全部 15 个源均**不开源级卡**：表 1/表 2 的仪器观测与红移列均为逐行标注 GCN 编号的转引
  （数值可直接在对应 GCN 检索到）；Figure 2/3 为改编图，原文无数表（图上读数不开卡）。
- 唯一非转引信息是表 1 的「Preliminary Classification」列（LGRB/SGRB+EE/XRF）与表 2 的
  宿主探测/超新星检测列——属研究文章级结论，接手各源的审核员可直接援引（引用本文即可，
  无需源级卡转载数值）。
- 库外源：GRB241217A、GRB250205A 在表 1/表 2 中出现但 `info/` 无条目；已按 §3.11 各开
  new-source Issue（GRB241217A→#1752、GRB250205A→#1753，2026-12-12 开，正文含两源表 1/表 2
  行内 GCN 编号清单；开 Issue 属审核端职责，是否建源由维护者裁定）。

## 待决

- 无（库外源 GRB241217A／GRB250205A 已开 new-source Issue #1752／#1753，建源由维护者裁定）。
