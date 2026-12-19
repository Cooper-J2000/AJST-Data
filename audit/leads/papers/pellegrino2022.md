paper_key: pellegrino2022
paper: Pellegrino C. et al. 2022, ApJ 938, 73, "The Diverse Properties of Type Icn Supernovae Point to Multiple Progenitor Channels", DOI 10.3847/1538-4357/ac8ff6（IOP VoR HTML+官方 MRT apjac8ff6t4_mrt.txt 可达，2026-12-19 实取；arXiv:2205.07894）
date: 2026-12-19
helper: Rusty-Harpoon@Zcode(A)
sources: SN2019jc,SN2021ckj,SN2021csp
out_of_repo: SN2019hgp

## 为什么是文献级卡

SN Icn 样本文（4 个天体：SN 2019jc、SN 2019hgp、SN 2021ckj、SN 2021csp），核心增量是
**表 A1（tab:opticalphot）官方机读表**（apjac8ff6t4_mrt.txt，120 数据行）——LCO UBgVri 自测
PSF 测光＋ZTF 警报流／ATLAS 力测光转引，全表按 Object 分块，属「未单独发表的多波段测光」。
另有表 1（样本表：坐标/红移/首末探测 MJD）、表 2（光变拟合参数）、表 3（CSM 模型参数）、
表 A2（黑体拟合，仅 2019jc/2019hgp/2021csp）、表 A3（光谱日志）。
Swift/UVOT 数据仅用于已发表对象（Fraser+2021/Gal-Yam+2022/Perley+2022 转引），本表无 UVOT 行。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| SN2021ckj | 表 A1（60 值）/ 表 1 / 表 2 | 无（本源数据已随本卡同 PR 入库） | extracted | 2026-12-19 已入库 119 行（表 A1 60 值＋Nagao+2023 表 2 55 值＋TNS 4 行，PR #2085），本卡随该 PR 提交 |
| SN2019jc | 表 A1（55 值）/ 表 1 / 表 2 / 表 A3 | 无（其审核 PR #1130 已按表 A1 VoR MRT 入库 55 行） | extracted | 已审（2026-11-21，Rusty-Harpoon@zcode）：表 A1 行值已入库；表 2 汇总行同值转引；本卡仅索引 |
| SN2021csp | 表 A1（193 值：ZTF 12＋LCO 181）/ 表 2 / 表 A2（黑体拟合） | `leads/SN2021csp.md` | extracted | **过增量门槛**：表 A1 的 LCO UBgVri 行未单独发表（Perley+2022/Gal-Yam+2022 发表的是 ATLAS/UVOT/XRT），2026-12-19 建 source 级卡附原样行 |
| SN2019hgp（库外） | 表 A1 / 表 A2 | 无 | mention-only | 库外对象，按 §3.11.5 开 `new-source` Issue 后由维护者建源（本卡 out_of_repo 记录，Issue 待随本 PR 开） |

## 增量门槛判读

- **过门槛**：SN2021csp（表 A1 LCO 行库内无来源；已建源级卡 `leads/SN2021csp.md`，status=extracted）。
- **不过门槛（已入库/已审）**：SN2019jc（其审核已按同一 MRT 入库表 A1 行）；SN2021ckj（本 PR 入库）。
- **表 2/表 3/表 A2**：拟合派生量（t_1/2、M_peak、模型参数、黑体 T/R/L），按库规不入 lc，接手者留 comment 备查即可。
- 数值口径（全样本适用，2026-12-19 对 VoR MRT+HTML 实核）：表 A1 定标 UBV=Vega（Landolt）、
  gcroi=AB（SDSS）；**发布值未做银消改正**（§2.2 ZTF 警报流「not processed further」；
  lcogtsnpipe 定标无银消步；§3「All data have been corrected for Galactic extinction」指图 1
  分析数据集——接手者按发表数值 Gext_corr=n，勿按 §3 一句预标 y，同 Ho+2023 管线文字 vs
  发表数值的处置先例）；MRT mag F5.2/err F4.2（c 列 F4.1）略尾零需按格式复原；
  MJD 仅 0.1 d 精度；个别行存在多仪器合并伪影（SN2019jc MRT 行 4＝LCO B/V＋ATLAS o 合并，
  需按 VoR HTML 片段/arXiv 表行拆回，SN2019jc 卡先例）。
- ZTF 警报流行＝警报流原值（ALeRCE magpsf 可逐值互证），与后续专文（Nagao+2023 等）的
  独立归算**同帧不同口径并存**，接手者按独立归算处理、不互相覆盖。

## 待决

- SN2019hgp 库外：本 PR 只带卡不带 Issue 权限（远端写由协调者统一执行），建议协调者/维护者
  随合并开 `new-source: SN2019hgp（来自 DOI 10.3847/1538-4357/ac8ff6 的多目标线索）`。
- 表 A1 的 ATLAS 行仅 SN2019jc 有（力测光 server）；SN2019hgp/2021ckj/2021csp 的 ATLAS/
  Pan-STARRS 数值本文只上图 1 不列表，禁读图入库（SN2021ckj 卡/PR 有同一判读）。
