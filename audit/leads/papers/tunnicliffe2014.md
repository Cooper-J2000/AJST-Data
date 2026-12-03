# 文献级索引卡：Tunnicliffe+2014（“无宿主”短暴余辉与深度成像研究）

- paper_key: tunnicliffe2014
- paper: Tunnicliffe, R. L., et al. 2014, MNRAS 437, 1495-1510（DOI 10.1093/mnras/stt1975；arXiv:1402.0766；LJMU 机构库 VoR PDF 已实取）
- date: 2026-12-03
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB090305, GRB091109B, GRB110112A, GRB111020A
- out_of_repo: 无（正文 4 个重点短暴均已核实库内存在）

## 为什么是文献级卡

该文针对 3 个“无宿主”短暴（GRB 090305A、GRB 091109B、GRB 111020A）发表了自有 Gemini-S/GMOS、VLT/FORS2 与 VLT/HAWK-I 光学/近红外测光表（表 1–表 3，均已做 Schlegel+1998 银河系消光改正，Gemini 为 AB、VLT 为 Vega），并在 §2.3 讨论了 GRB 110112A（WHT/ACAM 与 Gemini-S/GMOS）。审核 GRB090305（PR #1308）时实取发布版 VoR PDF，按 §3.11 建立本索引卡，供后续接手者直接查阅。

## 版本状态

通过 LJMU 机构库（`researchonline.ljmu.ac.uk/id/eprint/5698/1/Tunnicliffe_2014_MNRAS_437_1495.pdf`）实取并核对正式发表版 VoR PDF（MNRAS 437, 1495-1510，16 页），并与 arXiv:1402.0766 TeX 源逐表核对一致。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB090305 | §2.1、表 1、图 1–2 | 无（本源随 PR #1308 已审核） | extracted | 表 1 共 7 行（Gemini-S/GMOS r′/g′/i′ 5 探测 + 晚期 r′ 上限 + VLT/FORS2 R 上限，均已银消改正）已全数核对入库；并经 Gemini 归档证实表 1 第 6 行起始日期 2009-03-16 系 2009-03-14 笔误 |
| GRB091109B | §2.2、表 2、图 3–4 | 无 | mention-only | 过增量门槛：表 2 含 VLT/FORS2 R 与 VLT/HAWK-I J/K 自有测光/上限（Vega，已做 E(B-V)=0.17 银消改正），接手审核该源时请直接核对 VoR 表 2 |
| GRB110112A | §2.3 | `audit/leads/GRB110112A.md`（既有卡） | mention-only | 正文 §2.3 讨论 WHT/ACAM i′ 探测与 Gemini-S 晚期无探测及宿主环境（无单独测光表） |
| GRB111020A | §2.4、表 3、图 5–6 | 无 | mention-only | 过增量门槛：表 3 含 VLT/HAWK-I J 与 VLT/FORS2 R_SPECIAL 自有测光上限（Vega，已做 E(B-V)=0.43 银消改正），§2.4 另报偏置星系 FORS2 光谱弱发射线候选红移 z=0.019，接手时请直接核对 VoR 表 3 |

## 增量门槛判读

- GRB091109B（表 2）与 GRB111020A（表 3）均含未单独见于 GCN 的 VLT 自有测光与消光口径（`Gext_corr=y`，Vega），接手者请直接打开 VoR 表 2/3 逐值核对；按 §3.11 本 PR 先建文献级索引卡，不触碰其他源数据文件。
- GRB090305 已在本 PR #1308 完成核验入库。

## 待决

无。
