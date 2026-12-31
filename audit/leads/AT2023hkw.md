# 线索：AT2023hkw

- source_id: AT2023hkw
- status: extracted
- paper: Sevilla+2026, ApJ 1007, 38（DOI 10.3847/1538-4357/ae83b2；arXiv:2601.18926）表4（印刷 6 行，AT2023hkw 块；表9 光学在该文线上机读表，未取）；Jayaraman+2026, ApJ 1009, 171（DOI 10.3847/1538-4357/ae9b05；arXiv:2606.17129）表3（Sector 75，1 行，含 200 s cadence 与 2 h binned 两个上限值）
- pr: #2571
- helper: fsy@qoder
- date: 2026-12-31

## 版本状态

- Sevilla+2026：VoR（ApJ 1007:38 Publisher's version PDF，LJMU 机构库副本 researchonline.ljmu.ac.uk/id/eprint/29522）2026-12-31 实读；arXiv:2601.18926v2 对照。印刷表4 只印到 AT2023hkw 块（6 行，见下）；表9 与表4 完整版在线上机读表（IOP 页直连受拦，本 PR 未取），接手者需自行取 MRT。
- Jayaraman+2026：VoR（ApJ 1009:171 Publisher's version PDF，LJMU 机构库副本 researchonline.ljmu.ac.uk/id/eprint/29725）2026-12-31 实读；arXiv:2606.17129v1 对照。

## 原文口径（原样记录，**未做任何换算**）

- Sevilla+2026 表4：UTC Date (YYYYMMDD)、tobs (days，相对光变峰 t0)、Band、ν (GHz，观测者系)、Config.、fν (μJy)；表注：The full set of radio and millimeter observations for each LFBOT is available online in a machine-readable table. … Listed frequencies are in the observer frame. Some X-band observations are split into two subbands, one with a central frequency at 9 GHz and the other at 11 GHz. We require SNR > 3 for a detection. Otherwise, we list the 3σ upper limits for a nondetection.
- Jayaraman+2026 表3：Identifier / LFBOT Initial Peak Lν / TESS Sector / Start Time、End Time（相对 t0 days）/ 200 s cadence limits（Magnitude T_AB, Luminosity）/ 2 h binned limits；表注：The reported magnitudes and luminosities are corrected for Galactic extinction；§3 前：All magnitudes reported are in the AB system；t0 = 表1 发现时刻（TESS Barycentric JD 格式，BJD−2457000）。
- 本卡不做 T0/单位/消光换算，亦不做去重判断。

## 已核对 / 未核对

- 已核对：Sevilla+2026 VoR 表4 印刷 AT2023hkw 块 6 行逐行对照；Jayaraman+2026 VoR 表3 AT2023hkw 1 行（含 200 s cadence 与 2 h binned 两个上限值）对照。
- 未核对：未去重（与库内 GCN/其他文献）、未换算到库内 T0、未判断星等/消光口径、未读取 Sevilla+2026 线上机读表（表9 光学与表4 其余源）、未查其他文献。

## 原始行（原样）

Sevilla+2026 表4（Radio and Millimeter Observations，AT2023hkw 块）：

| Name | UTC Date | tobs (days) | Band | ν (GHz) | Config. | fν (μJy) |
|---|---|---|---|---|---|---|
| AT2023hkw | 20230614 | 44 | X | 9 | VLA-BnA | 79 ± 6 |
| AT2023hkw | 20230614 | 44 | X | 11 | VLA-BnA | 103 ± 7 |
| AT2023hkw | 20230704 | 64 | Ka | 33 | VLA-A | 124 ± 11 |
| AT2023hkw | 20230704 | 64 | Ku | 10 | VLA-A | 152 ± 7 |
| AT2023hkw | 20230826 | 117 | C | 6 | VLA-A | 74 ± 7 |
| AT2023hkw | 20230826 | 117 | X | 10 | VLA-A | 85 ± 8 |

Jayaraman+2026 表3（TESS 耀发上限，AT2023hkw 行；原行两列为 200 s cadence limits 与 2 h binned limits 的 (Magnitude T_AB, Luminosity erg s-1)）：

| LFBOT | Initial Peak Lν (erg s-1) | Sector | Start | End | 200 s cadence T_AB | 200 s Luminosity (erg s-1) | 2 hr binned T_AB | 2 hr binned Luminosity (erg s-1) |
|---|---|---|---|---|---|---|---|---|
| AT2023hkw | 6.80 × 10^43 (h) | 75 | t0 + 274.09 | t0 + 301.79 | 17.89 | < 4.06 × 10^44 | 19.89 | < 6.48 × 10^43 |

## 备注

Jayaraman+2026 表3 注：(h) 指 Initial Peak Lν 引自 C. Sevilla et al. (2026)。

Sevilla+2026 还包含 AT2023hkw 的表2（光学光谱日志）、表3（Swift XRT，AT2023hkw 块未在印刷表全列）、表5/6（宿主测光与性质）及表9（光学测光，线上 MRT）；见 `papers/sevilla2026.md`。Jayaraman+2026 另见 `papers/jayaraman2026.md`。本卡为审核 AT2023fhn（PR #2571）时留下的线索。
