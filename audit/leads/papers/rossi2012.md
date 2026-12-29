# 文献索引：Rossi+2012（17 个无光学余辉 Swift 暴的宿主星系深搜样本）

- paper_key: rossi2012
- paper: Rossi+2012, A&A 545, A77（DOI 10.1051/0004-6361/201117201；arXiv:1202.1434）
- date: 2026-12-12
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB050717, GRB050922B, GRB060211A, GRB060805A, GRB060919, GRB060923B, GRB061102, GRB070429A, GRB070517, GRB080207, GRB080218B, GRB080602, GRB080727A, GRB080915A, GRB081012, GRB081105, GRB081204

## 为什么是文献级卡

样本文章：17 个有 arcsec 级 XRT 误差圈但未探测到光学/NIR 余辉的 Swift 暴，用
VLT/FORS1+FORS2+VIMOS+ISAAC+HAWK-I 晚期深成像（2008–2010）搜宿主，部分源有
GROND 早期上限（表 A.3）与 NEWFIRM 补充。每暴给出：表 1（XRT 位 + T90 +
E(B−V)）、表 2（暗暴判定所用的最紧光学上限及 βOX/βX）、表 3（VLT host 候选
测光 R_AB/K_AB + 余辉位置 3σ 深限 ULR/ULK）、表 4（GROND host 候选测光）、
表 A.4（晚期观测日志：仪器/滤片/日期/定标/FWHM/Exp）。这些晚期深限与 host
测光是 GCN/目录检索拿不到的专篇表数值（增量门槛第 1 条），且 AB/Vega 口径
混排（增量门槛第 2 条）。本文还认证了 GRB070517 的光学余辉（§4.9）。

## 版本状态

VoR（A&A 545, A77）因 aanda.org DataDome 反爬 403（2026-12-12 三次实测）不可得；
以 arXiv:1202.1434v4 全文 PDF（29 页）替代通读，已在审核 GRB070517 的 PR #1742
登记 `audit/unverified.tsv`。关键口径（原文 §2.2 与表 2/3/4 注）：表 2 上限 r′
为 AB 系、其余 Vega/UVOT 系，ULR 为换算到 RC 波段（AB）并做银消改正后的推导限；
表 3/表 4 数值为 Observed magnitudes（未做银消改正），R_AB = R_Vega + 0.23
（FORS1/FORS2/VIMOS），K_AB = Ks,Vega + 1.86（ISAAC 2008-03 之后）；GROND
g′r′i′z′ 用 SDSS 定标、JHKs 用 2MASS。FORS1/FORS2/VIMOS 的 RC 分别用
RBessel+36 / Rspecial+76 / RBessel+36 滤片（表 A.4 注）。

## 涉及源一览

> 逐源数值均未提取入库（本卡只做索引）；`status` 为该源在本文语境下的提卡状态。
> GRB070517 已由 PR #1742 审核：按本文入库 2 行晚期深限、3 行 GCN 6420 改判注释、
> 定位/认证依据写进该源 info comment。

| 源 | 本文表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB050717 | 表 1/2/3/4、A.3/A.4 | 无 | mention-only | 已 reviewed：接手复核时核对其 lc 是否已含本表 GROND 深限与 host 候选 |
| GRB050922B | 表 1/2/3、A.4 | 无 | mention-only | 已 reviewed：同上（FORS2/ISAAC/NEWFIRM 深限） |
| GRB060211A | 表 1/2/3/4、A.4 | 无 | mention-only | 已 reviewed：同上（GROND+NEWFIRM） |
| GRB060805A | 表 1/2/3/4、A.3/A.4 | 无 | mention-only | **过门槛**：VLT host 候选 A/B 与 GROND 深限（GCN 无此数据） |
| GRB060919 | 表 1/2/3、A.4 | 无 | mention-only | 已 reviewed：同上（FORS1/ISAAC host 候选 A） |
| GRB060923B | 表 1/2/3、A.4 | 无 | mention-only | **过门槛**：5 个 host 候选 A–E 测光 + UVOT v>18.1@295 s（表 2 口径） |
| GRB061102 | 表 1/2/3、A.4 | 无 | mention-only | 已 reviewed：同上（FORS1/ISAAC 候选 A/B） |
| GRB070429A | 表 1/2/3、A.4 | 无 | mention-only | 已 reviewed：同上（4 候选 + ERO object D） |
| GRB070517 | 表 1/2/3、A.4 | （本源 PR #1742 已审核） | extracted | 本源：余辉认证（§4.9）+ FORS1 R_AB>26.6、ISAAC K_AB>23.4 两行已入库 |
| GRB080207 | 表 1/2/3/4、A.3/A.4 | 无 | mention-only | **过门槛**：本文最重结果——ERO host（(R−K)AB~4.7，Chandra 8 d 源认证，§4.10）+ VIMOS/ISAAC/GROND 逐表 |
| GRB080218B | 表 1/2/3/4、A.3/A.4 | 无 | mention-only | **过门槛**：GROND 早期 r′>24.7@11520 s（表 A.3）+ host 候选 A/B |
| GRB080602 | 表 1/2/3/4、A.3/A.4 | 无（本源 PR #2536 已审核） | extracted | 本源：object A（=Krühler+2015 确认宿主，与 X-shooter 光谱位相距 ~0.6″）六点宿主测光按表 3/4 VoR 值入 host_galaxy.photometry（Rc 22.95±0.02/Ks 22.55±0.05/g 22.96±0.10/r 22.93±0.08/i 22.86±0.13/z 22.60±0.14，AB observed mags），J/H/K 3σ 深限与 object B/C 邻源记入 host_galaxy.comment；表 1 XRT 位与 photoz=1.40+0.30−0.15 作定位/红移备查写入 info comment；表 2 第 12 行 UVOT v=20.3 上限（T+504 s mid-time，转引 Beardmore+2008e GCN Rep 145，源位有锚）已作瞬变 lc 行入库 1 行（PR #2536 R2 补收）；host 成像为爆发后 ~1–1.5 yr 宿主观测，除上述表 2 转引上限外无其他瞬变 lc 行可入库 |
| GRB080727A | 表 1/2/3、A.4 | 无 | mention-only | **过门槛候选**：表 3 无候选（仅 ULR=26.3/ULK=23.0 深限），增量视其 lc 现状 |
| GRB080915A | 表 1/2/3/4、A.4 | 无 | mention-only | 已 reviewed：同上（FORS1/HAWK-I 候选 A/B） |
| GRB081012 | 表 1/2/3/4、A.3/A.4 | 无 | mention-only | **过门槛候选**：host 候选 A + GROND 深限（表 A.3 r′>23.4@69660 s） |
| GRB081105 | 表 1/2/3/4、A.4 | 无 | mention-only | **过门槛**：host 候选 A/B/C（VIMOS/ISAAC） |
| GRB081204 | 表 1/2/3/4、A.3/A.4 | （本源 PR #2093 已审核） | extracted | 本源：GROND 首历元 7 上限按表 A.3 VoR 值替换 GCN 8627 早版（r′i′z′ 略浅），补 VIMOS R>26.4、ISAAC Ks>24.3、SOFI J>22.0（AB，日期锚 ±0.5 d）与 GROND 合并历元 H>21.5/K>20.9(AB) 共 5 行（本 PR 另补 GCN 8621 UVOT white 上限 1 行，合计新增 6 行）；host 候选 A–G 判为场星系未入库（GCN 8624 源＝天体 A，两行 LDSS3 探测置 discard） |

## 增量门槛判读

- **过门槛**（接手者按本卡打开原文逐值核对表 3/4/A.3/A.4）：060805A、060923B、
  080207、080218B、080602、081105、081204；**过门槛候选**（仅深限行）：080727A、
  081012。这些源的晚期 VLT/GROND 深限与 host 候选测光未见于各自 GCN，属于
  增量门槛第 1、2 条（数值 + AB/Vega 口径）。
- **不开源级卡**：7 个已 reviewed 源（050717/050922B/060211A/060919/061102/
  070429A/080915A）——复核时读本卡与原文即可。

## 待决

- 本文对 9 个未审核源的晚期深限/host 候选测光是否逐源入库，由各源接手审核员
  按本卡自行判断（一源一 PR）；因提出者 PR #1742 的路径白名单只含文献级卡，
  未随 PR 生成 9 张源级卡，逐源增量已压入上表「增量判读」列，需维护者认可此
  折衷（建议：认可，接手者按表展开即可）。
