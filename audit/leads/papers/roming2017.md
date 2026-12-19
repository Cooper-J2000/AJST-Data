# 文献索引：Roming+2017（Swift/UVOT GRB Afterglow Catalog 第二版，HLSP uvotgrb）

- paper_key: roming2017
- paper: Roming et al. 2017, ApJS 228, 13（DOI 10.3847/1538-4365/228/2/13；arXiv:1701.03713；MAST HLSP：https://archive.stsci.edu/prepds/uvotgrb/）
- date: 2026-11-03
- helper: Rusty-Harpoon@zcode
- sources: GRB050319A,GRB050406A,GRB050416B,GRB050525A,GRB050712,GRB050721,GRB050726,GRB050730A,GRB050801A,GRB050802A,GRB050815,GRB050827,GRB050908A,GRB051021A,GRB051117A,GRB060111B,GRB060203,GRB060313,GRB060403,GRB060418A,GRB060428B,GRB060507,GRB060510A,GRB060512A,GRB060526A,GRB060605A,GRB060607A,GRB060708A,GRB060804,GRB060813,GRB060912A,GRB061019,GRB061021A,GRB061025,GRB061121A,GRB070125A,GRB070318A,GRB070420,GRB070429A,GRB070508,GRB070518,GRB070616,GRB070628,GRB071112C,GRB071118,GRB080212,GRB080303,GRB080319D,GRB080328,GRB080330A,GRB080413B,GRB080430A,GRB080506,GRB080507,GRB080514B,GRB080625,GRB080703,GRB080714,GRB080721A,GRB080810A,GRB080916B,GRB080928A,GRB081007A,GRB081008A,GRB081011,GRB081029A,GRB081121A,GRB081126,GRB081127,GRB081203A,GRB081203B,GRB081204,GRB081210A,GRB081211A,GRB081222A,GRB090117A,GRB090123,GRB090401B,GRB090418A,GRB090419,GRB090424A,GRB090426,GRB090510A,GRB090915,GRB090926A,GRB090929B,GRB091018A,GRB091020A,GRB091221,GRB100111A,GRB100316B,GRB100316C,GRB100514A,GRB100522A,GRB100528A,GRB100802A,GRB100805A,GRB100906A,GRB101011A,GRB101017A,GRB101023A,GRB101024A,GRB101112A,GRB101117B,GRB101201A,GRB101204A,GRB101225A

## 为什么是文献级卡

该文（与 MAST HLSP `uvotgrb` 四个 FITS 库）是 Swift/UVOT GRB 余辉的**原始再处理目录**（538 暴 /
120,000+ 次观测，2005-01-17 至 2010-12-25），不是转引汇编：其逐次观测测光（`image-event-3db/5db`，
3″/5″ 孔径）与最优共加表（`noc-db`）只在此处发布。库内 106 个源以
`Roming et al. 2017, ApJS, 228, 13 (MAST HLSP uvotgrb, noc-db)` 形式直接引用（部分经 Dainotti2024 转引），
属**第 1 类来源**（已发表目录的机读表）。

关键口径（GRB090510A 实测核对，2026-11-03）：
- `noc-db.TIME` 与 `image-event-*.TSINCE_BUR` 均以 **Swift/BAT 触发时刻为历元**（`TRIGTIME` 列为 BAT MET）；
- `noc-db` 共加行 `TIME` 为曝光加权中点、`TSTART/TSTOP` 为窗口、`EXPOSURE` 为窗口内总曝光（time_err=EXPOSURE/2 的依据）；
- 星等系统为 UVOT Photometric System（Vega 惯例，Breeveld+2011）；
- 【2026-11-08 GRB081222A 审核补充】noc-db 的 MAG 列为 **V 归一标度量**：MAG=17.89−2.5log10(RATE)（85/85 行实测恒为 17.89＝V 波段零点），而 RATE=(CSRC×SCALE_FACT)/EXPOSURE、SCALE_FACT 为「把该滤波片归一到 NORM_TO（本源为 V）」的因子（论文 Table NOCDD 第 9/11/19/20 列）——即仅 V 行（SCALE_FACT=1）的 MAG 是 UVOT 系统真星等，U/B/UVW1 等 non-V 行的 MAG 不是该滤波片真星等、只可作同滤波片内相对形状使用（Dainotti2024 目录继承同一口径，影响其全部 UVOT non-V 行）；本例与 GRB090510A 的 Vega 标注不冲突（数值按目录原样保留），但接手者做 SED/色匹配时须注意该口径；
- 3″/5″ 孔径值与 noc-db 共加值不同（不同孔径/共加口径），不得混用或互相去重。

## 涉及源一览

上表 106 个源按 lc `reference` 程序化统计（2026-11-03，全库扫描）。GROND/UVOT 之外的源判读同 GRB090510A：
`noc-db` 逐值核对即可，无需逐源另建卡。

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB090510A | noc-db.fits（OBJECT='GRB090510' 57 行） | 无（本卡即索引） | extracted（57 行已逐值核对并入本源 PR） | 原始目录数据：time 列=BAT 触发后秒，mjd 须按 T0+time 重算 |
| GRB081222A | noc-db.fits（OBJECT='GRB081222' 85 行：U 52/B 28/UVW1 3/V 2） | 无（随 PR #996 同批审核） | extracted（85/85 行 time/mag/mag_err 已逐值核对并入 PR #996，reference 改指本目录） | 原始目录数据；non-V 行 MAG 为 V 归一标度（见上方关键口径补充）；另 2 行 V 为 Dainotti MRT 未收录、直接取自 noc-db |
| GRB090418A | noc-db.fits（OBJECT='GRB090418' 51 行：U 36/B 5/V 10） | 无（随 PR #1027 同批审核） | extracted（51/51 行 time/mag/mag_err 逐值核对并入 PR #1027，reference 改指本目录；另核对 GCN 9149/9175——GCN 9149 称 FC u "starting 859 s" 与 GCN 9175 表 T+160–410 矛盾，noc-db 25 个 ~10 s 快照（165–415 s）证实 FC=T+160–410；GCN9175 块 11 行 bot 历元 +12891 s 已修正） | 原始目录数据；non-V 行 MAG 为 V 归一标度（U 行 SCALE_FACT=1.07749、B 行 0.57131，见上方关键口径） |
| GRB081126 | noc-db.fits（OBJECT='GRB081126' 105 行：WHITE 47/U 12/B 21/V 25，SCALE_FACT 0.25139/2.78164/0.86655/1.0，NORM_TO=V） | 无（随 PR #2157 同批审核） | extracted（2026-12-20 Rusty-Harpoon@Zcode：105/105 行 time/mag/mag_err 逐值核对，MD5 484c9d35b83165eccd8240c32592e065；time_err=(TSTOP−TSTART)/2 与库内一致） | 原始目录数据；本源 NORM_TO=V——V 25 行（SCALE_FACT=1）真 V 星等保留，WHITE/U/B 80 行为 V 归一伪星等→discard=y（行值按目录原样保留）；本源 noc-db 行 time 原样为 BAT 触发历元，mjd 随 T0 亚秒裁定（21:34:10.280820）重算 |
| 其余 103 源 | 同一 noc-db / image-event-3db/5db | 无 | mention-only | 同口径判读；接手者直接下载 HLSP FITS 逐值核对 |
| GRB100316B | noc-db.fits（OBJECT='GRB100316B' 38 行：WHITE 23/U 13/B 2） | 无（已随 PR #1587 审核，2026-12-11） | extracted（38/38 行 time/mag/mag_err/NORM_TO/SCALE_FACT 逐值核对） | 本源 NORM_TO=U（非 V）：U 13 行（SCALE_FACT=1）为真 u 星等（MAG=18.34−2.5lg(RATE)，Breeveld+2011 u 零点）已保留、reference 改指本目录；WHITE 23/B 2 行 SCALE_FACT=0.244/0.923 为归一化伪星等→discard=y（口径同上「关键口径」节，NORM_TO 视暴而异）；另核 image-event 逐曝光库 242 行（早期全被 NOC 历元覆盖、晚期 ≥3σ 噪声级或 MAG=99 哨兵，无新历元→未入库） |

## 增量门槛判读

- 该目录本身即**最初来源**（非转引），库内行 `reference` 若仍是 `Dainotti2024;Roming2017` 链，接手审核时
  按各源审核改为 `Roming et al. 2017, ApJS, 228, 13 (MAST HLSP uvotgrb, noc-db)`（与 GRB090510A 同法）。
- noc-db 与 GCN 通告（如 GCN 9342 的 UVOT 精化分析）是**同一批观测的不同再处理**，数值不同不是错误，
  两套都保留、不去重（GRB090510A 先例）。

## 待决

- 无（本卡仅索引与口径记录）。
