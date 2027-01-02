# 文献索引：Liang+2026（EP eFXT 档案光学对应体搜索专文，9 个库内源）

- paper_key: liang2026
- paper: Liang, Run-Duo et al. 2026, ApJ 999, 239（doi:10.3847/1538-4357/ae41b1；arXiv:2602.06321；IOP VoR 全文 HTML + Table 3 机读 ASCII 实读，bibcode 2026ApJ...999..239L）
- date: 2027-01-01
- helper: Rusty-Harpoon@Zcode(A)
- sources: EP240315a, EP240414a, EP240506a, EP241030a, EP250108a, EP250226a, EP250304a, EP250427a

## 为什么是文献级卡

EP 团队/合作者的 eFXT 档案光学对应体搜索专文（「first results」）：报告 9 个 high-confidence
eFXT 与 TNS/档案巡天对应体的匹配（其 Table 1），并对 EP240506a/AT 2024ofs 给出专节分析
（§3.2 + Table 3 多波段测光 59 行）。一次覆盖 8 个库内源（另有 EP240425a 库内尚无、按
out_of_repo 处理但未开 new-source Issue，仅在此备注）→ 按 §3.11 第 8 项建文献级索引卡。

## 涉及源一览

| 源 | 文中位置 | 表号 | 源级卡 | 增量判读 |
|---|---|---|---|---|
| EP240315a | Table 1 + 附录 A.1 | Table 1 | 无 | 复述已发值（z=4.859、GRB 240315C、AT2024eju）；不开卡 |
| EP240414a | Table 1 + 附录 A.2 | Table 1 | 无 | 复述已发值（SN 2024gsa=Ic-BL、z=0.401）；不开卡 |
| EP240506a | §3.2 + Table 1/3 + 附录 A.4 | Table 1/3 | 无（本源，随本 PR 直接入库） | 本 PR 的审核对象：Table 3 测光 59 行已与 lc 对账补录（56 行新增、3 行 GCN 转引留 GCN 出处） |
| EP241030a | Table 1 + 附录 A.5 | Table 1 | 无 | 复述已发值（GRB 241030A、z=1.411）；已随 PR（2027-01-01）审核完毕；不开卡 |
| EP250108a | Table 1 + 附录 A.6 | Table 1 | 无 | 复述已发值（SN 2025kg=Ic-BL、z=0.176）；不开卡 |
| EP250226a | Table 1 + 附录 A.7 | Table 1 | 无 | 复述已发值（GRB 250226A、z=3.315）；不开卡 |
| EP250304a | Table 1 + 附录 A.8 | Table 1 | 无 | 复述已发值（AT2025fhm、Ic-BL、z=0.2）；不开卡 |
| EP250427a | Table 1 + 附录 A.9 | Table 1 | 无（已 reviewed，增量压入本卡，见下） | ⚠️ Table 1 该行 T0/S_X/Separation/δt 四列印刷错误：与 EP250108a 行完全相同（`EP250427a \| 2025-01-08 12:47:35 \| 6.27 \| AT 2025inn \| GRB \| 0.31 \| 0.970`），系排版串行错误；同文附录 A.9 正文正确（「detected by EP/WXT at 03:38:45 UTC on 2025 April 27」）。不得从本文 Table 1 取 EP250427a 的 T0（差 79 天）；复核者应引附录 A.9 正文。该源已于 2027-01-01 审核（reviewed），按 §3.11 已审源不挂源级卡，增量留证于本行 |
| （EP240425a） | Table 1 + 附录 A.3 | Table 1 | 库外 | 库内无此源；按契约应走 new-source Issue，本卡仅备注 |

## 增量门槛判读

- **EP240506a（本源）**：Table 3 测光表为库内检索拿不到的数值（门槛 1），已随本 PR 入库。
- **EP250427a**：其 Table 1 行 T0 印刷错误（重复 EP250108a 行 2025-01-08 12:47:35），属
  「会影响换算的不同 T0」（门槛 2）；因该源已 reviewed（2027-01-01，同批），不另挂源级卡
  （validate 会按「已审源线索卡」告警），增量与证据完整保留于上表行内及「待决」节。
- **其余 6 源一律不开源级卡**：Table 1/附录 A 为已发表值复述（门槛 1/2 不过）；无新的正式
  文献引用增量（门槛 3 不过——各源 GCN/专文均已入库）。

## 待决

- EP240425a 库内无条目：是否提请 new-source Issue 建源（附录 A.3 给出 jetted-TDE 解释、
  无 z、radio 增亮 ≳170 d），由维护者裁定；本卡不做建源动作。
- Liang Table 1 中 EP250427a 行的 T0/S_X/Separation/δt 四列均印成 EP250108a 行同值——
  维护者是否需要向作者转达勘误，由维护者决定（证据已在「涉及源一览」表行内照录，
  HTML VoR 与 arXiv PDF 两版核对一致）。
