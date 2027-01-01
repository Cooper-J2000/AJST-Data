# 文献索引：Anderson+2018（AMI 15.7 GHz GRB 余辉目录，137 暴逐历元射电测光/上限）

- paper_key: anderson2018
- paper: Anderson+2018, MNRAS 473, 1512（DOI 10.1093/mnras/stx2407；arXiv:1709.06232。VoR 未通读：OUP 全站反爬 403，按 §3.3 第 3 级以 arXiv TeX 全文 + ADS 元数据三方交叉，已逐值读取 arXiv 源 tables_ami_cat_mnras.tex）
- date: 2026-11-01
- helper: Rusty-Harpoon@zcode
- sources: GRB120305A, GRB120308A, GRB120311A, GRB120320A, GRB120324A, GRB120326A, GRB120404A, GRB120422A, GRB120514A, GRB120521C, GRB120711B, GRB120722A, GRB120724A, GRB120729A, GRB120802A, GRB120803B, GRB120805A, GRB120811C, GRB120816A, GRB120819A, GRB120907A, GRB120911A, GRB120923A, GRB120927A, GRB121001A, GRB121011A, GRB121017A, GRB121028A, GRB121031A, GRB121108A, GRB121125A, GRB121128A, GRB121202A, GRB121211A, GRB121212A, GRB130102A, GRB130122A, GRB130131A, GRB130131B, GRB130216A, GRB130327A, GRB130418A, GRB130420A, GRB130420B, GRB130427A, GRB130502A, GRB130505A, GRB130508A, GRB130511A, GRB130514A, GRB130521A, GRB130603A, GRB130603B, GRB130604A, GRB130606A, GRB130608A, GRB130609A, GRB130610A, GRB130612A, GRB130625A, GRB130701A, GRB130806A, GRB130829A, GRB130831A, GRB130907A, GRB130912A, GRB131002A, GRB131024B, GRB131127A, GRB131128A, GRB140103A, GRB140108A, GRB140114A, GRB140129B, GRB140206A, GRB140209A, GRB140211A, GRB140215A, GRB140304A, GRB140311B, GRB140318A, GRB140320B, GRB140419A, GRB140423A, GRB140428A, GRB140430A, GRB140502A, GRB140508A, GRB140515A, GRB140516A, GRB140518A, GRB140521A, GRB140606B, GRB140623A, GRB140629A, GRB140703A, GRB140709A, GRB140709B, GRB140710A, GRB140713A, GRB140801A, GRB140817A, GRB140824A, GRB140903A, GRB140907A, GRB140930B, GRB141005A, GRB141015A, GRB141020A, GRB141026A, GRB141031B, GRB141109B, GRB141121A, GRB141130A, GRB141212A, GRB141212B, GRB141220A, GRB141225A, GRB150110B, GRB150120A, GRB150211A, GRB150212A, GRB150213B, GRB150302A, GRB150309A, GRB150314A, GRB150317A, GRB150323A, GRB150323C, GRB150413A

## 为什么是文献级卡

AMI Large Array 15.7 GHz 对 137 个 Swift GRB 的逐历元射电观测目录（Table 1：探测/可能探测；Table 2：非探测/稳源/Concat，
两表列义相同：Date / Start MJD（2 位小数）/ Integration (h) / Days post-burst / Peak Flux (mJy/beam，forced Gaussian fit) /
Sig (σ_s) / RMS (mJy/beam)）。footnote g：Days 列括号值为响应时间（分钟，仅 ≤0.01 d 历元给）；footnote h：`*` = >4σ_s 且
与 Swift 位置符合的探测，其余为 Swift 位置强制拟合值（1σ 误差含 5% 定标误差）。库内射电快照 rssgrbag（Chandra & Frail 2012）
只覆盖到 2012 年，本目录对 2012–2016 的 Swift GRB 是**新的射电测光/上限来源**，共 130 个库内源有数据。

## 涉及源一览

GRB130701A 已由 PR #715 审核入库（7 行 15.7GHz 上限，band=15.7GHz）；GRB130604A 已由 PR #1317 审核入库
（6 历元 15.7GHz 非探测，concat 行未入库）；GRB140713A 已由 PR #1324 审核入库（在 Table 1，34 历元，另见下表）；
GRB131128A 已由 PR #2169 审核入库（5 历元 15.7GHz 非探测，3σ=3×RMS 上限口径，concat 行未入库，另见下表）。
其余 125 个源全部在 Table 2（非探测），表号统一 `tables_ami_cat_mnras.tex` Table 2（逐暴多行），
判读同下——不逐源列表，接手者按源名在表中检索。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB130701A | Table 2 | 无（本 PR 已审核） | extracted | AMI 7 历元非探测，forced-fit 值入库（PR #715） |
| GRB130604A | Table 2 | 无（PR #1317 已审核） | extracted（2026-12-03 Rusty-Harpoon@Zcode(A)：本暴 6 历元行逐值核对入库，time=起始 MJD+半积分、time_err=半积分 1800 s，concat 行未入库；OUP VoR 403 反爬，arXiv 源+SciX 题录三方交叉未通读 VoR） | AMI 6 历元非探测（Sig=2.2–3.4σ），forced-fit 值原样入库（PR #1317） |
| GRB140713A | Table 1（探测表，34 历元 + Concat 行） | 无（PR #1324 已审核） | extracted | AMI 34 历元已按 Higgins+2019 Table 1（µJy/3σ 上限形式，数据与本目录相同）入库（PR #1324）；另该文 §2.4 涉 140713A 文字判读见该 PR |
| GRB131128A | Table 2 | 无（PR #2169 已审核） | extracted（2026-12-20 Rusty-Harpoon@Zcode(A)：本暴 5 历元行逐值核对入库，time=起始 MJD+半积分、time_err=半积分（E1 2.0 h→3600 s、E2-E5 4.0 h→7200 s），concat 行未入库；3σ=3×RMS 正限值口径〔2026-12-17 check_photometry_semantics 非正上限守卫后，与 #1317 时代 raw 值入库法不同，原始 forced-fit 值在行 comment〕；OUP VoR 403 反爬，arXiv v2 Table 2+Crossref 题录交叉未通读 VoR） | AMI 5 历元非探测（Sig=1.9–2.2σ），历元锚点 Start MJD（2 位小数）+ 积分时长（PR #2169） |
| GRB130829A | Table 2 | 无（PR #2572 已审核） | extracted（2026-12-31 fsy@qoder：本暴 Table 2 1 历元行（2013-08-29 Start MJD 56533.35、1.0 h、Tel=BAT、forced-fit 0.02±0.02 mJy/beam、Sig=1.5σ_s、RMS=0.11）按官方 4σ_s=4×RMS=0.44 mJy/beam（Issue #2227/PR #2223 口径）入库，Concat 行未入库；GCN 15134/15136 两条 BAT 误差圆覆盖/典型深度上限按 2026-12-20 裁定撤回；OUP 403 反爬，ORA VoR PDF 通读＋VizieR J/MNRAS/473/1512/table2（IDIA 镜像 2026-12-31）＋arXiv v1 TeX 三方核对） | AMI 15.7 GHz 非探测（BAT 位 forced fit，Sig=1.5σ_s） |
| 其余 125 源 | Table 2 | 无 | mention-only（未提取） | 逐历元 15.7GHz forced-fit 值/上限，历元锚点 Start MJD（2 位小数）+ 积分时长；接手时按 §3.8 窗口约定换算 |

## 增量门槛判读

- 全部 130 源**过增量门槛**（第 1 条：库内 GCN/目录检索不到的 15.7 GHz 逐历元数值）；
- 但均为单历元 forced-fit 值/上限（无谱指数可用性存疑、Sig<4σ），源级卡留给各源审核时按需建立，
  本卡承载完整索引（130 源清单见 sources 键）。

## 待决

- 是否要求为 129 个未审源逐个建源级卡：建议不（会复制整张目录表，且接手者按源名检索成本低于维护 129 张卡）；
- Concat 行（无单一历元锚点）建议不入库，仅逐历元行入库；
- 目录含 7 个库外源（GRB120403A, GRB120913A, GRB130419A, GRB140305A, GRB140606A, GRB140607A, GRB150101A，多为本目录的拼写变体或库内以别名收录）：是否开 new-source Issue 由维护者裁定，本卡暂不写入 out_of_repo 键（该键要求逐源已开 Issue）。
GRB131128A 已由 PR #2169 审核入库（5 历元 15.7GHz 非探测，3σ=3×RMS 上限口径，concat 行未入库，另见下表）；
GRB140508A 已由 PR #2675 审核入库（4 历元 15.7GHz 非探测，4σ_s=4×RMS 上限口径（Issue #2227/PR #2223），concat 行未入库，另见下表）。
| GRB140508A | Table 2 | 无（PR #2675 已审核） | extracted（2027-01-01 fsy@qoder：本暴 4 历元行逐值核对入库，time=起始 MJD+半积分 2.0 h、time_err=半积分 7200 s，concat 行未入库；4σ_s=4×RMS 正限值口径（Issue #2227/PR #2223；RMS 0.05/0.04/0.04/0.08 → 0.20/0.16/0.16/0.32 mJy），原始 forced-fit 峰值 0.08±0.04 / 0.05±0.03 / 0.07±0.03 / 0.11±0.06 mJy/beam 在行 comment；OUP VoR 403 反爬，arXiv v1 tables_ami_cat_mnras.tex + Crossref 题录交叉未通读 VoR） | AMI 4 历元非探测（Sig=2.0–3.1σ），Type=L、Radio flag=C（拼接图检出、单历元均未探测）（PR #2675） |
GRB130603A 已由 PR #2680 审核入库（8 历元 15.7GHz 非探测，4σ_s=4×RMS 上限口径（Issue #2227/PR #2223），concat 行未入库，另见下表）。
| GRB130603A | Table 2 | 无（PR #2680 已审核） | extracted（2027-01-01 fsy@qoder：本暴 8 历元行逐值核对入库，time=起始 MJD+半积分、time_err=半积分（1.0 h→1800 s、3.0 h→5400 s），Type=L、Radio flag=N、Telescope=UVOT（注 d），4σ_s=4×RMS 正限值 0.52/0.68/0.40/0.40/0.36/0.20/0.40/0.32 mJy（Issue #2227/PR #2223 口径；forced-fit 原值与 Sig/RMS 在行 comment），Concat 行未入库；OUP VoR 403 反爬未通读、ORA VoR 排版 PDF 表注＋arXiv v1 TeX Table 2 交叉（audit/unverified.tsv 已登记） | AMI 8 历元非探测（Sig=1.7–3.0σ_s），历元锚点 Start MJD（2 位小数）+ 积分时长（PR #2680） |
其余 126 个源全部在 Table 2（非探测），表号统一 `tables_ami_cat_mnras.tex` Table 2（逐暴多行），
| 其余 126 源 | Table 2 | 无 | mention-only（未提取） | 逐历元 15.7GHz forced-fit 值/上限，历元锚点 Start MJD（2 位小数）+ 积分时长；接手时按 §3.8 窗口约定换算 |
## 附记（2027-01-01，GRB121017A 审核，fsy@qoder，PR #2686）
- **GRB121017A**：Table 2（arXiv:1709.06232 e-print `tables_ami_cat_mnras.tex` L500–505，2027-01-01 实取；OUP VoR 403 Cloudflare 未通读，登记 audit/unverified.tsv）本暴 5 历元非探测（Radio flag N、定点 XRT 位；Peak flux（PySE forced Gaussian fit）−0.29±0.18 / −0.40±0.87 / 0.31±0.87 / 0.07±0.07 / −0.49±2.22 mJy/beam；Sig 1.7 / 1.8 / 2.0 / 1.7 / 2.2σ；RMS 0.28 / 0.19 / 0.15 / 0.28 / 0.11 mJy/beam）+ 1 条 Concat 行（0.14±0.30 mJy/beam、Sig 2.0σ、RMS 0.08，无时间锚未入库）。5 历元已按官方 `4σ_s = 4×RMS` 正上限口径入库（1.12 / 0.76 / 0.60 / 1.12 / 0.44 mJy/beam，band=15.7GHz，time=起始 MJD+半积分、time_err=半积分 1800 s，forced-fit 原值与 Sig 留行 comment；PR #2223/Issue #2227 新形态）；该暴 Type=L（表列）已用作 sub_tag=lgrb 判据之一。本卡「其余 126 源」仍为 mention-only，接手者照旧须实取 arXiv 源码/机读表逐值核对。
GRB150302A 已由 PR #2687 审核入库（Table 2 单历元 15.7GHz 非探测 1 行，4σ_s=4×RMS 上限口径，concat 行未入库，另见下表）。
| GRB150302A | Table 2 | 无（PR #2687 已审核） | extracted（2027-01-01 fsy@qoder：本暴 Table 2 仅 1 历元行（2015-03-12，Start MJD 57093.89、Int 4.0 h、Peak Flux -0.11±0.04 mJy/beam、Sig=2.8σ_s、RMS=0.04 mJy/beam）逐值核对入库，time=Start MJD+半积分、time_err=半积分 7200.0 s，非探测上限=4σ_s=4×RMS=0.16 mJy/beam 正限值口径，原始 forced-fit 值在行 comment；concat 行未入库；OUP VoR 403 反爬、本网 CDS/VizieR 整站不可达，arXiv:1709.06232v1 TeX 源 Table 2+表注 i/j/k 逐值+Crossref 题录三方交叉，未通读 VoR） | AMI 1 历元非探测（Sig=2.8σ_s，RMS=0.04 mJy/beam），历元锚点 Start MJD（2 位小数）+ 积分时长（PR #2687） |
GRB120802A 已由 PR #2690 审核入库（6 历元 15.7GHz 非探测，4σ_s=4×RMS 上限口径（Issue #2227/PR #2223），concat 行未入库，另见下表）。
| GRB120802A | Table 2（recno89–94 + Concat recno95） | 无（PR #2690 已审核） | extracted（2027-01-01 fsy@qoder：6 历元逐值核对入库，4σ_s=4×RMS 正限值口径（Issue #2227/PR #2223）、time=起始 MJD+半积分、time_err=1800 s，concat 行未入库；ORA 出版版 VoR PDF 实取通读表注/正文（OUP 页 403），全表为在线材料 → arXiv:1709.06232 TeX + VizieR J/MNRAS/473/1512/table2（vizier.china-vo.org 镜像）逐值一致） | AMI 6 历元非探测（Sig 2.0–4.4σ_s），forced-fit 原值留行 comment |
