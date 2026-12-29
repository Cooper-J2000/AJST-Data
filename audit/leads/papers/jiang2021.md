# 文献索引：Jiang+2021（光学 TDE 红外回声，23 TDE 的 NEOWISE 差分测光）

- paper_key: jiang2021
- paper: Jiang+2021, ApJ 911, 31（DOI 10.3847/1538-4357/abe772；VoR PDF 10 pp 已取并核对，2026-12-29 实取；PTF09ge 审核 PR #2497）
- date: 2026-12-29
- helper: Rusty-Harpoon@Zcode(A)
- sources: PTF09ge, PTF09djl, PS1-10jh, ASASSN-14ae, ASASSN-14li, ASASSN-15oi, iPTF15af, iPTF16axa, AT2017eqx, AT2018zr, AT2018dyb, AT2018fyk, AT2018hyz, AT2018lna, AT2018bsi, AT2018hco, AT2018iih, AT2018lni
- out_of_repo: PTF-09axc, PS1-11af, iPTF-16fnl, OGLE16aaa, ASASSN-15lh

## 为什么是文献级卡

23 个光学 TDE（表 1 样本：坐标/z/MJDpeak/Lbb/TBB/p/t0/MBH/M★）的 NEOWISE 差分像测光专篇：
表 2 给 W1/W2 宿主基线扣除后 mJy 流量（带 Days=rest-frame days since optical peak 的历元；
『Only the epochs with 3σ detection are presented』，无 3σ 历元的源只给单行 `<` 上限对）。
表 1/2 覆盖库内 **18 源**（见 sources），远超 3 源门槛，故建文献级卡。
提出者审 PTF09ge 时已对表 2 全部 23 目标逐行实录（jiang21_vor.txt L403-441），本卡按源登记。

## 涉及源一览（源｜数据表｜源级卡：有/无｜增量判读）

表 2 行型分两类：**检测历元行**（Days+误差测量值）与 **上限行**（Days=`L`，单行 W1/W2 `<` 上限对，无历元）。

| 源 | 数据表 | 源级卡 | 增量判读 |
|---|---|---|---|
| PTF09ge | 表 1/2 | 无（本 PR 审核对象） | extracted——2 历元（Days=200/362）×W1/W2 共 4 值已逐值核对入 PR #2497（W1 波段 3σ 信号探测；W2 表 2 给测量值 SNR=3.4/2.4，原文 §3.1 自述无 3σ 信号，矛盾已如实记录于行 comment） |
| ASASSN-15oi | 表 1/2 | 有 → `audit/leads/ASASSN-15oi.md` | extracted——2 历元（Days=245/752）×W1/W2 共 4 值带误差测量；库内零测光（无 lc）＝直接可采纳 |
| PS1-10jh | 表 1/2 | 有 → `audit/leads/PS1-10jh.md` | extracted——上限行 1 行 2 值（W1<0.015、W2<0.034 mJy），**无历元时间锚**；库内无 lc；入库受 §3.3 时间锚门槛限制，接手者自核 |
| ASASSN-14li | 表 1/2 | 无（源已 reviewed——按 §3.11「已审核源不留卡」不新开源级卡以免 validate 常态警告；增量登记于此） | **7 历元**（Days=29/199/387/549/743/903/1257）×W1/W2＝14 个带误差测量值；库内 lc 仅 4 条 wise 行（Jiang+2016，星等形式 flux_density=12.94/13.04/12.89/12.95，MJD 57019.374/57189.476）且原文 §3.1 自述『the IR echoes of ASASSN-14li in the first two epochs have been reported by Jiang et al. (2016)』——首两历元或与已入库 Jiang+2016 行同测量（口径不同：mJy 差分 vs 星等），后 5 历元（387/549/743/903/1257）为库内未见新历元；接手者自核去重与口径 |
| ASASSN-14ae | 表 1/2 | 无（源已 reviewed——同上不新开源级卡） | 上限行 1 行 2 值（W1<0.023、W2<0.055 mJy），无历元时间锚；库内 lc 已有 368/366 条 wise-w1/w2（Langis+2026 星等）——增量有限，接手者自核 |
| PTF09djl | 表 1/2 | 无（本表行不足开卡；MRT 测光增量在 papers/arcavi2014.md + `audit/leads/PTF09djl.md`） | 上限行 1 行 2 值（W1<0.022、W2<0.043 mJy），无历元；该源主增量＝Arcavi MRT 100 行（见 arcavi2014 卡） |
| iPTF15af | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.033、W2<0.065 mJy），无历元；库内无 lc |
| iPTF16axa | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.023、W2<0.041 mJy），无历元；库内 lc 167 行无 wise 波段——上限对若采仍需时间锚，接手者自核 |
| AT2017eqx（=PS17dhz） | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.026、W2<0.044 mJy），无历元；库内 lc 已有 wise 行（19/5 条） |
| AT2018zr（=PS18kh） | 表 1/2 | 无 | 1 历元（Days=17）：0.052±0.010 / 0.065±0.018 mJy；库内 lc 9500 行已有 264/189 条 wise——是否已覆盖该历元由接手者自核 |
| AT2018dyb（=ASASSN-18pg） | 表 1/2 | 无 | 3 历元（Days=0/197/358）×W1/W2＝6 值带误差测量；库内无 lc——**直接可采纳增量** |
| AT2018fyk（=ASASSN-18ul） | 表 1/2 | 无 | 1 历元（Days=95）：0.052±0.012 / 0.017±0.017 mJy；库内无 lc——直接可采纳增量 |
| AT2018hyz（=ASASSN-18zj） | 表 1/2 | 无 | 3 历元（Days=21/170/369）×W1/W2＝6 值带误差测量；库内无 lc——直接可采纳增量 |
| AT2018lna（=ZTF19aabbnzo） | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.026、W2<0.052 mJy），无历元 |
| AT2018bsi（=ZTF18aahqkbt） | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.059、W2<0.069 mJy），无历元；库内无 lc |
| AT2018hco（=ZTF18abxftqm） | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.030、W2<0.060 mJy），无历元；库内无 lc |
| AT2018iih（=ZTF18acaqdaa） | 表 1/2 | 无 | 1 历元（Days=91）：0.040±0.008 / 0.009±0.015 mJy；库内 lc 7725 行已有 18/17 条 wise——是否已覆盖由接手者自核 |
| AT2018lni（=ZTF18actaqdw） | 表 1/2 | 无 | 上限行 1 行 2 值（W1<0.022、W2<0.039 mJy），无历元；库内无 lc |

表 1（样本元数据：坐标/z/MJDpeak/Lbb/TBB/p/t0/MBH/M★）覆盖上列全部库内源（Lbb/TBB 等取自
van Velzen+2020，表 1 注实录）——对已审源的 z/MJDpeak 可作并列备查，对无 lc 源是建库测光
之外的元数据增量。

## 增量门槛判读

- 过门槛（检测历元值、库内检索拿不到的自算差分流量）：ASASSN-15oi（已开卡）、ASASSN-14li、
  AT2018dyb、AT2018fyk、AT2018hyz、AT2018zr、AT2018iih——除 15oi（未审）外，其余或已
  reviewed 或已有 wise 覆盖，增量行数/口径已登记于上表，是否开新卡由各自下次审核裁定
  （14li/14ae 已 reviewed：按 §3.11「已审核源不留卡」，其增量只登记在本卡，接手者自核）。
- 上限行 10 源（PTF09djl/PS1-10jh/ASASSN-14ae/iPTF15af/iPTF16axa/AT2017eqx/AT2018lna/
  AT2018bsi/AT2018hco/AT2018lni，Days=`L`）：**无历元时间锚**，§3.3『有明确时间锚点才
  入库』受限；仅 PS1-10jh 开了卡（库内零测光且无 lc），其余登记于上表即可。
- 本源 PTF09ge 4 行已消费（PR #2497）：W1 为 3σ 信号探测（SNR=9.0/5.6）；W2 表 2 给测量值
  （SNR=3.4/2.4）与原文 §3.1『PTF-09ge and PTF-09axc only shows a 3σ signal in W1 band but
  not in W2 band』自述相悖——upperlimit=n 照录、矛盾如实记录于行 comment（接手者勿改判）。
- 共性口径（实录，未换算）：Days=rest-frame days since optical peak（表 2 注）；宿主基线
  before-2013 事件取 ≥1500 d 后历元、after-2013 取 ≥180 d 前历元（§2.2）；UV-optical 分量
  已在拟合中扣除（表 2 注）；差分像 PSF 测光（hotpants/unWISE PSF，§2.2）。

## 待决

- **库外源 5 个**（表 1/2 行）：PTF-09axc（1 历元 182 d：W1 0.033±0.009 探测、W2<0.054 上限）、
  PS1-11af（上限行）、iPTF-16fnl（1 历元 316 d：0.068±0.024 / 0.080±0.023）、OGLE16aaa（上限行）、
  ASASSN-15lh（**9 历元** 112/265/405/562/697/857/993/1153/1286，18 值）——按 §3.11 应开
  `new-source` Issue；本 PR 一源一 PR 未自行开 Issue，移交协调者裁定。
- 源名对应（库内 ID=发现名去连字符或 IAU 名）：iPTF15af=iPTF-15af、iPTF16axa=iPTF-16axa、
  AT2017eqx=PS17dhz、AT2018zr=PS18kh、AT2018dyb=ASASSN-18pg、AT2018fyk=ASASSN-18ul、
  AT2018hyz=ASASSN-18zj、AT2018lna=ZTF19aabbnzo、AT2018bsi=ZTF18aahqkbt、AT2018hco=
  ZTF18abxftqm、AT2018iih=ZTF18acaqdaa、AT2018lni=ZTF18actaqdw（表 1 列 2/3 实录）。
