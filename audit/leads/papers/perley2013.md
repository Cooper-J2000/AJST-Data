# 文献索引：Perley+2013（TOUGH 暗暴宿主星系，23 暴）

- paper_key: perley2013
- paper: Perley+2013, ApJ 778, 128（DOI 10.1088/0004-637X/778/2/128；VizieR 机读表 J/ApJ/778/128 实取核对，本 PR 未取全文 PDF，逐源数值以 CDS 表为准）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050915A, GRB051008, GRB051022A, GRB060202, GRB060306, GRB060319A, GRB060719A, GRB060814A, GRB060923A, GRB061222A, GRB070306A, GRB070521A, GRB070802A, GRB071021A, GRB080207, GRB080325A, GRB080607A, GRB081109A, GRB081221A, GRB090404, GRB090407A, GRB090417B, GRB090709A

## 为什么是文献级卡

该文（TOUGH 采样、Swift 暗暴/高消光暴宿主研究）Table 1 给出 23 暴的光学/NIR 对应体天体测量位（RAJ2000/DEJ2000，ePos 以角秒计，含望远镜来源）与宿主位（RAH/DEH，Rad=宿主半径、Prob=偶合概率），Table 3 给出 23 暴的多波段宿主测光（B/g/V/r/i/I/z/F105W/F160W/K/Spitzer-IRAC 3.6/4.5 μm，270 行，VizieR recno 逐行）。库内 23/23 源全部存在，远超 §3.11「≥3 个库内源须建文献级卡」门槛。**表 1 的 RAJ2000/DEJ2000 是已发表的光学/NIR 对应体天体测量位**——按《数据审核提示词》§3.1 定位优先级①，各源认领者应优先核对（勿把宿主位 RAH/DEH 与对应体位混淆：宿主位应入 host_galaxy，对应体位才是源 ra/dec 的优先级①候选）。ePos 未标注置信水平，pos_error_confidence 应留空。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050915A | 表1+表3 | 无（待各源认领） | free | 表1 对应体/宿主双位（0.2″ 级）+表3 宿主测光，§3.1 优先级①候选，接手时判读 |
| GRB051008 | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB051022A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB060202 | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB060306 | 表1+表3（VizieR J/ApJ/778/128 grb/table3；IOP VoR HTML §5.5 实读） | 无（PR #2689 2027-01-01 fsy@qoder 审毕） | extracted（PR #2689：§5.5 重新分析判 z=3.5 误、z=1.55 reasonably secure（z_phot=1.52+0.30−0.36）；Table 1 z=1.551、对应体/XRT 位 02:44:22.910 −02:08:54.00 ePos=1.3″、宿主位 RAH/DEH 02:44:22.89 −02:08:54.74（Rad 1.2″、Prob 0.037）；Table 3 九行宿主测光与 host_galaxy 逐值一致；§5.5 NIC-FPS 位 K>18.2 与前景源判定用于 GCN 4854/4857/4861/5079 行裁决；登记 articles[]） | 已消化（宿主测光既有已覆盖，无 lc 增量） |
| GRB060319A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB060719A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB060814A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB060923A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB061222A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB070306A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB070521A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB070802A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB071021A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB080207 | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB080325A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB080607A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB081109A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB081221A | 表1+表3 | 无（本源已审：PR #2031 采用表1 RAJ2000/DEJ2000=01:03:10.168,−24:32:51.67（ePos 0.15″，Gemini）为 ra/dec，宿主位 RAH/DEH 入 host_galaxy） | free（PR #2031 审核中） | 已按 §3.1 优先级①采纳；表3 recno 207–219 宿主测光已在 host_galaxy（bot 录入，本 PR 复核一致） |
| GRB090404 | 表1+表3 | 无（待各源认领） | free | 同上（各源通用判读） |
| GRB090407A | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB090417B | 表1+表3 | 无（待各源认领） | free | 同上 |
| GRB090709A | 表1+表3 | 无（待各源认领） | free | 同上 |

## 增量门槛判读

- **表 1 对应体位（RAJ2000/DEJ2000/ePos/Tel）**：对任一库内源都属于「库内 GCN/目录检索拿不到的天体测量位」（§3.11 门槛 1），各源接手时应实际取数核对并按 §3.1 判读是否升为 ra/dec；宿主位（RAH/DEH/Rad/Prob）对应 host_galaxy 建立。
- **表 3 宿主测光**：多为多台址 stacks（Keck/LRIS、GROND、HST/WFC3、Gemini/NIRI、Spitzer/IRAC），可作为 host_galaxy.photometry 增补线索；注意表 3 数值「未做前向银消改正（正文声明）」、误差 1σ、上限 2σ（正文 Figure 3 说明）。
- 逐源是否开源级卡由接手者按上述门槛判读；本卡只做索引、不含可采纳数值。

## 待决

- 无（纯索引卡）。
---
paper_key: perley2013
paper: Perley, D. A., Levan, A. J., Tanvir, N. R., et al. 2013, "A Population of Massive, Luminous Galaxies Hosting Heavily Dust-obscured Gamma-Ray Bursts: Implications for the Use of GRBs as Tracers of Cosmic Star Formation", ApJ 778, 128（DOI 10.1088/0004-637X/778/2/128；arXiv 1301.5903）
date: 2026-12-20
helper: Rusty-Harpoon@Zcode(A)
sources: GRB050915A, GRB051008, GRB060202, GRB060306, GRB060923A, GRB061222A, GRB080207, GRB090404, GRB090417B, GRB090709A
---
# perley2013 —— 尘暴宿主样本：余辉性质 + 宿主定位/测光
重尘埃（dark/obscured）GRB 宿主成像测光样本专篇：CDS 表 J/ApJ/778/128 含三张表——
`grb`（余辉性质 + 宿主坐标：RAJ2000/DEJ2000 为余辉/宿主标记位，RAH/DEH 为宿主位，
ePos 误差）、`phot`（宿主多波段测光：g/V/R/I/K/IRAC，未做银消改正）、以及致谢/样本说明。
覆盖本库 10 个源，建一张文献级卡收敛索引。
VoR 状态：ApJ 778 128（IOP）VoR 侧本环境不可达；VizieR Harvard 镜像实取 CDS 表逐行
（2026-12-20，GRB050915A 行见下）；arXiv 1301.5903 可作正文替代通道。
| 源 | 表号/位置 | 源级卡（本文） | status | 增量判读 |
| GRB050915A | `grb` 表（z=2.527；RAJ2000=05 26 44.804，DEJ2000=-28 00 59.27，ePos=0.18″；Rad=0.9″，Prob=0.010，Np=7）；`phot` 表（宿主 g/V/R/I/K/IRAC1/IRAC2 七行） | 无（本文即审核对象，见 PR #2149） | extracted | 余辉坐标 ePos=0.18″ 与 GCN 3990 PAIRITEL 天测位同值，#2149 已采纳为定位（pos_error_confidence=1sigma）；宿主测光与宿主专题由 host_galaxy 接手者判读 |
| GRB051008 | `grb`/`phot` 表 | 无 | mention-only | 宿主定位/测光表；接手者按增量门槛判读 |
| GRB060202 | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB060306 | `grb`/`phot` 表 | 无（PR #2689 已审） | mention-only（PR #2689：`grb`/`table3` 已核并消化，同前节） | 同前节 |
| GRB060923A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB061222A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB080207 | `grb`/`phot` 表 | 无 | mention-only | 同上（该源宿主数据已有专文，接手者比对） |
| GRB090404 | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB090417B | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB090709A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
- GRB050915A：余辉坐标为 GCN 3990 同值的正式文献载体（bibcode 级新引用），已在本源 PR
  （#2149）登记 `articles[]` 并作 `pos_ref`；宿主测光行属于 host_galaxy 专题，未逐值复核，
  不在本 PR 处置。
- 其余 9 个库内源：本文宿主测光多为库内 host_galaxy/其它宿主目录可能未收录的 Keck/VLT/
  Spitzer 值，但未逐源提取——接手者需回 VoR/CDS 逐值核对后判读，本卡只做索引。
## 库外覆盖暴
本文还覆盖 051022、060319、060719、060814、070306、070521、070802、071021、080325、
080607、081109、081221、090407（均不在库内；未开 new-source Issue，仅在此备查，
是否入库由维护者裁定）。
无。
