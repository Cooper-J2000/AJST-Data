# 贡献指南（CONTRIBUTING）

> 本仓库欢迎任何人 / 任何外部 agent 校验、扩充、提交数据。
> English: Anyone — human or automated agent — may validate, extend, and submit data
> to this repository. The data contract is [SCHEMA.md](SCHEMA.md); validate with
> `python3 tools/validate.py` (stdlib-only) and submit via pull request.

## 1. 四种工作方式（审核 / 校验 / 扩充 / 提交）

### 1.1 审核（audit）——外部贡献推荐入口

当前最有价值的贡献形式。库中已有数据一律视为「未核实」，逐源复核、把源从「未核实」变成「已核实」是项目最核心的工作。

把 [`数据审核提示词.md`](数据审核提示词.md) 里的「提示词本体」整段发给你的 agent（Claude Code / Cursor / ZCode 等）——支持项目指令文件的 agent（如 ZCode、Claude Code、Codex）还会自动读仓库根的 [`AGENTS.md`](AGENTS.md)（摘要版，权威仍是提示词），它会先与你确认**审核人姓名**，再用队列工具挑源、开 draft PR 认领，然后按约定完成单源复核：

挑源 + 认领 → 身份核验 → T0 口径统一 → 逐行溯源核对与补充（**零测光源须检索仓内快照与 GCN/ADS 并留证**） → 去重 → 元数据与 `extra_data.audit` 标记 → `tools/validate.py` → **独立子代理真实性核查** → 单源 Pull Request。

**并行查重（多个合作方同时审核时必做）**：`python3 tools/audit_queue.py --limit 20` 挑源、`--bucket 1/4` 分片；`--live` 的实时查询是判据，离线读 [`audit/state.tsv`](audit/state.tsv)（只能**排除已占用**、不能**确认空闲**；契约见 [`audit/README.md`](audit/README.md)）。开工用**空提交**开 `claim: <源ID>` draft PR，不得改 `info/lc` 或写入 `extra_data.audit.status="in_progress"`；认领只由 open PR 派生——一个源同时只应有一个未过期认领（普通源 14 天 / 巨源 30 天）。

**PR 上的 CI 守卫（红=必须改）**：`validate.py`（结构 + 逐行，含 `flux_density` 非空等 ERROR）、`check_photometry_semantics.py --strict`（只判 PR 新增的不可区分行与非正上限，历史存量不批量判红）、`check_pr_scope.py --strict`（**一源一 PR** + 改动路径白名单，越界改 `filters.json`/`tools/` 会红）、`check_duplicate_claim.py --strict`（同源多 PR 时**后开者**红）、`check_branch_freshness.py --strict --max-behind 400`（契约基线过期或落后 >400 会红，**不是仅警告**）、`check_t0_timebase.py --strict`（改 T0 后全表时间轴必须自洽）、`check_jd_mjd.py --selftest` 与 `--strict`（JD→MJD 换算错误会红）。reserved 源与线索卡检查是警告级，不得当成阻断项；完整级别以 `.github/workflows/validate.yml` 和 `jd-mjd.yml` 为准。另外：**维护者在你自己 open PR 下的评论就是审核意见**，处置完（改数据 + 回复 `commit sha`，或写明未采纳理由）才领下一个源（提示词 §2 第 2 条 / §5 第 8 项）。

**维护者自留的源不得认领**：`--id <源ID>` 显示 `reserved`（台账 [`audit/reserved.tsv`](audit/reserved.tsv)，`--reserved` 可列全部）时，不要开工、不要开 `claim:` PR；到期变 `reserved-expired` 后按 48 小时沟通协议处理。自留是维护者的授权性预留，不是排队，也不进 `state.tsv`。

**多目标文献**：一篇文献涉及多个库内源时，除自己那一源照常走流程，只能为**过了增量门槛**的其他源写 `audit/leads/<源ID>.md` 源级卡（只写信息、不写状态，**不改变目标源的 free/claimed/reviewed 判定**）；覆盖 ≥3 个库内源的文献先建一张 `audit/leads/papers/<paper_key>.md` 文献级索引卡（一篇一张，只做索引、不代替源级卡）。纯「汇总表转引 GCN」的行不开源级卡（2026-10-24 起）。挑源时用 `--id` / `--leads` / `--paper <key>` 查看。格式见 [`audit/leads/README.md`](audit/leads/README.md) 与 [`audit/leads/papers/README.md`](audit/leads/papers/README.md)。

要点：一源一 PR；数值必须本次从来源原文实际核对得出，严禁臆造/内插/估算；**以正式发表版（VoR）为准，arXiv 只在确实拿不到 VoR 时替代**，补充材料/机读表必须实际取到核对；派生列（`Gext_*`）一律留空；拿不准就停下来问。契约（`SCHEMA.md`、本文件、`audit/README.md`、`audit/leads/README.md`）效力高于该提示词。

### 1.2 校验（validate）

```bash
git clone https://github.com/Cooper-J2000/AJST-Data.git
cd AJST-Data
python3 tools/validate.py
```

零第三方依赖，任意 Python 3 环境可跑。发现错误请提 Issue 或直接 PR 修复。
`--strict` 模式把值域警告（如非法 `y/n` 取值）也算失败。

### 1.3 扩充（extend）

新增一个暂现源 = 新增一对文件：

1. `info/<id>.json`：按 [SCHEMA.md](SCHEMA.md) §2 的字段契约。**全部规范键都要写**，
   无值的写 `null`（列表写 `[]`）；`<id>` 只允许字母数字，且与 `transient_id` 一致。
2. `lc/<id>.csv`（可选）：按 SCHEMA.md §3 的 24 列契约，表头顺序固定。
3. 数据必须可溯源：`articles` 填文献（`name`/`url`），光变行 `reference` 列填出处。
   抓取/整理自其它目录时在 `extra_data` 注明来源（如 `{"src": "..."}`）。
4. 提交前本地跑 `tools/validate.py`，必须 0 错误。

修改已有条目同理：直接改对应文件，保证改完仍过校验。

### 1.4 提交（submit）

1. Fork 本仓库，在分支上提交，发起 Pull Request。
2. Commit 信息格式：`data: <中文或英文简述>`，例如
   `data: 新增 SN2024xyz 光变（来源 Li+2024）`。
3. PR 描述里写清：**数据来源**（文献/目录/通告）、**涉及源列表**、**校验结果**
   （`tools/validate.py` 输出末尾一行）。
4. CI（GitHub Actions）会自动重跑校验；红了请修好再请求 review。

## 2. 不要提交的内容

- `gcn/archive/`（GCN 存档，体积大且可再生成，见 README 接入方法）
- `backups/`、任何数据库 dump
- 未获授权的私有/内审数据；仅提交**已公开发表或公开通告**的数据
- 大体积二进制（光谱请用统一 JSON 文本格式放 `spectra/<id>/`）

## 3. 数据质量与引用

- 本库数据批量汇集自已发表文献与公开通告，质量审核仍在进行（见 README 免责声明）。
  贡献者对自己提交数据的准确性负责；拿不准的字段留 `null`，并在 `comment` 说明。
- 使用本库数据请遵循 CC BY 4.0（署名）；`external/` 子目录数据还需引用各自原始文献。
