# 文献索引：Swenson+2013（Swift UVOT 早期耀发样本）

- paper_key: swenson2013
- paper: Swenson et al. 2013, ApJ 774, 2（DOI 10.1088/0004-637X/774/1/2；标题 Gamma-Ray Burst Flares: Ultraviolet/Optical Flaring. I.〔VoR 页原文；复查修正：初稿所记「ultraviolet/optical flaring during early afterglow evolution」非本文标题〕；VoR IOP 页 2026-12-19 实读可达）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050712,GRB050721,GRB050815,GRB051117A,GRB060313,GRB060428B,GRB060904B,GRB070420,GRB070518,GRB070616,GRB070721B,GRB071112C,GRB080212,GRB080303,GRB080319B,GRB080319C,GRB080413B,GRB080703,GRB080905B,GRB080916A,GRB081126,GRB090123,GRB090401B,GRB090926A,GRB100425A,GRB100805A,GRB100814A,GRB100901A,GRB100906A,GRB101017A,GRB101117B

## 为什么是文献级卡

该文从 Swift/UVOT 早期光变中提取 flare（起始/止息/峰值时刻、Δt/t、幅度、置信度），样本与库内 31 个源相交。它不给测光数值，只给**作者自算的 flare 时标参数**（表中明确注明「All times are relative to the time of the initial burst trigger」——即触发仪器整秒通告历元口径，未做本库 §3.8 亚秒改正）。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB101117B | flare 表（VoR HTML 表区） | 无（本卡即索引） | extracted（本源 2 行 flare：T_peak=164.51/T_start=154.50/T_stop=174.52 s、Δt/t=0.12、幅度 0.47、置信 0.512；T_peak=307.99/T_start=234.39/T_stop=328.00 s、Δt/t=0.30、幅度 0.62、置信 0.3753；已随 PR #2090 在 info comment 检索段记档、并登记进本源 articles[]，无数值入库。复查修正 2026-12-19：初稿第一行误记 T_peak=180.65/T_start=144.90/T_stop=215.47、幅度 1.78、置信 0.7994——那是同表 GRB 101017A 的行；第二行幅度初稿误写 1.62，VoR 表实为 0.62） | flare 时标系 UVOT 光变（GCN/noc-db 同源数据）的派生量，不改测光行；接手者如需 flare 参数按 VoR 表核——双栏排版表按源名整行取值、勿跨行对齐 |
| GRB070518 | Table 2（flare 表，VoR HTML 实读） | 无（本卡即索引） | extracted（2027-01-01 fsy@qoder，PR #2682：3 行——T_peak/T_start/T_stop=273.72/243.70/317.92 s、Δt/t=0.27、Flux Ratio=1.63、Confidence=0.8283；193.65/177.69/206.81 s、0.15、1.24、0.5656；117.81/107.80/137.83 s、0.25、0.24、0.4614；时间为 Second UVOT Catalog（noc-db，零点 MET 201191181.2＝官方触发 MET−1.968 s）历元；仅派生 flare 时标、无数值测光→未入 lc，于本源 info comment 记档） | flare 时标系 UVOT 光变（noc-db）派生量，不改测光行 |
| 其余 29 源 | 同表 | 无 | mention-only | 纯派生时标参数、无新测光；接手者自行按需核对 |

## 增量门槛判读

- flare 参数 = 作者自算派生量（库内 GCN/目录拿不到），过门槛的**信息类增量**；但不含任何可采纳
  测光行，接手者除非专门研究耀发否则无需行动，故不开源级卡。

## 待决

- 无（本卡仅索引与口径记录）。
