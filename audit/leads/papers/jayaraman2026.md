# 文献级卡：Jayaraman+2026

- paper_key: jayaraman2026
- paper: Jayaraman, R., Ho, A. Y. Q., Fausnaugh, M. M., et al. 2026, ApJ 1009, 171, "Constraints on Late-time Flaring from Luminous Fast Blue Optical Transients Using the Transiting Exoplanet Survey Satellite and the Zwicky Transient Facility"（DOI 10.3847/1538-4357/ae9b05；arXiv:2606.17129）
- date: 2026-12-31
- helper: fsy@qoder
- sources: AT2018cow, AT2018lug, AT2020mrf, AT2020xnd, AT2022abfc, AT2022tsd, AT2023fhn, AT2023hkw, AT2023vth, AT2024wpp, CSS161010
- out_of_repo: AT2024qfm, AT2024aehp

## 为什么是文献级卡

本文对 14 个已知 LFBOT 做 TESS/ZTF 晚期耀发与 TESS 前驱搜索：表3 给出各 LFBOT 的 TESS 窗口与 200 s cadence / 2 h binned 限制星等（T_AB）及对应光度上限；表4 给出连续 TESS 扇区前驱窗口的光度上限（无星等）。库内已存在源 11 个、库外源 2 个（AT2024qfm、AT2024aehp，已开 new-source Issue；另有 AT2026dbl 仅出现于表1与表4 的前驱光度上限、无星等，未建卡亦未开 Issue）。建立卡日期 2026-12-31（审核 AT2023fhn，PR #2571）。

## 版本状态

VoR 可读：ApJ 1009:171（2026 October 1）Publisher's version PDF 经 LJMU 机构库副本（researchonline.ljmu.ac.uk/id/eprint/29725）2026-12-31 实取并核读；arXiv:2606.17129v1 HTML 对照一致。表3 注：The reported magnitudes and luminosities are corrected for Galactic extinction；所有星等 AB（§3 Results 前 “All magnitudes reported are in the AB system”）；窗口以 t0（表1 发现时刻重心化 BTJD−2457000）起算的 days 给出；200 s cadence 与 2 h binned 两列分别对应不同时标上限。附录 A（AT2023fhn 等）逐源交代 ZTF/TESS 非显著探测统计。

## 涉及源一览

| 源 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|
| AT2023fhn | 表3（Sector 72，1 行 2 个上限值）、表4（前驱光度限） | 本 PR 审核源 | 过门槛（本次已入库该行两个上限值，按 200 s cadence / 2 h binned 各立 1 行：17.57、19.56 T_AB） |
| AT2022abfc | 表3（Sector 98，1 行 2 个上限值）、附录 A | 无（已 reviewed，2026-12-25，lc 已含 Jayaraman+2026 行） | 已处理，不再开卡 |
| AT2023hkw | 表3（Sector 75，1 行 2 个上限值） | `audit/leads/AT2023hkw.md` | 过门槛（TESS 1 行 2 个上限值＋新正式文献引用） |
| AT2023vth | 表3（Sector 80，1 行 2 个上限值） | `audit/leads/AT2023vth.md` | 过门槛（TESS 1 行 2 个上限值＋新正式文献引用） |
| AT2018lug | 表3（Sector 42–43、70–71，共 2 行；每行 2 个上限值，共 4 个上限值） | `audit/leads/AT2018lug.md` | 过门槛（TESS 2 行 4 个上限值＋新正式文献引用） |
| AT2020mrf、AT2020xnd、AT2022tsd、AT2024wpp、CSS161010、AT2018cow | 表1、表3（及表4 前驱光度限） | 无（均已 reviewed） | 仅 TESS/ZTF 上限与汇总；AT2020mrf 审核已含 Jayaraman+2026 行；其余已 reviewed 未再建卡 |
| AT2024qfm、AT2024aehp | 表1、表3（AT2024qfm）、表4（AT2024aehp） | 库外 → new-source Issue（已开） | 过门槛但库外，不建卡 |

## 增量门槛判读

- 过门槛（库内、未 reviewed）：AT2018lug、AT2023hkw、AT2023vth；已为三者建源级卡。
- 已 reviewed 源：AT2022abfc 已纳入本文数据；AT2020mrf 审核已含本文行；AT2018cow/AT2020xnd/AT2022tsd/AT2024wpp/CSS161010 的审核早于本文，未建卡（避免“源已 reviewed 但留卡”告警，维护者可按需回溯补 TESS 上限）。
- 库外新源 AT2024qfm、AT2024aehp：不建卡，已开 new-source Issue。
- 库外 AT2026dbl：仅表1（TESS 扇区）与表4（前驱光度上限 10^43 erg s-1），无星等可入库，未开 new-source Issue（如维护者认为光度上限线索足够可另开）。

## 待决

- 表4 前驱窗口只给光度上限（单位 10^43 erg s-1），无星等：按本库 lc 契约不转为测光行；是否需要以 comment 形式补记入各源 info 留待维护者裁定。
