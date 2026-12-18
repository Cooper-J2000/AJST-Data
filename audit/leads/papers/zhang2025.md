# 文献级索引：Zhang et al. 2025（Zhang+2025）

- paper_key: zhang2025
- paper: Zhang Y.-Q. et al. 2025, ApJL 987:L38（DOI 10.3847/2041-8213/ade0aa），"Multi-instrument Search for Gamma-Ray Counterpart of X-Ray Transients Detected by EP/WXT"
- date: 2026-12-18
- sources: GRB240414A, GRB240930B, GRB241030A, GRB241101A, GRB241104A, GRB241115A, GRB241206A, GRB241223A

## 涉及源一览

| 源 | 表号/出处 | 源级卡 | 增量判读 |
|---|---|---|---|
| GRB241104A（EP241104a） | 表 3 + 表 4（γ 对应体探测与谱拟合） | `leads/GRB241104A.md`（extracted） | ETJASMIN γ 触发时刻、T90/T50、cpl 谱参数为新测量；表 1 WXT 时刻比 γ 触发晚 ~4 min，矛盾待接手者核对 |
| GRB241115A（EP241115a） | 表 2（ETJASMIN 3σ 通量上限，Insight-HXMT） | `leads/GRB241115A.md`（extracted） | ETJASMIN 上限为 GCN/目录检索拿不到的新数值 |
| GRB240414A（EP240414a） | 表 2 | 无卡（源已 reviewed） | 2026-12-18 复核时尚未审到该文；源已 reviewed，按 §3.11 不建卡（表 2 行：2024-04-14T09:53:05.000 Insight-HXMT UL 2.85/8.90/9.37 0.90/28.14/29.63 2.85/8.90/9.37） |
| GRB241030A（EP241030a） | 表 3 + 表 4 | 无卡（源已 reviewed） | 同上（γ 触发 2024-10-30T05:48:11.600、T90≈170.20 s、Band 谱；表 1 WXT 06:33:18.000 比其晚 45 min，矛盾原样存疑） |
| GRB241101A（EP241101a） | 表 2 | 无卡（源已 reviewed） | 同上（2024-11-01T23:52:49.000 Fermi/GBM UL 3.76/1.93/1.24 1.19/6.10/3.92 3.76/1.93/1.24） |
| GRB241206A（EP241206a） | 表 2 | 无卡（源已 reviewed） | 同上（2024-12-06T16:34:47.000 Fermi/GBM UL 4.84/2.75/1.70 1.53/8.70/5.37 4.84/2.75/1.70） |
| GRB241223A（EP241223a） | 表 2 | 无卡（源已 reviewed） | 同上（2024-12-23T07:21:23.000 Fermi/GBM UL 4.13/2.27/1.47 1.31/7.17/4.65 4.13/2.27/1.47） |
| （EP241107a） | 仅图 2/图 3 刻度 | 无卡 | 图上读数不可入库；表 2 另有 "EP241107aa"（带 aa 后缀）与 GRB241107A 的对应关系未核对 |

## 版本状态

VoR PDF 已从 IOP 直接下载并通读（ApJL 987:L38, 20pp，AAS 开放获取）；无另设补充材料。
注意：PDF 双栏排版的表 3/表 4 中，误差的 ±（上标/下标）两行被 pdftotext 拆行，归属不可靠——
源级卡原样照录拆行文本并标注「未核对」。

## 备注

- 表 1 为 GCN 汇编（各 EP 暂现源的 WXT 参数转引自对应 GCN 通告），按 §3.11 增量门槛不开源级卡。
- `sources` 列库内已存在的源（§3.11），是否有源级卡由 validate.py 警告跟进；另 5 个库内源在本文献覆盖范围内但已 `reviewed`
  （其审核未及本文献），按 §3.11 第 6 条「卡长期滞留（源已 reviewed）由 validate.py 警告、维护者清理」不建卡、相关信息保留在上表备查（2026-12-18 记）。
- 本卡由 GRB240930B 审核（PR #1984）提出；GRB240930B 自身在表 3/表 4 的行已并入本源 info comment
  备查（γ 参数非光学测光，未入 lc）。
