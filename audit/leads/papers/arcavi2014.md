# 文献索引：Arcavi+2014（PTF 档案 TDE 候选搜索，6 事件测光/光谱/宿主）

- paper_key: arcavi2014
- paper: Arcavi+2014, ApJ 793, 38（DOI 10.1088/0004-637X/793/1/38；IOP Free article，VoR PDF 16 pp＋表 2 机读表 apj499825t2_mrt.txt 已取并核对，2026-12-29 实取；PTF09ge 审核 PR #2497）
- date: 2026-12-29
- helper: Rusty-Harpoon@Zcode(A)
- sources: PTF09ge, PTF09djl, PS1-10jh, ASASSN-14ae
- out_of_repo: PTF09axc, PTF10nuj, PTF11glr, PTF10iam

## 为什么是文献级卡

PTF 档案搜索得到的 6 个 TDE 候选（表 1：09ge/09axc/09djl/10iam/10nuj/11glr，全部行）的专篇：
表 2 测光（正文排印表不完整，**官方机读表 MRT 为准**，6 源共 543 行）、表 3 光谱观测日志、
表 4/6 宿主性质（表 6 另含 PS1-10jh/ASASSN-14ae/SDSS J0748/TDE2）、表 5 ROSAT/Swift X 射线
限值（09ge/09axc/09djl）、表 7 谱线宽（PS1-10jh/PTF09ge/ASASSN-14ae/PTF09djl 等）。
MRT 覆盖库内 PTF09ge＋PTF09djl 两源、表 6/7 另涉库内 PS1-10jh/ASASSN-14ae，故建文献级卡。

## 涉及源一览（源｜数据表｜源级卡：有/无｜增量判读）

| 源 | 数据表 | 源级卡 | 增量判读 |
|---|---|---|---|
| PTF09ge | 表 1/2/3/4/5/6/7 | 有（本 PR 审核对象） | extracted——表 2 MRT 160 行已逐值核对入 PR #2497（P48 g×12、P48 r→R×101、P60 g×17、P60 r×15、P60 i×15；上限 28）；表 5 X 射线范围外留 info comment |
| PTF09djl | 表 1/2/3/4/5/6/7 | 有 → `audit/leads/PTF09djl.md` | extracted——同一 MRT 内 100 行（P48 r×39、P60 g×16、P60 r×39、P60 i×6；上限 81＋探测 19；哨兵 0 行）全部可采纳；库内零测光、自述光变待补＝直接增量 |
| PS1-10jh | 表 6（宿主 M/MBH/SFR）、表 7（He ii 4686 Å 线宽 5430±1460 km/s，phase −22） | 无（光谱/宿主量，测光增量在 Jiang+2021，另见 papers/jiang2021.md） | 非测光增量：表 6 宿主性质可作 host_galaxy 备查，表 7 线宽为光谱量 |
| ASASSN-14ae | 表 6（宿主 M/MBH/SFR）、表 7（Hα 线宽 3600±175 km/s）、图 16（宿主谱图注：弱 AGN 一致） | 无（源已 reviewed；此处为宿主/光谱量，非瞬变测光） | 非测光增量：host_galaxy/光谱备查；其 IR 上限增量在 papers/jiang2021.md 登记 |
| PTF09axc | 表 1/2/3/5/6/7 | 无（库外） | MRT 47 行（P48 g×23、P48 r×11、P60 r×13；上限 36＋探测 11）；表 5 XRT 7.13(+12.22/−3.06)×10⁴² erg/s 探测（弱 AGN 一致）；库外走 new-source Issue，见待决 |
| PTF10nuj | 表 1/2/6 | 无（库外） | MRT 107 行（全 P48 r；上限 85＋探测 22） |
| PTF11glr | 表 1/2/6 | 无（库外） | MRT 46 行（P48 r×23、P60 r×23；上限 28＋探测 18） |
| PTF10iam | 表 1/2/3/6 | 无（库外） | MRT 83 行（P48 r×40、P60 r×40、P60 i×3；上限 18＋探测 65）；表 1 ND=11.4（非宿主中心，偏移 929±67 mas） |

## 增量门槛判读

- **PTF09djl 过门槛**（同一机读表、同款列口径，库内零测光）：源级卡已开，行级口径与可入行数
  见该卡；提出者只做了行级解析与哨兵判读，未做换算/去重——「线索不是核验」，接手者须自行
  开原文逐值核对后入库。
- PS1-10jh/ASASSN-14ae 在本文只有宿主/光谱/线宽内容（无瞬变测光），不开源级卡；其测光线索
  在 papers/jiang2021.md 登记。
- 库内 PTF09ge 160 行已在本 PR #2497 消费（行注留证：AB、Schlafly & Finkbeiner 2011 银消、
  差分 PSF 测光，均在 §2.1 L294-305 实录）。
- 共性非增量：表 3 光谱日志、表 5 X 射线（本库范围外）、表 4/6 宿主星系性质。

## 待决

- **库外源 4 个**（表 1/2 行，MRT 行数见上表）：PTF09axc、PTF10nuj、PTF11glr、PTF10iam——
  按《数据审核提示词》§3.11 库外新源应开 `new-source` Issue；本 PR 一源一 PR 未自行开 Issue，
  按协调者指示仅在本清单登记，**移交协调者裁定是否排后续批次/开 Issue**。
- PTF10iam 表 1 ND=11.4、PTF10nuj ND=2.6：非宿主中心重合事件，若建源需留意 tag 判据
  （原文 §5 仍按 TDE 候选处理）。
