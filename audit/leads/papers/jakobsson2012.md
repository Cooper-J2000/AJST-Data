# 文献索引：Jakobsson+2012（TOUGH Survey III——红移分布）

- paper_key: jakobsson2012
- paper: Jakobsson+2012, ApJ 752, 62（DOI 10.1088/0004-637X/752/1/62；arXiv:1205.3490）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050714B, GRB050822, GRB050915A, GRB051001, GRB051117B, GRB060306, GRB060805A, GRB060923A, GRB060923C, GRB070103, GRB070129A, GRB070328, GRB070419B, GRB070808

## 为什么是文献级卡

TOUGH III 基于 TOUGH 样本做红移分布：正文 §3 逐暴给出红移/红移上限（含按 X 射线过剩柱密度推断的上限）与光学暗（OA/NIRA）分类注记，Table 1 列全部 20 个 VLT/FORS2 观测系统，Table 2 列发射线 EW/流量。审 GRB050714B（PR #1663）时核对了 §3.1 段；2026-12-25 审 GRB070808（PR #2259）时已通读 Table 1 全表并逐一对出上列 14 个库内源（建卡时 4 源 → 现扩为 14 源；库外尚有 GRB 051006、060719、060814、060908、061021、070306 六源，见「待决」）。本卡只做索引，不含可采纳数值。

版本状态：IOP VoR HTML 页面实取核对（2026-12-11 GRB050714B 段；2026-12-25 Table 1 全表 + §3.4/§3.7/§3.9/§3.20 段，随 PR #2259）；arXiv:1205.3490 TeX 交叉核对（2026-12-11）。

## 涉及源一览

| 源 | 文中位置 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050714B | §3.1 + Table 1 | 无（PR #1663 即审该源） | reviewed | 已消化：z≲3.5 系 N_H 推断上限（swift_grb 目录 z=3.5 的 SL 标记未体现上限语义，见 PR #1663 待决①） |
| GRB050822 | Table 1（z=1.434） | 无 | reviewed | 红移与库内现值一致，纯转引 |
| GRB050915A | Table 1（NIRA z≈2.54） | 无 | free | 目录已有同值；接手时判读 redshift_ref 是否引本文 |
| GRB051001 | §3.4 + Table 1 | `leads/GRB051001.md`（extracted） | free | 开卡：0.9≲z≲2.5 区间 + Lyα break 论证；TOUGH I 表 3 z=2.4296 为库内同值的正式引用候选 |
| GRB051117B | Table 1/2（发射线） | 无 | reviewed | z=0.481 已落库且 redshift_ref 已引本文；纯转引 |
| GRB060306 | §3.7 + Table 1 | 无（PR #2689 2027-01-01 fsy@qoder 审毕，源级卡已删） | extracted（PR #2689：IOP VoR HTML+arXiv TeX 逐字核对——600z 无发射线/连续谱、300V 连续谱 4300–6800 Å → 0.8≲z≲2.5、无 z=3.5 Lyα break，判 Salvaterra+2012 z=3.5 有误，暂提 z=2.35 或 1.55；库内 1.5597 出处链已裁决至 Krühler+2015，采信 z=1.56） | 已消化 |
| GRB060805A | §3.9 + Table 1/2 | `leads/GRB060805A.md`（extracted） | free | 开卡：双宿主候选（A 1.6%/B 6.6%）、仅 z≲2.5/≲2.0 上限 + A 之 z=0.603；库内 2.3633 与本文「cannot claim secured」矛盾 |
| GRB060923A | Table 1（NIRA z≲2.8） | 无 | reviewed | 库内 z=2.6(phot) 与本文上限不冲突；纯索引 |
| GRB060923C | Table 1（NIRA z≲3.5）+ Table 2 注 | 无 | reviewed | 库内 z=None；Table 2 注明其线流量因退卷积不确定而不报——接手时注意 |
| GRB070103 | Table 1（No，z≲3.5） | 无 | reviewed | 库内 z=2.6208 已由 Krühler+2012 落库，本文上限被后续测量取代 |
| GRB070129A | Table 1（OA z≈2.35） | 无 | reviewed | 库内 z=2.3384 已由 Krühler+2012 落库 |
| GRB070328 | Table 1（No，z≲3.5） | 无 | reviewed | 库内 z=2.0627 已由 Krühler+2015 落库 |
| GRB070419B | Table 1（OA 0.9≲z≲2.2） | 无 | reviewed | 库内 z=1.9586 已由 Krühler+2015 落库；注意本行上界「2.2」疑被 external/mpe_greiner 错挂到 GRB070808（PR #2259 待决①） |
| GRB070808 | §3.20 + Table 1/2 | 无（PR #2259 即审该源） | reviewed（本 PR） | 已消化：z≲3.5（X 射线过剩柱密度）→ redshift=3.5/type=upperlimit 落 info；候选宿主 R/Ks（ERO）与 25% 混合概率入 comment；Table 2 之 [O II]/Hβ 为圈外 object A（z=0.681）所有，不属宿主测光 |

## 增量门槛判读

- **开源级卡（3；GRB060306 已随 PR #2689 审毕删卡）**：GRB051001（新正式引用 + 区间口径）、GRB060306（库内 z 与本文结论冲突；已裁决）、GRB060805A（库内 z 与本文「未确证」结论冲突）——均属门槛 1/2/3 命中，卡内已原样转录原文行。
- **不开卡（11）**：GRB050714B 已消化；GRB050822/051117B/060923A/060923C/070103/070129A/070328/070419B 的红移值/上限与库内现值一致或已被更优文献取代（纯转引）；GRB070808 本 PR 已审完毕。

## 待决

- 无新增（GRB050714B 的 SL 上限语义见 PR #1663 待决①；GRB070808 的 mpe_greiner z=2.2 疑错挂见 PR #2259 待决①）。
- 库外六源（GRB 051006、060719、060814、060908、061021、070306，均在 Table 1 有红移/上限）是否开 `new-source` Issue 由维护者裁定（PR #2259 审核端无远端写权限，未代开）。
- sources: GRB050714B, GRB050822, GRB050915A, GRB051001
TOUGH III 基于 TOUGH 样本做红移分布：正文逐暴给出红移/红移上限（含按 X 射线过剩柱密度推断的上限，如 GRB 050714B 的 z≲3.5）与光学暗（OA/NIRA）分类注记。审 GRB050714B（PR #1663）时核对了 §3.1「GRB 050714B (No OA/NIRA)」段（XRT 误差圈内单一暗源、亮源光谱证认 M 星、暗源无发射线/连续谱），并确认该文红移处理还覆盖上列其余库内源（≥3 门槛达成）。该文实际覆盖全 TOUGH 样本，其余库内命中源待后续审核者按 VoR 扩充；本卡只做索引，不含可采纳数值，逐暴所在表号以 VoR 为准。
版本状态：IOP VoR 页面实取核对（2026-12-11，GRB050714B 段）；arXiv:1205.3490 TeX 交叉核对。
| 源 | 表号 | 源级卡 | status | 增量判读 |
| GRB050714B | 正文 §3.1（逐暴注记；样本表表号待核） | 无（本 PR #1663 即审该源） | reviewed（本 PR） | 已消化：z≲3.5 系 N_H 推断上限（swift_grb 目录 z=3.5 的 SL 标记未体现上限语义，见 PR 待决①） |
| GRB050822 | 红移分布样本（表号待核） | 无（待各源认领） | reviewed | 红移/上限注记；若与库内 redshift_ref 现挂文献不同，构成新正式引用候选（门槛 3），接手时判读 |
| GRB050915A | 红移分布样本（表号待核） | 无（待各源认领） | free | 同上 |
| GRB051001 | 红移分布样本（表号待核） | 无（本 PR #2309 即审该源） | reviewed（本 PR） | 未采用：本 PR 红移取 TOUGH V（Krühler+2012）与 Krühler+2015，本文未作数据依据（arXiv TeX 未含本源逐暴行，未逐值核对） |
- **GRB050714B**：本 PR 已消化（上限语义与 SL 标记辨析写入 info comment 与 PR 待决①）。
- **其余 3 源**：该文的红移值/上限若与各自库内 redshift_ref 现挂文献不同，可能构成「新的正式文献引用」（门槛 3）；纯转引则不开源级卡。接手时逐源判读。
- 无（纯索引卡）。
