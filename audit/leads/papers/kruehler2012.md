---
paper_key: kruehler2012
paper: Krühler, T., Malesani, D., Milvang-Jensen, B., et al. 2012, "The Optically Unbiased GRB Host (TOUGH) Survey. V. VLT/X-Shooter Emission-line Redshifts for Swift GRBs at z~2", ApJ 758, 46（DOI 10.1088/0004-637X/758/1/46；arXiv 1205.4036）
date: 2026-12-20
helper: Rusty-Harpoon@Zcode(A)
sources: GRB050819, GRB050915A, GRB051001, GRB060306, GRB060805A, GRB060923A, GRB060923C, GRB061222A, GRB070103, GRB070419B, GRB080207, GRB090926B, GRB100621A
---
# kruehler2012 —— TOUGH Survey V：X-shooter 发射线红移
## 为什么是文献级卡
TOUGH（Optically Unbiased GRB Host）样本 19 个光学暗/弱余辉 GRB 的宿主 X-shooter 发射线谱
红移专篇（TOUGH 系列 V；与 hjorth2012/jakobsson2012/kruehler2015 卡同属 TOUGH 系列索引）。
Table 1 为 TOUGH 样本（19 暴，含 R 亮度/exposure/p(chance)）；另有暗暴对比表列 22 个宿主的
红移/βOX/NH,X（部分引自 Perley+2012 与文献）。本文 13 个新发射线红移中多数已被 Swift 官方
目录收录（目录 z_ref 即本文），故建一张文献级卡收敛索引。
VoR 状态：ApJ 758 46（IOP）VoR 侧本环境不可达；arXiv:1205.4036v2 PDF 已实取通读
（2026-12-20），GRB 050915A 的 z=2.5273±0.0003 取自其红移表（[O II]+Hβ 发射线）。
## 涉及源一览
| 源 | 表号/位置 | 源级卡（本文） | status | 增量判读 |
|---|---|---|---|---|
| GRB050915A | 红移表（z=2.5273±0.0003，[O II]+Hβ）；暗暴对比表（βOX<0.4） | 无（本文即审核对象，见 PR #2149） | extracted | 本文为该源红移的正式文献出处（spec-host），#2149 已采纳 |
| GRB050819 | 红移表（z=2.5043±0.0007，本文新测） | 无 | mention-only | 红移与 swift_bat 目录一致（目录 z_ref 即本文） |
| GRB051001 | 红移表（z=2.4296±0.0003，本文新测） | 无 | mention-only | 同上 |
| GRB060306 | TOUGH 样本表（样本行，红移取自文献） | 无 | mention-only | 样本行，无数值增量 |
| GRB060805A | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB060923A | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB060923C | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB061222A | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引文献；βOX/NH,X 属 X 射线量，库外审核范围 |
| GRB070103 | 红移表（z=2.6208±0.0007，本文新测）；暗暴对比表 | 无 | mention-only | 红移与目录一致 |
| GRB070419B | 红移表（z=1.9588±0.0003，本文新测）；暗暴对比表 | 无 | mention-only | 红移与目录一致 |
| GRB080207 | 暗暴对比表（红移引自 Perley+2012） | 无 | mention-only | 红移转引 |
| GRB090926B | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引 |
| GRB100621A | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引 |
## 增量门槛判读
- GRB050915A：本文即其红移的正式文献（bibcode 级新引用），已在本源 PR（#2149）登记
  `articles[]` 并作 `redshift_ref`，不需另开源级卡。
- 其余源：本文红移大多已被 Swift 官方目录收录（目录 z_ref 指回本文，属「目录拿得到」）；
  暗暴对比表的 βOX/NH,X 为 X 射线量，不在本库审核范围——均不过增量门槛，不开源级卡。
## 库外覆盖暴
本文还覆盖 GRB050406、GRB060604、GRB060719、GRB060814、GRB070129、GRB070224、GRB071021、
GRB090113、GRB090407、GRB060210、GRB070306、GRB070521、GRB070802、GRB080805、GRB080913、
GRB081109、GRB081221、GRB090102、GRB090812（均不在库内；未开 new-source Issue，仅在此备查，
是否入库由维护者裁定）。
## 待决
无。
