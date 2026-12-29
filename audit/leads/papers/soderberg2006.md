paper_key: soderberg2006
paper: Soderberg A. M., Nakar E., Berger E., Kulkarni S. R. 2006, ApJ 638, 930, "Late-Time Radio Observations of 68 Type Ibc Supernovae: Strong Constraints on Off-Axis Gamma-Ray Bursts", DOI 10.1086/499121（arXiv:astro-ph/0507147；ApJ VoR PDF 已实际取得逐值核对，iopscience.iop.org/article/10.1086/499121/pdf HTTP 200）
date: 2026-12-28
helper: Rusty-Harpoon@Zcode(A)
sources: SN2002ap,SN2002bl,SN2003jd

## 为什么是文献级卡

68 个近距离（d≲200 Mpc）Type Ibc 超新星的晚期 VLA 射电普查（主体为 2003 Oct 15–Nov 2 一轮
8.46 GHz 观测＋个别源的更早/更晚历元），用于对 off-axis GRB 成协给出统计约束。核心表：

- 表 1：SN 2003jd 专表（4 历元：2003 Oct 29 / Nov 4 / Nov 15、2005 May 12；4.86/8.46/22.5 GHz；
  脚注 b：All flux densities are given as 1σ rms；脚注 a：Δt 按近似爆发日 2003 Oct 21 UT 计）；
- 表 2：68 个 SN 一行式晚期射电普查表（SN 名/宿主/距离/爆发日期/IAUC/观测日期/Δt/流量密度；
  脚注 d：除 SN 1991D 外均为 8.46 GHz、值=1σ rms）。

本卡建卡于 SN2003jd 数据审核（其表 1 全部 4 历元＋正文 §2.1 3σ 限值已随数据 PR 入库）；
表 2 覆盖的 68 个 SN 中除 SN2003jd 外另有两库内源（SN2002ap/SN2002bl），按 README 契约以本卡
索引、不代开源级卡。

## 涉及源一览

| 源 | 表号 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| SN2003jd | 表 1（4 历元×3 频段）＋表 2（2005 May 12 行）＋正文 §2.1 | 无（数据已随 SN2003jd 审核 PR #2382 入库） | extracted | 表 1 全部 4 历元＋正文 3σ 限值已入库（flux_density 以 3σ 限值入库、1σ rms 原值记 flux_density_err）；表 2 本源行（2005 May 12、Δt=569 d、±15 μJy）与表 1 末历元为同一观测 |
| SN2002ap | 表 2 行「2002ap e,h」 | 无 | mention-only | 晚期 VLA 程序测量：2003 Oct 17、Δt=626 d、29 μJy（1σ rms，8.46 GHz；爆发日期 2002 Jan 28–29、IAUC 7810、宿主 NGC 628、9.3 Mpc）。可得性评估：库内 lc 现有射电行为 Berger+2002 早期历元与 GCN 1237/1244/1248，该晚期值未单独发 GCN——潜在真增量，接手者取得 VoR 后自行核对去重与 3σ 口径（脚注 h：早期射电数据见 Berger+2002，已在库） |
| SN2002bl | 表 2 行「2002bl e,f」 | 无 | mention-only | 晚期 VLA 程序测量：2003 Oct 17、Δt=624 d、39 μJy（1σ rms，8.46 GHz；爆发日期 2002 Jan 31、IAUC 7845、宿主 UGC 5499、67.8 Mpc）。可得性评估：库内 lc 现仅 2 行（GCN 1266 早期 4.86/8.46 GHz），该晚期值未单独发 GCN——潜在真增量，接手者同上（脚注 f：早期射电上限见 Berger+2003a） |

## 增量门槛判读

- **过门槛（潜在源级卡对象）**：SN2002ap、SN2002bl 的表 2 晚期单历元测量——作者自测、
  未单独发 GCN，属「库内 GCN/目录检索拿不到的数值」；本卡只索引不载值，由各源审核者
  按增量门槛自行开卡入库。
- **不过门槛**：SN2003jd——建卡时（2026-12-28）其表 1/正文限值已随数据 PR 全量入库，无需源级卡。
  表 2 其余 65 个 SN 均库外（本卡不逐行列表；接手新源审核时按 §3.3 检索规则自查表 2）。

## 待决

- 无（表 2 为一行式普查表，各源是否入库由该源审核者按增量门槛与 §3.3/§3.4 自行裁定）
