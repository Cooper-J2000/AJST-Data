# 文献索引：Bellm+2011（RHESSI 准热模型时间分辨谱学，博士学位论文）

- paper_key: bellm2011
- paper: Bellm E. C. 2011, PhD dissertation「Studies of Gamma-Ray Burst Prompt Emission with RHESSI and NCT」（UC Berkeley；eScholarship: uc/item/4641m3kn；OpenAlex W78979235）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)（GRB020715 审核 PR #2105 顺带建卡）
- sources: GRB020715, GRB021008, GRB021206, GRB030329A, GRB030519B, GRB031111, GRB040228, GRB040810, GRB060805B

## 为什么是文献级卡

该学位论文第 4 章对 9 个高 S/N RHESSI GRB 做时间分辨谱学（Band/BBPL/BBCPL），第 5 章给单脉冲
样本的热演化分析；表 4.1 列各源拟合区间起点 T0 与子区间边界，表 4.2 与 Wigger+2008 时积分
Band 参数对标。涉及本库 9 个源，逐源开卡收益低，压成一张索引。

**VoR 状态**：eScholarship（加州大学机构库）2026-12-19 实测可取得全文 PDF（158 页），
已下载并存 `work/batch59/GRB020715/downloads/bellm2011_thesis_rhessi_nct.pdf`。
学位论文无期刊 VoR；其与 Wigger+2008（期刊 VoR）互为独立分析。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB020715 | 表 4.1、表 4.2、图 4.2/4.16、§4.4.3 | 无（本 PR #2105 已审核） | extracted | 高 S/N 样本 T0=19:21:08.666（4 子区间）、单脉冲样本 T0=19:21:07.907（8 子区间）；时积分 Band α=−0.71(+0.11/−0.10)、Ep=477(+59/−52) keV、β=−2.79(+0.24/−0.50)（90% CL）；已写进本源 info comment |
| GRB021008 | 表 4.1、表 4.2、§4.3 | 无 | extracted | 拟合能段 100 keV–17 MeV；区间起点 07:01:01.399（16 子区间） |
| GRB021206 | 表 4.1、表 4.2、图 4.4 | 无 | extracted | 区间起点 22:49:12.951（32 子区间）；与 Wigger+2008 的 4.5 MeV 硬化结论互为独立检验 |
| GRB030329A | 表 4.1、表 4.2 | 无 | extracted | 区间起点 11:37:25.954（13 子区间）；HETE 对标值转引 Vanderspek+2004/Sakamoto+2005 |
| GRB030519B | 表 4.1、表 4.2 | 无 | extracted | 区间起点 14:04:52.951（8 子区间） |
| GRB031111 | 表 4.1、表 4.2 | 无 | extracted | 区间起点 16:45:20.776（4 子区间） |
| GRB040228 | 表 4.1、表 4.2 | 无 | extracted | 区间起点 00:08:50.910（11 子区间）；β 未约束（<−2.52） |
| GRB040810 | 表 4.1、表 4.2 | 无 | extracted | 区间起点 14:16:40.241（4 子区间）；β 未约束（<−2.52） |
| GRB060805B | 表 4.1、图 4.18、§4.4.3 | 无 | extracted | 单脉冲样本（5 子区间），起点 14:27:15.989 |

库外源（未列 `out_of_repo`，因未开 new-source Issue）：GRB031027 亦在表 4.1/4.2 中。

## 增量门槛判读

- 表 4.1 的「T0 (UT)」是**谱拟合区间起点（作者自选 BayesBlocks 分段历元）**，不是触发时刻，
  不得用作各源 T0；对触发时刻只作旁证（起点晚于 IPN/目录触发数秒属正常上升时间）。
- 时积分 Band 参数（表 4.2，90% CL）与 Wigger+2008 表 4（1σ）同源对标，接手者引用任一方须
  注明置信水平口径。
- 单脉冲样本的热演化（图 4.16–4.18、kT/R 演化）为作者自算，GCN/目录拿不到，但属拟合派生量，
  建议接手者仅在 info comment 记要点。

## 待决

- 无。
