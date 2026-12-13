# 文献索引：Piranomonte+2015（0.8<z<1.3 GRB 宿主 X-shooter 谱）

- paper_key: piranomonte2015
- paper: Piranomonte, S., Japelj, J., Vergani, S. D., Savaglio, S., Palazzi, E., Covino, S., et al., 2015, MNRAS 452, 3293（DOI 10.1093/mnras/stv1569；arXiv:1506.07791）
- date: 2026-12-11
- helper: Rusty-Harpoon@Zcode(A)
- sources: GRB000210,GRB000418A,GRB000911A,GRB080413B,GRB100316B,GRB100724A

## 为什么是文献级卡

该文用 VLT/X-shooter 对 6 个 0.8<z<1.3 的 LGRB 宿主做发射线谱（[O II]/[O III]/Hβ/Hα 等），
给出**宿主谱红移、SFR、金属丰度、星等**——这些都是各源 `host_galaxy` 字段与宿主物理量的直接证据。
GRB100316B 审核时发现本源的 `host_galaxy` 曾被 bot 误挂（坐标=Konus 误差箱中心、source=Krühler+2015
而 Krühler+2015 样本不含本源），已按本文 §4.5 重建（PR #1587）；其余 5 源的审核者可据此核对各自的
host_galaxy 红移/物理量是否已含本文证据。

## 版本状态

arXiv:1506.07791v3（2015-07-10，接收后版）PDF 全文实取核对；VoR（MNRAS 452, 3293，OUP）403（Cloudflare），
已登记 `audit/unverified.tsv`（status=substituted）。表 1/表 2、§4.1-4.5 以 arXiv v3 为准。

## 涉及源一览

| 源 | 表号/节 | 源级卡 | status | 增量判读 |
|---|---|---|---|---|
| GRB000210 | §2.1.1/§4.1、表 1/2 | 无 | mention-only | 宿主谱红移/发射线通量、SFR、金属丰度（表 2）；核对 info 红移与 host_galaxy 是否一致 |
| GRB000418A（论文记 GRB 000418） | §2.1.2/§4.2、表 1/2 | 无 | mention-only | z=1.1183（表 1）；ALFOSC R 成像宿主测光与 AV=1.3 mag 汇编（§2.1.2） |
| GRB000911A（论文记 GRB 000911） | §2.1.3/§4.3、表 1/2 | 无 | mention-only | z=1.0585（表 1）；发射线谱物理量（表 2） |
| GRB080413B | §2.1.4/§4.4、表 1/2 | 无 | mention-only | z=1.10124（表 1，五条发射线共同红移）；本源 info z=1.1，接手者可精化 |
| GRB100316B | §2.1.5/§4.5、表 1/2 | 无（已随 PR #1587 审核） | extracted | 表 1 z=1.181（[O II] 双线，余辉坐标处 HOST 谱）；continuum ~1″ 偏南归属未定论（原文两可），已入 info host_galaxy comment |
| GRB100724A | §2.1.5/§4.5 | 无（该源已 reviewed） | mention-only | z=1.289（表 1）与该源 info z=1.288 相符；宿主谱物理量在表 2 |

## 增量门槛判读

- 上列各源若 `host_galaxy` 尚未引用本文（bibcode 2015MNRAS.452.3293P），本文构成**新的正式文献引用**
  （增量判据 3）：接手者核对后可按各自源采纳其宿主谱红移/物理量。
- 本文不含余辉逐点测光（GRB 080413B/100316B/100724A 的成像受余辉主导，原文明示）→ 无测光行可采。

## 待决

- 无（本卡仅索引）。
