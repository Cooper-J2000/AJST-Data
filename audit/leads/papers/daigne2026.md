# 文献级索引卡：Daigne+2026（SVOM 首批 GRB 专篇——Table 2「首批完整表征的 13 个 ECLAIRs GRB」）

- paper_key: daigne2026
- paper: Daigne+2026, "First Gamma-Ray Burst Observations with SVOM", RAA 26, 104035（DOI 10.1088/1674-4527/ae91ca；arXiv:2607.01090；PDF 实取通读，pdftotext -layout 提取）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB240821A, GRB241001A, GRB241209B, GRB250103B, GRB241030B, GRB250329A, GRB250327B, GRB250317B, GRB250103A, GRB250314A, GRB250328A

## 为什么是文献级卡

SVOM 首批 GRB 观测综述专篇。Table 2「The First Fully Characterised GRBs Detected by SVOM/ECLAIRs」实列 **13** 个 GRB（主表：分类 + prompt/MXT/XRT/FXT/VT/GFTs/其他各列 GCN 号；红移子表：z + 定标望远镜 + GCN + 宿主 + 超新星），两个子表同为 13 行。注意：正文 §3 散文的「16 GRBs during the first 9.3 months」是 ECLAIRs 自动 slew GRB 总数（8/16 MXT、16/16 Swift/XRT 等句的主语），**不是** Table 2 行数。13 源中 **11 个在库**（上 sources 键），库外 2 个（见下）。本卡随 GRB250329A 审核（PR #1799）建立：一审只用了本源行（「Preliminary classification: LGRB」与 z=2.91 佐证）并在待决事项自认「覆盖 ≥3 个库内源」，2026-12-13 复查指出漏交文献级卡后按 §3.11 补建。

## 涉及源一览

Table 2 主表各列均为「X（探测）/UL（上限）标记 + GCN 号」；下列 GCN 号 **78 个全部在仓内 `gcn/archive`**（2026-12-13 程序化逐一核对，含 250328A 的 44399）。红移子表 z 值与库内 `info/*.json` 现值 11/11 逐一相符（同日程序化核对）。

| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB240821A | Table 2 主表行 1 + 红移子表行 1 | 无 | existing（未审核） | GCN 转引：SGRB+EE；ECLAIRs 37220、GRM 37226、GBM 37219、MXT 37249、XRT 37316、VT UL 37243、Gemini N 37319；z=0.238 VLT 37731，宿主 GTC 检测（Daigne et al. in prep.，文献指针无数值）。audit=null、全仓 open PR 标题检索 0 命中（2026-12-13 实查）；bot info z=0.238 与表同值 |
| GRB241001A | Table 2 主表行 2 + 红移子表行 2 | 无 | existing（已 reviewed） | GCN 转引：XRF；ECLAIRs 37655、MXT 37725、XRT 37809、VT 37695、LCO 37673；z=0.573 VLT 37677，宿主 UL（Legacy Survey）；SN 检测 JWST（GCN 37867）。audit=reviewed（wa1kmoon@zcode 2026-11-06）；库内 z=0.573 同值 |
| GRB241209B | Table 2 主表行 3 + 红移子表行 3 | 无 | existing（已 reviewed） | GCN 转引：LGRB；ECLAIRs 38478、GRM 38478、Konus 38537、MXT 38525、XRT 38632、VT 38516；z=0.575 GTC 38646，宿主 UL（Legacy Survey）。audit=reviewed（Rusty-Harpoon@Zcode(R) 2026-12-08）；库内 z=0.575 同值 |
| GRB250103B | Table 2 主表行 4 + 红移子表行 4 | 无 | existing（已 reviewed） | GCN 转引：LGRB；ECLAIRs 38797、GRM 38797、BAT 38796、MXT 38796、VT 38813；z=1.416 VLT 38820，宿主 Legacy Survey 检测。audit=reviewed（wa1kmoon@zcode 2026-11-07）；库内 z=1.416 同值 |
| GRB241030B | Table 2 主表行 6 + 红移子表行 6 | 无 | existing（已 reviewed） | GCN 转引：LGRB；ECLAIRs 37984、GRM 38002、GBM/BAT 37980;37981、MXT 37981、VT 37999、Nanshan 37985；z=2.82 GTC 38004，宿主 UL（Pan-STARRS1）。audit=reviewed（Rusty-Harpoon@Zcode(A) 2026-12-05）；库内 z=2.82 同值 |
| GRB250329A | Table 2 主表行 7 + 红移子表行 7 | 无 | existing（本 PR 自身源） | GCN 转引：LGRB；ECLAIRs 39916、GRM 39916、MXT 39916、XRT 39924、VT 39917、COLIBRI 39915；z=2.91 VLT 39918，宿主 UL（Legacy Survey）。本卡即随其审核 PR #1799 建立；库内 z=2.921（GCN 39918，spec），表中 2.91 为该文自记值（精度更粗，相容） |
| GRB250327B | Table 2 主表行 8 + 红移子表行 8 | 无 | existing（未审核） | GCN 转引：LGRB；ECLAIRs 38888、GRM 列「Yang et al. (in prep.)」（文献指针无数值）、Konus 39978、MXT 38888、XRT 38895、VT 38890、COLIBRI 39897；z=3.035 NOT 38893，宿主 UL（Legacy Survey）。audit=null、open PR 0 命中（2026-12-13 实查）；bot info z=3.035 与表同值 |
| GRB250317B | Table 2 主表行 9 + 红移子表行 9 | 无 | existing（已 reviewed） | GCN 转引：XRF；ECLAIRs 39752、MXT 39752、XRT 39763、VT 列「Zhao et al. (in prep.)」（文献指针无数值）、COLIBRI 39754；z=3.44 GTC 39769，宿主 UL（Legacy Survey）。audit=reviewed（wa1kmoon@zcode 2026-11-07）；库内 z=3.44 同值 |
| GRB250103A | Table 2 主表行 11 + 红移子表行 11 | 无 | existing（已 reviewed） | GCN 转引：LGRB；ECLAIRs 38786、GRM 38786、GBM 38806、MXT UL 38786、XRT 38849、VT 38802、C-GFT UL 38791；z=4.01 GTC,NOT 38809;38814，宿主 Legacy Survey 检测。audit=reviewed（Rusty-Harpoon@Zcode(A) 2026-12-04）；库内 z=4.01 同值；该源 articles[] 已登记 Daigne+2026 但未建过本卡（债务溯源见「待决」①） |
| GRB250314A | Table 2 主表行 12 + 红移子表行 12 | 无 | existing（已 reviewed） | GCN 转引：LGRB；ECLAIRs 39719、GRM 39719、MXT UL 39729、XRT 39734、FXT 39739、VT UL 39728、NOT 39727；z≃7.3 VLT 39732，宿主与 SN 检测均 JWST（Levan et al. 2025a，文献指针非本表数值）。audit=reviewed（Rusty-Harpoon@zcode 2026-11-04）；库内 z=7.3 与「≃ 7.3」相容 |
| GRB250328A | Table 2 主表行 13 + 红移子表行 13 | 无 | existing（未审核，在途 PR #1700） | GCN 转引：LGRB；ECLAIRs 39910、MXT 39967、VT 39936、COLIBRI 39920；z=1.250 VLT 44399（在库），宿主 VLT 检测（GCN 44399）。audit=null；本作者 open data PR #1700 在途（2026-12-13 实查），接手者可在该 PR 核对 z=1.25 与宿主信息（bot info z=1.25 与表同值） |

## 增量门槛判读

- **无源过门槛、不建任何源级卡**：Table 2 主表是 GCN 索引型汇总表（每格 = X/UL 标记 + GCN 号，77 号全在仓内 archive），属 papers/README「明确不开卡」第 1 类（汇总表转引 GCN——数值与 GCN 同源、可直接检索到）；红移子表 z 值全部带 GCN 号且与库内现值 11/11 相符（2026-12-13 程序化核对，方法：逐一读 `info/<源ID>.json` 的 `redshift` 与表中值比对）。
- 「宿主/超新星检测」列多为 Legacy Survey/Pan-STARRS/JWST（Levan et al. 2025a）或「Daigne et al. / Yang et al. / Zhao et al. / Saccardi et al. (in prep.)」——目录巡天引用或未发表工作指针，**本表未给任何可提取数值**（与 Li+2026 Table 1 那类未发 GCN 的测光行性质不同，后者见 `papers/li2026.md`）。
- 库外源 2 个（不在本库，故不入 sources 键；是否开 new-source Issue 由维护者裁定；其引用 GCN 号亦全在仓内 archive）：
  - **GRB241217A**（主表行 5 + 红移子表行 5）：LGRB；ECLAIRs 38594、GRM 38594、EP/WXT 38606、MXT 38594、XRT 38599、FXT 38606、VT 38600；z=1.879 VLT 38637，宿主 Legacy Survey 检测。
  - **GRB250205A**（主表行 10 + 红移子表行 10）：LGRB；ECLAIRs 39154、GRM 列「Saccardi et al. (in prep.)」、GBM/WXT 39171;39165、MXT 39154、XRT 39161、FXT 39165、VT 列「Saccardi et al. (in prep.)」、COLIBRI 39162、LT 39156；z=3.55 GTC 39160，宿主 UL（Legacy Survey）。

## 待决

- ① **GRB250103A 债务溯源**：该源已合并的审核 PR（2026-12-04）同样在 articles[] 登记了 Daigne+2026，但未建本卡——历史欠账不回滚（papers/README 口径）；本卡即该文献唯一索引，接手 GRB250103A 复核时读本卡即可，无需重复建卡。
- ② 库外 2 源（GRB241217A、GRB250205A）是否开 new-source Issue：由维护者裁定（本卡不带 `out_of_repo` 键——契约要求该键内每源须已开 Issue，2026-12-13 实查两源均无 Issue）。
- ③ GRB250328A 在途 PR #1700 合并时无需改动本卡；若该审核吸收了 Table 2 的 z/宿主信息（GCN 44399），在其 PR 说明引用本卡即可。
