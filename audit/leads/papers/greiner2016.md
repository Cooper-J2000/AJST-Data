# 文献级索引卡：Greiner+2016（最大质量 GRB 宿主的尘埃遮蔽恒星形成——表 1/2「12 个宿主星系的 2013 ATCA/VLA 射电测光与深限」）

- paper_key: greiner2016
- paper: Greiner+2016, "Probing dust-obscured star formation in the most massive Gamma-Ray Burst host galaxies?", A&A 593, A17（DOI 10.1051/0004-6361/201628861；arXiv:1606.08285；VoR 全文 HTML 实取通读，表 1/2 单元格明细经 arXiv v1 PDF pdftotext -layout 提取——A&A HTML 将表渲染为链接、PDF DataDome 403）
- date: 2026-12-13
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB000210, GRB020127, GRB080319C, GRB090926B, GRB100621A, GRB110918A

## 为什么是文献级卡

大质量 GRB 宿主射电深限专篇（ATCA 2.1 GHz + VLA S-band 3.0 GHz，2013 年观测）。表 1「Observation log of the GRB host sample」逐段列出 12 个宿主的 2013 观测起止时刻/积分时长/标定源；表 2「GRB host flux density measurements」给 12 行流量（11 行 2σ 上限 + GRB 020819B 3 GHz 31±8 μJy 探测）；表 3 第一块给对应的射电导出 SFR 上限；附录 A 逐源注记文献史。12 源中 **7 个在库**：上 sources 键的 6 个（本卡服务对象）+ 本 PR 自身源 GRB020819B（其 3 GHz 31±8 行已随 PR #1830 入库 lc，本卡不再承载）；库外 5 个（见「待决」）。本卡随 GRB020819B 审核（PR #1830）建立：一审只收了本源行并在待决事项自认 6 源增量存在但未建卡，2026-12-13 复查（D1，数据级）指出漏交后按 §3.11 规则 8（6≥3）补建。

## 涉及源一览

表 2 脚注 a：「Upper limits are at the 2σ confidence level」。全部上限为 μJy/beam。表 1 的 pos.-error 列为「最佳已知余辉位」的不确定度（A&A 记号 0.̋5=0.5″）。下表数值**原样转录，未做任何换算/去重**（硬性禁令；库内现状为 2026-12-13 实查）。

| 源 | 表号/出处 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB000210 | 表 2 行 1 + 表 1 行 1–2 + §4.2 + 附录 A | 已转 Issue **#1847**（源级卡已删，2026-12-14） | existing（已 reviewed，Rusty-Harpoon@zcode 2026-10-29） | 2.1 GHz <32 μJy（2σ；flagged 29.6%，beam 5.̋83×3.̋18，PA 3.8°，强场源 24.3 mJy/beam @ 6.̋8）。ATCA 6A 两段：2013 FEB 08 01:28–08 12:19 UT（3.20 h）、FEB 10 03:06–10 11:23 UT（2.46 h）；标定 1934-638/0153-410。§4.2：对 Berger+2003 的 8.46 GHz 18±9 μJy 低显著度宿主探测「不提供进一步支持或否定」；SFR_radio<86 M☉/yr（表 3）。audit=reviewed、全仓 open PR 标题检索 0 命中（2026-12-13 实查）；其 `info/articles[]` 无本文、lc 无本文射电行（grep 0 命中）——增量未落地，接手者拿不到，故开源级卡 |
| GRB020127 | 表 2 行 2 + 表 1 行 3–5 + 附录 A | 有（`GRB020127.md`，本 PR #1830） | existing（未审核，audit=null） | 3 GHz <60 μJy（2σ；flagged 29.7%，beam 2.̋11×1.̋99，PA −44.2°，强场源 19.5 mJy/beam @ 12.̋4）。VLA B 三段：2013 NOV 05 13:48–14:30、NOV 07 13:03–13:47、NOV 08 12:47–13:29 UT（各 0.75 h）；标定 3C147/J0824+392。SFR_radio<1380 M☉/yr（表 3，z=1.9ph 光度红移）。audit=null、open PR 0 命中（2026-12-13 实查）；未审核源本可留待其审核吸收，但深限未单独发 GCN、且来源卡随本 PR 交付成本最低——卡已建，接手者可直接采用 |
| GRB080319C | 表 2 行 6（表内第 6 数据行） + 表 1 + 附录 A | 有（`GRB080319C.md`，本 PR #1830） | existing（未审核，audit=null） | 3 GHz <40 μJy（2σ；flagged 47.8%，beam 3.̋65×2.̋22，PA −13.6°，强场源 4.2 mJy/beam @ 1.̋1）。VLA B 一段：2013 NOV 05 23:27–NOV 06 00:09 UT（0.75 h）；标定 3C295/J1638+625。SFR_radio<976 M☉/yr（表 3）。附录 A 特别注记：Keck 300″ 蓝星系（Perley+2009 宿主解释、log M=12.22±0.47）「Recent evidence suggests that this large galaxy is a foreground object (Perley, priv. comm.), and thus the mass of the host of GRB 080319C remains unknown」——接手者核对该源 host_galaxy 时必读。audit=null、open PR 0 命中（2026-12-13 实查） |
| GRB090926B | 表 2 行 10 + 表 1 行 18–20 + 附录 A | 已转 Issue **#1848**（源级卡已删，2026-12-14） | existing（已 reviewed，Rusty-Harpoon@zcode 2026-11-01） | 2.1 GHz <26 μJy（2σ；flagged 34.3%，beam 4.̋95×2.̋99，PA 1.2°，强场源 25.1 mJy/beam @ 6.̋7）。ATCA 6A 三段：2013 FEB 08 01:45–08 12:36 UT（3.20 h）、FEB 10 03:23–10 14:22 UT（3.63 h）、FEB 12 01:01–12 12:31 UT（11.32 h）；标定 1934-638/0220-34。SFR_radio<171 M☉/yr（表 3）。audit=reviewed、open PR 0 命中（2026-12-13 实查）；lc 无本文射电行——增量未落地，故开源级卡 |
| GRB100621A | 表 2 行 11 + 表 1 行 21–22 + §4.3 + 附录 A | 已转 Issue **#1849**（源级卡已删，2026-12-14） | existing（已 reviewed，Rusty-Harpoon@Zcode(A) 2026-12-03） | 2.1 GHz <32 μJy（2σ；flagged 32.1%，beam 4.̋54×2.̋76，PA 4.2°，强场源 18.1 mJy/beam @ 17.̋6）。ATCA 6A 两段：2013 FEB 08 22:47–09 08:26 UT（4.52 h）、FEB 10 20:02–11 07:49 UT（2.00 h）；标定 1934-638/2005-489。SFR_radio<30 M☉/yr（表 3，全样本最深之一）。**摘要级结论**：该上限表明 Stanway+2014 报告的 2011-04 ATCA 5.5/9 GHz（120±32/106±42 μJy）「宿主探测」实为余辉辐射（§4.3/VoR：makes this interpretation very unlikely…implies that the flux measured in April 2011 was still the afterglow）。该源 `articles[]` 已登记本文（2026-12-13 实查）但射电行未收（grep 0 命中）——登记与数据脱节，接手者读源级卡即可补齐 |
| GRB110918A | 表 2 行 12 + 表 1 行 23–25 + 附录 A | 已转 Issue **#1850**（源级卡已删，2026-12-14） | existing（已 reviewed，Rusty-Harpoon@Zcode(R) 2026-12-09） | 2.1 GHz <22 μJy（2σ；flagged 30.2%，beam 8.̋52×2.̋66，PA −1.0°，强场源 19.0 mJy/beam @ 17.̋7；全样本名义最深限值）。ATCA 6A 三段：2013 FEB 08 02:03–08 12:53 UT（3.21 h）、FEB 10 02:49–10 11:43 UT（2.48 h）、FEB 13 02:00–13 10:39 UT（6.74 h）；标定 1934-638/0142-278（段 1、3）、0237-233（段 2）。SFR_radio<84 M☉/yr（表 3）。audit=reviewed、open PR 0 命中（2026-12-13 实查）；lc 无本文射电行——增量未落地，故开源级卡 |

（第 7 个库内源 GRB020819B = 本 PR 自身源：表 1 行 6–8 三段 VLA-B 观测 + 表 2 行 3 的 3 GHz 31±8 μJy（4σ）已按 PR #1830 入库 lc 行 36，射电峰位 ±0.3″ 已入库 info 定位；本卡 sources 键不重复登记。）

## 增量门槛判读

- **6 源全部过门槛、已各开源级卡**（status=extracted）：
  - 规则 1（GCN/目录检索拿不到的数值）：2013 年 ATCA/VLA 宿主深限从未单独发 GCN（正文/附录 A 无任何 GCN 号指向这批 2013 观测；一审待决⑤亦自认「增量门槛满足：表 2 数值为 GCN/目录检索拿不到的已发表深限」）；
  - 规则 3（新正式引用）：6 源中 5 源（000210/020127/080319C/090926B/110918A）此前 `articles[]` 未登记本文，本卡使其获得新 bibcode 级引用；GRB100621A 已登记（不算新增），但其射电行未收。
- **表 3 射电导出 SFR 上限列（<86/<1380/<976/<171/<30/<84 M☉/yr）与附录 A 的文献参数复述**：作者自算派生量，非测光本体；已注在各源级卡与上表判读列，接手者如需采纳须自行复核其公式与宇宙学参数（§3.2：Murphy+2011 eq.17、α=−0.75、Planck XIII 参数），本卡不搬运。
- 表 1 观测日志本身非测光数值，仅作各源级卡的时间锚原材料（原样时刻，未换算成 time/mjd——那是接手者的审核动作）。

## 待决

- ① **库外 5 源**（表 2 行 4/5/7/8/9：GRB030528 2.1 GHz <26、GRB050219 2.1 GHz <64（ATCA filler target，非原样本）、GRB080605 3 GHz <50、GRB081109 2.1 GHz <30、GRB090113 3 GHz <14）不在本库：2026-12-13 gh 实查均无 new-source Issue，故本卡**不带 `out_of_repo` 键**（契约要求该键内每源须已开 Issue；先例 daigne2026.md 同口径）。是否为其开 new-source Issue 由维护者裁定。
- ② **已处置（2026-12-14）**：4 张落在已 reviewed 源上的源级卡（GRB000210/GRB090926B/GRB100621A/GRB110918A）已按 §3.11 转为一源一 Issue（**#1847/#1848/#1849/#1850**）并从仓库删除（数据仓 commit `ff0f5a94`），卡内容（表 2 行原文、2σ 口径、beam/PA、表 1 观测段、候选行形态与时间锚要求）已完整迁入 Issue；`validate.py` 警告回到基线 2 条。
- ③ **GRB100621A 的 Stanway+2014 行语义（2026-12-14 更正）**：本文 §4.3 将该源 2011-04 的 5.5/9 GHz 检测改判为余辉辐射。**库内实测没有任何 Stanway+2014 行**（全表 grep 0 命中；该源现有射电行为 `Greiner+2013 A&A 560 A70` 的 5.5 GHz 137 与 9.0 GHz 150，另 345 GHz 35.5/23.6），故本条不是现存冲突；正确口径是：**将来若补入 Stanway+2014 数据，必须按本文 §4.3 标注为余辉辐射**，不得标成宿主辐射（已写入 Issue #1849）。
- ④ 本文 §4.1 对 GRB020819B（本 PR 源）另有宿主核 3 GHz 15±8 μJy 积分流量与 SFR 讨论——属本源审核范围内材料，已在本源 comment/lc 行注覆盖，不属本卡交接范围。
