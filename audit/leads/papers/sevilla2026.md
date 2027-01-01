# 文献级卡：Sevilla+2026

- paper_key: sevilla2026
- paper: Sevilla, C., Ho, A. Y. Q., Nayana, A. J., et al. 2026, ApJ 1007, 38, "Multiwavelength Analysis of Six Luminous Fast Blue Optical Transients"（DOI 10.3847/1538-4357/ae83b2；arXiv:2601.18926）
- date: 2026-12-31
- helper: fsy@qoder
- sources: AT2018cow, AT2018lug, AT2020mrf, AT2020xnd, AT2022abfc, AT2022tsd, AT2023fhn, AT2023hkw, AT2023vth, AT2024wpp, CSS161010
- out_of_repo: AT2024qfm, AT2024aehp

## 为什么是文献级卡

本文系统分析 6 个新 LFBOT（AT2022abfc、AT2023fhn、AT2023hkw、AT2023vth、AT2024qfm、AT2024aehp）的多波段数据，并把样本放进 13 个 LFBOT（含 AT2018cow、AT2018lug、AT2020mrf、AT2020xnd、AT2022tsd、AT2024wpp、CSS161010）的环境比较；库内已存在源 11 个、库外源 2 个（AT2024qfm、AT2024aehp，已开 new-source Issue）。建立卡日期 2026-12-31（审核 AT2023fhn，PR #2571）。

## 版本状态

VoR 可读：ApJ 1007:38（2026 August 10）Publisher's version PDF 经 LJMU 机构库副本（researchonline.ljmu.ac.uk/id/eprint/29522）2026-12-31 实取并核读；arXiv:2601.18926v2 HTML 对照一致。出版社 IOP 页直连被拦（非本源阻断，见 PR #2571）。印刷表：表1（LFBOT Summary，13 源坐标/z/t0/offset）、表2（光学光谱日志）、表3（Swift XRT）、表4（Radio and Millimeter Observations，印刷仅 AT2022abfc/AT2023fhn/AT2023hkw，其余在线上机读表）、表5（宿主测光）、表6（宿主性质）、表7–8（射电 SED 拟合）、表9（Optical Photometry，印刷仅 AT2022abfc/AT2023fhn，六源完整版在线上机读表）。表4/表9 注：表 4 探测 SNR>3、非探测为 3σ 上限；表 9 非探测为 3σ 上限；§2.1 明言 “We correct for Milky Way extinction using … Schlafly & Finkbeiner (2011) … R_V=3.1”，但表9 表值是否已改正原文未在表注声明（按 Table 9 机读表 “Measured AB magnitude” 口径与仓内 AT2022abfc 审核先例按未改正 n 记，接手者须自行复核定案）。全文 §1：all dates are in UTC and all magnitudes are in AB；t0 为光变峰（本项目各源表1 t0 列），tobs/trest 相对光变峰。

## 涉及源一览

| 源 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|
| AT2023fhn | 表1、表4、表9 | 本 PR 审核源 | 过门槛（本次已入库 29 行：表9 光学 14＋表4 射电/毫米 15） |
| AT2022abfc | 表1、表4、表9 | 无（已 reviewed，2026-12-25，数据已含 Sevilla+2026 行） | 已处理，不再开卡 |
| AT2023hkw | 表1、表4（印刷 6 行）、表9（线上 MRT） | `audit/leads/AT2023hkw.md` | 过门槛（表4 印刷 6 行射电＋线上表9/表4 完整版；新正式文献引用） |
| AT2023vth | 表1、表9/表4（线上 MRT，印刷未印该源行） | `audit/leads/AT2023vth.md` | 过门槛（表9/表4 机读表有该源测光＋新正式文献引用） |
| AT2018cow、AT2020mrf、AT2020xnd、AT2022tsd、AT2024wpp、CSS161010 | 表1（汇总）、宿主分析比较 | 无（均已 reviewed） | 仅样本/汇总表与宿主统计，无该源新测光表；不开新卡（已 reviewed 者须在本源后续维护时自行决定是否补引） |
| AT2018lug | 表1（汇总） | `audit/leads/AT2018lug.md`（由 Jayaraman+2026 过门槛，本卡仅登记提及） | 本文无该源新测光表 |
| AT2024qfm、AT2024aehp | 表1、表2、表3（AT2024qfm）、表4、表9（线上 MRT） | 库外 → new-source Issue（已开） | 过门槛但库外，不建卡 |

## 增量门槛判读

- 过门槛（库内、未 reviewed）：AT2023hkw、AT2023vth（印刷/线上表给出新的光学/射电测光与正式文献引用）；已为二者建源级卡。
- 已 reviewed 源（AT2022abfc、AT2018cow、AT2020mrf、AT2020xnd、AT2022tsd、AT2024wpp、CSS161010）：AT2022abfc 审核已纳入本文数据；其余在本文仅出现于汇总表/宿主比较，未建卡（避免“源已 reviewed 但留卡”告警）。
- 库外新源 AT2024qfm、AT2024aehp：不建卡，已开 new-source Issue（来自 10.3847/1538-4357/ae83b2 的多目标线索）。

## 待决

- 表9 数值是否已做银河系消光改正：原文 §2.1 有 “We correct for Milky Way extinction…” 表述，但表注未声明；PR #2571 对 AT2023fhn 表9 行按 Gext_corr=n 录入并列待决，需求维护者统一口径。
