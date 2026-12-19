---
paper_key: perley2013
paper: Perley, D. A., Levan, A. J., Tanvir, N. R., et al. 2013, "A Population of Massive, Luminous Galaxies Hosting Heavily Dust-obscured Gamma-Ray Bursts: Implications for the Use of GRBs as Tracers of Cosmic Star Formation", ApJ 778, 128（DOI 10.1088/0004-637X/778/2/128；arXiv 1301.5903）
date: 2026-12-20
helper: Rusty-Harpoon@Zcode(A)
sources: GRB050915A, GRB051008, GRB060202, GRB060306, GRB060923A, GRB061222A, GRB080207, GRB090404, GRB090417B, GRB090709A
---
# perley2013 —— 尘暴宿主样本：余辉性质 + 宿主定位/测光
## 为什么是文献级卡
重尘埃（dark/obscured）GRB 宿主成像测光样本专篇：CDS 表 J/ApJ/778/128 含三张表——
`grb`（余辉性质 + 宿主坐标：RAJ2000/DEJ2000 为余辉/宿主标记位，RAH/DEH 为宿主位，
ePos 误差）、`phot`（宿主多波段测光：g/V/R/I/K/IRAC，未做银消改正）、以及致谢/样本说明。
覆盖本库 10 个源，建一张文献级卡收敛索引。
VoR 状态：ApJ 778 128（IOP）VoR 侧本环境不可达；VizieR Harvard 镜像实取 CDS 表逐行
（2026-12-20，GRB050915A 行见下）；arXiv 1301.5903 可作正文替代通道。
## 涉及源一览
| 源 | 表号/位置 | 源级卡（本文） | status | 增量判读 |
|---|---|---|---|---|
| GRB050915A | `grb` 表（z=2.527；RAJ2000=05 26 44.804，DEJ2000=-28 00 59.27，ePos=0.18″；Rad=0.9″，Prob=0.010，Np=7）；`phot` 表（宿主 g/V/R/I/K/IRAC1/IRAC2 七行） | 无（本文即审核对象，见 PR #2149） | extracted | 余辉坐标 ePos=0.18″ 与 GCN 3990 PAIRITEL 天测位同值，#2149 已采纳为定位（pos_error_confidence=1sigma）；宿主测光与宿主专题由 host_galaxy 接手者判读 |
| GRB051008 | `grb`/`phot` 表 | 无 | mention-only | 宿主定位/测光表；接手者按增量门槛判读 |
| GRB060202 | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB060306 | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB060923A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB061222A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB080207 | `grb`/`phot` 表 | 无 | mention-only | 同上（该源宿主数据已有专文，接手者比对） |
| GRB090404 | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB090417B | `grb`/`phot` 表 | 无 | mention-only | 同上 |
| GRB090709A | `grb`/`phot` 表 | 无 | mention-only | 同上 |
## 增量门槛判读
- GRB050915A：余辉坐标为 GCN 3990 同值的正式文献载体（bibcode 级新引用），已在本源 PR
  （#2149）登记 `articles[]` 并作 `pos_ref`；宿主测光行属于 host_galaxy 专题，未逐值复核，
  不在本 PR 处置。
- 其余 9 个库内源：本文宿主测光多为库内 host_galaxy/其它宿主目录可能未收录的 Keck/VLT/
  Spitzer 值，但未逐源提取——接手者需回 VoR/CDS 逐值核对后判读，本卡只做索引。
## 库外覆盖暴
本文还覆盖 051022、060319、060719、060814、070306、070521、070802、071021、080325、
080607、081109、081221、090407（均不在库内；未开 new-source Issue，仅在此备查，
是否入库由维护者裁定）。
## 待决
无。
