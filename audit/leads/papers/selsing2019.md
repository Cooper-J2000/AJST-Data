# 文献索引：Selsing+2019（X-shooter GRB 余辉 legacy 样本，XS-GRB）
- paper_key: selsing2019
- paper: Selsing, J., Malesani, D., Goldoni, P., Fynbo, J. P. U., Krühler, T., Antonelli, L. A., et al., 2019, A&A 623, A92（DOI 10.1051/0004-6361/201832835；arXiv:1802.07727）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB090809A,GRB090926A,GRB100205A,GRB100219A,GRB100316B,GRB100316D,GRB100418A,GRB100424A,GRB100425A,GRB100615A,GRB100621A,GRB100625A,GRB100724A,GRB100728B,GRB100814A,GRB100816A,GRB100901A,GRB101219A,GRB101219B,GRB110128A,GRB110407A,GRB110709B,GRB110715A,GRB110721A,GRB110808A,GRB110818A,GRB111005A,GRB111008A,GRB111107A,GRB111117A,GRB111123A,GRB111129A,GRB111209A,GRB111211A,GRB111228A,GRB120118B,GRB120119A,GRB120211A,GRB120224A,GRB120311A,GRB120327A,GRB120404A,GRB120422A,GRB120712A,GRB120714B,GRB120716A,GRB120722A,GRB120805A,GRB120815A,GRB120909A,GRB120923A,GRB121024A,GRB121027A,GRB121201A,GRB121229A,GRB130131B,GRB130408A,GRB130418A,GRB130427A,GRB130427B,GRB130603B,GRB130606A,GRB130612A,GRB130615A,GRB130701A,GRB130925A,GRB131011A,GRB131030A,GRB131103A,GRB131105A,GRB131117A,GRB131231A,GRB140114A,GRB140213A,GRB140301A,GRB140311A,GRB140430A,GRB140506A,GRB140515A,GRB140614A,GRB140622A,GRB141028A,GRB141031A,GRB141109A,GRB150206A,GRB150301B,GRB150403A,GRB150423A,GRB150428A,GRB150514A,GRB150518A,GRB150616A,GRB150727A,GRB150821A,GRB150910A,GRB150915A,GRB151021A,GRB151027B,GRB151029A,GRB151031A,GRB160117B,GRB160203A,GRB160228A,GRB160303A,GRB160314A,GRB160410A,GRB160425A,GRB160625B,GRB160804A,GRB161001A,GRB161007A,GRB161014A,GRB161023A,GRB161117A,GRB161219B,GRB170113A,GRB170202A
## 为什么是文献级卡
该文发布 X-shooter 余辉谱 legacy 样本（103 个暴、97% 有红移，2009-03 至 2017-03），每个暴在附录 B.x
有一节（红移/吸收线/注记），表 1 给观测日期、曝光、∆t（触发后光谱起始）、acquisition 星等（R 带，approximate）、
红移。库内 100 余源被覆盖——其**谱红移是各源 redshift/redshift_type 的 VoR 级确认或精化来源**，
acquisition 星等与 GCN 快报同测（可互证）。GRB100316B 审核时实读全文（PR #1587），建本卡索引。
## 版本状态
arXiv:1802.07727v1（2018-02-23）PDF 全文实取核对；VoR（A&A 623, A92）aanda.org 403（DataDome），
已登记 `audit/unverified.tsv`（status=substituted）。表 1、附录 B.x 红移以 arXiv v1 为准。
## 涉及源一览
| 源 | 表号/节 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 117 源（上列 sources） | 表 1＋附录 B.x 对应节 | 无 | mention-only | 表 1 的 Magacq/∆t/红移与附录 B.x 谱节为**转引或自有谱的汇编**；接手者按各自源核对 z（红移确认/精化）与 acquisition 星等（与 GCN 快报互证） |
| GRB100316B | 表 1、附录 B.9 | 无（已随 PR #1587 审核） | extracted | z=1.180（吸收线谱，App B.9 明示为 GCN 10495 同数据）；Magacq=18.2 与 GCN 10495 获取图 R=18.2 同值互证；∆t=0.7 hr |
## 名称映射备注
论文表 1 部分行名带小写脚注字母（GRB090313a/090530a/090809a、GRB090926Aa）或无后缀（GRB091018/091127），
按 Swift 官方名映射到库内 `GRB090809A`/`GRB090926A`/`GRB091018A`/`GRB091127A`（红移逐一比对确认：2.737/2.106/0.971/0.490）。
真库外仅 `GRB 090313`、`GRB 090530` 两暴（库内无对应条目；未开 new-source Issue，2009 年早期 X-shooter ToO 暴、
红移/谱证据见论文附录 B.1/B.2，如需建源由维护者裁定）。
## 增量门槛判读
- 对上列源：本文的价值在**谱红移确认**（`redshift_type=spec` 的 VoR 级依据）与 acquisition 星等互证；
  逐点测光本文不发表（光谱产品另见论文数据发布）。接手者若其源红移目前仅 GCN 级，本文附录节可作
  `redshift_ref` 的正式文献候选（增量判据 3）。
## 待决
- 无（本卡仅索引；GRB090313/GRB090530 是否建源由维护者裁定）。
# 文献索引：Selsing+2019（X-shooter GRB afterglow legacy sample，XS-GRB）
- paper: Selsing+2019, A&A 623, A92（DOI 10.1051/0004-6361/201832835；HAL VoR：https://hal.science/hal-01724902/file/aa32835-18.pdf）
- sources: GRB090313A, GRB090530A, GRB090809A, GRB090926A, GRB091018A, GRB091127A, GRB100205A, GRB100219A, GRB100316B, GRB100316D, GRB100418A, GRB100424A, GRB100425A, GRB100615A, GRB100621A, GRB100625A, GRB100724A, GRB100728B, GRB100814A, GRB100816A, GRB100901A, GRB101219A, GRB101219B, GRB110128A, GRB110407A, GRB110709B, GRB110715A, GRB110721A, GRB110808A, GRB110818A, GRB111005A, GRB111008A, GRB111107A, GRB111117A, GRB111123A, GRB111129A, GRB111209A, GRB111211A, GRB111228A, GRB120118B, GRB120119A, GRB120211A, GRB120224A, GRB120311A, GRB120327A, GRB120404A, GRB120422A, GRB120712A, GRB120714B, GRB120716A, GRB120722A, GRB120805A, GRB120815A, GRB120909A, GRB120923A, GRB121024A, GRB121027A, GRB121201A, GRB121229A, GRB130131B, GRB130408A, GRB130418A, GRB130427A, GRB130427B, GRB130603B, GRB130606A, GRB130612A, GRB130615A, GRB130701A, GRB130925A, GRB131011A, GRB131030A, GRB131103A, GRB131105A, GRB131117A, GRB131231A, GRB140114A, GRB140213A, GRB140301A, GRB140311A, GRB140430A, GRB140506A, GRB140515A, GRB140614A, GRB140622A, GRB141028A, GRB141031A, GRB141109A, GRB150206A, GRB150301B, GRB150403A, GRB150423A, GRB150428A, GRB150514A, GRB150518A, GRB150616A, GRB150727A, GRB150821A, GRB150910A, GRB150915A, GRB151021A, GRB151027B, GRB151029A, GRB151031A, GRB160117B, GRB160203A, GRB160228A, GRB160303A, GRB160314A, GRB160410A, GRB160425A, GRB160625B, GRB160804A, GRB161001A, GRB161007A, GRB161014A, GRB161023A, GRB161117A, GRB161219B, GRB170113A, GRB170202A
该文是 XS-GRB 巡天（VLT/X-shooter，2009–2017）的正式数据释放：正文自述「spectroscopic
observations of 103 individual GRBs observed within 48 hours of the GRB trigger」＋均匀选样 93
条余辉谱；附录 Table A.1 给出全部观测日志（140 数据行 / 121 个不同 GRB，含多历元与 footnote c
的晚期宿主谱观测），附录 C 给出逐暴谱图。经 `pdftotext -layout` 程序化提取 Table A.1 的 GRB
编号（去掉 footnote 小写字母 a–f 与 `-N` 多历元后缀、无字母编号按 `GRB<6位>`/`GRB<6位>A`
双候选归一）并与库内 `info/` 比对：121/121 全部库内已存在（0 库外），远超文献级卡门槛，
建本卡做索引。
表号说明：Table A.1 列＝GRB / Obs date / Exptime(UVB/VIS/NIR, ks) / Slit width / Airmass /
Seeing / Δt(h) / Magacq / Redshift / Notes；Notes 列 C.x 指附录 C 逐暴谱节。footnote：a=非统计
样本、b=宿主光主导、c=爆发后很久所取宿主谱、d=RRM 观测、e=ADC 故障、f=短暴。本卡只做索引，
不含可采纳数值。
| 源 | 表号 | 源级卡 | status | 增量判读 |
| GRB090313A | Table A.1（Notes C.1） | 无（待各源认领） | reviewed | Magacq 21.6（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.1 宿主/余辉谱 → 接手时判读 |
| GRB090530A | Table A.1（Notes C.2） | 无（待各源认领） | reviewed | Magacq 22（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.2 宿主/余辉谱 → 接手时判读 |
| GRB090809A | Table A.1（Notes C.3） | 无（待各源认领） | free | Magacq 21（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.3 宿主/余辉谱 → 接手时判读 |
| GRB090926A | Table A.1（Notes C.4） | 有（leads/GRB090926A.md） | free | Magacq 17.9（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.4 宿主/余辉谱 → 接手时判读 |
| GRB091018A | Table A.1（Notes C.5；VoR/HAL 镜像；arXiv v1 作 Table 1/Appendix B.5） | 无（待各源认领） | reviewed（随 PR #2681 审核） | 已随 PR #2681 核对：仅取 z=0.971 入 info redshift_ref（三版本一致）；Magacq 19.1 为 acquisition 近似值，同 acquisition 精确测光见 Wiersema+2012 Table 3 X-shooter R=18.91±0.02@0.131725 d，不重复补行；表内 Δt 三版本互异（VoR 22 h、arXiv v1 PDF 10.2 h、e-print TeX 3.5 h，曝光 7.2/7.2/7.2 vs 2.4/2.4/2.4 ks），接手者以打开版本为准 |
| GRB091127A | Table A.1（Notes C.6） | 无（待各源认领） | free | Magacq 21.2（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.6 宿主/余辉谱 → 接手时判读 |
| GRB100205A | Table A.1（Notes C.7） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.7 宿主/余辉谱 → 接手时判读 |
| GRB100219A | Table A.1（Notes C.8） | 无（待各源认领） | free | Magacq 23（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.8 宿主/余辉谱 → 接手时判读 |
| GRB100316B | Table A.1（Notes C.9） | 无（待各源认领） | free | Magacq 18.2（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.9 宿主/余辉谱 → 接手时判读 |
| GRB100316D | Table A.1（Notes C.10）（4 行历元） | 无（待各源认领） | free | Magacq 19.9、20.2、21.5（4 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.10 宿主/余辉谱 → 接手时判读 |
| GRB100418A | Table A.1（Notes C.11）（3 行历元） | 无（待各源认领） | free | Magacq 18.1、19.2、>24（3 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.11 宿主/余辉谱 → 接手时判读 |
| GRB100424A | Table A.1（Notes C.12） | 无（原 Vielfaure 源级卡 leads/GRB100424A.md 已随 PR #1662 采纳后 git rm） | free（main）→ reviewed（本 PR #1662 已置 extra_data.audit） | **已随本 PR #1662 采纳**：Table A.1 行 Magacq=R>24〔footnote c=host，占位上限〕入 host_galaxy comment（非 lc 行）；C.12 宿主 X-shooter 谱为 GCN 14291 数据基础（A.1 z=2.465 与正式值 2.4656 一致，互证记 info comment）；articles[] 已登记 Selsing+2019（DOI） |
| GRB100425A | Table A.1（Notes C.13） | 无（待各源认领） | free | Magacq 20.6（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.13 宿主/余辉谱 → 接手时判读 |
| GRB100615A | Table A.1（Notes C.14） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.14 宿主/余辉谱 → 接手时判读 |
| GRB100621A | Table A.1（Notes C.15） | 无（待各源认领） | reviewed | Magacq 22（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.15 宿主/余辉谱 → 接手时判读 |
| GRB100625A | Table A.1（Notes C.16） | 有（leads/GRB100625A.md） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.16 宿主/余辉谱 → 接手时判读 |
| GRB100724A | Table A.1（Notes C.17） | 无（待各源认领） | reviewed | Magacq 19.52（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.17 宿主/余辉谱 → 接手时判读 |
| GRB100728B | Table A.1（Notes C.18） | 无（待各源认领） | free | Magacq 23（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.18 宿主/余辉谱 → 接手时判读 |
| GRB100814A | Table A.1（Notes C.19）（3 行历元） | 无（待各源认领） | free | Magacq 19、20（3 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.19 宿主/余辉谱 → 接手时判读 |
| GRB100816A | Table A.1（Notes C.20） | 无（待各源认领） | free | Magacq 21.6（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.20 宿主/余辉谱 → 接手时判读 |
| GRB100901A | Table A.1（Notes C.21） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.21 宿主/余辉谱 → 接手时判读 |
| GRB101219A | Table A.1（Notes C.22） | 有（leads/GRB101219A.md） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.22 宿主/余辉谱 → 接手时判读 |
| GRB101219B | Table A.1（Notes C.23）（3 行历元） | 无（待各源认领） | free | Magacq 20、22.7、>24（3 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.23 宿主/余辉谱 → 接手时判读 |
| GRB110128A | Table A.1（Notes C.24） | 无（待各源认领） | free | Magacq 22.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.24 宿主/余辉谱 → 接手时判读 |
| GRB110407A | Table A.1（Notes C.25） | 无（待各源认领） | reviewed | Magacq 23（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.25 宿主/余辉谱 → 接手时判读 |
| GRB110709B | Table A.1（Notes C.26） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.26 宿主/余辉谱 → 接手时判读 |
| GRB110715A | Table A.1（Notes C.27） | 无（待各源认领） | free | Magacq 18.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.27 宿主/余辉谱 → 接手时判读 |
| GRB110721A | Table A.1（Notes C.28） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.28 宿主/余辉谱 → 接手时判读 |
| GRB110808A | Table A.1（Notes C.29） | 无（待各源认领） | free | Magacq 21.2（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.29 宿主/余辉谱 → 接手时判读 |
| GRB110818A | Table A.1（Notes C.30） | 无（待各源认领） | free | Magacq 22.3（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.30 宿主/余辉谱 → 接手时判读 |
| GRB111005A | Table A.1（Notes C.31） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.31 宿主/余辉谱 → 接手时判读 |
| GRB111008A | Table A.1（Notes C.32）（2 行历元） | 无（待各源认领） | reviewed | Magacq 21、22（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.32 宿主/余辉谱 → 接手时判读 |
| GRB111107A | Table A.1（Notes C.33） | 无（待各源认领） | reviewed | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.33 宿主/余辉谱 → 接手时判读 |
| GRB111117A | Table A.1（Notes C.34） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.34 宿主/余辉谱 → 接手时判读 |
| GRB111123A | Table A.1（Notes C.35）（2 行历元） | 无（待各源认领） | reviewed | Magacq >24（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.35 宿主/余辉谱 → 接手时判读 |
| GRB111129A | Table A.1（Notes C.36） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.36 宿主/余辉谱 → 接手时判读 |
| GRB111209A | Table A.1（Notes C.37）（2 行历元） | 有（leads/GRB111209A.md） | free | Magacq 20.1、23（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.37 宿主/余辉谱 → 接手时判读 |
| GRB111211A | Table A.1（Notes C.38） | 无（待各源认领） | free | Magacq 19.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.38 宿主/余辉谱 → 接手时判读 |
| GRB111228A | Table A.1（Notes C.39） | 无（待各源认领） | free | Magacq 20.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.39 宿主/余辉谱 → 接手时判读 |
| GRB120118B | Table A.1（Notes C.40） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.40 宿主/余辉谱 → 接手时判读 |
| GRB120119A | Table A.1（Notes C.41）（3 行历元） | 无（待各源认领） | free | Magacq 17、20、>24（3 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.41 宿主/余辉谱 → 接手时判读 |
| GRB120211A | Table A.1（Notes C.42）（2 行历元） | 无（待各源认领） | reviewed | Magacq >24（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.42 宿主/余辉谱 → 接手时判读 |
| GRB120224A | Table A.1（Notes C.43） | 无（待各源认领） | reviewed | Magacq 22.3（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.43 宿主/余辉谱 → 接手时判读 |
| GRB120311A | Table A.1（Notes C.44） | 无（待各源认领） | reviewed | Magacq 21.6（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.44 宿主/余辉谱 → 接手时判读 |
| GRB120327A | Table A.1（Notes C.45）（2 行历元） | 无（待各源认领） | free | Magacq 18.8、22.5（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.45 宿主/余辉谱 → 接手时判读 |
| GRB120404A | Table A.1（Notes C.46） | 有（leads/GRB120404A.md） | free | Magacq 21.3（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.46 宿主/余辉谱 → 接手时判读 |
| GRB120422A | Table A.1（Notes C.47） | 无（待各源认领） | free | Magacq 22（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.47 宿主/余辉谱 → 接手时判读 |
| GRB120712A | Table A.1（Notes C.48） | 无（待各源认领） | free | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.48 宿主/余辉谱 → 接手时判读 |
| GRB120714B | Table A.1（Notes C.49） | 无（待各源认领） | reviewed | Magacq 22.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.49 宿主/余辉谱 → 接手时判读 |
| GRB120716A | Table A.1（Notes C.50） | 无（待各源认领） | free | Magacq 20.9（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.50 宿主/余辉谱 → 接手时判读 |
| GRB120722A | Table A.1（Notes C.51） | 无（待各源认领） | free | Magacq 23.6（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.51 宿主/余辉谱 → 接手时判读 |
| GRB120805A | Table A.1（Notes C.52） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.52 宿主/余辉谱 → 接手时判读 |
| GRB120815A | Table A.1（Notes C.53） | 无（待各源认领） | free | Magacq 18.9（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.53 宿主/余辉谱 → 接手时判读 |
| GRB120909A | Table A.1（Notes C.54） | 无（待各源认领） | reviewed | Magacq 21（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.54 宿主/余辉谱 → 接手时判读 |
| GRB120923A | Table A.1（Notes C.55） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.55 宿主/余辉谱 → 接手时判读 |
| GRB121024A | Table A.1（Notes C.56） | 无（待各源认领） | free | Magacq 20（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.56 宿主/余辉谱 → 接手时判读 |
| GRB121027A | Table A.1（Notes C.57） | 无（待各源认领） | free | Magacq 21.15（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.57 宿主/余辉谱 → 接手时判读 |
| GRB121201A | Table A.1（Notes C.58） | 无（待各源认领） | reviewed | Magacq 23（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.58 宿主/余辉谱 → 接手时判读 |
| GRB121229A | Table A.1（Notes C.59） | 无（待各源认领） | free | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.59 宿主/余辉谱 → 接手时判读 |
| GRB130131B | Table A.1（Notes C.60） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.60 宿主/余辉谱 → 接手时判读 |
| GRB130408A | Table A.1（Notes C.61） | 无（待各源认领） | free | Magacq 20（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.61 宿主/余辉谱 → 接手时判读 |
| GRB130418A | Table A.1（Notes C.62） | 无（待各源认领） | free | Magacq 18.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.62 宿主/余辉谱 → 接手时判读 |
| GRB130427A | Table A.1（Notes C.63） | 无（待各源认领） | reviewed | Magacq 19（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.63 宿主/余辉谱 → 接手时判读 |
| GRB130427B | Table A.1（Notes C.64） | 无（待各源认领） | free | Magacq 22.7（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.64 宿主/余辉谱 → 接手时判读 |
| GRB130603B | Table A.1（Notes C.65） | 有（leads/GRB130603B.md） | free | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.65 宿主/余辉谱 → 接手时判读 |
| GRB130606A | Table A.1（Notes C.66） | 无（待各源认领） | reviewed | Magacq 19（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.66 宿主/余辉谱 → 接手时判读 |
| GRB130612A | Table A.1（Notes C.67） | 无（待各源认领） | free | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.67 宿主/余辉谱 → 接手时判读 |
| GRB130615A | Table A.1（Notes C.68） | 无（待各源认领） | reviewed | Magacq 21（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.68 宿主/余辉谱 → 接手时判读 |
| GRB130701A | Table A.1（Notes C.69） | 无（待各源认领） | reviewed | Magacq 19.9（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.69 宿主/余辉谱 → 接手时判读 |
| GRB130925A | Table A.1（Notes C.70） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.70 宿主/余辉谱 → 接手时判读 |
| GRB131011A | Table A.1（Notes C.71） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.71 宿主/余辉谱 → 接手时判读 |
| GRB131030A | Table A.1（Notes C.72） | 有（leads/GRB131030A.md） | free | Magacq 18.0（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.72 宿主/余辉谱 → 接手时判读 |
| GRB131103A | Table A.1（Notes C.73） | 无（待各源认领） | free | Magacq 20.48（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.73 宿主/余辉谱 → 接手时判读 |
| GRB131105A | Table A.1（Notes C.74） | 无（待各源认领） | free | Magacq 22.4（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.74 宿主/余辉谱 → 接手时判读 |
| GRB131117A | Table A.1（Notes C.75） | 无（待各源认领） | free | Magacq 20（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.75 宿主/余辉谱 → 接手时判读 |
| GRB131231A | Table A.1（Notes C.76） | 无（待各源认领） | reviewed | Magacq 18.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.76 宿主/余辉谱 → 接手时判读 |
| GRB140114A | Table A.1（Notes C.77） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.77 宿主/余辉谱 → 接手时判读 |
| GRB140213A | Table A.1（Notes C.78） | 无（待各源认领） | free | Magacq 19.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.78 宿主/余辉谱 → 接手时判读 |
| GRB140301A | Table A.1（Notes C.79） | 无（待各源认领） | reviewed | Magacq 23.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.79 宿主/余辉谱 → 接手时判读 |
| GRB140311A | Table A.1（Notes C.80） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.80 宿主/余辉谱 → 接手时判读 |
| GRB140430A | Table A.1（Notes C.81） | 无（待各源认领） | reviewed | Magacq 19（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.81 宿主/余辉谱 → 接手时判读 |
| GRB140506A | Table A.1（Notes C.82）（2 行历元） | 无（待各源认领） | free | Magacq 20.9、>24（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.82 宿主/余辉谱 → 接手时判读 |
| GRB140515A | Table A.1（Notes C.83） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.83 宿主/余辉谱 → 接手时判读 |
| GRB140614A | Table A.1（Notes C.84） | 无（待各源认领） | free | Magacq 21.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.84 宿主/余辉谱 → 接手时判读 |
| GRB140622A | Table A.1（Notes C.85） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.85 宿主/余辉谱 → 接手时判读 |
| GRB141028A | Table A.1（Notes C.86） | 无（待各源认领） | reviewed | Magacq 20（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.86 宿主/余辉谱 → 接手时判读 |
| GRB141031A | Table A.1（Notes C.87；arXiv v1 为 Table 1＋附录 B.87） | 无（已随 PR #2098 审核） | extracted | Magacq >24（approximate R、日期级锚；该行 Δt=10912 hr 与 Obs Date 2015-01-29 原文内自相矛盾）判读为不入 lc，提 PR #2098 待决①；附录 B.87 晚时 host 谱（4×600 s，2015-01-29）z=na 已采信（2D 谱两源疑前景）；详录见 PR #2098 与 info comment |
| GRB141109A | Table A.1（Notes C.88）（2 行历元） | 无（待各源认领） | reviewed | Magacq 19.2、>24（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.88 宿主/余辉谱 → 接手时判读 |
| GRB150206A | Table A.1（Notes C.89） | 无（待各源认领） | free | Magacq 21.9（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.89 宿主/余辉谱 → 接手时判读 |
| GRB150301B | Table A.1（Notes C.90） | 有（leads/GRB150301B.md） | free | Magacq 21.0（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.90 宿主/余辉谱 → 接手时判读 |
| GRB150403A | Table A.1（Notes C.91） | 无（待各源认领） | reviewed | Magacq 19.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.91 宿主/余辉谱 → 接手时判读 |
| GRB150423A | Table A.1（Notes C.92） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.92 宿主/余辉谱 → 接手时判读 |
| GRB150428A | Table A.1（Notes C.93） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.93 宿主/余辉谱 → 接手时判读 |
| GRB150514A | Table A.1（Notes C.94） | 无（待各源认领） | reviewed | Magacq 19.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.94 宿主/余辉谱 → 接手时判读 |
| GRB150518A | Table A.1（Notes C.95） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.95 宿主/余辉谱 → 接手时判读 |
| GRB150616A | Table A.1（Notes C.96） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.96 宿主/余辉谱 → 接手时判读 |
| GRB150727A | Table A.1（Notes C.97） | 无（本卡随 PR #2180 更新行状态） | reviewed（PR #2180 已置 extra_data.audit） | **已随 PR #2180 采纳**：z=0.313（附录 B.97/C.97 与 GCN 18080 同值）已作 redshift_ref（redshift_type=spec）；Magacq 20.5、Δt=5.0 h 为 GCN 未载 acquisition 点，接手者可与 UVOT white 互证 |
| GRB150821A | Table A.1（Notes C.98） | 无（待各源认领） | reviewed | Magacq 16（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.98 宿主/余辉谱 → 接手时判读 |
| GRB150910A | Table A.1（Notes C.99） | 无（待各源认领） | free | Magacq 21.2（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.99 宿主/余辉谱 → 接手时判读 |
| GRB150915A | Table A.1（Notes C.100） | 有（leads/GRB150915A.md） | free | Magacq 23（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.100 宿主/余辉谱 → 接手时判读 |
| GRB151021A | Table A.1（Notes C.101） | 无（待各源认领） | reviewed | Magacq 18.2（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.101 宿主/余辉谱 → 接手时判读 |
| GRB151027B | Table A.1（Notes C.102） | 有（leads/GRB151027B.md） | free | Magacq 20.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.102 宿主/余辉谱 → 接手时判读 |
| GRB151029A | Table A.1（Notes C.103） | 无（待各源认领） | free | Magacq 20（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.103 宿主/余辉谱 → 接手时判读 |
| GRB151031A | Table A.1（Notes C.104） | 无（待各源认领） | reviewed | Magacq 20.4（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.104 宿主/余辉谱 → 接手时判读 |
| GRB160117B | Table A.1（Notes C.105） | 无（待各源认领） | reviewed | Magacq 20.8（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.105 宿主/余辉谱 → 接手时判读 |
| GRB160203A | Table A.1（Notes C.106） | 无（待各源认领） | free | Magacq 18（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.106 宿主/余辉谱 → 接手时判读 |
| GRB160228A | Table A.1（Notes C.107） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.107 宿主/余辉谱 → 接手时判读 |
| GRB160303A | Table A.1（Notes C.108） | 无（待各源认领） | reviewed | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.108 宿主/余辉谱 → 接手时判读 |
| GRB160314A | Table A.1（Notes C.109） | 无（待各源认领） | free | Magacq 21.7（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.109 宿主/余辉谱 → 接手时判读 |
| GRB160410A | Table A.1（Notes C.110） | 无（待各源认领） | free | Magacq 20.3（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.110 宿主/余辉谱 → 接手时判读 |
| GRB160425A | Table A.1（Notes C.111） | 有（leads/GRB160425A.md） | free | Magacq 21.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.111 宿主/余辉谱 → 接手时判读 |
| GRB160625B | Table A.1（Notes C.112） | 无（待各源认领） | reviewed | Magacq 19.1（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.112 宿主/余辉谱 → 接手时判读 |
| GRB160804A | Table A.1（Notes C.113）（2 行历元） | 无（待各源认领） | reviewed | Magacq 21.2、>24（2 行历元）（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.113 宿主/余辉谱 → 接手时判读 |
| GRB161001A | Table A.1（Notes C.114） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.114 宿主/余辉谱 → 接手时判读 |
| GRB161007A | Table A.1（Notes C.115） | 无（待各源认领） | free | Magacq >24（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.115 宿主/余辉谱 → 接手时判读 |
| GRB161014A | Table A.1（附录样本表，Notes C.116） | 无（本 PR #2047 已审） | reviewed（PR #2047 置 extra_data.audit） | **已随 PR #2047 采纳**：Magacq=21.4（原文注明 approximate magnitude、未给误差 → err 留空；VoR 表 3 的 21.4±0.3 是氢柱密度 log NHI/cm⁻²，与 Magacq 无关，复查时已纠正一审的 ±0.3 误配）@Δt=11.6 h 已入库（band=G、mag_system 留空——acquisition 未声明滤光片/系统）；附录 C.116 z=2.823 确认 GCN 20043；定位未给出（info 用 GCN 20050 XRT 位） |
| GRB161023A | Table A.1（Notes C.117） | 无（待各源认领） | free | Magacq 17.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.117 宿主/余辉谱 → 接手时判读 |
| GRB161117A | Table A.1（Notes C.118） | 无（待各源认领） | reviewed | Magacq 19（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.118 宿主/余辉谱 → 接手时判读 |
| GRB161219B | Table A.1（Notes C.119） | 无（待各源认领） | reviewed | Magacq 19.5（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.119 宿主/余辉谱 → 接手时判读 |
| GRB170113A | Table A.1（Notes C.120） | 无（待各源认领） | reviewed | Magacq 21.7（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.120 宿主/余辉谱 → 接手时判读 |
| GRB170202A | Table A.1（Notes C.121） | 有（leads/GRB170202A.md） | free | Magacq 20.8（acquisition 像测点或上限，多数为 GCN 未载的新测光点）＋附录 C.121 宿主/余辉谱 → 接手时判读 |
（status 列为建卡当日读 `main/info/*.json` 的 `extra_data.audit` 实况：有 audit 键者照录
status，无键者记 free；共 12 个源已有源级卡，另 GRB100424A 的 Vielfaure 源级卡已随 PR #1662
采纳后 git rm。）
- **Magacq 列的性质（判据 1＋3）**：Table A.1 的 Magacq＝导星获取像（acquisition camera，
  典型 R 波段）里余辉或宿主的近似星等（表注原文「Magacq gives the approximate magnitude
  (typically in the R-band) of the afterglow or the host in the acquisition image」）。绝大多数行
  是 GCN 通告未单独发布的新测光点/上限（尤其 Δt 很大的晚期宿主点与各暴首时标导星点），即
  「库内 GCN/目录检索拿不到的数值」（§3.11 判据 1），同时为各源提供正式文献引用
  2019A&A...623A..92S 供 `articles[]` 追溯（判据 3）。接手各源时按行判读是否入库。
- **>24 占位口径（§4.4）**：Magacq 一列凡未探测统一填 `>24`——正文 §4.4 明示「not detected in
  the acquisition camera, an upper limit of >24 mags is used」（Table A.1 共 38 个库内源
  该值为 >24）。这是**非探测占位上限**（非探测约束、定标口径弱），接手时不得当作真实深度
  的 R>24 上限直接入库，须按源核对是否另有更紧的 GCN 上限。
- **GRB100424A（本卡唯一已采纳源）**：其 Table A.1 行（Obs date 2013-03-11、Δt≈25239 h、
  Magacq=R>24、footnote c=宿主谱、Notes C.12）与 C.12 宿主 X-shooter 谱已随本 PR #1662 采纳：
  host acquisition R>24 占位上限记入 host_galaxy comment（非 lc 行），C.12 为 GCN 14291 宿主谱
  的数据基础（A.1 z=2.465 与正式发表值 2.4656 一致，互证记 info comment），`articles[]` 已登记
  Selsing+2019——状态记「已随审核采纳」，其余 120 个源尚无源级处置，接手者仍须自行开原文。
- **其余源**：仅 Table A.1 观测日志一行＋附录 C 谱图（图上读数、原文无数表者不开卡）；
  Magacq 值本身是否构成增量由接手者按判据 1 判定。
- 无（纯索引卡；本卡由 PR #1662 建，源级处置按行见上表）。


## 合并并入的行（同批其它审核 PR）

- GRB161014A（2026-12-19，PR #2047，Rusty-Harpoon@Zcode(A)）：VoR 复验——aanda.org 仍 DataDome
  阻断，取 LJMU 机构库镜像 aa32835-18.pdf（42 页 VoR，同 arXiv:1802.07727 内容）实读：附录
  样本表 Table A.1（VoR 附录编号为 C.x，arXiv v1 为 B.x，逐暴节号一致：C.116=161014A）。
  Magacq 21.4 已按库键 G 入 lc（原文注明 approximate magnitude、未给误差，err 留空；复查
  纠正一审误配的 ±0.3——该 ±0.3 实为 VoR 表 3 氢柱密度 log NHI/cm⁻² 之误差，与 Magacq
  无关；band=G 系 acquisition 无滤光片描述的近似映射，若维护者认为应设 xshooter-acq 键可
  另行迁移）；该值即本卡第二块表中 161014A 行的 Magacq 21.4。z=2.823 为 redshift_type=spec 的 VoR 级依据（info redshift_ref 仍指
  GCN 20043，Selsing+2019 已登记 articles[]）。
