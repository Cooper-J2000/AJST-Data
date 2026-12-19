paper_key: drout2014
paper: Drout M. R. et al. 2014, ApJ 794, 23, "Rapidly Evolving and Luminous Transients from Pan-STARRS1", DOI 10.1088/0004-637X/794/1/23（arXiv:1405.3668，OA）
date: 2026-12-03
helper: Rusty-Harpoon@Zcode(A)
sources: PS1-10ah,PS1-10bjp,PS1-11qr,PS1-12bb,PS1-12brf,PS1-12bv,PS1-13dwm

## 为什么是文献级卡

Pan-STARRS1 Medium-Deep Survey（PS1-MDS）快演化亮暂现源（FBOT/RET）奠基样本文章：共 14 个源（Gold 6 个 + Silver 4 个 + Bronze 4 个），其中 **7 个已是库内源**（Gold 全部 6 个 + Silver 的 `PS1-13dwm`）。核心增量为 IOP VoR 机读光学测光表 **Table 2**（`apj500456t2_mrt.txt`，共 535 行，覆盖 13 个源）以及宿主星系光谱/物理性质表（Table 3/Table 5）与实测光变参数表（Table 4）。上述测光未发 GCN/TNS，属于库内检索拿不到的原始一手数值（满足 §3.11 增量门槛 1）。

## 版本与可用性（2026-12-03 实核）

- **IOP VoR 全文及全部机读表均实测直通（HTTP 200，无 Radware 拦截）**：
  - 文章 HTML：`https://iopscience.iop.org/article/10.1088/0004-637X/794/1/23`
  - 文章 PDF：`https://iopscience.iop.org/article/10.1088/0004-637X/794/1/23/pdf`
  - **Table 2 机读测光表（MRT，535 行）**：`https://content.cld.iop.org/journals/0004-637X/794/1/23/revision1/apj500456t2_mrt.txt`
  - Table 1/3/4 ASCII：`https://iopscience.iop.org/0004-637X/794/1/23/suppdata/apj500456t{1,3,4}_ascii.txt?doi=10.1088/0004-637X/794/1/23`（注：t5_ascii 端点返回 500，Table 5 可从 VoR HTML/PDF 完整读取）
  - VizieR 镜像目录：`J/ApJ/794/23`（`table1` 14 行、`table2` 535 行；2026-12-03 实测 CfA 镜像目录元数据可达，但后端 Postgres 连接临时报错，直接取 IOP 官方 MRT 即可）。

## 原文口径要点（供后续接手者参考，原样记录、未做换算）

- **波段与星等系统**：PS1/GPC1 `g_P1`, `r_P1`, `i_P1`, `z_P1`（Table 2 另有极少数 Gemini/GMOS、Magellan/IMACS 补充点见 §2.4：`PS1-11bbq`, `PS1-12brf`, `PS1-13ess`）；Table 2 表头明确为 **AB Mag**；`emag = -99.90` 哨兵值代表 `3σ` 上限（入库时清空 `flux_density_err`、置 `upperlimit=y`）。
- **银河系消光改正（`Gext_corr`）**：**Table 2 全部为未做银河系消光改正的原始观测星等（`Gext_corr=n`）**。双重证据：① §3.1 原话「Stars represent our observed magnitudes corrected for distance and MW extinction」；② Table 4 检验 `m_obs,max − M_obs,max = DM − 2.5 lg(1+z) + A_MW` 对 `PS1-11qr` 四波段残差 `<= 0.009 mag`，并对 `PS1-10ah`/`PS1-10bjp`/`PS1-12bb`/`PS1-12brf`（高消光 `E(B−V)=0.084`）等典型源亦稳定吻合（仅个别表行如 `PS1-12bv z_P1`、`PS1-13ess r_P1` 存在异常偏离），数学上确证 Table 2 未做银消改正。
- **红移口径**：Table 3 标明了每个源光谱的目标是 `Host` 还是 `Transient`！仅拍宿主光谱的源（`PS1-10ah`, `PS1-10bjp`, `PS1-11qr`, `PS1-13dwm`, `PS1-13ess`）顶层 `redshift_type` 须修正为 `spec-host`（`host_galaxy.redshift_type = "spec"`）。
- **协同文献提醒**：
  - `Ho+2020`（DOI `10.3847/1538-4357/ab8bcf`，IOP VoR 可达）Table 7 给出了 `Drout+2014` 样本中 12 个 PS1 源（含本库 6 个：`PS1-10ah`, `PS1-11qr`, `PS1-12bb`, `PS1-12bv`, `PS1-12brf`, `PS1-13dwm`；不含 `PS1-10bjp`）的 **VLASS 3 GHz 射电非探测上限**（带 Δt 时间锚点，相对 Drout+2014 Table 1 发现日期）。
  - `Villar+2020`（DOI `10.3847/1538-4357/abc6fd`）Table 1/3 给出了 PS1 源的官方 PS1-MDS `PSc*` 别名与宿主坐标；其配套 Zenodo（`10.5281/zenodo.3974950`）为同一批 PS1 原始曝光的 SNANA 管线重跑，接手者注意去重、避免与 `Drout+2014` Table 2 重复入库。

## 涉及源一览（仅列库内已存在源）

| 源 | 样本 | Table 2 MRT 行数（探测/上限） | Table 3 光谱目标 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|---|---|
| PS1-11qr | Gold | 32 行（17 探测 + 15 上限） | Host（Magellan-Clay/LDSS3） | 本源已审（PR #1293）：已入 lc 33 行（含 Ho+2020 VLASS 1 行） | extracted | 已随本 PR 完成审核并入库 |
| PS1-10ah | Gold | 55 行（19 探测 + 36 上限） | Host（NOT/MMT） | 无（接手者直取 MRT） | mention-only | 过增量门槛：55 行 PS1 测光 + Ho+2020 VLASS 1 行 + Villar+2020 别名 `PSc010411` |
| PS1-10bjp | Gold | 59 行（26 探测 + 33 上限） | Host（MMT） | 无（接手者直取 MRT） | mention-only | 过增量门槛：59 行 PS1 测光 + Villar+2020 别名 `PSc091902` |
| PS1-12bb | Gold | 40 行（19 探测 + 21 上限） | Transient（MMT/Gemini-S） | 无（接手者直取 MRT） | mention-only | 过增量门槛：40 行 PS1 测光 + Ho+2020 VLASS 1 行 + Villar+2020 别名 `PSc350224` |
| PS1-12bv | Gold | 49 行（19 探测 + 30 上限） | Transient（MMT） | 本源已审（PR #2089，2026-12-19）：已入 lc 50 行（49 Drout+2014 Table 2 + Ho+2020 VLASS 1 行）；T0 维持 Table 1 发现日期（最早探测 i_P1 MJD 55945.6 在锚前 0.4 d、发现日当日首探 z_P1 MJD 55946.7，整数日精度内自洽）；别名 `PSc350352` 与宿主坐标（Villar+2020 Table 1：186.3938/46.6908）已采纳 | extracted | 已随本 PR 完成审核并入库 |
| PS1-12brf | Gold | 33 行（21 探测 + 12 上限，含 IMACS） | Transient（MMT） | 无（接手者直取 MRT） | mention-only | 过增量门槛：33 行光学测光 + Ho+2020 VLASS 1 行 + Villar+2020 别名 `PSc440088` |
| PS1-13dwm | Silver | **0 行（MRT 遗漏！）** | Host（MMT） | 无 | mention-only | 注意：Table 2 MRT 漏录该源（仅 535 行覆盖 13 源），但 Ho+2020 Table 7 有 VLASS 1 行、Villar+2020 Zenodo 有 `PSc570060` 管线光变，接手者务必核查 |

其余 7 个论文源（Silver：`PS1-11bbq`、`PS1-13duy`、`PS1-13ess`；Bronze：`PS1-10iu`、`PS1-13aea`、`PS1-13bit`、`PS1-13cgt`）目前不在仓库 `info/` 中，不列入 `sources`，已在 PR #1293 待决事项报告维护者。

## 待决

- `PS1-13dwm` 在 `Drout+2014` IOP VoR Table 2 MRT（535 行）中被遗漏，接手该源时需核查 `Villar+2020` Zenodo（`PSc570060`）及是否能从其他渠道补回；
- 库外 7 个 `Drout+2014` 源（3 Silver + 4 Bronze）是否建源由维护者裁决。
