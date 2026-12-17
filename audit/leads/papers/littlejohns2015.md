# 文献索引：Littlejohns+2015（Swift 时代 GRB 光学消光 / RATIR 首夜测光样本）

- paper_key: littlejohns2015
- paper: Littlejohns+2015, MNRAS 449, 2919（DOI 10.1093/mnras/stv479；arXiv:1412.6530。VoR 未通读：OUP 全站反爬 403，按 §3.3 第 3 级以 arXiv TeX 全文 + ADS 元数据三方交叉，已逐值读取 arXiv 源 ms.tex）
- date: 2026-11-01
- helper: Rusty-Harpoon@zcode
- sources: GRB130122A, GRB130215A, GRB130327A, GRB130418A, GRB130420A, GRB130427A, GRB130502A, GRB130504A, GRB130514A, GRB130606A, GRB130609A, GRB130610A, GRB130612A, GRB130626A, GRB130701A, GRB130907A, GRB130925A, GRB131004A, GRB131030A, GRB140114A, GRB140118A, GRB140129A, GRB140215A, GRB140311A, GRB140318A, GRB140331A, GRB140518A, GRB140614B, GRB140622A, GRB140703A, GRB140709A, GRB140710A

## 为什么是文献级卡

RATIR（1.5m Harold L. Johnson Telescope, OAN-SPM）对 Swift GRB 的光学消光研究（Table 1 快样本 33 暴、Table 4 首夜堆叠测光 30 暴）。
对本库有增量的表：
- **Table 4（tab:first_night_phot）**：30 暴 RATIR **首夜堆叠测光**（r/i/Z/Y/J/H 列，AB 系统、未做银消改正，原文声明）。
  其中 30 个源全部在库内（含上限行如 131004A）。
- **Table 1（tab:fast_sample）**：delay（RATIR 首历元起始，分钟）、首历元 duration（分钟）、RATIR 探测性（M/D/UL）、
  β_X、β_OX（5.5/11 h）、N_H,rest 等样本参数——目录级参数，可作审核时的补充口径，不直接入库。
- SED 图（sed_new_*.eps）与 Table 6 消光拟合结果：图上读数不入库（§3.3）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB130701A | Table 4 r/i/Z/Y | 无（本 PR 已审核） | extracted | 4 行已入库（PR #715）；历元按 Table 1 delay=300.3 min + duration=21 min 中点±半宽 |
| GRB140419A | Table 4 r/i/Z/Y/J/H | 无（本卡即索引） | extracted（2026-11-10 Rusty-Harpoon@zcode，PR #1031） | 6 行已入库：r 17.65±0.17、i 17.30±0.12、Z 16.91±0.09、Y 16.76±0.08、J 17.19±0.11、H 16.57±0.07（arXiv ms.tex 实读，VoR 反爬已登记 unverified.tsv）；历元同 130701A 口径（Table 1 delay=8.8 min + duration=97 min → mid=3438±2910 s，窗口与 GCN 16121 的 9–40 min coadd 不同窗、非重复）；本源 RATIR 逐次值另见 Dainotti2024;Nissim 私享数据 177 行（同一数据的不同分箱，两者并存） |
| GRB130609A | Table 4 r/i/Z/Y/J/H | 无（本 PR 已采纳） | extracted（2026-12-11 Rusty-Harpoon@Zcode(A)，PR #1692） | 6 行首夜叠加上限已入库（PR #1692）：与 GCN 14831 行为同批第一夜观测的不同归约、数值差最高 0.31 mag 超出舍入 → §3.4 双保留互注；时间锚按 GCN 14831 窗口（0.56–2.52 h 中点±半宽）而非 Table 1 delay+duration——本暴行 Delay=702 min/Duration=85 min 与 GCN 14831 起始 0.56 h 及其自身「within 10 hours」样本选择矛盾无法调和，已在行 comment 留档 |
| 其余 31 源（28 源在 Table 4；GRB130122A/GRB130626A/GRB140118A 仅 Table 1） | Table 4 / Table 1 | 无 | mention-only（未提取） | 首夜堆叠 r/i/Z/Y/J/H 测光或上限；历元锚点只有 delay+首历元 duration，接手者按 §3.8 coadd 约定处理 |

## 增量门槛判读

- Table 4 的 RATIR 堆叠测光**过增量门槛**（第 1 条：多数暴无 RATIR GCN 通告，库内拿不到该数值）；
- Table 1 的 β/N_H 等为目录级参数（§3.3「目录级快照不含光变表」同类），只在审核时作 comment 备考，不开卡；
- 30 源规模同 anderson2018 卡的处理：源级卡留给各源审核时按需建立。

## 待决

- Table 4 堆叠历元的锚定方式（本 PR 对 GRB130701A 采用 delay+duration 中点±半宽并在 comment 声明堆叠真实历元不可恢复）
  是否作为该表入库的统一口径，请维护者裁定；
- 部分源的 RATIR 通道记号（Z/Y）与库内 filters.json 键（Z=UKIRT/UKIDSS、Y=UKIRT/UKIDSS）为近似对应，接手者需在 comment 声明。

## 2026-12-13 更新（Rusty-Harpoon@Zcode(A)，PR #1814，GRB140614B 审核）

### 版本状态补充

- 2026-12-13 下载 **arXiv v1 与 v2** 两版 TeX 源码 + v2 PDF 交叉核对：本源（GRB140614B）堆叠行
  两版逐值一致（v1 ms.tex:866 ＝ v2 ms.tex:918 ＝ v2 PDF 表 3：>22.71/>22.56/>21.66/>21.09/>21.05/>20.52）；
  v2 PDF 由 pdftotext -layout 解析、列序经 GRB140614B/GRB130215A/GRB130606A 与库内行交叉验证。
- **表号勘误**：arXiv v1 与 v2 渲染编号一致——Table 1=响应率（tab:response_times）、
  **Table 2=快样本（tab:fast_sample）**、**Table 3=首夜堆叠（tab:first_night_phot）**、
  Table 4=AV 拟合（tab:av_model）、Table 5=K-S、Table 6=N_HI（tab:optical_nh；
  v1/v2 两版同在）。本卡原文的
  「Table 1 快样本 / Table 4 首夜堆叠 / Table 6 消光拟合」记号系旧版误记，两版 TeX 渲染均不支持；
  后续引用以 tab: 标签＋caption（"Stacked photometry obtained during the first night…"）为准。
  已入库行中的旧表号（PR #715/#1031 comment）由维护者酌情回修，不在本数据 PR 范围内。
- VoR 仍 403（OUP DataDome）；CDS 网络不可达；本卡数值继续绑定 arXiv（v1/v2 同值，
  已在 PR #1814 audit/unverified.tsv 登记）。

### 源级卡（本次新增 15 张、并入 2 张，均 status=extracted，见 audit/leads/GRB<id>.md）

- GRB130215A（新建）
- GRB130418A（新建）
- GRB130420A（新建）
- GRB130502A（新建）
- GRB130504A（新建）
- GRB130514A（新建）
- GRB130609A（新建）
- GRB130610A（新建）
- GRB130612A（新建）
- GRB131004A（并入既有卡（Fong+2015, ApJ 815, 102（DOI 10.1088/0004-637X/815/2/102；arXiv:1509.02922）表 7（光学/NIR 目录）、表 8（射电目录）））
- GRB131030A（并入既有卡（Ershova+2020, Astronomy Reports 64, 126（DOI 10.1134/S1063772920020018）Table 20））
- GRB140129A（新建）
- GRB140215A（新建）
- GRB140318A（新建）
- GRB140331A（新建）
- GRB140518A（新建）
- GRB140709A（新建）

- **GRB140614B（本 PR 直接处理，不开源级卡）**：表 3 堆叠限值为同一首夜观测的正式发表版，
  与 GCN 16399 快报值差 +0.01~0.03 mag（定标更新、非转引），6 行 RATIR 行已按发表版
  升级数值与 reference（GCN 快报值留 comment 备查）；堆叠窗口取 GCN 16399 首夜观测窗
  0.11–4.62 h（中点 8509±8208 s），快样本表的 delay=6.5 min、duration=43 min 系**首历元**
  （caption 原文 "duration of the first RATIR epoch"），非堆叠全窗，分歧已记录。
- 其余 12 源已 reviewed（GRB130327A/130427A/130606A/130701A/130907A/130925A/140114A/
  140311A/140419A/140622A/140703A/140710A），**不开滞留卡**；回审时读本卡与本更新节即可
  （判据不变：表 3 为可升级的正式引用）。

### 增量门槛判读（补充）

- 对有 RATIR GCN 快报的源（如 GRB140614B），表 3 的增量判据是 ③（正式文献引用）＋①
  （发表版与快报差 ~0.01–0.03 mag，重新定标、非纯转引）——不属「汇总表转引 GCN」豁免类；
- 原卡「Table 4 过门槛」判读对 v1/v2 编号下的 **Table 3** 继续成立。

## 2026-12-18 更新（Rusty-Harpoon@Zcode(A)，PR #1972，GRB140518A 审核）

- 源级卡 `audit/leads/GRB140518A.md` 已采纳并删除：表 3（tab:first_night_phot）本暴行
  r 20.52±0.32 / i 19.00±0.08 / Z 18.60±0.06 / Y 18.20±0.05 / J 18.12±0.04 / H 17.80±0.03
  六行已入库（arXiv v2 ms.tex 实读 + v2 PDF 逐值核对，VoR 403 已登记 unverified.tsv #1972）。
- 堆叠历元：按 GRB140614B（PR #1814）同口径——窗口取 GCN 16302 首夜观测窗
  2014/05 18.41–18.46 UTC（0.60–1.75 h 触发后，两种表述分钟级互差）→ mid=4118±2160 s；
  表 2（tab:fast_sample）delay=36.3 min / duration=43 min 系首历元口径（caption: duration of
  the first RATIR epoch），非堆叠全窗，行 comment 留档。
- 同暴 GCN 16302 快报堆叠行（r 20.50±0.04 等 6 行）按 §3.4 判定被发表版再定标取代 → discard=y；
  同日 Dainotti2024;Nissim 逐次 139 行（grbLC/140518A_mag.txt）逐值核对无误，与堆叠行并存不合并。
