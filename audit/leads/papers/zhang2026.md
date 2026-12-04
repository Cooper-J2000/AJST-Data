# 文献级索引卡：Zhang+2026（eROSITA-RU TDEs with Keck-I/LRIS）

- paper_key: zhang2026
- paper: Zhang+2026, A&A 708, A374（DOI 10.1051/0004-6361/202558567；arXiv:2512.12480；eROSITA-RU tidal disruption events with Keck-I/LRIS: Sample selection, optical properties, and host galaxy demographics）
- date: 2026-12-03
- helper: Rusty-Harpoon@Zcode(A)
- sources: AT2020ksf, AT2020ocn, AT2020pj, AT2021ehb, AT2021qth
- out_of_repo: AT2021imi、AT2021swi 及仅具 SRGe 编号的其余 eROSITA-RU 候选体（共 70 源中的库外源；如需入库走 new-source Issue）

## 为什么是文献级卡

Zhang+2026 汇总了 SRG/eROSITA-RU 发现的 70 个 X 射线选样 TDE 候选体（Tables 1–2 坐标与 X 射线峰值）、Keck-I/LRIS 后续光谱观测日志与 pPXF 精测宿主红移（Table 3）、Gold/Silver 分类样本（Tables 4–5）以及宽发射线拟合参数（Table B.1）。其中 Gold 样本涵盖 **5 个库内已存在 TDE 源**（≥3 源门槛），全篇不含逐历元光学/射电测光表，但为上述库内源提供了统一精测的宿主主导光谱红移、光学宿主对应体坐标、BPT/WHAN 宿主分类及正式文献引用，故建文献级索引卡。

> 版本说明：2026-12-03 实测 A&A 出版社页返回 HTTP 403（DataDome 反爬），本索引基于 arXiv:2512.12480v1 全文＋SIMBAD＋SciX 元数据三方交叉核对，未通读 VoR。

## 涉及源一览

| 源 | 表号（文中 ID / SRGe 名） | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| AT2020ksf | 表 2/3/4/B.1（ID 66，SRGe J213527.2-181635，z=0.0939±0.0001） | 本 PR #1301（已审核） | 已审核（2026-12-03） | 过门槛②③：已采用晚期宿主主导 Keck-I/LRIS 谱 pPXF 红移 z=0.0939±0.0001（SIMBAD 互证）、宿主中心坐标与别名 SRGe J213527.2-181635，并入 articles[] |
| AT2020ocn | 表 1/3/4（ID 31，SRGe J135353.7+535949，z=0.0705±0.0002） | 无 | mention-only | 过门槛③：Keck-I/LRIS pPXF 宿主红移、BPT/WHAN 分类与 SRGe 别名 |
| AT2020pj | 表 1/3/4（ID 38，SRGe J153134.9+330539，z=0.0679±0.0003） | 无 | mention-only | 过门槛③：Keck-I/LRIS pPXF 宿主红移、BPT/WHAN 分类与 SRGe 别名 |
| AT2021ehb | 表 1/3/4（ID 17，SRGe J030747.8+401842，z=0.0180±0.0005） | 无 | mention-only | 过门槛③：Keck-I/LRIS pPXF 宿主红移、BPT/WHAN 分类与 SRGe 别名 |
| AT2021qth | 表 2/3/4（ID 63，SRGe J201138.9-210935，z=0.0804±0.0001） | 无 | mention-only | 过门槛③：Keck-I/LRIS pPXF 宿主红移、BPT/WHAN 分类与 SRGe 别名 |

## 增量门槛判读

- **逐源可取的增量**：Table 3 的 Keck-I/LRIS 晚期宿主主导谱 pPXF 拟合红移（含统计误差）、Tables 1–2 的 eROSITA X 射线/光学宿主对应体坐标与 `SRGe J...` 精化命名、Table 4 的 BPT/WHAN 宿主星系分类，以及正式期刊引用 `2026A&A...708A.374Z`。
- **不单独开源级卡的理由**：本文不含逐历元光学/UV/射电测光表（仅光谱与目录级参数），单行信息压入本索引卡已足够接手者定位原文。

## 待决

- 无。
