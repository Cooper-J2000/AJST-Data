# 线索：AT2023vth

- source_id: AT2023vth
- status: extracted
- paper: Jayaraman+2026, ApJ 1009, 171（DOI 10.3847/1538-4357/ae9b05；arXiv:2606.17129）表3（Sector 80，1 行，含 200 s cadence 与 2 h binned 两个上限值）；Sevilla+2026, ApJ 1007, 38（DOI 10.3847/1538-4357/ae83b2；arXiv:2601.18926）表1（汇总）及表4/表9（AT2023vth 行仅在线上机读表，未取）
- pr: #2571
- helper: fsy@qoder
- date: 2026-12-31

## 版本状态

- Jayaraman+2026：VoR（ApJ 1009:171 Publisher's version PDF，LJMU 机构库副本 researchonline.ljmu.ac.uk/id/eprint/29725）2026-12-31 实读；arXiv:2606.17129v1 对照。
- Sevilla+2026：VoR（ApJ 1007:38 Publisher's version PDF，LJMU 机构库副本 researchonline.ljmu.ac.uk/id/eprint/29522）2026-12-31 实读；印刷表4/表9 仅印 AT2022abfc、AT2023fhn（及表4 AT2023hkw），AT2023vth 的光学/射电测光只在其线上机读表（IOP 页直连受拦，本 PR 未取），接手者需自行取 MRT。

## 原文口径（原样记录，**未做任何换算**）

- Jayaraman+2026 表3：Identifier / LFBOT Initial Peak Lν / TESS Sector / Start Time、End Time（相对 t0 days）/ 200 s cadence limits（Magnitude T_AB, Luminosity）/ 2 h binned limits；表注：The reported magnitudes and luminosities are corrected for Galactic extinction；§3 前：All magnitudes reported are in the AB system；t0 = 表1 发现时刻（BJD−2457000 重心化）。
- Sevilla+2026 §1：all dates are in UTC and all magnitudes are in AB；表4 注：探测 SNR>3、否则为 3σ 上限；表9 注：非探测为 3σ 上限。
- 本卡不做 T0/单位/消光换算，亦不做去重判断。

## 已核对 / 未核对

- 已核对：Jayaraman+2026 VoR 表3 AT2023vth 1 行（含 200 s cadence 与 2 h binned 两个上限值）逐值对照；Sevilla+2026 VoR 表1 AT2023vth 汇总行（z、坐标、offset、t0）对照。
- 未核对：未取 Sevilla+2026 线上机读表（表9 光学、表4 射电/毫米 AT2023vth 行未提取）；未去重、未换算到库内 T0、未查其他文献。

## 原始行（原样）

Jayaraman+2026 表3（TESS 耀发上限，AT2023vth 行）：

| LFBOT | Initial Peak Lν (erg s-1) | Sector | Start | End | 200 s cadence T_AB | 200 s Luminosity (erg s-1) | 2 hr binned T_AB | 2 hr binned Luminosity (erg s-1) |
|---|---|---|---|---|---|---|---|---|
| AT2023vth | 2.71 × 10^43 (h) | 80 | t0 + 244.27 | t0 + 270.72 | 17.18 | < 2.72 × 10^43 | 18.77 | < 6.30 × 10^42 |

Sevilla+2026 表1（LFBOT Summary，AT2023vth 行原样；非测光，仅登记）：

| TNS Name | Survey Name | Redshift | R.A. (J2000) | Decl. (J2000) | Offset (kpc) | t0 (UTC) | References |
|---|---|---|---|---|---|---|---|
| AT2023vth | ZTF23ableqsp | 0.0747 | 17:56:34.403 | 08:02:37.30 | 3 | 2023-10-20 03:08:39 | This work |

（注：Decl. 列为 +08:02:37.30；表1 注：t0 is chosen to be the peak of the optical light curve；AT2023vth 的坐标/offset 按 §4.1 方法学由本文测定。）

Jayaraman+2026 表3 注：(h) 指 Initial Peak Lν 引自 C. Sevilla et al. (2026)。

## 备注

另见 `papers/sevilla2026.md`、`papers/jayaraman2026.md`。本卡为审核 AT2023fhn（PR #2571）时留下的线索。
