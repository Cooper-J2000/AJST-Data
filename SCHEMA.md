# AJST-Data 数据契约（SCHEMA）

> 本文件是 AJST-Data 数据格式的**唯一权威定义**。改动数据格式必须先改本文件。
> 机器校验：`python3 tools/validate.py`（纯标准库，任意环境可跑）。
>
> English summary: every transient is one `info/<id>.json` (metadata) plus an optional
> `lc/<id>.csv` (lightcurve points). Since format version **v2.30**, all canonical
> `info` keys are ALWAYS present — missing values are explicit `null`, never omitted
> keys. Lists (`alias`/`tag`/`sub_tag`/`articles`) are always arrays (possibly empty).
> Times: `T0` is ISO8601 UTC; lc `time` is seconds relative to T0; `mjd` is the
> authoritative absolute time (**由 `T0 + time` 换算时保留 7 位小数**，避免 4–5 位小数的
> 舍入破坏与 `time` 的自洽；直接来自来源的 `mjd` 按来源精度写)。Bands: every `lc` `band` is either a `filters.json`
> key (optical/UV/IR) or a numeric+unit string — `4.86GHz` (radio frequency) /
> `10keV` (X-ray, monochromatic Fν at 10 keV); see §3.1. Run `tools/validate.py`
> before submitting.

## 1. 目录结构与命名

| 路径 | 内容 | 命名规范 |
|---|---|---|
| `info/<id>.json` | 每个暂现源一份元数据 | `<id>` 只允许字母和数字（1–32 字符），与 JSON 内 `transient_id` 完全一致 |
| `lc/<id>.csv` | 每个暂现源一份光变点 | 同名 `<id>.csv`；纯信息源（无任何光变点）可以没有 CSV |
| `spectra/<id>/` | 每个暂现源一个子目录，公开光谱（统一 JSON） | 同名 `<id>` |
| `filters.json` | 滤光片/波段定义（消光改正、拟合用） | 键 = 波段 id |
| `tags.json` | 主/副标签索引 | 数组 `[{name, kind, description, color}]` |
| `tmplibrary/` | 光变模板库（ChromaShift 派生数据；`library.json` 为目录） | 见 `tmplibrary/` 内说明 |
| `external/<目录>/` | 外部目录与文献样本 | 各含 `README.md` + `parse.py` + `normalized.jsonl`，契约见 `external/SCHEMA.md` |

不进仓库的内容：`gcn/archive/`（可再生成）、`backups/`、本机名单文件。

## 2. `info/<id>.json` 字段契约

顶层对象。**v2.30 起全部规范键恒在**：值为空时显式写 `null`（列表写 `[]`），不省略键。
读取方应把「键缺失」与「键 = null」视为等价（兼容 v2.30 之前的旧文件）。

| 键 | 类型 | 空值 | 说明 |
|---|---|---|---|
| `transient_id` | string | 必填 | 源 id，与文件名一致；只允许字母数字 |
| `alias` | string[] | `[]` | 别名列表；只收录**真实有出处**的名字（SIMBAD/TNS/GCN 用名、官方目录名），禁止空串与「日期+触发序列」拼接伪形（详见《数据审核提示词》§3.10） |
| `ra` | number\|null | `null` | 赤经，十进制度，[0, 360]，J2000 |
| `dec` | number\|null | `null` | 赤纬，十进制度，[-90, 90]，J2000 |
| `T0` | string\|null | `null` | 参考时刻（触发/发现/峰值等），ISO8601 UTC（如 `2023-01-22T09:21:36Z`） |
| `T0_ref` | string\|null | `null` | T0 的取值依据（引用） |
| `T0_offset` | number\|null | `null` | T0 偏移量，秒（正 = 向后，负 = 提前）；纯元数据，不改写光变时间轴 |
| `T0_offset_ref` | string\|null | `null` | T0 偏移量的引用 |
| `Trigger_Instrument` | string\|null | `null` | 触发仪器（如 `Swift/BAT`、`IPN`） |
| `redshift` | number\|null | `null` | 红移 |
| `redshift_type` | string\|null | `null` | 红移类型，受控取值见下 |
| `redshift_ref` | string\|null | `null` | 红移引用 |
| `pos_error` | number\|null | `null` | 定位误差半径 |
| `pos_error_confidence` | string\|null | `null` | 定位误差的置信水平，受控取值：`90`（90% 包含半径）、`68`、`3sigma`、`1sigma`。**可选键**（2026-10-12 新增）：来源明确给出则填，未给出留空（或省略）并在 `comment` 写「来源未标注置信水平」。惯例：高能卫星探测器（Swift/Fermi/IPN）通常 90%，光学设备通常 1σ |
| `pos_error_unit` | string | 默认 `"arcsec"` | 定位误差单位 |
| `pos_ref` | string\|null | `null` | 定位引用 |
| `comment` | string\|null | `null` | 备注 |
| `tag` | string[] | `[]` | 主标签（如 `grb`、`sn`；受控词表见 `tags.json`）。`orphan-afterglow` 采用窄义：无已接受成协的高能触发；光学独立发现后确认成协的历史写 `comment`，不与该标签混用 |
| `sub_tag` | string[] | `[]` | 副标签（如 `lgrb`、`snii`） |
| `extra_data` | object\|null | `null` | 自由扩展字段（入库来源、抓取标记等），不做 schema 约束；其中 `params` 子键为规格统一物理量（`{"<key>": {"v","err","src"}}` 平铺结构，键注册表在代码仓库 `backend/params_registry.json`），其余子键自由扩展不变。**`catalog_data` 与 `derived` 两个键已于 v2.37（2026-11-04）全库删除，禁止再写回**（见 §2.1a） |
| `articles` | object[] | `[]` | 研究文章，见 §2.1 |
| `host_galaxy` | object\|null | `null` | 宿主星系，见 §2.2 |

**`redshift_type` 受控取值**（2026-10-12 新增；校验器按**警告级**检查）：

| 取值 | 含义 |
|---|---|
| `spec` | 光谱红移 |
| `phot` | 测光红移（**测光红移统一写 `phot`**；历史写法 `phot_z` 已废止并已归并） |
| `upperlimit` | 红移上限 |
| `spec-host` | 由宿主星系光谱得到的红移 |
| `value` | 早期导入只记了数值、未区分类型（历史存量，审核时逐步改判） |
| `est` | 估计值 / 理论推导值（**非实测**；必须在 `comment` 注明推导来源与性质。2026-10-12 维护者裁定**保留该取值**，`GRB090227B` 为其唯一用例：`Muccino+2013` 由 Ep,i–Eiso 关系理论反推 z=1.61±0.14） |

### 2.1 `articles[]` 元素

`articles[]` 只放**研究文章**（期刊/会议/预印本）。**GCN Circular 不登记**（2026-10-26 维护者裁定）：通告出处写在 `comment` 的核对记录与 `lc` 行的 `reference` 列。检索留证用的、与源相关的**样本/统计型论文**（仅把源列入样本表、不提供入库数值）同样允许登记（2026-12-31 维护者裁定）。`tools/validate.py` 对含 `gcn.gsfc.nasa.gov` / `gcn.nasa.gov` 链接的条目按警告级普查。

| 键 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 短引用名（如 `Smith+2023`） |
| `url` | string | 是 | 文章链接 |
| `title` | string | 否 | 标题 |
| `bibtex` | string | 否 | BibTeX 条目 |
| `source` | string | 是 | 录入者短标记：`bot` 或审核员账号名（与本源 `extra_data.audit.auditor` 同一字符串）。只记录入者，不得写说明性文字（`tools/validate.py` 按 ERROR 拦） |

### 2.1a `extra_data` 的骨架与禁用键（v2.37 起）

审核后 `extra_data` 只应出现这些键：

| 键 | 用途 |
|---|---|
| `audit` | 审核标记 `{status, auditor, date}`（必写，否则审核队列一直显示 free） |
| `params` / `params_computed` | 规格统一的物理量（12 个迁移键，逐量带 `src` 溯源）与计算日期 |
| `src` / `t0_note` / `t0_basis` | 入库来源、T0 判读依据与备注（历史形态，可保留） |
| `bot_created` / `ingest_source` / `merged_from` | 建库/导入管线留下的既有标记 |

**禁用键**（v2.37 全库删除，`tools/validate.py` 按 ERROR 拦，CI 会红）：

- `catalog_data`：外部目录（FERMIGBRST / 2FLGC / BATSE …）的原样 dump，1403 个源、40 万行级。
  原件留在 `external/<catalog>/` 作再推导原料，**不进 info**。
- `derived`：派生量。要保留就按 `params` 规格写（`{"v","err","src"}`），键名须在
  代码仓库 `backend/params_registry.json` 注册。

理由：这两个键让 info JSON 单文件涨到几十 KB～MB 级，且旧结构经 ETL 会原样进库，把已完成的
迁移退回去。既有历史里 `t0_note` 等**文字**里提到 "catalog_data" 不算违规——判据是**键**存不存在。

### 2.2 `host_galaxy` 对象

整个对象为 `null` 表示该源无宿主记录（导入语义：null = 删除库中宿主记录）。
对象内字段为空的键省略不写：

| 键 | 类型 | 说明 |
|---|---|---|
| `ra` / `dec` | number | 宿主坐标，十进制度 J2000 |
| `redshift` / `redshift_err` | number | 宿主红移及误差 |
| `redshift_type` | string | `spec` / `phot` 等 |
| `photometry` | object[] | 宿主测光点 `[{band, mag, mag_err, mag_sys, source}]` |
| `derived` | object | 拟合派生量缓存（M\*、SFR 等） |
| `comment` / `source` | string | 备注 / 来源 |

## 3. `lc/<id>.csv` 列契约

表头恰为下列 **24 列**（顺序固定）。空值一律为空字符串。`time`/`mjd` 语义见 §1 顶部说明。

| 列 | 类型 | 必填 | 允许值 / 说明 |
|---|---|---|---|
| `time` | float | 是 | 观测中心时间，相对 T0 |
| `time_err` | float | 否 | 时间误差（如半曝光时间） |
| `time_unit` | str | 是 | `s`/`sec`、`m`/`min`、`h`/`hour`、`d`/`day` |
| `mjd` | float | 否 | 权威绝对时间（T0 + time 换算；T0 为空时为空）；**换算时计算并保留 7 位小数**（见 §1 顶部说明）；若直接来自来源则按来源精度写。**2026-11-03 起 CI 阻断级**：同一 PR 改了 `T0` 时，全部行的 `mjd` 必须与 `T0 + time` 自洽（容差 1 s），见《数据审核提示词》§3.8 与 `tools/check_t0_timebase.py` |
| `band` | str | 是 | 波段标识，见 §3.1（`filters.json` 键，或频率 / 能量串） |
| `flux_density` | float | 是 | 原始流量密度值（或星等值）。**2026-10-29 起由 `validate.py` 以 ERROR 强制**：上限行的限度、探测行的测量值都必须写进本列，数值只写在 `comment` 里同样算违规；**2026-10-31 起同时强制「必须是纯数字」**：`~15`、`>21`、`15±0.2` 这类原文写法会让 ETL 写库时报错并使整批同步回滚，近似/上限语义写进 `comment` 与 `upperlimit`。`upperlimit=y` 时本列是**权威限值且必须为正**，不得直接填带符号的非显著强制测光；原测量值与误差可留 `comment` 备查 |
| `flux_density_err` | float | 否 | 原始误差（1σ） |
| `flux_density_unit` | str | 是 | `mJy`、`uJy`、`nJy`、`Jy`、`cgs`(erg/cm²/s/Hz)、`magnitude`（`1 nJy = 1e-6 mJy`；`Jy` 为 X 射线/射电行常用，见 §3.1） |
| `mag_system` | str | 条件必填 | `AB`/`Vega`；`flux_density_unit=magnitude` 时必填；**原文未声明星等系统时留空**并在 `comment` 注明（惯例可推定时须写明推定依据）。2026-10-12 修订 |
| `Gext_corr` | str | 是 | `y`/`n`：该行**录入的权威数值**是否已做银河系消光改正（2026-11-06 维护者裁定，只标记录入值状态、与后续是否处理无关）。`y` = 原文/来源已改正——本库**永不**对该行计算任何消光改正，派生列必须全空，且必须在 `reference` 或 `comment` 留证（`tools/validate.py` 按 ERROR 强制）。`n` = 原文明确未改正，或全文检索确认没有改正声明——用户点击改正/行编辑/坐标或滤光片变动时引擎计算改正量并写入右侧派生列，**本列保持 `n` 不变**，检索依据写入 PR 说明或维护者报告。**新审核/修改行必须明确填 `y` 或 `n`，空值不得机械补 `n`**；无法确认时列待决，既有空值逐行复核，不做全库批量填充。v2.39 的 `extra_data` 行级守卫列已删除 |
| `upperlimit` | str | 否 | `y`/`n`，是否上限（非探测），缺省 `n`。`y` 行的 `flux_density` 必须是正的权威限值；ATLAS 等非显著强制测光若采用 3σ 上限，按官方定义存 `3×duJy`，原始带符号通量及误差写 `comment`，不得把原始通量直接当限值 |
| `Gext_Alambda` | float | 否 | 银河系消光量，由后端消光程序给出 |
| `mag_Gextcor` | float | 否 | 消光改正后 AB 星等（Vega 先转 AB 再减 Aλ） |
| `mag_Gextcor_err` | float | 否 | 改正后星等误差（1σ），等于原星等误差 |
| `flux_density_Gextcor` | float | 否 | 改正后流量密度，单位固定 mJy |
| `flux_density_Gextcor_err` | float | 否 | 改正后流量误差（1σ），mJy |
| `flux_density_Gextcor_unit` | str | 否 | 固定 `mJy` |
| `weights` | float | 否 | 拟合权重，默认 1 |
| `discard` | str | 否 | `y`/`n`，是否弃点，缺省 `n` |
| `telescope` | str | 否 | 望远镜名称 |
| `instrument` | str | 否 | 仪器名称 |
| `reference` | str | 否 | 文献引用或数据源 |
| `comment` | str | 否 | 备注 |
| `source` | str | 否 | 录入来源（账户名 / 管线标识） |

**数值列解析（2026-10-31 起由 `validate.py` 逐行检查）**：`time`、`time_err`、`mjd`、
`flux_density`、`flux_density_err`、`mag_Gextcor`、`mag_Gextcor_err`、
`flux_density_Gextcor`、`flux_density_Gextcor_err`、`Gext_Alambda`、`weights` 在库内都是
数值型列，非空时必须能被 `float()` 完整解析且为有限值（科学计数法如 `2.72225e-4` 合法，`NaN`/`Infinity` 非法）：`flux_density` 违规记 **ERROR**（ETL 阻断，
见上表），其余列记 **WARN**。空值放行（`time_err`、`weights`、派生列等非必填列允许留空），
但**写了内容就必须是纯数字**——`weights=n` 这类串列错位会在这里直接报 WARN（`flux_density_Gextcor_unit` 是字符串列，本检查兜不住，仍需按 `mJy`/空 的值域人工核）。

### 3.1 `band` 两条车道

`band` 的值只有两类，解析端用同一个正则识别（代码仓库 `backend/fitting/jobs.py` 的
`_FREQ_BAND_RE`；大小写不敏感，容许内部空格）：

| 车道 | 取值 | 示例 | 进 `filters.json`？ |
|---|---|---|---|
| 一：光学 / UV / IR | `filters.json` 中已有的波段键 | `r`、`V`、`J`、`TESS` | 是（新波段由维护者另提配置 PR，外部数据 PR 不得修改） |
| 二：射电 / 亚毫米 | 「数字 + 单位」串，单位 `Hz`/`kHz`/`MHz`/`GHz`/`THz` | `4.86GHz`、`250GHz` | 否 |
| 二′：X 射线 | 「数字 + 单位」串，单位 `eV`/`keV`/`MeV`/`GeV`（光子能量） | `10keV` | 否 |

- 库内惯例**无空格**（写 `4.86GHz`，不写 `4.86 GHz`）；同一源内保持一致。
- 同一波段的**不同发表值**（`4.8GHz` / `4.86GHz` / `4.9GHz`）是不同文献的不同测量，
  **不得**互相归一化或合并。
- **K 系列三键并存（2026-12-03 维护者裁定）**：`K-prime`、`Ks`、`K` 是三个独立滤光片，
  来源明确哪个就记录哪个，不得互相归并。`K′` 与 `infra-Kp` 均规范记为 `K-prime`；
  后者须在行 `comment` 简要说明「原文 infra-Kp，按 K-prime 记录」。不得另设 `infra-Kp` 键。
- X 射线行语义：能量串（如 `10keV`）表示 **10 keV 处的单色流量密度 Fν**，**不是**能段
  积分流量；单位由该行 `flux_density_unit` 给出（库内 Swift/XRT 的 `10keV` 行多为 `Jy`，
  来源 UKSSDC Swift Burst Analyser）。**X 射线行同样必须满足 `mjd = T0 + time`**：导入时的
  `mjd` 由 `T0_old + time` 算出，因此 `T0` 一经改正，该源 X 射线行的时间轴必须对齐，口径按
  《数据审核提示词》§3.8 二选一，**优先「保 `mjd`、平移 `time`」**（`time_new = time_old −
  (T0_new − T0_old)`，`mjd` 与其余列不动——`mjd` 是来源发布的绝对时刻，不该被 T0 裁定改写）；
  只有该行 `time` 本就是新 T0 口径时才 `mjd := T0_new + time`。两种都只动其中一列，
  `flux_density`、`band`、`upperlimit`、`comment` 等一律不动（2026-10-31 裁定、2026-11-14 修订）。
  `validate.py` 的「mjd 与 T0+time 不自洽」警告与 `tools/check_t0_timebase.py` 的阻断级检查
  对 X 射线行同样生效。
- `tools/validate.py` 逐行检查 `band`：为空、或不在上述两条车道内 → **错误**（见 §5）。

## 4. `filters.json` / `tags.json`

- `filters.json`：对象，键 = 波段 id；每项必备数值 `wavelength`（埃），可选 `type`、`Vega2AB`、`description`、`extra_data`（含透过率曲线等）。新增键须采用官方或 SVO 等可复核的响应曲线并记录出处；`TESS` 对应 SVO `TESS/TESS.Red`（2026-12-09 落地）。
- `tags.json`：数组，元素 `{name, kind, description, color}`；`kind` ∈ `main`/`sub`。

## 5. 校验

```bash
python3 tools/validate.py            # 全量校验，结构性错误 → 退出码 1
python3 tools/validate.py --strict   # 值域警告也算失败
```

- `lc` 的 `band` 逐行检查是否落在 §3.1 的两条车道内、是否为空：越界算**错误**
  （`filters.json` 缺失/损坏时只报根因一次并跳过车道一判定，不逐行报错）。
- **警告级检查**（2026-10-12 新增，`--strict` 下算失败）：
  - `info.alias` 含空字符串、或含「日期+触发序列」拼接形/10 字符截断形（别名伪形；逐项收集后**汇总成一条警告**，存量见 Issue #69）；
  - `info.redshift_type` 不在 §2 的受控取值集内；
  - `info.pos_error_confidence` 不在受控取值 `{90, 68, 3sigma, 1sigma}` 内；
  - `lc` 的 `mjd` 与 `T0 + time` 不自洽（差 > 1 s；逐文件**汇总成一条警告**）—— 通常意味着换算出的
    `mjd` 只写了 4–5 位小数（舍入即达秒级），见 §3 `mjd` 的 7 位小数要求。该容差与三层验收的
    L3 不变量（`test_time_agrees_with_mjd_and_t0`）一致，把问题拦在 PR 阶段而不是入库之后。
- GitHub Actions 会对每个 push / PR 自动运行同一脚本（`.github/workflows/validate.yml`），
  跑的是非 `--strict` 模式 —— 因此 band 越界会直接让 PR 变红。
- PR 另跑 `tools/check_photometry_semantics.py --strict`：只阻断本 PR 新增的 24 列不可区分重复行、
  以及新增/修改的非正上限；历史存量只作基线，不因该守卫批量判红。同历元/设备/文献的活跃行
  同时含探测与上限时给出警告，要求按来源块完成版本裁决。
