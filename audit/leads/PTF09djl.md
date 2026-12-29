# 线索：PTF09djl（Arcavi+2014 表 2 机读表 100 行）

- source_id: PTF09djl
- status: extracted
- paper: Arcavi+2014, ApJ 793, 38（DOI 10.1088/0004-637X/793/1/38）表 2 机读表（IOP content.cld.iop.org revision1/apj499825t2_mrt.txt，2026-12-29 下载，sha256 5e2c1f01899c5fc301f08a2d6c5e6e99f368d9a6f2bb36e25e7ac831b4c79e2e）；另表 1/3/4/5/6/7（见 papers/arcavi2014.md）
- pr: #2497
- helper: Rusty-Harpoon@Zcode(A)
- date: 2026-12-29

## 版本状态

- 表 2 机读表与 PTF09ge 审核 PR #2497 所用为**同一文件**（逐字节同 sha256）；本卡行数为提出者
  在审核该文件时对全部 6 个源逐行列解析的副产品（不是转抄他人数字）。
- 文献级索引卡：`audit/leads/papers/arcavi2014.md`。

## 库内现状（2026-12-29 实查）

- `info/PTF09djl.json` 在：z=0.184、T0=2009-07-24T00:00:00Z、tag=[tde]、无 `extra_data.audit`；
  **无 lc 文件**；comment 自述「仅基础元数据，光变待补」→ 本表为**直接可采纳增量**。

## 原文口径（与 PTF09ge 行同构，原样记录，未做换算）

- MRT 列（byte-by-byte 表头实录）：1-9 Name、11-13 Tel、15 Filter、17-27 JD（F11.3，d）、
  29 `l_mag`（Upper 3σ non-detection limit flag on mag）、30-36 mag（F7.4）、38-47 e_mag（F10.8）。
- **PTF09djl 共 100 行**（MRT 行序）：P48 r×39、P60 g×16、P60 r×39、P60 i×6；
  上限 81 行（l_mag=`>`，有 mag 无 e_mag）＋探测 19 行（全部带 e_mag）；mag 19.5966–22.4561；
  JD 2454964.790–2455442.742（0.001 d 粒度，单历元起点/中点未说明）。
- **哨兵逐行判读：0 行**——无 mag≤0 或 ≥99 的值，无空 mag，上限行均有正限值（可入行数＝100/100，
  其中 81 行 upperlimit=y 照录星等限值、19 行探测）。
- 表 1 09djl 行：Type=H、α=16:33:55.94、δ=+30:14:16.3、z=0.184、Discovery 2009 Jul 24、
  mR=20.76±0.10、Peak MR=−20.20±0.10、ND=0.8（宿主中心判定，与库内 T0=2009-07-24 同源自洽）。
- 表 5（X 射线，范围外仅备查）：ROSAT 0.1–2.5 keV（7/1990–2/1991）<6.28×10⁴³ erg/s、
  Swift XRT 0.3–10 keV（3/2014–4/2014）<1.91×10⁴³ erg/s。
- band 映射先例（同一文件 PTF09ge 行，PR #2497 行注留证）：P48 r→`R`（正文 §2.1『in the R and g
  bands using P48』→ Mould R）、P48/P60 g→`g`、P60 r→`r`、P60 i→`i`；AB 系统（§2.1）；
  银消改正已做（§2.1 Schlafly & Finkbeiner 2011 经 NED）；P48/P60 差分影像 PSF 测光（宿主扣除）。

## 已核对 / 未核对

- 已核对：100 行逐行列解析（Tel/Filter/JD/旗标/mag/e_mag）、上限/探测行数 81/19、哨兵 0、
  银消与定标声明实录（同 PTF09ge 佐证串，arcavi2014_vor.txt L294-305）。
- 未核对：未提取入库（他源，一源一 PR）、未做任何换算/去重、未对库内 z=0.184 与表 1 做深核
  （数值同，来源引用留接手者审核）。

## 增量判读

- **100 行全部可采纳**（0 哨兵、0 口径障碍；band 键 R/g/r/i 均为 filters.json 既有键；
  时间锚=表 1 Discovery Date，与库内 T0 同值）。接手者按 PTF09ge PR #2497 同法
  （build_lc.py 的 MRT 列解析＋Decimal 换算模式）消费即可。
