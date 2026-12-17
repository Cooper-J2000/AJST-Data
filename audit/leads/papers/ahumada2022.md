# 文献索引：Ahumada+2022（ZTF 短暴对应体搜索战役文，9 个库内源）

- paper_key: ahumada2022
- paper: Ahumada et al. 2022, ApJ 932, 40（DOI 10.3847/1538-4357/ac6c29，VoR PDF 19 页已实读；arXiv:2203.11787 为同文预印本）
- date: 2026-12-18
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB180913A, GRB180523B, GRB180626C, GRB180715B, GRB181126B, GRB200514B, GRB200826A, GRB201130A, GRB210510A

## 为什么是文献级卡

本文是 ZTF 对 Fermi-GBM 短暴的 ToO 搜索战役汇总（约 2 年、9 次 ToO 触发 + GRB 200826A 专篇转引），
一次性覆盖 **9 个库内源**（含本卡随附 PR 审核的 GRB180913A）。结构：§4 逐暴战役叙述（中位限、
覆盖简报、候选体处置）+ Table 1（9+1=10 个 SGRB 的 γ 射线参数：trigger/JD/T90/90%与50% C.R. 面积/SNR/
Epeak/fluence/P_SGRB）+ Table 2（筛选效率计数）+ Table 3（逐暴战役汇总：覆盖面积/概率%/时段/曝光/
中位限/候选体数）+ Table 4（候选体清单：ZTF 名/坐标/发现星等/红移/否证理由）。

## 涉及源一览

| 源 | 文中位置 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|---|
| GRB180913A | §4.5 + Fig.3 + Fig.5（ZTF18abvzfgy）| Table 1/2/3/4 | 无（本 PR #1949 直接审核完毕） | VoR 归属证据已用（Sept 15 夜归属矛盾→待决①） |
| GRB180523B | §4.1（候选体=Coughlin+2018b GCN 22739 转引） | Table 1/2/3/4 | 无 | 汇总表转引 GCN，不开卡 |
| GRB180626C | §4.2（=Coughlin+2018a GCN 23379 转引） | Table 1/2/3/4 | 无 | 汇总表转引 GCN，不开卡 |
| GRB180715B | §4.3（=Cenko+2018 GCN 转引） | Table 1/2/3/4 | 无 | 汇总表转引 GCN，不开卡 |
| GRB181126B | §4.6（=Ahumada+2018 GCN 转引） | Table 1/2/3/4 | 无 | 汇总表转引 GCN，不开卡 |
| GRB200514B | §4.7（=Ahumada+2020/Reusch+2020a 转引） | Table 1/2/3/4 | 无 | 汇总表转引 GCN，不开卡 |
| GRB200826A | §4.8（专篇=Ahumada+2021；本文仅综述） | Table 1/2/Fig.7/8 | 无 | 数值全在专篇，不开卡 |
| GRB201130A | §4.9（=Reusch+2020b 转引） | Table 1/2/3 | 无 | 汇总转引，不开卡 |
| GRB210510A | §4.10（=Anand+2021 转引） | Table 1/2/4/Fig.6 | 无 | 汇总表转引 GCN，不开卡 |

## 增量门槛判读

- **一律不开源级卡**：各源光学中位限/覆盖度均为其对应 GCN 通告的转引或压缩（文中逐处注明 GCN 出处，
  见上表）；Table 1 γ 参数转引自公开 Fermi 目录（von Kienlin et al. 2020）＝仓内 `external/fermi_gbm`
  快照可得；Table 4 是「其他暂现源（候选体）」清单而非 GRB 本身测光。
- **顺带核对建议（不构成开卡门槛）**：接手上述各源的审核员可对照 Table 4 的候选体终判列
  （LDT/Keck/P200 谱分类与 z，如 ZTF18abvzfgy=SN Ic z=0.04、ZTF18acrkkpc=SN II z=0.061 等）核销各自
  GCN 候选体的否证链；Table 3 的「时段」列（如 GRB180913A 行 8.3–39.0 hr）为战役级粗口径，
  与各 GCN 的逐夜起点并存。
- GRB180913A 已随本卡所在 PR（#1949，2026-12-18）完成审核：T0 由误锚的 ZTF 观测起点改正为 GBM
  目录触发时刻，6 行 ZTF/LCO 中位上限逐行溯源 GCN 23324。

## 待决

无新增（GRB180913A 的「GCN 23324 写 GRB 180913B、VoR 归 180913A」归属矛盾已在数据 PR #1949
待决① 提出，由维护者裁定）。
