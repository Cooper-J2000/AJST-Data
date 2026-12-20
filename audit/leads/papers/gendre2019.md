# 文献级卡：Gendre+2019（ulGRB 判据样本）
- paper_key: gendre2019
- paper: Gendre, B., Joyce, Q. T., Orange, N. B., Stratta, G., Atteia, J. L., Boër, M., 2019, MNRAS 486, 2471（DOI 10.1093/mnras/stz1036；arXiv:1904.04550）「Can we quickly flag Ultra-long Gamma-Ray Bursts?」；VoR（OUP）整站 403，取值以 arXiv v1 为准（见正文）
- date: 2026-12-19
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB101225A, GRB111209A, GRB121027A, GRB130925A, GRB170714A, GRB060111A, GRB060218A, GRB121211A, GRB140413A, GRB141031A, GRB141121A, GRB161129A, GRB081028A, GRB090417B, GRB111016A, GRB111123A, GRB111215A, GRB121217A, GRB130606A, GRB140114A, GRB150616A
- out_of_repo:

## 为什么是文献级卡
本文研究超长暴（ulGRB）的快速判别：表 1 gold 样本（T_X>5×10^3 s）、表 2 silver 样本
（10^3 s<T_X<5×10^3 s，doubtful）、表 3 control 长暴样本，各给 T90 与 T_X；表 4 给各源
BAT 谱提取（起始 UTC、积分时长、谱指数、流量）。全文样本共 21 源（表 1 gold 5＋表 2 silver 7＋
表 3 control 9），全部库内已存在（0 库外），远超文献级卡门槛，建本卡做索引。

## 涉及源一览

| 源 | 表号/节 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| 全部 21 源（上列 sources） | 表 1/2/3＋表 4 对应行 | 无（待各源认领） | mention-only | T90 一列为转引 BAT 目录/GCN（无增量）；T_X 为本文自定义口径（XRT 硬 X 射线持续时长），可作 comment 级备注；silver/gold 分类为**非受控词表**的文献分类，仅供 comment 引用，不得映射成 sub_tag（ulgrb 虽为 tags.json 既有受控词、库内 7 源在用，但均用于明确分类；silver 明确标 doubtful，非明确分类） |
| GRB141031A | 表 2、表 4 | 无（已随 PR #2098 审核） | extracted | T90=920 s（同 GCN 17010）、T_X=1100 s，silver（doubtful）ulGRB 候选——已按通告 T90 判 lgrb 并在 comment 记 silver 候选；详情见 PR #2098 |

## 增量门槛判读
- 表 2/3 的 T90 为转引（Swift/BAT 目录口径），纯转引不开源级卡。
- T_X 与 silver/gold 分档是本文自有判据：对疑似 ulGRB 的源（如 GRB141031A、GRB121211A、
  GRB161129A）可作为 comment 的文献分类引用（增量判据 3 的弱形式），不构成 reclassify 依据。
- 表 4 为前 300 s 谱拟合（谱指数/流量）：X 射线谱参数，非测光，不入 lc；如需登记进
  info 需走 params 注册表，由维护者决定。

## 待决
- VoR（OUP）整站 403（Radware），取值以 arXiv v1 为准；若维护者可通读 VoR 请顺带核对表 2-4。
- tags.json 已有 `ulgrb` 受控词（库内 7 源在用，均为来源表/研究文章的明确分类）；本文
  silver（doubtful）分档是否可作加 `ulgrb` 标签依据（如 GRB141031A）——维护者裁定；
  裁定前各源不自造标签、不据 doubtful 分档加标。
