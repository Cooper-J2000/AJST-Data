# 文献索引：Krühler+2012（TOUGH Survey V——X-Shooter 宿主发射线红移）

- paper_key: kruehler2012
- paper: Krühler+2012, ApJ 758, 46（DOI 10.1088/0004-637X/758/1/46；arXiv:1205.4036）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050819, GRB050915A, GRB051001, GRB060306, GRB060719A, GRB060805A, GRB060814A, GRB060923A, GRB060923C, GRB070103, GRB070129A, GRB070419B, GRB080207

## 为什么是文献级卡

TOUGH V 对 19 个 TOUGH/暗暴宿主做 VLT/X-Shooter 近红外谱，Table 1 逐源给宿主 R（Vega）、A_V、曝光组合、发射线证认与新红移（13/19 源取得发射线红移，§3.3 逐源讨论单线解模糊）。审 GRB050819（PR #2074）时逐值核对了其 Table 1/§3.3.1 行（z=2.5043±0.0007 已采信入 info.redshift/redshift_ref），并确认 Table 1 还覆盖上列其余库内源（≥3 门槛达成）。另有 4 个 Table 1 源库外（GRB050406、GRB060604、GRB070224、GRB071021），按惯例不在本卡展开。该文与 hjorth2012.md（TOUGH I）、kruehler2015.md（XES 96 宿主）样本部分重叠，接手者三卡互参。本卡只做索引，不含可采纳数值。

版本状态：IOP VoR PDF 实取核对（2026-12-19，GRB050819 行 Table 1 与 §3.3.1）；arXiv:1205.4036 v2 交叉核对一致。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050819 | Table 1、§3.3.1 | 无（本 PR #2074 即审该源） | reviewed（本 PR） | 已消化：z=2.5043±0.0007（发射线 [O III]λ5007@17545 Å，[O II]/Hβ 边缘支持）采信入 redshift/redshift_ref/redshift_type=spec |
| GRB050915A | Table 1 | 无（待各源认领） | free | 宿主发射线红移 2.5273±0.0003（[O II],Hβ,([O III])）＋宿主 R（Vega）：正式文献引用（bibcode 级），接手时比对各自 redshift_ref/host_galaxy 判读 |
| GRB051001 | Table 1 | 无（本 PR #2309 即审该源） | reviewed（本 PR） | 已消化：z=2.4296±0.0003（Hβ,[O III],(Hα)）采信为 info.redshift/redshift_ref（redshift_type=spec，IOP VoR HTML 2026-12-25 实取与 arXiv v2 TeX 双核一致）；VoR 正文明示本源 XRT 位 1.7″ 90% confidence（定位依据） |
| GRB060306 | Table 1（A_V<0.5、R=24.1、发射线 \nodata、红移 \nodata）＋§3.3.2 | 无（PR #2689 2027-01-01 fsy@qoder 审毕） | mention-only（PR #2689：§3.3.2 记 X-shooter 过浅无法确认/否决 z=3.5 单线，z≲2.5 低解更合理（2.35/1.55）；无新测光/无新红移采纳） | 已核，无 lc 增量 |
| GRB060719A | Table 1 | 无（待各源认领） | reviewed | 1.5320±0.0004（([O II]),Hα）；该源已 reviewed，接手/回访时比对 |
| GRB060805A | Table 1 | 无（待各源认领） | free | 单线未定解，宿主 R 判读 |
| GRB060814A | Table 1 | 无（待各源认领） | reviewed | 1.9229±0.0004（[O ii],[O iii],Hα）；已 reviewed，回访时比对 |
| GRB060923A | Table 1 | 无（待各源认领） | reviewed | 单线未定解，宿主 R 判读 |
| GRB060923C | Table 1 | 无（待各源认领） | reviewed | 单线未定解，宿主 R 判读 |
| GRB070103 | Table 1 | 无（待各源认领） | free | 2.6208±0.0007（(Hβ),[O iii]） |
| GRB070129A | Table 1 | 无（待各源认领） | reviewed | 2.3384±0.0003（[O ii],[O iii],Hα）；已 reviewed，回访时比对 |
| GRB070419B | Table 1 | 无（待各源认领） | free | 1.9588±0.0003（[O iii],Hα） |
| GRB080207 | Table 1 | 无（待各源认领） | free | 2.0858±0.0003（[O iii],Hα；暗暴） |

## 增量门槛判读

- **GRB050819**：本 PR 已消化（红移三元组采信），不开源级卡。
- **其余 12 源**：Table 1 行为「宿主 R（Vega）＋发射线红移（多数为该文首次发表，bibcode 级新引用）＋A_V」，属宿主属性而非余辉测光；对 redshift/redshift_ref/host_galaxy 尚未采信该文的源可能构成增量（门槛 1/3），接手时逐源判读，本卡不批量开源级卡（与 hjorth2012.md 先例同口径）。
- 4 个库外源（GRB050406/GRB060604/GRB070224/GRB071021）不在库内，本 PR 不开 new-source Issue（远端写入由协调者统一执行），在 PR 待决中报告。

## 待决

- 无（纯索引卡）。
# 文献索引：Krühler+2012（TOUGH Survey V——VLT/X-shooter 发射线红移）
- sources: GRB050406A, GRB050819, GRB050915A, GRB051001, GRB060306, GRB060604A, GRB060719A, GRB060805A, GRB060814A, GRB060923A, GRB060923C, GRB070103, GRB070129A, GRB070224A, GRB070419B, GRB071021A, GRB080207, GRB090113A, GRB090407A
TOUGH V 对 19 个 z≈2 GRB 宿主做 VLT/X-shooter 发射线光谱，Table 1 逐暴给 β_OX、宿主 R 波段亮度、p_chance、曝光、选择方式、发射线与红移（多数 ±0.0002–0.0007）。19/19 均为库内已存在源，远超 §3.11 门槛，建本卡做索引。审 GRB070419B（PR #2112）时逐值核对了其 Table 1 的 070419B 行（z=1.9588±0.0003，[O III]+Hα 发射线，宿主 R=25.2）并采为 info.redshift 的备查值；本卡只做索引，不含可采纳数值。名称映射：表内 6 位名按库内 id 补 A 后缀（060210→GRB060210A 等）；GRB050819 库内即无 A 后缀。
## 版本状态
VoR 已取（IOP PDF，downloads/kruhler2012_VoR.pdf），与 arXiv v2 逐值一致（本卡行值以 VoR 为准）。
| 源 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|
| GRB050406A | Table 1 | 无（待认领） | 无发射线红移（···），仅宿主亮度/β_OX，mention-only |
| GRB050819 | Table 1 | 无（待认领） | z=2.5043±0.0007（[O II],Hβ,[O III]），可能构成新红移引用，接手时判读 |
| GRB050915A | Table 1 | 无（待认领） | z=2.5273±0.0003（[O II],Hβ,([O III])），可能构成新红移引用，接手时判读 |
| GRB051001 | Table 1 | 无（本 PR #2309 已审） | z=2.4296±0.0003 已采为本源 info.redshift/redshift_ref（正式值，含 ±0.0003 误差；Host R=24.4±0.05 备查） |
| GRB060306 | Table 1 | 无（PR #2689 已审） | 无发射线红移（···）；PR #2689 核对 §3.3.2 同前，mention-only |
| GRB060604A | Table 1 | 无（待认领） | z=2.1357±0.0002（Hβ,[O III],Hα），可能构成新红移引用，接手时判读 |
| GRB060719A | Table 1 | 无（待认领） | z=1.5320±0.0004（([O II]),Hα），可能构成新红移引用，接手时判读 |
| GRB060805A | Table 1 | 无（待认领） | 无发射线红移（···），mention-only |
| GRB060814A | Table 1 | 无（待认领） | z=1.9229±0.0004（[O II],[O III],Hα），可能构成新红移引用，接手时判读 |
| GRB060923A | Table 1 | 无（待认领） | 无发射线红移（···），mention-only |
| GRB060923C | Table 1 | 无（待认领） | 无发射线红移（···），mention-only |
| GRB070103 | Table 1 | 无（待认领） | z=2.6208±0.0007（(Hβ),[O III]），可能构成新红移引用，接手时判读 |
| GRB070129A | Table 1 | 无（待认领） | z=2.3384±0.0003（[O II],[O III],Hα），可能构成新红移引用，接手时判读 |
| GRB070224A | Table 1 | 无（待认领） | 无发射线红移（···），mention-only |
| GRB070419B | Table 1 | 无（本 PR #2112 已审） | z=1.9588±0.0003 已采为本源 info.redshift 备查值（正式值取 Krühler+2015 z=1.9586） |
| GRB071021A | Table 1 | 无（待认领） | z=2.4520±0.0004（Hβ,[O III],Hα），dark GRB，可能构成新红移引用，接手时判读 |
| GRB080207 | Table 1 | 无（待认领） | z=2.0858±0.0003（[O III],Hα），dark GRB，可能构成新红移引用，接手时判读 |
| GRB090113A | Table 1 | 无（待认领） | z=1.7493±0.0002（[O II],Hα），可能构成新红移引用，接手时判读 |
| GRB090407A | Table 1 | 无（待认领） | z=1.4485±0.0006（[O II],(Hβ),Hα），dark GRB，可能构成新红移引用，接手时判读 |
- 过门槛（3：新正式文献引用）：表中 14 个有 X-shooter 发射线红移的源——若接手时库内 redshift_ref 尚未引本文，本文构成 bibcode 级新引用（红移值以 VoR Table 1 为准逐值核对，不得从本卡抄）。
- 不过门槛：4 个无发射线红移源（050406A/060306/060805A/060923A/060923C/070224A 中 ··· 行）仅宿主测光与 β_OX，为 mention-only。
- 另：正文 §3.3.5 对 GRB 070419B 有成协性判据说明（OT/host 精确位置成协），亦为 mention-only。
- 无（本卡仅索引与口径记录；各源红移是否改引本文由各源认领者按 VoR 判读）。
---
paper_key: kruehler2012
paper: Krühler, T., Malesani, D., Milvang-Jensen, B., et al. 2012, "The Optically Unbiased GRB Host (TOUGH) Survey. V. VLT/X-Shooter Emission-line Redshifts for Swift GRBs at z~2", ApJ 758, 46（DOI 10.1088/0004-637X/758/1/46；arXiv 1205.4036）
date: 2026-12-20
helper: Rusty-Harpoon@Zcode(A)
sources: GRB050819, GRB050915A, GRB051001, GRB060306, GRB060805A, GRB060923A, GRB060923C, GRB061222A, GRB070103, GRB070419B, GRB080207, GRB090926B, GRB100621A
---
# kruehler2012 —— TOUGH Survey V：X-shooter 发射线红移
TOUGH（Optically Unbiased GRB Host）样本 19 个光学暗/弱余辉 GRB 的宿主 X-shooter 发射线谱
红移专篇（TOUGH 系列 V；与 hjorth2012/jakobsson2012/kruehler2015 卡同属 TOUGH 系列索引）。
Table 1 为 TOUGH 样本（19 暴，含 R 亮度/exposure/p(chance)）；另有暗暴对比表列 22 个宿主的
红移/βOX/NH,X（部分引自 Perley+2012 与文献）。本文 13 个新发射线红移中多数已被 Swift 官方
目录收录（目录 z_ref 即本文），故建一张文献级卡收敛索引。
VoR 状态：ApJ 758 46（IOP）VoR 侧本环境不可达；arXiv:1205.4036v2 PDF 已实取通读
（2026-12-20），GRB 050915A 的 z=2.5273±0.0003 取自其红移表（[O II]+Hβ 发射线）。
| 源 | 表号/位置 | 源级卡（本文） | status | 增量判读 |
| GRB050915A | 红移表（z=2.5273±0.0003，[O II]+Hβ）；暗暴对比表（βOX<0.4） | 无（本文即审核对象，见 PR #2149） | extracted | 本文为该源红移的正式文献出处（spec-host），#2149 已采纳 |
| GRB050819 | 红移表（z=2.5043±0.0007，本文新测） | 无 | mention-only | 红移与 swift_bat 目录一致（目录 z_ref 即本文） |
| GRB051001 | 红移表（z=2.4296±0.0003，本文新测） | 无（本 PR #2309 即审该源） | reviewed（本 PR） | 已采纳为 info.redshift 正式出处（spec）；VoR HTML 2026-12-25 实取（此前「VoR 侧本环境不可达」已解除，VoR 与 arXiv v2 一致） |
| GRB060306 | TOUGH 样本表（样本行，红移取自文献） | 无 | mention-only（PR #2689 已审：样本行，无数值增量） | 样本行，无数值增量 |
| GRB060805A | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB060923A | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB060923C | TOUGH 样本表（样本行） | 无 | mention-only | 样本行 |
| GRB061222A | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引文献；βOX/NH,X 属 X 射线量，库外审核范围 |
| GRB070103 | 红移表（z=2.6208±0.0007，本文新测）；暗暴对比表 | 无 | mention-only | 红移与目录一致 |
| GRB070419B | 红移表（z=1.9588±0.0003，本文新测）；暗暴对比表 | 无 | mention-only | 红移与目录一致 |
| GRB080207 | 暗暴对比表（红移引自 Perley+2012） | 无 | mention-only | 红移转引 |
| GRB090926B | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引 |
| GRB100621A | 暗暴对比表（红移/βOX/NH,X 行） | 无 | mention-only | 红移转引 |
- GRB050915A：本文即其红移的正式文献（bibcode 级新引用），已在本源 PR（#2149）登记
  `articles[]` 并作 `redshift_ref`，不需另开源级卡。
- 其余源：本文红移大多已被 Swift 官方目录收录（目录 z_ref 指回本文，属「目录拿得到」）；
  暗暴对比表的 βOX/NH,X 为 X 射线量，不在本库审核范围——均不过增量门槛，不开源级卡。
## 库外覆盖暴
本文还覆盖 GRB050406、GRB060604、GRB060719、GRB060814、GRB070129、GRB070224、GRB071021、
GRB090113、GRB090407、GRB060210、GRB070306、GRB070521、GRB070802、GRB080805、GRB080913、
GRB081109、GRB081221、GRB090102、GRB090812（均不在库内；未开 new-source Issue，仅在此备查，
是否入库由维护者裁定）。
无。
