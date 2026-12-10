#!/usr/bin/env python3
"""PR 范围守卫 —— 「一源一 PR」+ 改动路径白名单，把越界变成 CI 上看得见且**会红**的事实。

背景（2026-10-29 批次 155 个 PR 实测暴露的两个洞口）：
  1. `check_duplicate_claim.py` 只看「同一个源被多个 open PR 占用」，看不见
     **一个 PR 改多个源**：#490（`GRB220711B`+`GRB220712B`）、#495（`GRB220403A`+`GRB220403B`）
     都是 §3.7 源级处置（迁入/幽灵条目），一路绿到维护者手检才被拦下。
  2. 数据 PR 顺带改配置/工具文件无人拦：#550 顺手在仓库根 `filters.json` 加了 `infra-Kp` 键。

判据（提示词 §3.6 / §7、AGENTS.md 第 5 条）：
  * 本 PR 的 `info/<id>.json`、`lc/<id>.csv` 源集合必须 ≤ 1；
  * 改动路径只能是这些数据文件 + `audit/leads/*.md`（§3.11 卡）+ 文档白名单；
  * **维护者**（author_association ∈ OWNER/MEMBER/COLLABORATOR）的 PR 豁免范围检查
    （改 `tools/`、文档、配置走维护者 PR）；
  * 文档-only PR（只改提示词/AGENTS/SCHEMA/README 等）单独放行，不要求带源。

用法 / Usage:
  python3 tools/check_pr_scope.py --selftest              # 离线跑判定用例（不联网）
  python3 tools/check_pr_scope.py --pr 550                # 本地查单个 PR（需 gh token）
  python3 tools/check_pr_scope.py --files a.txt           # 本地查文件清单（每行一个路径）
  python3 tools/check_pr_scope.py --strict                # CI：读环境变量，违规非零退出
环境变量：GITHUB_REPOSITORY、GITHUB_EVENT_PULL_REQUEST_NUMBER、（可选）
          GITHUB_EVENT_PULL_REQUEST_AUTHOR_ASSOCIATION、GH_TOKEN / GITHUB_TOKEN
退出码：0 = 通过（可带警告）；1 = 有 ERROR；2 = 查询失败（拿不到文件清单，不要当成通过）
"""
import argparse
import csv
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = 'https://api.github.com'
DATA_RE = re.compile(r'^(?:info|lc)/(?P<src>[^/]+)\.(?:json|csv)$')
LEAD_RE = re.compile(r'^audit/leads/(?:papers/)?[^/]+\.md$')
# 未能核实的文献材料登记表：审核员对每个追不到的 VoR/补充材料各写一行（契约见 audit/README.md）。
# 允许出现在数据 PR 里——否则「取不到的必须在某处留痕」这条规则就没有写入通道。
UNVERIFIED_RE = re.compile(r'^audit/unverified\.tsv$')
CLAIM_RE = re.compile(r'^\s*claim\s*[:：]\s*(?P<src>[A-Za-z0-9_.\-]+)', re.I)
# 标题里的源名 token（与维护者侧 review.py 同一套；不认 IceCube-/HAWC- 会误判，见 PR#563）
TITLE_SRC_RE = re.compile(
    r'\b(GRB\d{6}[A-Z]?|EP\d{6}[a-z]|AT\d{4}[a-z]{3}|SN\d{4}[a-z]{2}|ZTF\d+[a-z]+'
    r'|IceCube-\d{6}[A-Z]?|HAWC-\d{6}[A-Z]?)\b')
MAINTAINER_ASSOC = {'OWNER', 'MEMBER', 'COLLABORATOR'}
# 文档-only PR 的白名单（提示词 §9：文档修订走单独 PR，不必带源）
DOC_FILES = {
    'AGENTS.md', 'README.md', 'SCHEMA.md', 'CONTRIBUTING.md',
    '数据审核提示词.md', '数据统一列定义.md', '部分数据说明及导入记录.md',
    'audit/README.md', 'audit/leads/README.md', 'audit/leads/papers/README.md',
}
MAX_FILE_PAGES = 3          # 100/页；超了只警告（不阻断），避免大 PR 卡住

# ── lc/<id>.csv 的 source 列守卫（2026-12-10 批次实测暴露）──────────────────
# 背景：PR #1541（GRB030416）把整段出处说明写进 source，单值 205–422 字符。
# `lightcurves.source` 在库里是 varchar(128)，`etl.py --sync` 插入时抛
# StringDataRightTruncation，整批 29 源同步回滚；而 validate.py 只查
# `articles[].source` 的形态，lc 行没查，CI 全绿。该列语义（SCHEMA.md §3）：
# **录入者短标记**（`bot` 或与 `extra_data.audit.auditor` 相同的账号名），
# 出处说明写 `reference` / `comment`。X 射线行按契约 source 恒空（UKSSDC/BA 编译行，
# 不是审核员录入），把署名整表补齐时最容易顺带写进去。
LC_KEV_RE = re.compile(r'\d+(?:\.\d+)?\s*keV', re.I)
LC_SRC_DB_MAX = 128         # lightcurves.source 的列宽（硬上限）
LC_SRC_MARK_MAX = 64        # 短标记的经验上限（实测账号名最长 22）
LC_SRC_CJK_RE = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]')


def scan_lc_source(path, text):
    """→ 错误列表：lc CSV 的 source 列形态（只对**本 PR 改动的文件**判，不扫全库）。"""
    try:
        reader = csv.DictReader(io.StringIO(text))
        fields = reader.fieldnames or []
        if 'source' not in fields:
            return [f'{path}: 缺少 source 列（24 列表头，见 SCHEMA.md §3）']
        too_long, descriptive, xray = [], [], []
        for i, row in enumerate(reader, 2):
            if not any((v or '').strip() for v in row.values()):
                continue
            src = (row.get('source') or '').strip()
            if not src:
                continue
            if LC_KEV_RE.search(row.get('band') or ''):
                xray.append(i)
                continue
            if len(src) > LC_SRC_DB_MAX:
                too_long.append((i, len(src)))
            elif len(src) > LC_SRC_MARK_MAX or ' ' in src or LC_SRC_CJK_RE.search(src):
                descriptive.append((i, len(src)))
    except Exception as e:                      # noqa: BLE001
        return [f'{path}: 解析失败（{type(e).__name__}: {e}）']

    errs = []
    if too_long:
        errs.append(f'{path}: {len(too_long)} 行 source 超过库列上限 {LC_SRC_DB_MAX} 字符'
                    f'（行 {[i for i, _ in too_long[:3]]}{" …" if len(too_long) > 3 else ""}，'
                    f'最长 {max(n for _, n in too_long)} 字符）—— `lightcurves.source` 是 '
                    f'varchar({LC_SRC_DB_MAX})，`etl.py --sync` 会 StringDataRightTruncation 并让整批同步回滚')
    if descriptive:
        errs.append(f'{path}: {len(descriptive)} 行 source 疑似说明性文字'
                    f'（行 {[i for i, _ in descriptive[:3]]}{" …" if len(descriptive) > 3 else ""}）'
                    '—— 该列只写录入者短标记（`bot` 或与 `extra_data.audit.auditor` '
                    '相同的账号名），出处写 reference/comment（SCHEMA.md §3）')
    if xray:
        errs.append(f'{path}: {len(xray)} 行 X 射线行（band 含 keV）填了 source'
                    f'（行 {xray[:3]}{" …" if len(xray) > 3 else ""}）'
                    '—— X 射线行为 UKSSDC/BA 编译行，契约要求 source 恒空')
    return errs


def gh(path, token, timeout=30):
    req = urllib.request.Request(f'{API}{path}', headers={
        'Authorization': f'Bearer {token}',
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'ajst-data-pr-scope-guard',
    })
    with urllib.request.urlopen(req, timeout=timeout) as fh:
        return json.loads(fh.read().decode() or '{}')


def pr_files(repo, number, token):
    """→ (文件名列表, 是否被截断)"""
    out, truncated = [], False
    for page in range(1, MAX_FILE_PAGES + 1):
        batch = gh(f'/repos/{repo}/pulls/{number}/files?per_page=100&page={page}', token)
        out.extend(f.get('filename') or '' for f in batch)
        if len(batch) < 100:
            break
    else:
        truncated = True
    return [f for f in out if f], truncated


def is_doc(path):
    return path in DOC_FILES or path.startswith('.github/')


def evaluate(files, title='', assoc='', lc_texts=None):
    """纯函数：文件清单 → (errors, warnings, sources)。--selftest 直接吃这一层。

    lc_texts：{path: 文件正文}，只给本 PR 改动的 lc/*.csv；None/缺键表示读不到内容（跳过检查，
    不当作通过——CI 里内容由本地 checkout 或 contents API 提供）。
    """
    errors, warnings = [], []
    sources = set()
    for f in files:
        m = DATA_RE.match(f)
        if m:
            sources.add(m.group('src'))
    if assoc.upper() in MAINTAINER_ASSOC:
        return [], [f'维护者 PR（author_association={assoc}）：范围检查豁免'], sources
    if not files:                      # 纯认领 PR（只有空提交）没有任何改动文件
        return [], [], sources
    ok_side = lambda f: bool(DATA_RE.match(f) or LEAD_RE.match(f)
                          or UNVERIFIED_RE.match(f) or is_doc(f))
    bad = [f for f in files if not ok_side(f)]
    data_side = [f for f in files if DATA_RE.match(f) or LEAD_RE.match(f)]
    if not data_side and not bad:      # 文档-only PR：提示词 §9 允许单独 PR，不要求带源
        return [], [], sources
    if bad:
        errors.append(
            '越界文件：' + '、'.join(sorted(bad)[:5]) + (f' 等 {len(bad)} 个' if len(bad) > 5 else '')
            + '（数据 PR 只允许 info/<源ID>.json、lc/<源ID>.csv、audit/leads/*.md；'
              '配置/工具/文档改动请单独提 PR —— 提示词 §7）')
    if len(sources) > 1:
        # §3.7 跨源迁行形态（2026-10-30 维护者裁定）：一个源承载审核结论（带 info/<id>.json），
        # 其余源只出现 lc/<id>.csv —— 把错置/幽灵条目里的光变行迁入或迁出，不改对方 info。
        # 这是 §3.7「同时把待删条目里的光变数据一并审核」的必然形态：迁行本身跨源，
        # 而「一源一 PR」的本意是防止顺手改别人的数据，不是禁止迁行。
        by_src = {}
        for f in files:
            m = DATA_RE.match(f)
            if m:
                by_src.setdefault(m.group('src'), set()).add('json' if f.endswith('.json') else 'csv')
        primary = sorted(s for s, kinds in by_src.items() if 'json' in kinds)
        others = sorted(s for s in by_src if s not in primary)
        if len(primary) == 1 and others and all(by_src[s] == {'csv'} for s in others):
            warnings.append(
                f'跨源迁行（§3.7）：主源 {primary[0]} 带 info，附带源 {others} 仅 lc 行 —— '
                'PR 说明「待决事项」须列出迁入/迁出各行与建议保留的条目')
        else:
            errors.append(
                '一源一 PR 违规：本 PR 触碰 ' + str(len(sources)) + ' 个源（'
                + '、'.join(sorted(sources)) + '）。§3.7 源级处置也要拆成两个 PR（保留源 / 待删源各一个），'
                '除非维护者在本 PR 下明确裁定接受（提示词 §3.6 / §7）；'
                '唯一放行形态是「一个源带 info + 其余源仅 lc/<id>.csv」（跨源迁行）')
    if sources:
        claim = CLAIM_RE.match(title or '')
        if claim and claim.group('src') not in sources:
            warnings.append(f'标题 claim: {claim.group("src")} 与 diff 源 {sorted(sources)} 不一致')
        elif not claim:
            t_ids = set(TITLE_SRC_RE.findall(title or ''))
            if t_ids and not (t_ids & sources):
                warnings.append(f'标题源 {sorted(t_ids)} 与 diff 源 {sorted(sources)} 不一致'
                                '（确认标题写的是本源 ID，别人靠 `in:title` 查认领）')
    for f in files:
        if not DATA_RE.match(f) or not f.endswith('.csv'):
            continue
        text = (lc_texts or {}).get(f)
        if text is None:                     # 删源/读不到：不判内容，交给其它守卫
            continue
        errors.extend(scan_lc_source(f, text))
    return errors, warnings, sources


def lc_texts_from_disk(files):
    """本地/CI checkout 里读本 PR 改动的 lc CSV 正文。"""
    out = {}
    for f in files:
        if DATA_RE.match(f) and f.endswith('.csv') and os.path.isfile(f):
            try:
                with open(f, encoding='utf-8-sig') as fh:
                    out[f] = fh.read()
            except OSError:
                pass
    return out


def lc_texts_from_api(repo, number, files, token):
    """--pr 模式：按 head SHA 取本 PR 改动的 lc CSV 正文（contents API）。"""
    out = {}
    meta = gh(f'/repos/{repo}/pulls/{number}', token)
    sha = (meta.get('head') or {}).get('sha')
    if not sha:
        return out
    for f in files:
        if not (DATA_RE.match(f) and f.endswith('.csv')):
            continue
        try:
            req = urllib.request.Request(
                f'{API}/repos/{repo}/contents/{urllib.parse.quote(f, safe="/")}?ref={sha}',
                headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github.raw',
                         'User-Agent': 'ajst-data-pr-scope-guard'})
            with urllib.request.urlopen(req, timeout=30) as fh:
                out[f] = fh.read().decode('utf-8-sig', 'replace')
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as e:
            print(f'::warning::读不到 {f}（{e}）；该文件跳过 source 列检查')
    return out


def report(pr_label, files, errors, warnings, sources, ci):
    say = (lambda m: print(f'::error::{m}')) if ci else (lambda m: print(f'  [ERROR] {m}'))
    sayw = (lambda m: print(f'::warning::{m}')) if ci else (lambda m: print(f'  [WARN ] {m}'))
    print(f'{pr_label}：{len(files)} 个改动文件，源 {sorted(sources) or "（无，纯文档/认领）"}')
    for w in warnings:
        sayw(w)
    for e in errors:
        say(e)
    print(f'  汇总：{len(errors)} 错误 / {len(warnings)} 警告 → '
          + ('FAIL' if errors else 'PASS'))
    return 0 if not errors else 1


SELFTEST_CASES = [
    ('单源数据 PR 通过', ['info/GRB200803A.json', 'lc/GRB200803A.csv'],
     'data: 审核 GRB200803A（补测光）', 'NONE', 0),
    ('带线索卡的数据 PR 通过', ['info/GRB200803A.json', 'lc/GRB200803A.csv',
                        'audit/leads/GRB190821A.md', 'audit/leads/papers/fong2015.md'],
     'data: 审核 GRB200803A', 'NONE', 0),
    ('两个源 → 违规', ['info/GRB220711B.json', 'lc/GRB220711B.csv',
                  'info/GRB220712B.json', 'lc/GRB220712B.csv'],
     'data: 审核 GRB220712B', 'NONE', 1),
    ('跨源迁行（主源 info + 附带源仅 lc）→ 只警告', ['info/GRB220403A.json', 'lc/GRB220403A.csv',
                                    'lc/GRB220403B.csv'],
     'data: 审核 GRB220403A', 'NONE', 0),
    ('跨源迁行但两个源都带 info → 违规', ['info/GRB220403A.json', 'lc/GRB220403A.csv',
                              'info/GRB220403B.json'], 
     'data: 审核 GRB220403A', 'NONE', 1),
    ('越界文件 → 违规', ['info/GRB000214.json', 'lc/GRB000214.csv', 'filters.json'],
     'data: 审核 GRB000214', 'NONE', 1),
    ('两源 + 越界 → 两条错误', ['info/A.json', 'lc/A.csv', 'info/B.json', 'tools/validate.py'],
     'data: 审核 A', 'NONE', 2),
    ('维护者 PR 豁免', ['tools/validate.py', 'tools/check_pr_scope.py', 'filters.json'],
     'tools: 新增 PR 范围守卫', 'OWNER', 0),
    ('文档-only PR 通过', ['数据审核提示词.md', 'AGENTS.md', '.github/PULL_REQUEST_TEMPLATE.md'],
     'docs: 契约修订', 'NONE', 0),
    ('纯认领 PR 通过', [], 'claim: GRB001019', 'NONE', 0),
    ('认领标题与源不一致只警告', ['info/GRB001019.json', 'lc/GRB001019.csv'],
     'claim: GRB010326A', 'NONE', 0),
]


def selftest_lc_source():
    """source 列守卫的离线用例（不联网）。"""
    hdr = ('time,time_err,time_unit,band,flux_density,flux_density_err,flux_density_unit,'
           'mag_system,Gext_corr,upperlimit,Gext_Alambda,mag_Gextcor,mag_Gextcor_err,'
           'flux_density_Gextcor,flux_density_Gextcor_err,flux_density_Gextcor_unit,'
           'weights,discard,telescope,instrument,reference,comment,source,mjd')
    ok_row = f'{hdr}\n100,10,s,R,20.0,0.1,magnitude,Vega,n,y,,, ,,,,1.0,n,T,INST,GCN1,c,Rusty-Harpoon@Zcode(R),55000.0\n'
    long_src = 'GCN 2250 表列「Apr 17.143 / +16.361 h / B / 300 s x1 / lim=20.1(3σ) / 1.3-m USNO」' * 3
    cases = [
        ('正常 source 通过', 'lc/NORMAL.csv', ok_row, 0),
        ('超 128 字符（库列上限）→ 违规', 'lc/LONG.csv',
         f'{hdr}\n100,10,s,R,20.0,0.1,magnitude,Vega,n,n,,, ,,,,1.0,n,T,INST,GCN1,c,{long_src},55000.0\n', 1),
        ('说明性文字（短）→ 违规', 'lc/DESC.csv',
         f'{hdr}\n100,10,s,R,20.0,0.1,magnitude,Vega,n,n,,, ,,,,1.0,n,T,INST,GCN1,c,GCN 2250 无 transient,55000.0\n', 1),
        ('X 射线行填 source → 违规', 'lc/XRAY.csv',
         f'{hdr}\n100,10,s,10keV,1e-6,1e-7,cgs,,n,n,,, ,,,,1.0,n,Swift,XRT,BA,-,Rusty-Harpoon@Zcode(R),55000.0\n', 1),
        ('缺少 source 列 → 违规', 'lc/NOSRC.csv',
         hdr.replace('source,', '') + '\n100,10,s,R,20.0,0.1,magnitude,Vega,n,n,,, ,,,,1.0,n,T,INST,GCN1,c,55000.0\n', 1),
    ]
    ok = True
    for name, path, text, want in cases:
        errs = scan_lc_source(path, text)
        good = len(errs) == want
        ok = ok and good
        print(('PASS' if good else 'FAIL') + f'\t{name}\t错误 {len(errs)}（期望 {want}）')
        if not good:
            for e in errs:
                print('      →', e)
        elif errs:
            print('      →', errs[0][:120])
    return 0 if ok else 1


def selftest():
    ok = True
    for name, files, title, assoc, want_err in SELFTEST_CASES:
        errors, warnings, sources = evaluate(files, title, assoc)
        good = len(errors) == want_err
        ok = ok and good
        print(('PASS' if good else 'FAIL') + f'\t{name}\t错误 {len(errors)}（期望 {want_err}）'
              + (f'\t警告 {len(warnings)}' if warnings else ''))
        if not good:
            for e in errors:
                print('      →', e)
    print('自检结果：' + ('全部通过' if ok else '有失败'))
    print('— lc source 列守卫 —')
    ok = (selftest_lc_source() == 0) and ok
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pr', type=int)
    ap.add_argument('--files', help='本地文件清单（每行一个路径）')
    ap.add_argument('--repo', default=os.environ.get('GITHUB_REPOSITORY'))
    ap.add_argument('--title', default=os.environ.get('GITHUB_EVENT_PULL_REQUEST_TITLE', ''))
    ap.add_argument('--assoc', default=os.environ.get('GITHUB_EVENT_PULL_REQUEST_AUTHOR_ASSOCIATION', ''))
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()

    if a.selftest:
        return selftest()

    ci = bool(os.environ.get('GITHUB_ACTIONS'))
    if a.files:
        files = [x.strip() for x in open(a.files, encoding='utf-8') if x.strip()]
        title, assoc, label = a.title, a.assoc, f'文件清单 {a.files}'
        lc_texts = lc_texts_from_disk(files)
    else:
        n = a.pr or int(os.environ.get('GITHUB_EVENT_PULL_REQUEST_NUMBER') or 0)
        token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
        if not n or not a.repo or not token:
            print('缺少 --pr / --repo / token（GH_TOKEN）：本地用法见文件头', file=sys.stderr)
            return 2
        try:
            files, truncated = pr_files(a.repo, n, token)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as e:
            print(f'查询 PR 文件列表失败：{e}', file=sys.stderr)
            return 2
        if truncated:
            print(f'::warning::PR 改动文件超过 {MAX_FILE_PAGES * 100} 个，只检查了前 {len(files)} 个')
        if not a.title or not a.assoc:
            try:
                meta = gh(f'/repos/{a.repo}/pulls/{n}', token)
                title = a.title or (meta.get('title') or '')
                assoc = a.assoc or (meta.get('author_association') or '')
            except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError):
                title, assoc = a.title, a.assoc
        else:
            title, assoc = a.title, a.assoc
        label = f'PR #{n}'
        lc_texts = lc_texts_from_api(a.repo, n, files, token)
    errors, warnings, sources = evaluate(files, title, assoc, lc_texts=lc_texts)
    return report(label, files, errors, warnings, sources, ci)


if __name__ == '__main__':
    sys.exit(main())
