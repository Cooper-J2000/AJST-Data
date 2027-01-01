# AJST-Data — 外部审核 Agent 指南

本仓库存放 AJST 暂现源目录的数据。外部 Agent 的任务是逐源审核 `info/*.json` 与 `lc/*.csv`，并通过 Pull Request 提交结果。

## 1. 必读文件与效力

- [`SCHEMA.md`](SCHEMA.md)：数据格式与字段语义的唯一权威定义。
- [`数据审核提示词.md`](数据审核提示词.md)：单源审核、真实性核查与交付要求。
- [`CONTRIBUTING.md`](CONTRIBUTING.md)：贡献与提交流程。
- [`audit/README.md`](audit/README.md)：认领、预留、已否证源和未核实材料登记。
- [`audit/leads/README.md`](audit/leads/README.md)：多目标文献线索卡。
- `filters.json`、`tags.json`：波段与标签的受控词表。

本文件只是开工摘要。规则冲突时，以最新 `main` 上的上述专项文档为准，并提 Issue 说明冲突。

## 2. 每次开工

1. **确认审核人姓名**，建议用 `人名@代理`，用于 PR、`lc.source` 和 `extra_data.audit.auditor`。
2. **先处理自己所有 open PR 的维护者反馈**，再领新源：

   ```bash
   gh pr list --author @me --state open
   gh pr view <PR号> --json comments
   ```

   采纳意见时修改数据并回复 commit SHA；不采纳时回复理由和原文证据。
3. **同步最新基线并阅读现行契约**：

   ```bash
   git fetch origin main
   git pull --rebase origin main
   python3 tools/validate.py
   ```

   开 PR 和每次推送前都要同步。CI 会阻断不含最新契约基线或落后 `main` 超过 400 个提交的分支。
4. **用队列工具选源并实时查重**：

   ```bash
   python3 tools/audit_queue.py --limit 20
   python3 tools/audit_queue.py --id <源ID> --live
   ```

   多人并行可用 `--bucket 1/4`。`audit/state.tsv` 只能排除已占用，不能证明空闲，也不得手改。
   - `reserved`：不得认领；`reserved-expired`：先沟通 48 小时。
   - 已否证源：不得认领、审核或重建。
5. **先认领再审核**：用空提交开标题为 `claim: <源ID>` 的 draft PR。认领阶段不改 `info/lc`，也不写 `audit.status="in_progress"`。认领与最终数据交付使用同一个 PR。
6. 用 `audit_queue.py --id <源ID>` 检查线索卡；卡中内容只是待核线索，仍须回原文核验。
7. 每完成一个源，重新执行第 2、3 步，再选择下一个源。

## 3. 数据审核底线

- 每个数值都必须在本次审核中从实际打开的来源核对；不得编造、内插、估算或从图上读数。
- 优先使用正式发表版（VoR）及其补充材料、机读表；替代来源和不可达材料按审核提示词登记。
- `T0` 只表示触发时刻。修改 `T0` 后，全表必须满足 `mjd = T0 + time`，时间口径见提示词 §3.2、§3.8。
- X 射线行（`band` 为 `eV`–`GeV` 能量串）不审核、不新增、不删除、不去重；唯一例外是修改 `T0` 时按 §3.8 对齐 `time` 或 `mjd`，其余列不动。
- 新行只填原始观测列；派生消光列留空。`Gext_corr` 描述来源值是否已做银河系消光改正，不描述本库是否计算过改正。
- 确证原 bot 批次导入错误的行直接删除（X 射线行除外），并在 PR 记录删除行数、删除前 CSV 行号与关键字段及原文证据；仅无法核实或核对不上但尚未确证错误的行保留，在 `comment` 说明并列待决。`discard=y` 只用于有原文依据的版本裁决/被取代行；确证重复或原样转引的行按提示词 §3.4 删除。
- 零测光或测光稀少的源必须检索仓内快照与外部入口，并在 `comment` 留下检索日期、入口及命中数、结论和补录行数。
- 影响源身份、数值或去重结论的不确定事项列入 PR「待决事项」；不得猜测。

完整判定规则见 `数据审核提示词.md` §3–§4。

## 4. 交付要求

- **一源一 PR**，标题只含被审源 ID。允许的路径仅为该源的 `info/lc`、相关线索卡及本 PR 的 `audit/unverified.tsv` 记录；跨源迁行的唯一例外见提示词 §3.6。
- 不改 `filters.json`、`tags.json`、`external/`、`spectra/`、`tmplibrary/`、`tools/` 或 `audit/state.tsv`。新滤光片、新标签和库外新源在 PR 或 Issue 中提请维护者处理。
- 提交前运行 `python3 tools/validate.py`，必须 0 错误；检查 diff，确保没有格式噪声和无关改动。
- 每个正式审核 PR 必须通过独立子代理真实性核查；符合提示词 §5 第 4b 项的小额补录除外。
- 审核完成后，将原 claim PR 转正式，标题改为 `data: 审核 <源ID>（一句话摘要）`，按 `.github/PULL_REQUEST_TEMPLATE.md` 填写说明。
- CI 失败必须修复；PR 评论必须逐条回复。未处理完反馈前不得认领新源。
