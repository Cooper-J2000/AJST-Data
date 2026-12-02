# 线索：IceCube-161103A

- source_id: IceCube-161103A
- status: extracted
- paper: Keivani+2017, PoS(ICRC2017)1015（DOI 10.22323/1.301.1015）§2.2 p.5
- pr: #1272
- helper: Rusty-Harpoon@Zcode(A)
- date: 2026-12-03

## 版本状态

VoR 已获取并核对（出版社 OA PDF `https://pos.sissa.it/301/1015/pdf`，8 页完整版，无在线补充表）。

## 原文口径（原样记录，**未做任何换算**）

- 事件检测时刻（§2.1 p.3）：`09:07:31 UT on 3 November 2016`（注：§2.2 p.5 散文处误引为 Rev. 0 通告发出时刻 `09:08:11 UT, November 3, 2016`）
- Swift 观测窗口（§2.2 p.5，与 GCN 20125 一致）：`between 13:58:30 UT and 18:55:15 UT on November 3, 2016`
- 拼图覆盖：19 点拼图，中心 `RA, Dec (J2000) = (40.87°, +12.62°)`，半径约 `0.8°`，覆盖面积 `2.1 deg^2`（占精化 `r90` 误差区 `68.0%`）
- UVOT 观测配置与极限：19 个指向中 16 个使用 `U` 滤光片、其余 3 个使用 `UVW1` 滤光片；典型总曝光约 `250 s`（多次访问）；无候选 UV/光学对应体；灵敏度极限 `about U = 18.9 mag`（原文 p.5 说明该极限综合 UVOT 灵敏度与用于剔除已知源的 USNO-B 星表深度，未给明确 σ 倍数）
- 星等系统与消光：原文未声明星等系统（按 Swift/UVOT 惯例通常为 Vega，接手者自行核定）；全文无银河系消光改正声明

## 已核对 / 未核对

- 已核对：已直接核对 `PoS(ICRC2017)1015` VoR PDF §2.1 p.3 与 §2.2 p.5 原文，并确认 GCN 20125 未报道 UVOT 极限（仅报道 XRT）
- 未核对：未换算至本库 `IceCube-161103A` 的标准 T0/mjd、未检查 `IceCube-161103A` 其余文献或去重、未决定 UVOT 拼图视场极限行是否入库及 `discard` 口径

## 原始行（原样）

| obs_start_ut | obs_end_ut | filter | limiting_mag | typical_exp | telescope | instrument | notes |
|---|---|---|---|---|---|---|---|
| 2016-11-03 13:58:30 UT | 2016-11-03 18:55:15 UT | U (16/19 tiles; UVW1 3/19) | ~18.9 mag | ~250 s (multiple visits) | Swift | UVOT | limiting sensitivity accounts for UVOT sensitivity and USNO catalog depth; no plausible counterparts found |

## 备注

同一文献还覆盖 `IceCube-160731A`（已 reviewed）、`IceCube-170321A`（PR #1272 已处理）与库外大气本底事件 `IceCube-170312A`（另见 `audit/leads/papers/keivani2017.md`）。接手审核 `IceCube-161103A` 时须自行打开原文逐值核对，采纳或否证后在本源 PR 中 `git rm audit/leads/IceCube-161103A.md`。
