# 文献索引：Roming+2017（Swift/UVOT GRB Afterglow Catalog 第二版，HLSP uvotgrb）

- paper_key: roming2017
- paper: Roming et al. 2017, ApJS 228, 13（DOI 10.3847/1538-4365/228/2/13；arXiv:1701.03713；MAST HLSP：https://archive.stsci.edu/prepds/uvotgrb/）
- date: 2026-11-03
- helper: Rusty-Harpoon@zcode
- sources: GRB050319A,GRB050406A,GRB050416B,GRB050525A,GRB050712,GRB050721,GRB050726,GRB050730A,GRB050801A,GRB050802A,GRB050815,GRB050827,GRB050908A,GRB051021A,GRB051117A,GRB060111B,GRB060203,GRB060313,GRB060403,GRB060418A,GRB060428B,GRB060507,GRB060510A,GRB060512A,GRB060526A,GRB060605A,GRB060607A,GRB060708A,GRB060804,GRB060813,GRB060912A,GRB061019,GRB061021A,GRB061025,GRB061121A,GRB070125A,GRB070318A,GRB070420,GRB070429A,GRB070508,GRB070518,GRB070616,GRB070628,GRB071112C,GRB071118,GRB080212,GRB080303,GRB080319D,GRB080328,GRB080330A,GRB080413B,GRB080430A,GRB080506,GRB080507,GRB080514B,GRB080625,GRB080703,GRB080714,GRB080721A,GRB080810A,GRB080916B,GRB080928A,GRB081007A,GRB081008A,GRB081011,GRB081029A,GRB081121A,GRB081126,GRB081127,GRB081203A,GRB081203B,GRB081204,GRB081210A,GRB081221A,GRB081211A,GRB081222A,GRB090117A,GRB090123,GRB090401B,GRB090418A,GRB090419,GRB090424A,GRB090426,GRB090510A,GRB090915,GRB090926A,GRB090929B,GRB091018A,GRB091020A,GRB091221,GRB100111A,GRB100316B,GRB100316C,GRB100514A,GRB100522A,GRB100528A,GRB100802A,GRB100805A,GRB100906A,GRB101011A,GRB101017A,GRB101023A,GRB101024A,GRB101112A,GRB101117B,GRB101201A,GRB101204A,GRB101225A,GRB100213B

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
- 【2026-12-19 GRB081221A 审核补充】归一化目标随源而异（本源 NORM_TO=UVW1 而非 V）：FILTER≠NORM_TO 且 SCALE_FACT≠1.0 的行为按 NORM_TO 归一缩放的伪星等（本源 2 行 WHITE，SCALE_FACT=0.16497，已逐行 discard=y）；FILTER=NORM_TO（SCALE_FACT=1.0）行为真测光（本源 3 行 UVW1 保留）。另：经 Dainotti2024 转引的源 lc `reference` 写作「Dainotti2024;Roming2017」，全库扫描按「Roming et al. 2017, ApJS, 228, 13 …」模式匹配时不会命中——核对转引源时应加该形态。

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
- sources: GRB050319A,GRB050406A,GRB050416B,GRB050525A,GRB050712,GRB050721,GRB050726,GRB050730A,GRB050801A,GRB050802A,GRB050815,GRB050827,GRB050908A,GRB051021A,GRB051117A,GRB060111B,GRB060203,GRB060313,GRB060403,GRB060418A,GRB060428B,GRB060507,GRB060510A,GRB060512A,GRB060526A,GRB060605A,GRB060607A,GRB060708A,GRB060804,GRB060813,GRB060912A,GRB061019,GRB061021A,GRB061025,GRB061121A,GRB070125A,GRB070318A,GRB070420,GRB070429A,GRB070508,GRB070518,GRB070616,GRB070628,GRB071112C,GRB071118,GRB080212,GRB080303,GRB080319D,GRB080328,GRB080330A,GRB080413B,GRB080430A,GRB080506,GRB080507,GRB080514B,GRB080625,GRB080703,GRB080714,GRB080721A,GRB080810A,GRB080916B,GRB080928A,GRB081007A,GRB081008A,GRB081011,GRB081029A,GRB081121A,GRB081126,GRB081127,GRB081203A,GRB081203B,GRB081204,GRB081210A,GRB081211A,GRB081222A,GRB090117A,GRB090123,GRB090401B,GRB090418A,GRB090419,GRB090424A,GRB090426,GRB090510A,GRB090915,GRB090926A,GRB090929B,GRB091018A,GRB091020A,GRB091221,GRB100111A,GRB100316B,GRB100316C,GRB100514A,GRB100522A,GRB100528A,GRB100802A,GRB100805A,GRB100906A,GRB101011A,GRB101017A,GRB101023A,GRB101024A,GRB101112A,GRB101117B,GRB101201A,GRB101204A,GRB101225A
- 【2026-12-19 GRB101117B 审核补充】image-event 库的 `TSINCE_BUR = TSTART − TRIGTIME` 且
  `TIME = TSTART + TELAPSE/2`（论文 Table 4 col 10/11），其中 TRIGTIME 取**整秒 MET**（本例
  311714003.0＝19:13:23.000 UT），而 BAT 官方目录亚秒触发为 .925160 s——image-event/noc-db 的
  「触发后秒」均带整秒截断口径，接手者按本库亚秒 T0 重算 mjd 时全表统一平移 δ（本例 +0.925160 s），
  不要逐行混用两种历元。`MAG_LIM` 为 **Nσ 限值**（Table 4 col 55/56；论文 col 56 称「库默认
  N=2.0」，但 GRB101117B 交付文件 154 行中 67 行 `MAG_LIM_SIG=3.0`、87 行为 2.0——**逐行实读
  为准，勿按论文默认值一刀切**，与 GCN 常用的 3σ 上限口径混用时尤须注意）；`MAG=99.00` 为
  未探测哨兵（col 51）、`NSIGMA` 为探测显著度（col 71，float32 实值，勿以 1 位小数舍入值作
  ≥2σ 判定——GRB101117B 有 1.99/1.95 两行舍入后假越界）。
| 其余 101 源 | 同一 noc-db / image-event-3db/5db | 无 | mention-only | 同口径判读；接手者直接下载 HLSP FITS 逐值核对 |
| GRB101117B | noc-db.fits（OBJECT='GRB101117B' 52 行：WHITE 22/U 15/B 3/V 12）＋ image-event-3db 154 行 | 无（已随 PR #2090 审核，2026-12-19） | extracted（52/52 行 time/MAG/MAG_ERR/NORM_TO/SCALE_FACT 逐值核对；image-event 154 行全部过目） | 本源 NORM_TO=V：V 12 行（SCALE_FACT=1）真星等保留；WHITE/U/B 40 行 SCALE_FACT=0.27641878/1.9163637/0.4043216 伪星等→discard=y（同「关键口径」节）。**与 GRB100316B 不同点**：non-V 行弃用后 white/u/b 无真星等留存（GCN 11420 仅 6 历元）→自 image-event-3db（3″ 孔径）补录 125 行真星等（WHITE 23/U 46/B 13/UVW1 11/UVM2 11/UVW2 16 全部；NSIGMA≥2 探测 39〔按文件 float32 实值，1.99/1.95 两行 <2σ 按上限入库〕；NSIGMA<2 或 MAG=99 按 MAG_LIM 上限入库 86〔MAG_LIM_SIG 逐行实值：2σ 62＋3σ 24〕）＋V 5 行（slew 段 QUALITY flag 1 行 discard=y＋NOC 共加窗未覆盖 4 行）；其余 29 个 V bin 已被 NOC V 共加覆盖不重复入库。另核 GCN 11411/11420（FC 白光 >20.4→17.81±0.08 版本链；11420 表 9 行全部入库，uvw1/uvm2/uvw2 三个 coadd 3σ 深限窗口内逐 bin 2σ 限值均浅于 coadd 限→保留）与 GCN 11421 GROND（telescope 补 MPG/ESO 2.2m、窗口中点口径） |
| GRB100213B | noc-db 0 行；image-event-3db 37 行（60 行 OBJECT='GRB100213' 块内 TRIGTIME=287794714.0 的 37 行；同块另 23 行为 GRB100213A，TRIGTIME=287792868）；image-event-5db 37 行；grb-cat 1 行 | 无（PR #2694 2027-01-01 fsy@qoder 审毕） | extracted（PR #2694：3db 37 行逐行核对；其中首轨 13 行（T+157.7–5722.4 s）与 GCN 10421 UVOT 官方 3σ 表 7 行为同批曝光（窗口/曝光逐一吻合：white 158–4654 Exp273=76.07+196.62 s、v 3430–5065 Exp393=196.61+196.63 s、m2 3634–5269 Exp393、w1 3840–5475 Exp393、u 4044–5679 Exp393、b 4250–5722 Exp233=196.63+36.86 s、w2 4660–4860 Exp197），按 GRB060306/GRB060202 先例采纳 GCN 10421 官方 3σ 表 7 行入库、3db 首轨 13 行不重复入库；其余 24 行（首帧 11.34 s V 曝光 + 第 2–8 轨 T+50973–346293 s，无 GCN 表覆盖）按 2σ 限值列 MAG_LIM 逐曝光入库；5db 同曝光 5″ 孔径 37 行不混用） | 已提取 24 行入库（upperlimit=y，flux_density=MAG_LIM，MAG_LIM_SIG=2.0、全部 NSIGMA<2σ，次阈强制测光 MAG±MAG_ERR 写入行 comment；time=TIME列−官方 BAT 触发 MET 287794719.744，time_err=EXPOSURE/2）；grb-cat FRST/PEAK 为 5db 5″ 孔径形式值 V 20.08±2.39（NSIGMA=0.41，TSTART 143.6 s），未入库 |
> 【2027-01-01 GRB100213B 审核补充（fsy@qoder，PR #2694）】image-event 的 `TRIGTIME` 列**不等于**官方 BAT 触发 MET 的整秒：本源 TRIGTIME=287794714.0，而 Swift/BAT 官方 batgrbproduct 通告页 BAT Trigger Time=287794719.744 MET（UTC 2010-02-13T22:58:34.216240，includes UTCF correction），差 **5.744 s**（5 s + UTCF 0.744 s，不是单纯亚秒截断）。以官方触发 MET 换算的 HLSP 曝光窗口与 GCN 10421 UVOT 表 T_start/T_stop 全部 7 个滤光片逐一吻合（white 157.66–4654.16 vs 158–4654；v 3429.76–5064.86 vs 3430–5065 等），直接减 TRIGTIME 则全部偏晚 5.744 s；GCN 10412 finding chart 起点 157 s 亦与 157.66 s 吻合（GCN 10421 取整 158 s）。接手者须以官方 BAT 触发 MET 为零点：time = 表列 TIME（MET）− trigger MET，勿直接 TIME−TRIGTIME。另本源 3db 首行（V, 11.34 s, T+137.86–149.36 s）为 GCN 未列的早期曝光，2σ MAG_LIM=18.46（NSIGMA=0.10）。
