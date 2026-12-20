# 文献索引：Stein+2023（ZTF 中微子后随计划前 24 个 campaign）

- paper_key: stein2023
- paper: Stein+2023, MNRAS 521, 5046（DOI 10.1093/mnras/stad767；arXiv:2203.17135；Neutrino follow-up with the Zwicky transient facility: results from the first 24 campaigns）
- date: 2026-12-12
- helper: Rusty-Harpoon@Zcode(A)
- sources: IceCube-190331A, IceCube-190503A, IceCube-190504A, IceCube-190730A, IceCube-190922B, IceCube-191001A, IceCube-200107A, IceCube-200109A, IceCube-200117A, IceCube-200512A, IceCube-200530A, IceCube-200615A, IceCube-200620A, IceCube-200916A, IceCube-200926A, IceCube-200929A, IceCube-201007A, IceCube-201021A, IceCube-201114A, IceCube-201115A, IceCube-201130A, IceCube-201209A, IceCube-201222A, IceCube-210210A, IceCube-210510A, IceCube-210629A, IceCube-210811A, IceCube-210922A, IceCube-211208A

## 为什么是文献级卡

ZTF/GROWTH 中微子后随计划前 24 个 campaign 的总结文章：表 1 逐 campaign 摘要（RA/Dec、90% 区面积、
观测面积、观测延迟、覆盖率——数值与各自 GCN 同源，属转引）、表 4 逐事件 Pastro/Pobs 概率（作者自算）、
附录 B（表 B1–B20）逐事件候选暂现源清单（ZTF 名/IAU 名/分类/峰值星等——**GCN 通告没有的数据**，
其中多数候选未经单独 GCN/ATel 发布）、附录 A 表 A1 为 57 个未被后随事件及原因。作者称 IC200107A/
IC201007A/IC201222A/IC210922A 四个 campaign 无候选、无附录表。另：该文各表均可用 arXiv v1/v2 表核对
（VoR 状态见下）。

## 版本状态

OUP VoR 不可达（academic.oup.com 反爬，2026-12-12 实测）；莱顿大学机构库旧链失效（openaccess.leidenuniv.nl
返回 PrimoVeNde 壳页，2026-12-12 实测；2026-12-04 审核 IceCube-200109A 时该链尚可用）。本卡由
arXiv:2203.17135 e-print（MNRAS 排版稿）生成，已登记 audit/unverified.tsv（PR #1739）。

## 涉及源一览

| 源 | 表号（原文位置） | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| IceCube-190331A | 表 A1（未后随，Southern Sky 类） | 无 | mention-only | 转引型：仅"未被后随+原因"，无数值，不开卡 |
| IceCube-190503A | 表 1（1.9/1.4 deg²、延迟 10.2 h、36%）；表 B1 候选表 | 无 | mention-only | 过门槛①：附录 B1 候选清单（ZTF/IAU 名、分类、峰星等）GCN 无；接手者自行从 VoR/arXiv 表 B1 核对 |
| IceCube-190504A | 表 A1（未后随，Southern Sky 类） | 无 | mention-only | 转引型：不开卡 |
| IceCube-190730A | 表 1；表 B3 候选表 | 无 | mention-only | 过门槛①：附录 B3 同上 |
| IceCube-190922B | 表 1；表 B4 候选表 | 无 | mention-only | 过门槛①：附录 B4 同上（SN 2019pqh 已另见 §3.1） |
| IceCube-191001A | 表 1；表 B5 候选表 | 无 | mention-only | 过门槛①：附录 B5 同上 |
| IceCube-200107A | 表 1（7.6/6.3 deg²、延迟 2.0 h、覆盖率 −）；§3 无候选；§5.2 BZB J0955+3551 光变（图 13） | 无 | 已核对（2026-12-12，PR #1739） | 无候选（与 GCN 26667 一致）；候选对应体 blazar 光变为 figure 无数表；本次审核未从中取数值 |
| IceCube-200109A | 表 1（22.5/22.4 deg²、延迟 32.4 h、77%）；表 B6 候选表 | 无 | 已审核（2026-12-04，见该源 info comment） | 已核对：B6 五候选已在该源审核中逐值核用（AT 2020uw 改判 Artefact 等） |
| IceCube-200117A | 表 1；表 B7 候选表 | 无 | mention-only | 过门槛①：附录 B7 同上 |
| IceCube-200512A | 表 1；表 B8 候选表 | 无 | mention-only | 过门槛①：附录 B8 同上 |
| IceCube-200530A | 表 1；表 B9 候选表 | 无 | 已核对（2026-12-19，PR #2055） | B9 三个 IAU 命名候选已在该源审核中逐值核用（AT 2019fdr/ZTF19aatubsj=TDE 候选保留 discard=n；SN2020lam=ZTF20abbpkpa、SN2020lls=ZTF20abdnpdo 判 unrelated discard=y，表 B9 峰值星等为 campaign 峰值无逐点历元未入库）；表 1 数值与 GCN 27872 同源转引 |
| IceCube-200615A | 表 A1（未后随，Low Altitude 类） | 无 | mention-only | 转引型：不开卡 |
| IceCube-200620A | 表 1；表 B10 候选表 | 无 | mention-only | 过门槛①：附录 B10 同上 |
| IceCube-200916A | 表 1；表 B11 候选表 | 无 | mention-only | 过门槛①：附录 B11 同上 |
| IceCube-200926A | 表 1；表 B12 候选表 | 无 | mention-only | 过门槛①：附录 B12 同上 |
| IceCube-200929A | 表 1；表 B13 候选表 | 无 | mention-only | 过门槛①：附录 B13 同上 |
| IceCube-201007A | 表 1（无候选之一）；表 4 | 无 | mention-only | 转引型：无候选，P 值仅供统计，不开卡 |
| IceCube-201021A | 表 1；表 B14 候选表 | 无 | mention-only | 过门槛①：附录 B14 同上 |
| IceCube-201114A | 表 A1（未后随，Separation from Galactic Plane 类） | 无 | mention-only | 转引型：不开卡 |
| IceCube-201115A | 表 A1（未后随，Low Altitude 类） | 无 | mention-only | 转引型：不开卡 |
| IceCube-201130A | 表 1；表 B15 候选表 | 无 | mention-only | 过门槛①：附录 B15 同上 |
| IceCube-201209A | 表 1；表 B16 候选表 | 无 | mention-only | 过门槛①：附录 B16 同上 |
| IceCube-201222A | 表 1（无候选之一）；表 4 | 无 | mention-only | 转引型：不开卡 |
| IceCube-210210A | 表 1；表 B17 候选表 | 无 | mention-only | 过门槛①：附录 B17 同上 |
| IceCube-210510A | 表 1；表 B18 候选表 | 无 | mention-only | 过门槛①：附录 B18 同上 |
| IceCube-210629A | 表 1；表 B19 候选表 | 无 | mention-only | 过门槛①：附录 B19 同上 |
| IceCube-210811A | 表 1；表 B20 候选表 | 无 | mention-only | 过门槛①：附录 B20 同上 |
| IceCube-210922A | 表 1（无候选之一）；表 4 | 无 | mention-only | 转引型：不开卡 |
| IceCube-211208A | 表 A1（未后随，Telescope Maintenance 类）；正文 Bronze>50% 示例 | 无 | mention-only | 转引型：不开卡 |

## 增量门槛判读

- 过门槛①（附录 B 候选表含 GCN 拿不到的候选清单与星等）：190503A、190730A、190922B、191001A、
  200109A（已审）、200117A、200512A、200530A、200620A、200916A、200926A、200929A、201021A、
  201130A、201209A、210210A、210510A、210629A、210811A——共 19 源。**本卡只给索引不代取值**；
  接手者按各自表号自行打开 VoR/arXiv 逐值核对。
- 转引型（不开卡）：表 A1 六源（190331A/190504A/200615A/201115A/201114A/211208A，仅"未后随+原因"）、
  四个无候选 campaign（200107A/201007A/201222A/210922A）。
- 库外未后随/后随事件（如 IC190619A、IC170922A、IC200806A 等）不在本卡登记；如需建源走 new-source Issue。

## 待决

- 无（本卡仅索引；未为任何源代取附录 B 数值）。
