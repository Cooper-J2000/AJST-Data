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
| GRB051001 | Table 1 | 无（待各源认领） | free | 同上（2.4296±0.0003，Hβ,[O III],(Hα)） |
| GRB060306 | Table 1 | 无（待各源认领） | free | 单线未定解（无红移采纳），宿主 R（Vega）判读 |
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
| GRB051001 | Table 1 | 无（待认领） | z=2.4296±0.0003（Hβ,[O III],(Hα)），可能构成新红移引用，接手时判读 |
| GRB060306 | Table 1 | 无（待认领） | 无发射线红移（···），mention-only |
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
