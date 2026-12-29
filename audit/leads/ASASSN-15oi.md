# 线索：ASASSN-15oi（Jiang+2021 表 2 IR echo 2 历元 4 值）

- source_id: ASASSN-15oi
- status: extracted
- paper: Jiang+2021, ApJ 911, 31（DOI 10.3847/1538-4357/abe772）表 2（VoR PDF 页 7 逐值实录，downloads/jiang21_vor.txt L428-429；全文提取件同目录）
- pr: #2497
- helper: Rusty-Harpoon@Zcode(A)
- date: 2026-12-29

## 版本状态

- VoR PDF 已取并核对（jiang2021_vor.pdf，10 pp）；本卡数值为提出者审 PTF09ge（同表 2 行）
  时对全表逐行实录的副产品。
- 文献级索引卡：`audit/leads/papers/jiang2021.md`。

## 库内现状（2026-12-29 实查）

- `info/ASASSN-15oi.json` 在：z=0.0484、T0=2015-08-14T04:48:00Z、tag=[tde]、无 `extra_data.audit`；
  **无 lc 文件**；comment 自述「仅基础元数据，光变待补」→ 本表为**直接可采纳增量**。

## 原文口径（原样记录，未做换算）

- 表 2 行（逐值实录）：
  - `9 ASASSN-15oi 245 0.045 ± 0.014 0.041 ± 0.021 41.34 ± 0.14 41.17 ± 0.23 41.28 ± 1.31 985 ± 707`
  - `9 ASASSN-15oi 752 0.043 ± 0.014 0.087 ± 0.023 41.33 ± 0.14 41.50 ± 0.11 41.63 ± 0.58 654 ± 148`
- 列义（表 2 注实录）：列 3 Days=『Rest-frame days since the optical peak』、列 4/5 fW1/fW2（mJy）、
  列 6/7 logLW1/logLW2、列 8/9 拟合尘埃参数；『The contribution from the UV-optical components has
  been subtracted off during the fitting. Only the epochs with 3σ detection are presented』
  → 本源 2 历元 4 值（2 历元 × W1/W2）均为带误差测量值（探测），无 `<` 限值行。
- 时间锚：表 1 行 `8 ASASSN-15oi … 0.0484 57178*`（MJDpeak=57178，星号=首探测时刻）；z=0.0484
  （表 1）与库内一致；换算式留接手者（同表 PTF09ge 行的公式先例见 PR #2497 行注：
  mjd=MJDpeak+Days×(1+z)、time=(mjd−T0)×86400）。
- 基线口径（§2.2 实录）：TDE after 2013 取『at least 180 days before the optical peak』宿主基线
  （15oi 为 2015 年事件，适用此支）；差分像 PSF 测光（hotpants/unWISE PSF，§2.2 脚注实录）。
- 表 1/表 2 的 Lbb 等派生列取自 van Velzen+2020（表 1 注实录）；§3.2 提及 Mockler+2019 对本源
  做过模型拟合（转引备查）。

## 已核对 / 未核对

- 已核对：表 2 两行逐值实录（fW1/fW2/误差）、Days 历元 245/752、表 1 MJDpeak/z、库内 info 字段。
- 未核对：未提取入库（他源，一源一 PR）、未做历元换算/去重、未核库内 T0（2015-08-14）与
  MJDpeak 57178 的关系（接手者审核动作）。

## 增量判读

- **4 行可采纳**（2 历元 × W1/W2，带误差探测值；库内零测光，WISE 中红外差分流量为 GCN/目录
  检索拿不到的自算值）。band 键 wise-w1/wise-w2 均为 filters.json 既有键；接手者需按
  §3.3 自定时间锚口径（表 1 自身量 MJDpeak+Days 即足）。
