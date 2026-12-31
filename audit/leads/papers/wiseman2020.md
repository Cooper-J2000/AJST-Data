paper_key: wiseman2020
paper: Wiseman P. et al. 2020, MNRAS 498, 2575, "The host galaxies of 106 rapidly evolving transients discovered by the Dark Energy Survey", DOI 10.1093/mnras/staa2474（arXiv:2005.08653v1，OA）
date: 2026-11-06
helper: wa1kmoon@zcode
sources: DES13X1hav,DES13X3gmd,DES13X3gms,DES14C3tnz,DES14S2pli,DES15C3mgq,DES15E2nqh,DES15S1fli,DES16C1cbd,DES16C2ggt,DES16E2pv,DES16X1eho,DES16X3cxn,DES17C3gen,DES17S2fee,DES17X3cds

## 为什么是文献级卡

DES 5 年 RET 宿主星系研究（106 个 RET = Pursiainen+2018 样本 + Season 5 + 新搜索法补充）。库内全部 16 个
DES 源（上表）都在其 106 样本中。**宿主研究文章：无瞬变体测光**；增量为宿主层面的量与样本选择口径：

- 表 1（tab:obs）：106 源宿主信息——宿主 RA/Dec（J2000，机读全表仅在线版）、宿主 r 波段 Kron 星等（深 coadd）、
  z、光谱巡天/曝光时间。**库内 DES 源的 ra/dec 即本表宿主坐标**（DES16X3cxn 审核时已做一致性推证，
  见该源 comment；z=0.58464 等精确值来自本表机读版）。
- 表 2（宿主性质）：49 个有光谱宿主的 log M*/log SFR/log sSFR/12+log(O/H)（多标度），在线机读。
- 表 5（tab:fluxes，arXiv v1 表序第 5）：发射线流量（附录）。
- §2 的 RET 选择口径（g−r 色 + r 波段上升时标 cut，Gaussian Process 光变拟合）是各源 tag=[fbot] 的分类依据。

## 涉及源一览（全部 mention-only，未开源级卡）

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 16 个库内 DES 源 | 表 1（机读）、表 2（49 源子集） | 无 | mention-only | 表 1 机读行（宿主坐标/z）未逐行核（OUP 反爬）；表 2 中 DES13C1tgd/DES13C3bcok/…/DES17X3cds 等 49 源行在 arXiv v1 TeX L449–504 已见，接手者审核时可直接取 |
| DES13X3gmd、DES14C3tnz、DES17C3gen、DES17S2fee、DES17X3cds | 表 1 | 无 | mention-only | **仅见于本文**（Season 5 / 新搜索法，不在 Pursiainen+2018 样本）——其 z/宿主信息的唯一文献出处；T0/t_peak 在本文中不提供（无逐源光变参数表） |

## 增量门槛判读

- 不为各源写源级卡：表 1/表 2 的机读行本次不可得（OUP Cloudflare 403，已登记 unverified.tsv），
  arXiv TeX 只印了表 1 前 40 行与表 2 的 49 行；各源接手者需先取 VoR 机读表（或 arXiv TeX 表 2 行）再核。
- DES17C3gen 的 z=0.92（无类型标注）已在建源时按本文表 1 机读版提取，接手者注意该值只有本文出处。

## 版本与可用性

- VoR（OUP）Cloudflare 反爬 403；web.archive.org 超时；SciX 返回 JS 壳。arXiv:2005.08653v1 TeX 已通读：
  表 1 机读全表、表 2 机读全表均不在 arXiv 侧（正文只印节选）。
- 光变：本文无逐源测光表/图（GP 拟合参数只在样本层面）——瞬变体测光仍以 Pursiainen+2018 附录图
  为唯一出处（见 papers/pursiainen2018.md）。

## 2026-11-20 更新（DES17S2fee 审核，Rusty-Harpoon@zcode，PR #1117）

- **表 1 机读全表已上 VizieR**：`J/MNRAS/498/2575`（CDS 收录日期 2026-08-03），经 CfA 镜像
  （vizier.cfa.harvard.edu）实取，含 `table1`（96 行宿主信息＝VoR 在线机读版 tab:obs；106 样本中 96 源有宿主检出、10 源无宿主不入表〔正文 L386 自证〕，列
  More/Name/RAJ2000/DEJ2000/rmag/e_rmag/z/f_z/Survey/ExpTime）、`table2`（49 行宿主性质）、
  `tablea1`（发射线流量）。**上表「表 1 机读行未逐行核（OUP 反爬）」的阻塞对本表已解除**；
  DES17S2fee 行（RA 41.40953 / Dec −1.33278 / rmag 18.17±0.05 / z=0.23737 / OzDES / 2.00 h）
  与 DES-SN5YR HEAD SNID=1908467 行互证一致。接手其余 15 源者可直接用该镜像逐行复核表 1
  （表 2 的 arXiv TeX L449–504 行仍可用作交叉）。
- **逐源绝对时间锚点有了新出处**：Sánchez+2024（2024ApJ...975....5S，DOI 10.3847/1538-4357/ad739a，
  arXiv:2406.05046）DES-SN5YR 官方释出（github.com/des-science/DES-SN5YR，Zenodo 12720778）SMP
  光变 HEAD 表给全部 19706 个候选的 **PEAKMJD / MJD_TRIGGER / MJD_DETECT_FIRST / MJD_DETECT_LAST**
  （0.1 d 精度）与 64 级 g/r/i/z 逐历元测光。SNID 为内部数字号（NAME_TRANSIENT 多为 UNKNOWN），
  与 DES 候选名须经宿主坐标+z 定量互证（DES17S2fee＝SNID 1908467：宿主坐标 5 位小数全同、
  REDSHIFT_HELIO=0.23737 全同、HOSTGAL_MAG_r 同值）；注意候选名不在 Pursiainen+2018 的 Season 5
  源（DES17S2fee/DES17C3gen 等）此前「T0 无出处」，现可按本释出补锚。逐历元测光为 DES g/r/i/z
  波段、FLUXCAL（ZP 27.5 fluxcal counts）口径，filters.json 尚无 des-g/des-r/des-i/des-z 键，
  入库待键落地（DES17S2fee PR #1117 待决事项已提申请）。


## 2027-01-01 更新（DES17C3gen 审核，fsy@qoder，PR #2692）

- **DES17C3gen 已审并入库（lc 0→60 行）**：表 1 行经 **VizieR china-vo 镜像**（`vizier.china-vo.org`，2026-12-31 实取；
  CDS 主站 Page unavailable/404、CfA 镜像 301 自循环、OUP 正文 403 Cloudflare）逐值复核：RA 052.93346 / Dec −29.01119（宿主坐标）、
  rmag 22.79±0.04（脚注 a：DES-SN deep coadd Kron 星等、未银消改正）、**z 列为空且 f_z=c = 脚注 c「Host targetted by OzDES but
  no redshift measurement possible」**、Survey=OzDES、ExpTime 空；表 2（49 行）与表 A1 实查 0 命中；Wiseman+2020a
  （`J/MNRAS/495/4040` tableb4，49 行有宿主谱红移 RET）亦 0 命中。→ **本卡「DES17C3gen 的 z=0.92 出自本文」的建源记述有误**：
  本文无该源红移，z=0.92 唯一出处是 Ho+2023 表 3（见 papers/ho2023.md）；且 Ho+2023 表 3 该行 Ref.=[7] 指本篇但本篇 72 源样本无本源。
- **DES-SN5YR 身份链**：官方释出 HEAD 19706 行中位置交叉唯一命中 **SNID=1923231**（RA 52.933647 / Dec −29.010965，距表 1 宿主坐标
  1.00″；FAKE=0、SNTYPE=0=NO_TYPE、NOBS=60、REDSHIFT_HELIO=−999、MWEBV=0.008736、HOSTGAL_NMATCH=0）；PHOT FIELD=C3 与名段 C3 一致；
  60 历元 SMP（g15/r16/i16/z13，PTROBS 1016524–1016583）呈快速上升-缓降蓝色暂现形态（g 峰 24.19、z 峰 24.55、g−z≈−0.36）。
- **测光入库**：`filters.json` des-g/des-r/des-i/des-z 键 2026-12-30 落地（commit 8edd3e0b0）后，本源 DES-SN5YR DES-SMP 全部 60 行已入库
  （`Fν=0.03631×FLUXCAL μJy`、AB ZP 27.5、`mjd` 直取发布、`time=mjd−T0`、`time_err` 留空〔发布未载曝光口径/曝长〕、`Gext_corr=n`、
  `upperlimit=n` 含负通量原样保留）；**T0=2017-12-06T01:07:40.800Z 取 PEAKMJD/PHOT g 最大流量历元 MJD 58093.047**（MJD_TRIGGER=58108.184
  晚于峰 15.14 d 未采用，同 DES16C2ggt 先例；DES17S2fee 族）。`host_galaxy` 以表 1（r 22.79±0.04 AB，无红移）建档，
  HOSTGAL_NMATCH=0 作为反证写入 host comment/待决。接手 DES17X3cds/DES13X3gmd/DES14C3tnz 者可直接用 china-vo 镜像复核表 1 行，
  并按同样流程在 DES-SN5YR 释出中按坐标匹配 SNID。
