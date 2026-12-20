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
