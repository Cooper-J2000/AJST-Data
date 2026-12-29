# 线索：PS1-10jh（Jiang+2021 表 2 W1/W2 3σ 上限对，无历元）

- source_id: PS1-10jh
- status: extracted
- paper: Jiang+2021, ApJ 911, 31（DOI 10.3847/1538-4357/abe772）表 2（VoR PDF 页 7 逐值实录，downloads/jiang21_vor.txt L409；全文提取件同目录）；另 Arcavi+2014 表 6/7（宿主质量、谱线宽，见 papers/arcavi2014.md）
- pr: #2497
- helper: Rusty-Harpoon@Zcode(A)
- date: 2026-12-29

## 版本状态

- VoR PDF 已取并核对（jiang2021_vor.pdf，10 pp）。
- 文献级索引卡：`audit/leads/papers/jiang2021.md`。

## 库内现状（2026-12-29 实查）

- `info/PS1-10jh.json` 在：z=0.17、T0=2010-06-17T16:19:12Z、tag=[tde]、无 `extra_data.audit`；
  **无 lc 文件**；comment 自述「仅基础元数据，光变待补」。

## 原文口径（原样记录，未做换算）

- 表 2 行（逐值实录）：`4 PS1-10jh L <0.015 <0.034 <42.04 <41.77 LL`
  ——Days 列为 `L`（『3σ upper limits are given for TDEs showing <3σ detections at all epochs』，
  表 2 注实录）：全历元均 <3σ，故只给**单行 W1/W2 3σ 流量上限**（W1<0.015 mJy、W2<0.034 mJy），
  **无历元 Days、无时间锚**；列 6/7 为对应光度上限。
- 表 1 行：`4 PS1-10jh L 16:09:28.28 +53:40:24.1 0.1696 55393 - …`（z=0.1696、MJDpeak=55393；
  库内 z 存 0.17——数值一致性核对留接手者）。
- 基线口径（§2.2 实录）：TDE before 2013 取『at least 1500 days after optical peak』宿主基线
  （PS1-10jh 为 2010 年事件，适用此支）。

## 已核对 / 未核对

- 已核对：表 2 行逐值实录、Days=`L` 的含义（表 2 注）、表 1 行、库内 info 字段。
- 未核对：未提取入库、未做任何换算、未核其他文献对 PS1-10jh 的测光（Gezari+2012 等不在
  本卡范围）。

## 增量判读

- 增量为 **1 行 2 值**（W1/W2 3σ 流量上限，差分像测量、GCN/目录检索拿不到），
  **但无历元时间锚**——§3.3『有明确时间锚点才入库』门槛不过：接手者若采需先从原文/档案
  补时间锚，否则仅备查登记。判读=线索成立、入库受限，接手者自核。
