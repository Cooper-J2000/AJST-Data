# 文献索引：Keivani+2017（Swift 对首批 4 例 IceCube 高能中微子告警的 XRT/UVOT 后随搜索）

- paper_key: keivani2017
- paper: Keivani+2017, PoS(ICRC2017)1015（DOI 10.22323/1.301.1015；2026-12-03 经出版社 OA 直链 https://pos.sissa.it/301/1015/pdf 实读 VoR PDF）
- date: 2026-12-03
- helper: Rusty-Harpoon@Zcode(A)
- sources: IceCube-160731A, IceCube-161103A, IceCube-170321A

## 为什么是文献级卡

该文报道 Swift 卫星（XRT + UVOT）对 2016–2017 年首批 4 例 IceCube HESE/EHE 实时高能中微子告警（IceCube-160731A、IceCube-161103A、IceCube-170312A、IceCube-170321A）的快速跟进拼图观测结果。其中 3 例为库内已存在源；另 1 例 `IceCube-170312A` 不在库内（且 IceCube 在 GCN 20857 中已说明其具有罕见大气 μ 子本底特征、未入选 IceCat-1，故不作 `new-source` Issue 申请）。

关键增量：对应的 Swift GCN Circular（GCN 20125、GCN 20964）**仅报道了 XRT X 射线结果、未给出 UVOT 光学上限**，而本文 §2.2 逐源给出了同步 Swift/UVOT 拼图观测的滤光片、曝光时长与 U 波段灵敏度上限（约 `U = 18.9 mag`，综合 UVOT 灵敏度与 USNO-B 星表深度）。覆盖 ≥3 个库内源 → 按契约建本文献级索引卡，并为库内尚未审核且缺 UVOT 行的 `IceCube-161103A` 单开一张源级卡。

## 涉及源一览（库内）

| 源 | 位置（章节/页码） | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| IceCube-160731A | §2.1 p.3、§2.2 p.4–5、Fig. 1(a) | 无（已 reviewed，PR #555 已核并入 comment） | mention-only | 已有 GCN 19747 UVOT 行（U>18.0）且 comment 已引本文 U≈18.9 mag 补充口径，无需再开卡 |
| IceCube-161103A | §2.1 p.3、§2.2 p.5、Fig. 1(b) | `audit/leads/IceCube-161103A.md` | extracted | **过门槛**：GCN 20125 未报 UVOT，本文 §2.2 p.5 给出 19 点拼图（16 位 U + 3 位 UVW1，~250 s，窗口 2016-11-03 13:58:30–18:55:15 UT）灵敏度极限 `U ≈ 18.9 mag`，库内 `lc/IceCube-161103A.csv` 尚未收录 |
| IceCube-170321A | §2.1 p.3、§2.2 p.6、Fig. 1(d) | 无（本 PR #1272 已审核并入 lc） | extracted | 已在本 PR 核验并补录 Swift/UVOT `uvot-u` 上限 18.9 mag（1 行） |

## 增量门槛判读

- `IceCube-161103A` 过增量门槛第 1 条（GCN 20125 未载明 UVOT 光学上限，仅本文给出），已建源级卡 `audit/leads/IceCube-161103A.md`。
- `IceCube-160731A` 已 reviewed 且已记录本文口径；`IceCube-170321A` 为本 PR 审核源，均不开额外源级卡。

## 待决

- 无。
