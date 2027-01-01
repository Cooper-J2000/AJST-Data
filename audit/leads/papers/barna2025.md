# 文献索引：Barna+2025（ZTF 千新星冒充者目录与公开观测光变）

- paper_key: barna2025
- paper: Barna T., Fremling C., Ahumada T. et al. 2025, PASP 137, 084105, "IIb or not IIb: A Catalog of ZTF Kilonova Imposters", DOI 10.1088/1538-3873/adf578（arXiv:2506.15900，OA；VoR HTML 与官方数据仓库 github.com/tylerbarna/IIb-or-not-IIIb 均于 2026-12-03 实取核对）
- date: 2026-12-03
- helper: Rusty-Harpoon@Zcode(A)
- sources: AT2019esf, AT2019kyw, AT2019van, AT2020bdh, AT2020bot, AT2023fhn, AT2023hkw, GRB170817A, GRB201103B, SN2018bcc, SN2018ghd, SN2018gjx, SN2019deh, SN2019ehk, SN2019qav, SN2019rsq, SN2019rta, SN2020ano, SN2020ikq, SN2020jji, SN2020jmb, SN2020rsc, SN2020vyv, SN2020xlt, ZTF20aajnksq, ZTF20abtxwfx, ZTF21aaeyldq, GRB210204A, ZTF21aahifke, ZTF22aaajecp, ZTF22aabjpxh, ZTF22acaruqr, ZTF23aabmzlp, ZTF23aaoohpy

## 为什么是文献级卡

ZTF 6 年（2018–2024）千新星冒充者（Kilonova Imposters）样本研究：正文表 1 列出 66 个通过高斯过程插值筛选的分类暂现源（以 SN IIb 为最多），文章明确指向官方公开 GitHub 数据仓库 `https://github.com/tylerbarna/IIb-or-not-IIIb`，其中的 `imposter_observed_lightcurves.csv`（blob SHA `74065c1c0e3c942ca49c2957052475e4bb0470dd`）包含 **188 个**暂现源的 ZTF `g/r/i` 观测光变数据（MJD、表观星等、误差及绝对星等，未做银河系消光改正，按 ZTF 标准 AB 口径，且经 SN2019rsq 逐点核实为 ZTF 警报流/Fritz 实测值），覆盖 **34 个** AJST-Data 库内已存在源（其中多个零测光待审源）。

建卡缘起：审核 `SN2019rsq`（PR #1284）时由 OpenAlex 发现本文并从官方仓库提取其 6 行 ZTF 探测入库。本卡仅作多目标文献索引，不含可采纳数值，接手各源审核者须自行打开原文与仓库逐值核对并与 Ho+2023/TNS/ALeRCE 去重。

## 涉及源一览

> 除已 `extracted` 者外，`status` 多为 `mention-only`（未在此提取他源数值）；下表仅列与本仓库 `info/` 匹配的 34 个库内源。

| 源 | 仓库名（obj_id） | 表 1 / 仓库行数 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|---|
| SN2019rsq | ZTF19acbumks | 表 1＋仓库 6 行 | 无（本卡随 SN2019rsq PR #1284 提交） | mention-only | 6 行已随 PR #1284 逐值核对入库 |
| AT2019van | ZTF19acsakuv | 仓库 7 行（未入表 1） | 无 | mention-only | 库内待审零测光源，潜在真增量（须核对 ZTF 警报/强迫测光） |
| AT2020bdh | ZTF20aaivtof | 仓库 9 行（未入表 1） | 无 | mention-only | 9 行已随 PR #2134 逐值核对入库（其中发现帧与 r 探测帧两行同帧 TNS phot 舍入版已按 §3.4/§4 去重保留本仓值；另见 `ho2023.md`） |
| AT2020bot | ZTF20aakypiu | 仓库 27 行（未入表 1） | 无 | mention-only | 同上（另见 `ho2023.md`） |
| AT2023fhn | ZTF23aaeozpp | 表 1＋仓库 19 行 | 无 | mention-only | 库内待审零测光 FBOT，潜在增量（接手者需与 Chrimes+2024 合并去重） |
| AT2023hkw | ZTF23aaimsja | 仓库 5 行（未入表 1） | 无 | mention-only | 库内待审零测光源，潜在增量 |
| SN2018ghd | ZTF18abvkmgw | 表 1＋仓库 28 行 | 无 | mention-only | 库内待审零测光源，潜在增量（需与 Ho+2023 表 4 核对去重） |
| SN2019deh | ZTF19aapfmki | 表 1＋仓库 16 行 | 无（另有 Ho+2023 源级卡） | mention-only | 库内待审零测光源，需与 Ho+2023 表 4 核对去重 |
| SN2019ehk | ZTF19aatesgp | 表 1＋仓库 43 行 | 无 | mention-only | 库内待审零测光源，需与 Jacobson-Galán+2020 / Ho+2023 核对去重 |
| SN2019rta | ZTF19accjfgv | 表 1＋仓库 9 行 | 无 | mention-only | 库内待审零测光源，需与 Ho+2023 表 4 核对去重 |
| SN2020ano | ZTF20aahfqpm | 表 1＋仓库 40 行 | 无 | mention-only | 库内待审零测光源，需与 Ho+2023 表 4 核对去重 |
| SN2020jji | ZTF20aazchcq | 表 1＋仓库 5 行 | 无 | mention-only | 库内待审零测光源，潜在增量 |
| SN2020rsc | ZTF20aburywx | 表 1＋仓库 5 行 | 无（另有 Ho+2023 源级卡） | mention-only | 库内待审零测光源，需与 Ho+2023 表 4 核对去重 |
| SN2020vyv | ZTF20acigusw | 表 1＋仓库 7 行 | 无 | mention-only | 库内待审零测光源，需与 Ho+2023 表 4 核对去重 |
| SN2020xlt | ZTF20aclfmwn | 表 1＋仓库 21 行 | 无 | mention-only | 已审源但仅 3 行 TNS（Ho+2023 表 4 尚待补），仓库 21 行为潜在真增量 |
| SN2018bcc / SN2018gjx / AT2019esf / AT2019kyw / SN2019qav / SN2020ikq / SN2020jmb | ZTF18aakuewf 等 | 6–118 行 | 无 | mention-only | 多已审并收录 Ho+2023 表 4 或专文光变；仓库 ZTF 警报点与强迫测光须仔细去重 |
| GRB170817A / GRB201103B / ZTF20aajnksq / ZTF20abtxwfx / ZTF21aaeyldq / GRB210204A / ZTF21aahifke / ZTF22aaajecp / ZTF22aabjpxh / ZTF22acaruqr / ZTF23aaoohpy | AT2017gfo / ZTF* | 1–35 行 | 无 | mention-only | 多已有 GRB/余辉专文或 ZTFReST 光变，仓库可作新文献引用及漏点核查 |
| ZTF23aabmzlp | ZTF23aabmzlp | 仓库 7 行（4 探测帧，3 对重复；未入表 1） | 无（本 PR #2683 审核） | extracted（2027-01-01 fsy@qoder：4 探测帧已逐值对官方仓库核对，重复行按 §3.4 取首现行，同帧 GCN 33229/TNS 两位小数舍入值按 §4 归并；仓库 type=afterglow） | 已随 PR #2683 采用为 ZTF 探测行主来源（§4 同行评审数据 > GCN），另补入 GCN 33229 g>19.7 前检测上限 |

## 增量门槛判读

- **过门槛**：尚未入库 Ho+2023 表 4 或专文测光的库内 ZTF 源（如 `SN2019rsq`、`AT2019van`、`SN2020jji`、`AT2023hkw` 等）以及为库内源提供的新正式同行评审文献引用（`2025PASP..137h4105B`）。
- **需注意**：`imposter_observed_lightcurves.csv` 中部分源的 `type` 列仍保留早期分类（如 `ZTF19acbumks` 在 CSV 内标 `Ic-BL`，而 VoR 表 1 与 `imposter_rates.csv` 已更新为 `IIb`），且绝对星等列未扣银河系消光，接手者须以 VoR 表 1 及 TNS 最终分类为准、原样核对表观星等并置 `Gext_corr=n`。
- 仓库另含 154 个库外对象，暂未逐一开 `new-source` Issue。

## 待决

- `imposter_gp_lightcurves.csv` / `imposter_gp_lightcurves_downsample.csv` 为高斯过程插值曲线，**严禁**入库（违反 §7 禁内插规则）；仅 `imposter_observed_lightcurves.csv` 为真实观测点。
