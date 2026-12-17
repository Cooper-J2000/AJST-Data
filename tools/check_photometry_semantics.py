#!/usr/bin/env python3
"""PR 增量测光语义守卫：新增不可区分行 / 非正上限 / 探测类型冲突。

只比较 base 与 head 的 lc CSV，不把历史存量判红。`--head WORKTREE` 可读本地工作区。
退出码：0 = 通过（可有警告）；1 = strict 下有新增错误；2 = 读取失败。
"""
import argparse
import collections
import csv
import io
import os
import subprocess
import sys

from validate import LC_HEADER


def read_rows(text):
    if not text:
        return []
    return list(csv.DictReader(io.StringIO(text.replace('\r\n', '\n').lstrip('\ufeff'))))


def row_key(row):
    return tuple((row.get(col) or '') for col in LC_HEADER)


def active_type_key(row):
    return tuple((row.get(col) or '') for col in
                 ('time', 'band', 'telescope', 'instrument', 'reference'))


def conflict_keys(rows):
    groups = collections.defaultdict(set)
    for row in rows:
        if (row.get('discard') or 'n') == 'y':
            continue
        key = active_type_key(row)
        if not key[2]:
            continue
        groups[key].add((row.get('upperlimit') or 'n') == 'y')
    return {key for key, kinds in groups.items() if len(kinds) > 1}


def evaluate(path, base_text, head_text):
    base, head = read_rows(base_text), read_rows(head_text)
    bc, hc = collections.Counter(map(row_key, base)), collections.Counter(map(row_key, head))
    errors, warnings = [], []
    for key, count in hc.items():
        added = count - bc[key]
        if added <= 0:
            continue
        row = dict(zip(LC_HEADER, key))
        if count > 1:
            errors.append(f'{path}: 新增 {added} 行使同一 24 列记录出现 {count} 份；'
                          '独立观测必须能回原始来源区分，重复导入应删除多余行')
        if (row.get('upperlimit') or 'n') == 'y':
            try:
                nonpositive = float(row.get('flux_density') or '') <= 0
            except ValueError:
                continue
            if nonpositive:
                errors.append(f'{path}: 新增/修改的上限行 flux_density={row["flux_density"]}；'
                              'upperlimit=y 的权威限值必须为正，带符号强制测光只能留在 comment 备查')
    new_conflicts = conflict_keys(head) - conflict_keys(base)
    for key in sorted(new_conflicts):
        warnings.append(f'{path}: 同历元/设备/文献的活跃行同时含探测与上限 '
                        f'(time={key[0]}, band={key[1]}, telescope={key[2]})——请按来源块完成版本裁决')
    return errors, warnings


def selftest():
    header = ','.join(LC_HEADER) + '\n'
    def line(**kw):
        row = {col: '' for col in LC_HEADER}
        row.update(time='10', time_unit='s', band='r', flux_density='19',
                   flux_density_unit='magnitude', upperlimit='n', discard='n',
                   telescope='T', reference='R')
        row.update(kw)
        return ','.join(row[col] for col in LC_HEADER) + '\n'
    valid = line()
    errors, warnings = evaluate('x.csv', header + valid, header + valid + valid)
    assert len(errors) == 1, errors
    errors, _ = evaluate('x.csv', header + valid + valid, header + valid + valid)
    assert not errors, errors
    errors, _ = evaluate('x.csv', header + valid,
                         header + valid + line(flux_density='-1', upperlimit='y'))
    assert any('必须为正' in e for e in errors), errors
    errors, warnings = evaluate('x.csv', header + valid,
                                header + valid + line(upperlimit='y', flux_density='20'))
    assert not errors and len(warnings) == 1, (errors, warnings)
    print('selftest: OK')


def git(*args, cwd=None):
    result = subprocess.run(['git', *args], capture_output=True, cwd=cwd)
    if result.returncode:
        raise RuntimeError(result.stderr.decode()[:400])
    return result.stdout.decode('utf-8', 'replace')


def changed_lc(base, head, cwd=None):
    if head == 'WORKTREE':
        out = git('diff', '--name-only', '--diff-filter=AM', base, cwd=cwd)
    else:
        try:
            out = git('diff', '--name-only', '--diff-filter=AM', f'{base}...{head}', cwd=cwd)
        except RuntimeError:
            out = git('diff', '--name-only', '--diff-filter=AM', base, head, cwd=cwd)
    return [p for p in out.splitlines() if p.startswith('lc/') and p.endswith('.csv')]


def blob(ref, path, cwd=None):
    if ref == 'WORKTREE':
        with open(os.path.join(cwd or '.', path), encoding='utf-8-sig') as fh:
            return fh.read()
    result = subprocess.run(['git', 'show', f'{ref}:{path}'], capture_output=True, cwd=cwd)
    return result.stdout.decode('utf-8', 'replace') if result.returncode == 0 else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', default='HEAD')
    parser.add_argument('--head', default='WORKTREE')
    parser.add_argument('--strict', action='store_true')
    parser.add_argument('--selftest', action='store_true')
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return
    errors, warnings = [], []
    try:
        paths = changed_lc(args.base, args.head)
        for path in paths:
            e, w = evaluate(path, blob(args.base, path), blob(args.head, path))
            errors.extend(e)
            warnings.extend(w)
    except (OSError, RuntimeError) as exc:
        print(f'[ERROR] 无法比较测光版本：{exc}', file=sys.stderr)
        sys.exit(2)
    for message in errors:
        print(f'[ERROR] {message}')
    for message in warnings:
        print(f'[warn ] {message}')
    print(f'测光增量语义检查：{len(paths)} 个变更 lc，{len(errors)} 个错误，{len(warnings)} 个警告')
    if args.strict and errors:
        sys.exit(1)


if __name__ == '__main__':
    main()
