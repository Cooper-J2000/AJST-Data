# AJST-Data — agent 必读（每次开工先读这一页）

本仓库是 AJST 暂现源光变目录的**数据**仓库（`info/*.json` + `lc/*.csv`，GRB / 超新星 / FRB 等）。
**唯一权威是 [`数据审核提示词.md`](数据审核提示词.md)**——本文件只是入口与最常违规项的摘要，
**冲突时以提示词为准**。

## 开工顺序（缺一不可）

0. **先清自己手上的反馈**：`gh pr list --author @me --state open`，逐个 `gh pr view <n> --json comments`。
   维护者在**你自己** open PR 下的评论就是审核意见，**处理完（改数据 + 回复 commit sha，或写明未采纳理由）才允许领新源**
   （提示词 §2 第 2 条 / §5 第 8 项）。已合并/已关闭的不必回看。
1. 通读 `数据审核提示词.md`（尤其 §2 开始之前、§3 单源审核流程、§7 禁止事项、§8 自检清单）；
2. 契约补充：`SCHEMA.md`、`CONTRIBUTING.md`、`audit/README.md`、`audit/leads/README.md`、`filters.json`、`tags.json`；
3. `python3 tools/audit_queue.py --id <源ID>` 查状态：`reserved` = 维护者自留，**不得认领、不得开 claim PR**；
4. 开工第一件事用**空提交**开 `claim: <源ID>` **draft** PR；不得改 `info/lc` 或写入 `extra_data.audit.status="in_progress"`，认领只由 open PR 派生。审核与子代理核查通过后转正式，标题改 `data: 审核 <源ID>（一句话摘要）`；
5. PR 正文按 `.github/PULL_REQUEST_TEMPLATE.md` 填（对应提示词 §5 七要素）；
6. **[硬要求] 开 PR 之前必须 `git fetch origin main && git pull --rebase origin main`**：本 PR 的 head
   必须包含当前 base，且**必须包含 base 上最近一次改动契约文件（`SCHEMA.md` / `数据审核提示词.md` /
   `tools/validate.py` / `tools/check_photometry_semantics.py`）的提交**。CI 的 `check_branch_freshness.py --strict` 会拦：契约基线过期
   （分支不含那次提交）或落后 base > 400 个提交 → **红**，红着不能合。修法只有一条：rebase 后重推
   （2026-11-14 维护者裁定；背景：11-14 批次 10 个 PR 用 v2.39 的 25 列表头、135 行 `Gext_corr=y`
   旧语义，全是「基线早于契约定版」的机械缺陷，只能二次打回）。
7. **每交付一个源后**：`git fetch origin main && git log --oneline HEAD..origin/main`。有变动先
   `git pull --rebase origin main` 再挑下一个源；新提交若碰到你刚提交的源、或你下一个要审的源，
   先读改动再动手。维护者会直接改 `info/`、`lc/`、`tools/` 与文档，这条保证**我方改动在你的下一次任务里一定可见**
   （提示词 §2 第 10 条 / §5 第 7 条，2026-10-24 新增）。PR 页面上那条「分支落后」的 CI 注解会列出
   落后多少提交、落后哪几个。

## 最常被违反的 7 条（细节见提示词）

1. **PR 有评论就要回**（§2 第 2 条 / §5 第 8 项，2026-10-29 新增）：维护者评论＝审核意见。采纳就改数据并在回复里给
   `commit sha`，不采纳就写理由 + 证据；**不得静默重推同一 diff**。有未处理反馈时不领新源。
2. **`lc/` 为空或行数偏少的源必须检索并留证**（§3.3，2026-10-24 新增）。先查仓内
   `gcn/archive`（45 563 篇 Circular 全文）、`external/rssgrbag`、`external/grbsn_webtool`，再查
   GCN 站 / **ADS 或 SciX** / TNS；`comment` 末段按「**检索日期 + 入口与篇数 + 结论 + 补了几行**」留证。
   **只写一句「已检索」不算留证。** 检索到的探测与上限，只要有明确时间锚点（绝对时刻，或 `+26.3 h`
   这类相对触发时长），就要入库，不能只写 comment。
3. **`T0` 只能是触发时刻**（§3.2）：GCN 通告里观测窗口的起止时刻（`from 07:00-09:30 UTC`、
   `through to 04:55:50 UT`、`starting at 13:40 UT`）**不得**写进 `T0`；通告只给「窗口 + 相对触发时长」时，
   用该时长反算触发时刻并在 `T0_ref` 写明依据。见 Issue #84。
4. **X 射线行（`band` 为能量串，如 `10keV`）不改、不删、不新增、不参与去重**（§3.3 / §3.4 / §7）。
5. **一源一 PR**（CI 的 `check_pr_scope.py` 会拦：一个 PR 只能碰一个 `info/lc` 源）。**唯一放行形态是跨源迁行**（提示词 §3.6）：一个源带 `info/<id>.json` 承载审核结论，其余源只出现 `lc/<id>.csv`；两个源都改 `info` 仍违规。旧的「§3.7 源级处置也要拆成两个 PR」说法已作废，迁行本身跨源、无法拆开。不动别人的源、不动 `spectra/` `tmplibrary/` `external/` `tools/`；不手改 `audit/state.tsv`；
   库外新源用 `new-source` Issue，不擅自新建 `info/<id>.json`。
6. **提交前 `python3 tools/validate.py` 必须 0 错误**（含新增的「每行 `flux_density` 非空」ERROR）；PR 另受 `tools/check_photometry_semantics.py --strict` 增量语义守卫约束（不可区分行、非正上限）；`--strict` 的告警看「相对基线是否新增」，
   不要用退出码当唯一判据（main 上本来就有历史告警）。
7. **分支基线必须跟得上契约**（2026-11-14 起 CI 阻断，`tools/check_branch_freshness.py --strict`）：
   开 PR 前、每次推之前 `git pull --rebase origin main`。判据是「head 是否包含 base 上最近一次改
   `SCHEMA.md` / `数据审核提示词.md` / `tools/validate.py` / `tools/check_photometry_semantics.py` 的提交」＋「落后 > 400 提交」。
   拿旧契约写数据（25 列表头、`Gext_corr=y` 旧语义、`catalog_data` 键）一律红，不要指望维护者替你 rebase。

## 最近更新（外部 agent 请注意版本）

- **2026-12-17**：`flux_density_unit` 新增 `nJy`（`1 nJy = 1e-6 mJy`），24 列不变；数值列支持科学计数法，但必须是完整有限数值，`NaN` / `Infinity` 非法。前端小流量与误差改为三位有效数字自适应显示，不改存储精度。

- **2026-12-17**：`orphan-afterglow` 固定为「无已接受成协高能触发」的窄义；独立发现后成协的历史写 `comment`，不与 orphan 标签混用。校验器对 orphan + GRB 形别名 / 高能或后随仪器 / `meta_trigger` 给聚合警告，必须回原始证据人工裁决，不设置 `grb + orphan` 硬互斥。后随仪器不得冒充触发设备；改 T0 时保持 MJD 不变并重算 time。

- **2026-12-17**：保持 24 列契约不变，新增版本裁决与限值语义：同观测的 GCN→VoR 修订只留一个默认有效版，早期版置 `discard=y` 留证，不得无依据写“不同管线”；`upperlimit=y` 的 `flux_density` 必须是正的权威限值，ATLAS 非显著强制测光按官方 `3×duJy` 存 3σ 上限、原测量留 `comment`，30 s 曝光起点统一加 15 s。PR 新增 `tools/check_photometry_semantics.py` 阻断不可区分行与非正上限，历史存量不批量判红。详见提示词 §3.3/§3.4 与 SCHEMA §3/§5。

- **2026-12-14**：**补录类 PR 允许轻量正文**（提示词 §5 第 4b 项、PR 模板首行例外条款）：对已 reviewed 源的同源增量、≤3 行、不动 `T0`/定位/红移/分类/`alias` 时，标题写 `data: 补录 <源ID> …`、正文首节 `Close #<Issue>`，用六节轻量结构（改动清单 / 原文→库内值对照 / 时间锚算式 / 去重说明 / 判据实录 / 出处取件方式）替代七要素，并以「原文→库内值逐格对照表」替代独立子代理核查；涉及 `T0`/定位/分类/多源时仍按 §6 强制子代理核查。本批 #1851–#1854 为首例。

- **2026-12-09**：外部反馈修复批次固化了五条审核规则：原表时间语义须独立证明、来源块全量审计、数值与版本标签绑定、原始字段变化使派生缓存失效、外部反馈必须回 VoR 原文（反例：Kumar+2022 Table A1 三个 GIT 值仍带 `>`，不得改成探测）。`TESS` 滤光片键已按 SVO `TESS/TESS.Red` 落地；后续 TESS 数据逐源回 VoR/MRT 补录去重，不批量转抄。详见提示词 §3.2、§3.3、§3.6、§8。

- **2026-12-03**：`Gext_corr` 空值不得机械补 `n`（提示词 §3.3、SCHEMA §3）。原文已改正填 `y` 并留证、派生列全空；原文明确未改正或全文检索确认无改正声明才填 `n`，检索依据写入 PR 说明或维护者报告。无法确认列待决，既有空值逐行复核，不做全库批量填充。

- **2026-12-03**：K 系列波段裁定（提示词 §3.3、SCHEMA §3.1）：保留 `K-prime`、`Ks`、`K` 三个独立键，来源明确哪个就记录哪个，不得互相归并；`K′` 与 `infra-Kp` 均规范记为 `K-prime`，其中 `infra-Kp` 必须在行 `comment` 简要说明原始写法。不得另设 `infra-Kp` 键。历史「无键暂记」或「未入库」留痕不构成批量迁移/补录依据。

- **2026-11-30**：定位采用优先级裁定（提示词 §3.1 新增条目）：有已发表文献的光学/NIR 对应体坐标时**优先于** XRT 增强位与触发仪器地面位；改坐标须在 `comment` 留旧值备查，`pos_error_confidence` 勿沿用 XRT 的 90% 口径。维护者已按此改 4 个高红移 GRB（060116A/090423A/240218A/250314A，commit `936e32b2`）。

- **2026-11-14**：两条硬变更：
  1. **分支基线从「软要求」升为 CI 硬闸**（见上面「开工顺序」第 6 条与「最常被违反」第 7 条）：
     `tools/check_branch_freshness.py --strict` 现在会在「分支不含 base 上最近一次契约提交」或
     「落后 > 400 提交」时失败。11-14 批次里 10 个 PR 用 v2.39 的 25 列表头、3 个 PR 共 135 行
     `Gext_corr=y` 旧语义，都是基线过期造成的机械缺陷。
  2. **X 射线行随 `T0` 改动的口径修订**：《数据审核提示词》§3.3 / §7 与 `SCHEMA.md` §3 原来写
     「只动 `mjd` 一列」，现统一为 §3.8 的两条路径，**优先「保 `mjd`、平移 `time`」**
     （`time_new = time_old − (T0_new − T0_old)`，`mjd` 不动）——`mjd` 是来源发布的绝对时刻，
     不该被 T0 裁定改写；只有该行 `time` 本来已按新 T0 重写过时才 `mjd := T0 + time`。
     两条都必须让 `|mjd − (T0+time)| ≤ 1 s`（`check_t0_timebase.py` 阻断级）。

- **2026-11-06**：`Gext_corr` 语义**维护者裁定重定义**（v2.40），以 `SCHEMA.md` §3 与本仓
  《数据审核提示词》对应条目为准：
  1. `Gext_corr` 只描述**录入的权威数值**是否已做银河系消光改正：`n` = 未改正（本库引擎可在
     用户点击改正等情形下计算，改正量写入 `Gext_Alambda`/`mag_Gextcor*`/`flux_density_Gextcor*`
     派生列，**本列保持 `n`**——「算没算过」由派生列有无体现，不看本列）；`y` = 录入权威值已改正
     （原文/来源已改正），**本库永不对该行计算任何改正，派生列必须全空**。
  2. 审核录入「原文已改正」行时填 `y` **即生效**，且必须在 `reference` 或 `comment` 留证
     （`validate.py` 按 **ERROR** 强制；`y` 行带派生值同样 ERROR）。
  3. v2.39 曾短暂引入的 `lc` 第 25 列 `extra_data`（行级守卫标记）**已删除**，契约回到 24 列；
     存量库已完成迁移（引擎改正行 y→n 共 80,614 行；「原文已改正」行 311 行记 `y`）。
     **不要**在历史 PR 里看到 `extra_data` 列就模仿——那是已撤销的机制。

- **2026-11-04**：`extra_data` 骨架固化（v2.37），**旧键不得写回**：
  `catalog_data`（1403 个源的目录原样 dump）与 `derived`（603 个源的派生量）已全库删除。
  `tools/validate.py` 对这两个**键**报 **ERROR**（CI 红）；判据是「键」，`t0_note` 等文字里提到不算违规。
  派生量按 `params` 规格写（`{"<key>": {"v","err","src"}}` + `params_computed`，键须在
  `backend/params_registry.json` 注册），外部目录原件留在 `external/`。**解 rebase/merge 冲突时禁止用
  「保留 ours」把这两个键恢复**（本批 55 个 PR 里 28 个的分支仍是旧结构，逐个剥离过）。
  条文：`SCHEMA.md` §2.1a、《数据审核提示词》§3.5、PR 模板「元数据硬检查」栏。
**同批另立两条数据卫生口径**：`discard`/`upperlimit`/`Gext_corr` 全库基线 **0 行为空**（新行写 `y`/`n`，
不要留空）；`sub_tag` 只填 `tags.json` 受控词表词条，表里的 `--`/`UB^` 这类占位符是「无值」，**必须留空**
（曾因此被 ETL 注册成两个垃圾 tag）。
- **2026-10-29**：三条契约硬化（本批 155 个 PR 审核暴露）：
  1. **PR 有评论就要回**（§2 第 2 条 / §5 第 8 项）：领新源前先 `gh pr list --author @me --state open` 扫自己 PR 的
     维护者评论，改数据 + 回复 `commit sha`（或不采纳理由）后才允许继续；PR 模板新增「前序 PR 反馈处理」栏。
  2. **一源一 PR 由 CI 强制**：新增 `tools/check_pr_scope.py`（`validate` job 内运行）——`info/lc` 源集合 >1 或改动路径
     越界（如 `filters.json`）即红；维护者 PR 豁免。§3.7 源级处置同样要拆两个 PR。
  3. **`flux_density` 每行必须非空**：`validate.py` 升级为 ERROR。上限行的限度、探测行的测量值都要写进列，
     只写在 `comment` 里不算（本批 5 个 draft PR、94 行犯此错，`main` 上基线是 0 行）。
  另：**空转认领可被提前释放**（§5.6）——认领 72 h 内零提交零更新、维护者留言无回应者，维护者直接关闭并释放源
  （先例 #342–#344 `GRB001019`/`GRB010326A`/`GRB021125`，10-26 → 10-29 释放）。

- **2026-10-26**：三条维护者裁定，已落进契约与校验器：
  1. **`articles[]` 不收 GCN 通告**（§3.5、SCHEMA §2.1）。通告出处只写在 `comment` 的核对记录与 `lc` 行的
     `reference`；`articles[]` 只放研究论文（DOI/arXiv）。`validate.py` 新增警告级普查「articles 含 GCN 通告」
     （存量回扫后应归零）。
  2. **alias 伪形豁免**（§3.10）：伪形在 `comment`/`extra_data` 文本里带证据串 **`<GCN nnn> … 原文用名`**
     （同段内既有通告编号、又出现该别名原文写法）即视为有出处、不计入伪形普查；没有证据串的照旧计入。
     `validate.py` 现已自动豁免并单列「另 N 项豁免」。这条回答了 Issue #69 的白名单申请。
  3. **`sub_tag` 可用来源表的 `t90` 字段判定**（§3.9）：须在 `comment` 写明 `t90=<值>±<误差> s（<目录/通告>）`
     并注明「按目录 t90 判 lgrb/sgrb」；禁止自己从光变曲线现算 T90。冲突时仍留空待决。
- **2026-10-24**：§3.11 线索卡加**增量门槛**（只有「库内 GCN/目录拿不到的量、不同口径、新的正式文献引用」
  才开源级卡；纯汇总表转引 GCN 不开卡），并新增**文献级索引卡** `audit/leads/papers/<paper_key>.md`
  （一篇多源文献一张，覆盖 ≥3 个库内源时先建；契约见 `audit/leads/papers/README.md`）。
  工具同步：`audit_queue.py --paper <key>` / `--check-leads`（PR 守卫，警告级）、`validate.py` 校验文献级卡、
  PR 模板加「多目标文献线索」一栏；历史已合并的源级卡**不追溯回滚**。
- **2026-10-24**：§3.3 新增「零测光 / 测光稀少的源：检索义务与留证」，并同步 §8 自检清单；
  同日 §3.3 写明「历史上限有时间锚点才入库」，检索入口加入 **SciX**（= ADS 升级版，2026-11-16 ADS 并入 SciX）；
  `tools/audit_queue.py --id` 与 `tools/validate.py` 也会就零测光留证给出提示/警告。
- **2026-10-12**：无滤光片 → `band=G` + comment（不新增臆造波段）；`T0_offset` 只记真实爆发时刻相对
  **设备自动触发** T0 的偏移，且要求 `|offset| > 1 s`。

## 不确定时

按提示词 §7 分 A / B 两档：A 档（影响数据对错或源身份）写进 PR 说明的「待决事项」等维护者裁决；
B 档按默认动作处理并写进 `comment`。两档都**不得臆造**；拿不准就停下来问用户。
