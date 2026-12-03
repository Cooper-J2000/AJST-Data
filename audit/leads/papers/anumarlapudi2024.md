# 文献级索引卡：Anumarlapudi+2024（ASKAP RACS 光学 TDE 无偏射电样本）

- paper_key: anumarlapudi2024
- paper: Anumarlapudi+2024, ApJ 974, 241（DOI 10.3847/1538-4357/ad64d3；arXiv:2407.12097；Radio Afterglows from Tidal Disruption Events: An Unbiased Sample from ASKAP RACS）
- date: 2026-12-03
- helper: Rusty-Harpoon@Zcode(A)
- out_of_repo: 无（Table A1 与 Table A2 全部 44 个 TDE 均在库内）
- sources: ASASSN-14li, ASASSN-15oi, AT2016fnl, AT2018dyb, AT2018fyk, AT2018hco, AT2018hyz, AT2018iih, AT2018lna, AT2018zr, AT2019ahk, AT2019azh, AT2019bhf, AT2019dsg, AT2019gte, AT2019lwu, AT2019qiz, AT2019vcb, AT2020acka, AT2020neh, AT2020pj, AT2020vwl, AT2020zso, AT2021ack, AT2021axu, AT2021blz, AT2021ehb, AT2021gje, AT2021jjm, AT2021jsg, AT2021lo, AT2021mhg, AT2021qxv, AT2021uqv, AT2021uvz, AT2021yte, AT2021yzv, AT2022adm, AT2022arb, AT2022bdw, AT2022czy, AT2022dsb, AT2022dyt, AT2022exr

## 为什么是文献级卡

Anumarlapudi+2024 利用 ASKAP RACS（RACS-low 887.5 MHz 两期、RACS-mid 1367.5 MHz、RACS-high 1655.5 MHz）、VAST（887.5 MHz）及 VLA VLASS（3 GHz）系统普查 44 个落入 RACS 足迹的光学 TDE 的射电余辉，IOP VoR 正文及两张机读附表均直接可达：
- **Table A1**（`apjad64d3t2_mrt.txt`）：10 个在 RACS-low 有射电探测的 TDE 多频段流量密度测量与上限（RACS-low / RACS-mid / RACS-high / VLASS，单位 `mJy`，给出发现日期 UT 与精确至 0.1 d 的相对发现时长 `δt`）；
- **Table A2**（`apjad64d3t3_mrt.txt`）：34 个在 RACS 足迹内无射电探测的 TDE 的 3σ 流量密度上限（RACS-low 887.5 MHz 与 VAST 887.5 MHz，单位 `mJy`，给出相对发现日整数天 `δt` 与 3σ 射电光度上限 `νL_ν`）。

全样本 44 源均已在 `info/` 建档，统一建文献级索引卡供后续各源审核员逐源核验入库。

## 涉及源一览

| 源 | 表号（IOP VoR MRT） | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| Table A1 共 10 源（ASASSN-14li、ASASSN-15oi、AT2018hyz、AT2019ahk、AT2019azh、AT2019qiz、AT2020zso、AT2021qxv、AT2022bdw、AT2022dsb） | Table A1（`apjad64d3t2_mrt.txt`）：RACS-low 887.5 MHz / RACS-mid 1367.5 MHz / RACS-high 1655.5 MHz / VLASS 3 GHz 流量密度与 3σ 上限 | 无 | mention-only | 过门槛①③：新发表射电多频段测光表（mJy）与正式文献引用；接手者须按各源标准 T0 核对 `δt` 换算并入库 |
| AT2021jjm | Table A2（`apjad64d3t3_mrt.txt`）：RACS-low 887.5 MHz 3σ 上限 2 行（`δt=−540 d` `<1.3 mJy`、`δt=+365 d` `<0.7 mJy`） | 本 PR #1310（已审核入库） | 已审核（2026-12-03） | 已按 24 列契约入库 2 行（`band=887.5MHz`、`flux_density_unit=mJy`、`upperlimit=y`、`time_err=43200.0 s`） |
| Table A2 其余 33 源（AT2016fnl、AT2018dyb、AT2018fyk、AT2018hco、AT2018iih、AT2018lna、AT2018zr、AT2019bhf、AT2019dsg、AT2019gte、AT2019lwu、AT2019vcb、AT2020acka、AT2020neh、AT2020pj、AT2020vwl、AT2021ack、AT2021axu、AT2021blz、AT2021ehb、AT2021gje、AT2021jsg、AT2021lo、AT2021mhg、AT2021uqv、AT2021uvz、AT2021yte、AT2021yzv、AT2022adm、AT2022arb、AT2022czy、AT2022dyt、AT2022exr） | Table A2（`apjad64d3t3_mrt.txt`）：RACS-low / VAST 887.5 MHz 3σ 流量密度上限（mJy） | 无 | mention-only | 过门槛①③：新发表有时间锚点（相对发现日整数天 `δt`）的射电 3σ 上限表与正式文献引用；接手者须打开 VoR MRT 逐行核对 |

## 增量门槛判读

- **44 源全部过门槛①③**：TDECat（Langis+2026）与 Yao+2023 均不含射电测光，本篇提供了 44 个库内光学 TDE 的无偏 ASKAP RACS/VAST（及部分 VLASS）射电测量与 3σ 上限（全部带相对发现时刻 `δt` 锚点）。
- **频率与时间口径提示**：表 1 明确给出中心频率：RACS-low `887.5MHz`（两期，15 min 积分）、RACS-mid `1367.5MHz`、RACS-high `1655.5MHz`、VAST `887.5MHz`（12 min 积分）、VLASS `3GHz`（3000 MHz）。Table A2 的 `δt` 为相对发现日整数天，换算时建议取 `±0.5 d = 43200 s` 等效时间误差并核实源 T0 是否与论文发现日一致。
- **未逐源开源级卡的理由**：涵盖 44 源且 IOP VoR 机读表可直接稳定下载，按 `audit/leads/papers/README.md` 收敛为一张文献级索引卡避免刷屏与合并冲突。

## 待决

- 无。
