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
| GRB140508A | 同上 | 无（本 PR 已审核） | 已审核（2027-01-01 fsy@qoder，PR #2675） | 专篇（§3.4，iPTF14aue）；Table 2 P48×3+P60×80+UVOT×9 与 Table 3 VLA×6 已入库（UVOT 05-08 V/U/B 为 VoR AB 重校准值，取代 GCN 16243 初报）；RATIR×18 与 GCN 16236/16246 同值不重复 |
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
# 文献级索引卡：Singer+2015（iPTF/Palomar 对 Fermi GBM 暴的余晖搜寻专篇——Table 2 光学测光 + Table 3 射电覆盖 8 个库内源）
- paper: Singer+2015, "The Needle in the 100 deg² Haystack: Uncovering Afterglows of Fermi GRBs with the Palomar Transient Factory", ApJ 806, 52（DOI 10.1088/0004-637X/806/1/52；arXiv:1501.00495；VoR PDF 与机读表 apj511259t2/t3/t4_mrt.txt 实取通读）
- date: 2026-12-13
- sources: GRB131011A,GRB130702A,GRB131231A,GRB140508A,GRB140606B,GRB140620A,GRB140623A,GRB140808A
iPTF（P48 探测 + P60 等后随）在 Fermi GBM 误差圈内搜寻光学余晖的专篇，全文 6 张表全部围绕 **8** 个 GBM-iPTF 余晖事件（即 sources 键 8 源，**全部在库；库外源 0 个**）：
- **Table 2「Optical observations of GBM-iPTF afterglows」**（VoR MRT，333 数据行）：逐源光学测光主表；列 = GRB / OT（iPTF 名）/ 观测 UTC 中点 / deltat（相对 GBM 触发，d）/ 仪器 / 滤光片 / AB 星等（列注 (2)：未做银消改正）/ 误差；表注 (1) 点名部分数据出自 GCN：RATIR ← GCN 14980/14993/16236、GROND ← GCN 15328、GRB140606B Keck NIR ← GCN 16387（2026-12-13 程序化核对 6 个 GCN 号全部在仓内 `gcn/archive`）。
- **Table 3「Radio observations of GBM-iPTF afterglows」**（53 数据行）：ATCA/CARMA/VLA/AMI 射电，非探测行给 3σ 上限；表注 (1) 点名 ATCA 行 ← GCN 15395（在库）。
- **Table 4「GBM-iPTF detections」**（8 数据行 = 8 源各 1 行）：J2000 位 / GLAT / z / Epeak / E_γ / T90 / 初探 R 汇总。z 列与库内 `info/*.json` 现值 **6/8 逐一同值**（2026-12-13 程序化核对：T4 MRT z 列字节切分逐值比对）；另 2 源差异两案并列——**GRB140508A** 表值 1.03（2 位小数）＝库内 1.027 的圆整，表值精度更粗、相容；**GRB131231A** 表值 0.6419 与库内 0.6427 同为 4 位小数、差 0.0008，非圆整关系（T4 z 列 F6.4 该行满列精度，表值精度并不更粗）——两案均见待决②，孰为精化值由各源接手者回原文判定，本卡不判。T4 星等列注 (3) =「In initial P48 detection」。
- Table 1（各源 P48 候选筛查统计）、Table 5（P48 覆盖日志 35 行，箭头标 8 次余晖探测；行以 GBM 触发时刻记、不印 GRB 名）、Table 6（光谱观测日志，覆盖除 130702A 外的 7 源；出处列为作者年文献指针）——三张为流程/日志性质，不承载源测光数值。
- 本卡随 GRB131011A 审核（PR #1823）建立：一审已吸收本源 Table 2/3 全部行（iPTF 10 行新入库；GROND 7 行同 GCN 15328、ATCA 1 行同 GCN 15395，判同测量同值不重复入库）并在 articles[] 登记本文，2026-12-13 复查指出漏交文献级卡后按 §3.11 补建。原样下载物（VoR PDF、Table 2/3/4 MRT、arXiv v4 源）在审核工作目录 `downloads/`（仓库外路径），接手者经 DOI/arXiv 可自取同版。
（表内行数/仪器构成为 VoR MRT 2026-12-13 程序化解析；Table 2 Note 1 点名的 GCN 已随表号注明。）
| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
| GRB131011A | Table 2×17（P48×3、P60×7、GROND×7〔出 GCN 15328〕）+ Table 3×1（ATCA〔出 GCN 15395〕）+ Table 4 + Table 6×2（Gemini South/GMOS、VLT UT3/X-shooter） | 无 | existing（本 PR 自身源，PR #1823 在途） | 本 PR 已全量处置（10 行新入库 + 8 行判同 GCN 同值不重复 + articles[] 登记）；接手者读 PR #1823 正文即可，无需另建源级卡 |
| GRB130702A | Table 2×55（P48×2、P60×35、RATIR×18〔出 GCN 14980/14993/16236〕）+ Table 3×12（CARMA×10、VLA×2）+ Table 4 | 无 | existing（未审核，audit=null；open PR 标题+正文检索 0 命中，2026-12-13 gh 实查） | 门槛 1 候选面最大（P48/P60 共 37 行 Note 1 未点名 GCN，是否与仓内 GCN 同测量须逐行比对）+ 门槛 3（articles[] 无本文；其 Singer 命中为同组 2013 发现篇 Singer+2013, ApJL 776, L34，非本文） |
| GRB131231A | Table 2×50（P48×7、P60×42、UVOT×1）+ Table 3×2（CARMA）+ Table 4 + Table 6×1（Gemini South/GMOS） | 无 | existing（已 reviewed，Rusty-Harpoon@Zcode(A) 2026-12-06；open PR 0 命中） | 门槛 1 候选（Note 1 未点名 GCN 的 49 行）+ 门槛 3（articles[] 无本文）；T4 z 与库内差 0.0008（待决②），接手时须回 GCN/VoR 判版本 |
| GRB140508A | Table 2×110（P48×3、P60×80、UVOT×9、RATIR×18〔出 GCN 14980/14993/16236〕；上限 10）+ Table 3×6（VLA）+ Table 4（Table 6：MRT NoSuchKey 不存在于 VoR revision1，ms.tex 光谱日志无测光行） | 无（本 PR 已审核） | 已审核（2027-01-01 fsy@qoder，PR #2675） | Table 2 P48×3+P60×80（含 MRT l_mag='>' 上限 5 行）+UVOT×9（含上限 5 行）+ Table 3 VLA×6 已入库（新增 98 行；VoR MRT 逐值）；RATIR×18 与 GCN 16236/16246 同值不重复（注 1 点名出处）；UVOT 05-08 三行 VoR AB 重校准值（V 19.27±0.10/U 19.62±0.07/B 19.27±0.08）取代 GCN 16243 初报（discard 留证）；P48×3 取代 GCN 16226 首值；VLA×6 取代 GCN 16266；T4 z=1.03 为 GCN 16229 下限值 2 位圆整，与库内 1.027（GCN 16231 WHT）相容 |
| GRB140606B | Table 2×48（P48×3、P60×25、DCT×19、Keck I×1〔Keck NIR 出 GCN 16387〕；上限 7）+ Table 3×4（CARMA×1、VLA×3）+ Table 4 + Table 6×1（Keck II/DEIMOS） | 无 | existing（未审核，audit=null；open PR 0 命中） | 门槛 1 候选（P60/DCT 共 44 行 Note 1 未点名 GCN）+ 门槛 3 |
| GRB140620A | Table 2×13（P48×3、UVOT×4、P60×6；上限 3）+ Table 3×4（VLA）+ Table 4 + Table 6×1（Gemini North/GMOS，双波段段） | 无 | existing（未审核，audit=null；open PR 0 命中） | 门槛 1 候选（UVOT/P60 共 10 行）+ 门槛 3 |
| GRB140623A | Table 2×32（P48×3、P60×29；上限 7）+ Table 3×4（VLA×3、CARMA×1）+ Table 4 + Table 6×1（Gemini North/GMOS） | 无 | existing（未审核，audit=null；open PR 0 命中） | 门槛 1 候选（P60×29）+ 门槛 3 |
| GRB140808A | Table 2×8（P48×3、P60×5）+ Table 3×20（AMI×14、VLA×6）+ Table 4 + Table 6×1（GTC/OSIRIS） | 无 | existing（未审核，audit=null；open PR 0 命中） | 门槛 1 候选面大（Table 3 AMI×14 射电 Note 1 未点名 GCN；P60×5）+ 门槛 3 |
- **门槛 3（新正式文献引用）8/8 源全命中**：bibcode `2015ApJ...806...52S` 可入各源 `articles[]`。2026-12-13 程序化核查：除 GRB131011A（PR #1823 已登记）外，其余 7 源 `articles[]` 均无本文；GRB140508A 已随 PR #2675 登记（余 6 源待各自审核）。
- **门槛 1（库内 GCN/目录检索拿不到的数值）**：Table 2 Note 1 只点名 RATIR（GCN 14980/14993/16236）、GROND（GCN 15328）、GRB140606B Keck NIR（GCN 16387），Table 3 Note 1 只点名 ATCA（GCN 15395）；其余 P48/P60/UVOT/DCT/AMI 等行原文未给出处指针——其中一部分可能与仓内 GCN 同一次测量（如 GRB131011A 的 P48/P60 行即 GCN 15324 初报的同帧精化值），是否构成增量须各源接手者逐行比对仓内 GCN 后判定。
- **门槛 2（同测量不同口径）**：全表星等 AB（MRT 列注）、未做银消改正（Table 2 Note 2）、观测时刻为 UTC 中点且 deltat 相对 GBM 触发（1 min 粒度）——接手者与库内 GCN 口径并读时须注意口径差。
- **明确不开卡情形**：Table 1（候选筛查统计）、Table 5（P48 覆盖日志）、Table 6（光谱日志，出处为文献指针）不承载可采纳源测光，不必为它们建源级卡。
- 库外源 0 个：全文 6 表涉及的 GRB 均在 sources 键内（与 PR #1823「库外新源 Issue：无」一致）。
- ① **本卡只做索引、不含可采纳数值**（复查判定口径）：各源接手者须回 VoR 机读表（DOI 10.1088/0004-637X/806/1/52 / arXiv:1501.00495 自取；审核工作目录 `downloads/` 留有同版 PDF + MRT×5）逐值核对后再决定源级卡与入库行。
- ② **z 口径两案**（T4 vs 库内；2026-12-13 差值复查 R2 更正原「7/8 同值」之漏计，实算 6/8）：
  - **GRB140508A**（已随 PR #2675 审核处置）：T4 z=1.03（2 位小数；ms.tex 行 312 承 GCN 16229「z = 1.03」）＝库内 redshift=1.027（GCN 16231 WHT/ACAM Mg II 2796/2803、Fe II 2600 吸收；GCN 16229 为 NOT z<2.1 保守下限下的测得值、仅并列备查）的 2 位圆整，相容。
  - **GRB131231A**：T4 z=0.6419 与库内 redshift=0.6427 同为 4 位小数、差 0.0008——非圆整关系（表值精度不更粗）；库内值 `redshift_ref`=Krühler+2015 宿主发射线光谱口径（并列 GCN 15645 z=0.642、GCN 15652 z=0.6439），表值疑承吸收线 GCN 口径，相容性与版本须该源接手者回原始 GCN/VoR 判定。
  - 两案本卡均不判（GRB140508A 已随 PR #2675 结案，见上；GRB131231A 仍待其接手者回原文判定）。
- ③ GRB131011A 的入库处置随 PR #1823 审核（其待决①②③如改判，以 PR 终态为准）；本卡与 PR 正文互为索引。
