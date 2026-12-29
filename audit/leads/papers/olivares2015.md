- paper_key: olivares2015
- paper: Olivares E. et al. 2015, A&A 577, A44（DOI 10.1051/0004-6361/201321936；arXiv:1502.00630。VoR aanda.org DataDome 拦截、CDS VizieR 软 404（2026-12-28 实测，已登记 GRB101219B 的 audit/unverified.tsv 行）；arXiv v1 TeX 附录表 A1/A2/A3 逐值核对）
- date: 2026-12-28
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB081007A, GRB091127A, GRB101219B

## 为什么是文献级卡

Olivares+2015（GROND 三 SN 专篇）附录给出三个库内 GRB-SN 的**完整 GROND 七波段测光表**：
表 A1（GRB 081007/SN 2008hw）、表 A2（GRB 091127/SN 2009nz）、表 A3（GRB 101219B/SN 2010ma）。
数值未单发 GCN（各源 GCN 只有一两个历元快报），属「库内 GCN/目录检索拿不到的测光表」→ 三源全部过增量门槛。
GRB101219B 的表 A3 已在本 PR（#2500）内全量入库并裁决时标口径，故本源不再留源级卡。

**全表共性口径（对三张表同样成立，接手者必读）**：
1. 各表表注给出 `t0 = <触发时刻> MJD`（A1: 54746.225；A2: 55162.976；A3: 55549.686，均为 BAT 触发的 3 位舍入值）。
2. `t−t0` 列为**曝光中点**口径——实证：GRB 101219B 的 GCN 11478（同一 GROND 团队）明写二历元
   "03:10 UT mid-time"，与表 A3 的 0.446 d（=03:10:04.8 UT）精确吻合；若按「起点」解读会差 Δt/2
   （最长 9.85 ks 块差 83 min）。本 PR 据此把库内 Dainotti/webtool 块（起点+Δt/2 的错误中点）修正为中点口径。
3. 附录卷首声明：三张表均**已做银河系前景消光改正**（Schlegel+98）→ 按现行契约 `Gext_corr=y`（须留证）。
4. 全文「All magnitudes throughout the paper are in the AB system」→ JHK 也是 AB（勿按 GROND 惯例 JHK=Vega 填写）。
5. 各表另有 host 改正声明，**逐表不同**：A1 `AV,host=0.68±0.08 (SMC)` 且 g′r′i′z′ 做了 host 图像相减；
   A2 `AV,host<0.03 (LMC)` 未改正（可忽略）；A3 `AV,host=0.12±0.01 (SMC)`。host 改正≠银河系改正，
   不影响 `Gext_corr` 的取值，但须写进行 comment。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB101219B | A3 | 无（本 PR #2500 直接审核入库） | extracted | 132 行已入库；中点口径+去重+Gext_corr=y 已裁决 |
| GRB081007A | A1 | `audit/leads/GRB081007A.md` | extracted | 库内已有 Dainotti2024;Olivares2015 92 行，但疑带「起点+Δt/2」时标错误与重复导入（235 行空 reference 块），须按本卡口径重查 |
| GRB091127A | A2 | `audit/leads/GRB091127A.md` | extracted | 库内无 Olivares+2015 行（现仅 Filgas2011 GROND/Cobb2010/Roming2017），表 A2 全部为增量 |

## 增量门槛判读

- 三源均过门槛（判据 1：未单发 GCN 的已发表测光表；081007A 另过判据 2：库内现值时标口径疑错）。
- 无「仅汇总转引」内容——正文其余表（宿主极限 t2、SN 拟合 t4/t7、标准星 t6）不涉库内源测光，不开卡。

## 待决

- GRB081007A 现存 235 行空 reference GROND 块与 92 行 Dainotti2024;Olivares2015 块疑为同数据双导入
  （与 GRB101219B 同型缺陷），接手者按本卡第 2/3 条口径逐值重查后处置；需维护者认可的仅时标口径本身
  （本 PR 已在 A3 上先行采用中点口径，见 #2500 差异说明）。
