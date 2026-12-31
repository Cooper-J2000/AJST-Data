# 线索：AT2018lug

- source_id: AT2018lug
- status: extracted
- paper: Jayaraman+2026, ApJ 1009, 171（DOI 10.3847/1538-4357/ae9b05；arXiv:2606.17129）表3（Sector 42–43 与 70–71，共 2 行；每行含 200 s cadence 与 2 h binned 两个上限值，共 4 个上限值）
- pr: #2571
- helper: fsy@qoder
- date: 2026-12-31

## 版本状态

VoR（ApJ 1009:171 Publisher's version PDF，LJMU 机构库副本 researchonline.ljmu.ac.uk/id/eprint/29725）2026-12-31 实读；arXiv:2606.17129v1 HTML 对照一致。

## 原文口径（原样记录，**未做任何换算**）

- Jayaraman+2026 表3：Identifier / LFBOT Initial Peak Lν / TESS Sector / Start Time、End Time（相对 t0 days）/ 200 s cadence limits（Magnitude T_AB, Luminosity）/ 2 h binned limits；表注：The reported magnitudes and luminosities are corrected for Galactic extinction；§3 前：All magnitudes reported are in the AB system；t0 = 表1 发现时刻（BJD−2457000 重心化）。Sectors 1–26 为 1800 s cadence、27–55 为 600 s、56 起为 200 s。
- 表4 前驱窗口无 AT2018lug 行。
- 本卡不做 T0/单位/消光换算，亦不做去重判断。

## 已核对 / 未核对

- 已核对：Jayaraman+2026 VoR 表3 AT2018lug 2 行（每行 2 个上限值：200 s cadence T_AB 与 2 h binned T_AB，共 4 个上限值）逐值对照。
- 未核对：未去重、未换算到库内 T0、未查其他文献（Sevilla+2026 表1 仅作汇总提及 AT2018lug，无该源新测光表）。

## 原始行（原样）

Jayaraman+2026 表3（TESS 耀发上限，AT2018lug 行）：

| LFBOT | Initial Peak Lν (erg s-1) | Sector | Start | End | 200 s cadence T_AB | 200 s Luminosity (erg s-1) | 2 hr binned T_AB | 2 hr binned Luminosity (erg s-1) |
|---|---|---|---|---|---|---|---|---|
| AT2018lug | 4.71 × 10^43 (c) | 42–43 | t0 + 1073.79 | t0 + 1124.98 | 18.16 | < 1.84 × 10^44 | 19.46 | < 5.54 × 10^43 |
| AT2018lug | 4.71 × 10^43 (c) | 70–71 | t0 + 1834.45 | t0 + 1886.06 | 17.65 | < 2.96 × 10^44 | 19.55 | < 5.10 × 10^43 |

（注：表3 的限制作者注释 (c) 指 Initial Peak Lν 引自 A. Y. Q. Ho et al. (2020)，见原文表注。）

## 备注

另见 `papers/jayaraman2026.md`。本卡为审核 AT2023fhn（PR #2571）时留下的线索。
