# 文献级卡：Berger+2007（短暴宿主候选成像/光谱）

- paper_key: berger2007
- paper: Berger, E., et al. 2007, ApJ 664, 1000（arXiv:astro-ph/0611128，标题 A New Population of High Redshift Short-Duration Gamma-Ray Bursts；DOI 未从原文取得，引用以 ApJ 664, 1000 为准）
- date: 2026-12-18
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB051210,GRB051227,GRB060121,GRB060313,GRB060502B,GRB060801A,GRB061006A,GRB061210A,GRB061217A,GRB050509B,GRB050709A,GRB050724A,GRB051221A

## 为什么是文献级卡

该文对 13 个短暴的宿主候选给出 Magellan LDSS3 / Gemini GMOS 自有成像与光谱（含宿主测光、
特征谱缺失论证、红移下限），并给出样本表（宿主 R_C、红移、OA?）。其增量为**宿主星系测光与
红移下限**——均非瞬变体测光，接手者按《数据审核提示词》§3.10（候选宿主不建 host_galaxy、
宿主测光不入瞬变体 lc）处置。库内 id 的 A 后缀对应（050709→GRB050709A、050724→GRB050724A、
060801→GRB060801A、061006→GRB061006A、061210→GRB061210A、061217→GRB061217A）需接手者逐一核验。

## 涉及源一览

| 源 | 表号/章节 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB051210 | 表 1 + §5.1 | 无（原 #360 卡已由 PR #2008 采纳并删除） | extracted | §5.1 已核：宿主 r′(AB)=24.04±0.15（2006-01-05）、误差圆 3σ r′(AB)>24.9 UL 已入库（GRB051210 lc）、无特征谱→z≳1.4 |
| GRB051227 | 表 1 + §5.2 | 无 | mention-only | 宿主 r′(AB)=25.78±0.15、z 未定 |
| GRB060121 | 表 1 | 无 | mention-only | 宿主/上限见该文表 1 |
| GRB060313 | 表 1 | 无 | mention-only | 同上 |
| GRB060502B | 表 1 | 无 | mention-only | 同上 |
| GRB060801A | 表 1 | 无 | mention-only | 同上 |
| GRB061006A | 表 1 | 无 | mention-only | 同上 |
| GRB061210A | 表 1 | 无 | mention-only | 同上 |
| GRB061217A | 表 1 | 无 | mention-only | 同上 |
| GRB050509B | 表 1/引文 | `audit/leads/GRB050509B.md`（#360） | mention-only | 宿主为 z=0.2248 椭圆星系（转引） |
| GRB050709A | 引文 | 无 | mention-only | 宿主 z=0.1606（转引） |
| GRB050724A | 表 1/引文 | 无 | mention-only | 宿主 z=0.2576（转引） |
| GRB051221A | 表 1 | 无 | mention-only | 宿主 z=0.547（转引） |

## 增量门槛判读

- 过门槛（潜在）：各源自有的 GMOS/LDSS3 宿主测光与特征谱论证（未单独发 GCN）——接手者
  按 §3.11 第 7 条自判是否开源级卡；注意这些是宿主候选测光，处置走 §3.10。
- 不过门槛：表 1 中转引自文献的宿主红移/星等（050509B/050709/050724/051221A 等）。

## 待决

无（本卡只做索引）。
