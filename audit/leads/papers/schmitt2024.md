# 文献索引：Schmitt+2024（MISTRAL@OHP 仪器论文，表 6 为 21 个 GRB 的 T193/MISTRAL 跟测汇总 + 表 7 为 GRB 221009A 光变）

- paper_key: schmitt2024
- paper: Schmitt et al. 2024, A&A 687, A198（DOI 10.1051/0004-6361/202449254，VoR；arXiv:2404.03705v1 为同文预印本）。VoR aanda.org 被 DataDome 整站反爬拦截，本卡依据 arXiv 2404.03705v1 全文实读（表 6/表 7 经 2026-12-13 复查轮自 arXiv PDF 第 10 页渲染图逐行逐格重核：首轮转录在 220711B/230409B/230427A 三行有错值、230812B 行漏一历元，均已按重核改正/补全，见 audit/unverified.tsv GRB230805B 行）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB220623A, GRB220708B, GRB220711B, GRB221009A, GRB230205A, GRB230328B, GRB230409B, GRB230427A, GRB230506C, GRB230510A, GRB230723B, GRB230805B, GRB230812B, GRB231205B, GRB231215A, GRB231216A, GRB240204A, GRB240209A, GRB240218A, AT2023sva
- out_of_repo: AT2023lcr（表 6 行 r=20.84/Tobs−TGRB=44.4 h；GCN 载体 34030（ZTF23aaoohpy/AT2023lcr OHP/T193 通告，Adami et al. 2023j）；new-source Issue 未开——审核端不改 GitHub 状态，如需建源请维护者裁定后补开）

## 为什么是文献级卡

MISTRAL 是 OHP T193cm 的新成像-光谱仪器，本文 §4 汇总了 2022A–2023B 半年内 21 个 GRB 的跟测
（表 6：mode/setting/Exp/detection/mag/Tobs−TGRB/GCN 引文）与 GRB 221009A 的专用光变表（表 7）。
表 6 绝大多数行逐行标注了对应 GCN（Turpin/Schneider/Adami/ParraRamos 等 2022–2023 通告），
属「汇总表转引 GCN」，数值与 GCN 同源；仅 GRB 220711B 行（GCN 列为「–」）与表 7 的 5 个晚历元点
是库内 GCN/目录检索拿不到的增量。本卡在审核 GRB 230805B（PR #1806）时建立：
GRB 230805B 行（r≥21.5/3000 s/9.7 h/Turpin+2023d＝GCN 34356）已与该源 PR 数据交叉核对一致。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB230805B | 表 6 行 230805B | 无（本卡随该源数据 PR #1806 建立，行已核） | extracted（r≥21.5、3000 s、9.7 h＝GCN 34356 同值） | 转引型，与 GCN 34356 一致，无需源级卡 |
| GRB220711B | 表 6 行 220711B | 无（已 reviewed 2026-12-03，PR 待决②报告） | extracted（imaging/blue/3000 s/No/r≥21.3/Tobs−TGRB=3.1 h，GCN 列「–」；曝光时长经复查轮自渲染页重核改正——首轮误抄相邻 220708B 行的 3600 s） | **增量型**：该上限未发 GCN，2026-12-03 审核检索（18 篇 GCN 32365-32416 + SciX）未覆盖本文；已 reviewed，回补方式待维护者裁定 |
| GRB221009A | 表 7 | 无（已 reviewed 2026-11-13，PR 待决②报告） | extracted（8 行 AB 星等，E(B−V)=1.32 未改正；其中 3.27 d 附近 3 点与 GCN 32753 同源） | **增量型**：6.214 d i′=20.09±0.11、6.242 d z′=19.46±0.14、8.235 d r′=21.37±0.10、9.220 d i′=20.83±0.11、9.262 d z′=19.96±0.13 五点未发 GCN（archive 全文检索 221009A+OHP 仅 GCN 32753）；另 3.259 d i′=19.14±0.08 与 GCN 32753 i=18.91±0.11 并存（口径差异如实并列） |
| GRB220623A | 表 6 | 无 | mention-only（i≥21.5/15.2 h＝GCN 转引） | 转引型，不开卡 |
| GRB220708B | 表 6 | 无 | mention-only（r≥22.3/19.5 h＝GCN 转引） | 转引型，不开卡 |
| GRB230205A | 表 6 | 无 | mention-only（r≥20.95/17.8 h＝GCN 转引） | 转引型，不开卡 |
| GRB230328B | 表 6 | 无 | mention-only（Rc=20.03/4.5 h＝GCN 转引） | 转引型，不开卡 |
| GRB230409B | 表 6 | 无 | mention-only（i≥20.6/Tobs−TGRB=22.3 h＝GCN 转引；该行无 r≥22.3——首轮曾把 Tobs=22.3 h 误读为星等，经复查轮改正） | 转引型，不开卡 |
| GRB230427A | 表 6 | 无 | mention-only（r≥22.3/11.3 h＝GCN 转引；imaging+spectro、blue、4920 s） | 转引型，不开卡 |
| GRB230506C | 表 6 | 无 | mention-only（r=20.9/3.8 h＋光谱 z≈3.7–4＝GCN 转引） | 转引型，不开卡 |
| GRB230510A | 表 6 | 无 | mention-only（r=21.8/13.2 h＝GCN 转引） | 转引型，不开卡 |
| GRB230723B | 表 6 | 无 | mention-only（r≥21./10.0 h＝GCN 转引） | 转引型，不开卡 |
| GRB230812B | 表 6 | 无 | mention-only（5 历元 r=20.32@25 h、22.36@120 h、22.37@145 h、22.45@169 h、22.37@241 h＝GCN 转引；首轮漏抄 r=20.32@25 h 一历元，经复查轮补全） | 转引型，不开卡 |
| GRB231205B | 表 6 | 无 | mention-only（r≥20.65/5.2 h＝GCN 转引） | 转引型，不开卡 |
| GRB231215A | 表 6 | 无 | mention-only（r=21.32/7.4 h＝GCN 转引） | 转引型，不开卡 |
| GRB231216A | 表 6 | 无 | mention-only（r≥22.2/3.0 h＝GCN 转引） | 转引型，不开卡 |
| GRB240204A | 表 6 | 无 | mention-only（r=21.82/4.1 h＝GCN 转引） | 转引型，不开卡 |
| GRB240209A | 表 6 | 无 | mention-only（r=20.06/4.9 h＝GCN 转引） | 转引型，不开卡 |
| GRB240218A | 表 6 | 无 | mention-only（r≥23.0/0.5 h＝GCN 转引） | 转引型，不开卡 |
| AT2023sva | 表 6 | 无 | mention-only（r=20.96＝GCN 转引，无高能触发） | 转引型，不开卡 |

## 增量门槛判读

- 过门槛（增量数值在库内 GCN/目录检索拿不到）：GRB220711B（表 6 无 GCN 行）、GRB221009A（表 7 五个
  晚历元点）。两源均已 `reviewed`（分别 2026-12-03、2026-11-13，前者为本账号审核、检索通道未覆盖
  仪器类论文，属漏检；后者审核先于本卡信息），按 §3.11 卡机制面向未审核源交接、对 reviewed 源写卡
  会长期滞留成警告，故**不写源级卡**，把提取值连同处置请求放进 PR #1806 待决②，由维护者裁定回补
  路径（维护者就地补行 / 释放源重审 / 另开 Issue 批量处理仪器论文线索）。
- 不过门槛：其余 17 个库内源（表 6 行全部标注对应 GCN，数值同源）＋ AT2023sva，只在本卡登记。

## 待决

- 两源增量数据的回补路径（见上与 PR #1806 待决②）。
- AT2023lcr：库外源，已按卡头 `out_of_repo` 键登记（表 6 行 r=20.84/44.4 h，GCN 载体 34030）；
  new-source Issue 未开（审核端不得改 GitHub 状态），如需建源请维护者裁定后补开 Issue（表 6 行数值与
  GCN 34030 同源）。
