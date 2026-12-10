"""Stdlib-only external evidence audit. Nonzero never means full green.

The original D11/D12 boundary is retained in approved source documents. The
EXACT b68f9d3 reverse delta is a separate explicit I1 human-authorized exception,
not a rewritten requirement. Missing Python3.14/legacy evidence remains incomplete.
"""
import argparse
import ast
from collections import Counter
import datetime
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
PHASE = Path(__file__).resolve().parent
EVIDENCE = ROOT / '.planning/tmp/phase15-evidence'
PIN = '4c37025fb6705054810a343193bde5141b9992e5'
APPROVED_FEATURE = '50715be2bb5c1e9a337d3e2a105c5273d44683ad'
REVERSE_EXCEPTION = 'b68f9d31e6afc56c23dc2fab21dd9f2a344a1926'
PYTHON = '/usr/bin/python3'
SITE = '/home/Yuki/.local/lib/python3.12/site-packages'
KNOWN = 'tests.test_reverse::test_reverse_scenario_traceability'
SOURCES = ('__init__.py', '__main__.py', 'aggregator.py', 'formatters.py', 'sources.py', 'tokenizer.py')


def sha(value):
    return hashlib.sha256(value).hexdigest()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def read_cases(path):
    try:
        cases = ET.parse(path).findall('.//testcase')
    except (OSError, ET.ParseError) as error:
        raise AssertionError(f'missing/malformed JUnit: {path}: {error}') from error
    assert cases, f'empty JUnit: {path}'
    result = {kind: Counter() for kind in ('all', 'failure', 'error', 'skipped')}
    details = {}
    for case in cases:
        classname, name = case.get('classname'), case.get('name')
        assert classname and name, path
        key = classname + '::' + name
        result['all'][key] += 1
        details[key] = {'classname': classname, 'name': name, 'result': 'passed'}
        for kind in ('failure', 'error', 'skipped'):
            element = case.find(kind)
            if element is not None:
                result[kind][key] += 1
                details[key].update(result=kind, message=element.get('message'), text=element.text)
    assert max(result['all'].values()) == 1, f'duplicate JUnit: {path}'
    return result, details


def parse_collection(text, exit_code):
    assert exit_code == 0, f'collection exit {exit_code}'
    result = Counter(line for line in text.splitlines() if line.startswith('tests/') and '::' in line)
    assert result and max(result.values()) == 1, 'empty or duplicate collection'
    return result


def collection(label):
    return parse_collection((EVIDENCE / (label + '.stdout')).read_text(),
                            json.loads((EVIDENCE / (label + '.meta.json')).read_text())['exit'])


def junit_key(node):
    path, *classes, test = node.split('::')
    return path.removesuffix('.py').replace('/', '.') + ('.' + '.'.join(classes) if classes else '') + '::' + test


def check_scope_bytes(path, old, new, allowed):
    assert old == new or (path in allowed and new == allowed[path]), f'unauthorized bytes: {path}'


def function_segments(content):
    text = content.decode('utf-8')
    return {node.name: ast.get_source_segment(text, node) for node in ast.parse(text).body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}


def scope_audit():
    allowed = {name: git('show', commit + ':' + name) for name, commit in (
        ('wordfreq/__main__.py', APPROVED_FEATURE), ('wordfreq/formatters.py', APPROVED_FEATURE),
        ('tests/test_cli.py', APPROVED_FEATURE), ('tests/test_reverse.py', REVERSE_EXCEPTION))}
    tracked = git('ls-tree', '-r', '--name-only', PIN).decode().splitlines()
    current = set(git('ls-files').decode().splitlines())
    # Save the complete tracked diff, including parent-owned planning dirt. Only
    # product/tests/declarations are evaluated as implementation scope here.
    diff = git('diff', PIN, '--')
    (EVIDENCE / 'p03-all-tracked.diff').write_bytes(diff)
    checked = []
    for name in tracked:
        if name.startswith(('wordfreq/', 'tests/')) or name == 'pyproject.toml':
            assert name in current and (ROOT / name).is_file(), f'deleted {name}'
            old, new = git('show', PIN + ':' + name), (ROOT / name).read_bytes()
            check_scope_bytes(name, old, new, allowed)
            checked.append({'path': name, 'old_sha256': sha(old), 'new_sha256': sha(new),
                            'changed': old != new})
    added = {n for n in current-set(tracked) if n.startswith(('tests/', 'wordfreq/'))}
    assert added == {'tests/test_word_first.py'}, added
    # Exact source segments prove old tracer/mutation/evidence functions unchanged
    # except the two approved CLI functions and the two exact reverse functions.
    exceptions = {'tests/test_cli.py': {'test_max_length_compatibility', 'test_percent_help_contract'},
                  'tests/test_reverse.py': {'test_reverse_compatibility', 'test_reverse_faults'}}
    changed_segments = {}
    for name in (n for n in tracked if n.startswith('tests/') and n.endswith('.py')):
        old = function_segments(git('show', PIN + ':' + name))
        new = function_segments((ROOT/name).read_bytes())
        changed = {key for key in old if old[key] != new.get(key)}
        assert changed <= exceptions.get(name, set()), (name, changed)
        if changed:
            changed_segments[name] = sorted(changed)
    cli = (ROOT/'tests/test_cli.py').read_text()
    old_cli = git('show', PIN+':tests/test_cli.py').decode()
    target_pattern = r'target = \{"runtime-exclusion".*?\}\[mutation\]'
    current_target = re.search(target_pattern, cli, re.S)
    original_target = re.search(target_pattern, old_cli, re.S)
    assert current_target is not None and original_target is not None
    target = current_target.group()
    assert target == original_target.group()
    for value in ('"runtime-exclusion": "test_exclude_parser"',
                  '"global-negative": "test_exclude_legacy_parser_boundaries"',
                  '"help-hyphens": "test_exclude_help"'):
        assert value in target
    # Exact authorized reverse delta, including original assert strengths.
    reverse_delta = git('diff', REVERSE_EXCEPTION+'^', REVERSE_EXCEPTION, '--', 'tests/test_reverse.py')
    (EVIDENCE/'p03-authorized-reverse.diff').write_bytes(reverse_delta)
    reverse = (ROOT/'tests/test_reverse.py').read_bytes()
    assert reverse == git('show', REVERSE_EXCEPTION+':tests/test_reverse.py')
    product = (ROOT/'wordfreq/formatters.py').read_bytes()
    for symbol in ('_format_percent', 'format_json'):
        assert function_segments(product)[symbol] == function_segments(git('show', PIN+':wordfreq/formatters.py'))[symbol]
    new_test = (ROOT/'tests/test_word_first.py').read_bytes()
    assert new_test.startswith(git('show', 'f709afc21cc416b2dc32990eac1061bb4544faa7:tests/test_word_first.py'))
    assert not re.search(rb'pytest\.(skip|xfail)|@pytest\.mark\.(skip|xfail)|TODO|FIXME', new_test)
    subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
    report = dict(status='passed', baseline=PIN, checked_files=checked, old_function_changes=changed_segments,
                  target_table=target, authorized_reverse_exception=REVERSE_EXCEPTION,
                  authorized_reverse_diff_sha256=sha(reverse_delta), full_diff_sha256=sha(diff),
                  parent_owned_planning='recorded in full diff, never edited by executor',
                  assertion_strength='approved exact snapshots; remainder byte/source-segment identical',
                  dependencies='pyproject.toml byte-identical', product_version_branches='none added')
    write_json(EVIDENCE/'p03-scope.json', report)
    return report


FAULTS = (
    ('M1', 'formatters.py', 'if word_first else', 'if False else',
     'test_word_first_tracer[default-W01-repeat-1]', 'apple'),
    ('M2', 'formatters.py', 'columns += f"\\t{_format_percent(count, total_count)}%"',
     'columns = f"{word}\\t{_format_percent(count, total_count)}%\\t{count}"',
     'test_word_first_columns_percent[W08-P01-P03-text-True-True]', '50.00'),
    ('M3', 'formatters.py', 'for word, count in pairs:', 'for word, count in reversed(pairs):',
     'test_word_first_columns_percent[W09-O03-top-before-word]', 'beta'),
    ('M4', '__main__.py', 'pairs = top_words(maximum_length_filtered_counts, args.top)',
     'pairs = sorted(maximum_length_filtered_counts.items())[:args.top] if args.sort == "word" else top_words(maximum_length_filtered_counts, args.top)',
     'test_word_first_columns_percent[W09-O03-top-before-word]', 'alpha'),
    ('M5', 'formatters.py', 'json.dumps(items, ensure_ascii=True)', 'json.dumps(items, ensure_ascii=True, separators=(",", ":"))',
     'test_word_first_json_legacy[W12-plain]', 'apple'),
    ('M6', 'formatters.py', 'word_first: bool = False', 'word_first: bool = True',
     'test_word_first_json_legacy[W13-default]', 'apple'),
)


def faults_audit():
    env = dict(os.environ, PYTHONPATH=SITE, PYTHONDONTWRITEBYTECODE='1')
    assert not env.get('PYTEST_ADDOPTS')
    real = {ROOT/'wordfreq'/n: (ROOT/'wordfreq'/n).read_bytes() for n in SOURCES}
    real[ROOT/'tests/test_word_first.py'] = (ROOT/'tests/test_word_first.py').read_bytes()
    scratch = Path(tempfile.mkdtemp(prefix='phase15-faults-', dir=os.environ['TMPDIR']))
    all_runs = []
    try:
        for fault, name, old, new, test, reason in FAULTS:
            directory = scratch/fault
            repo = directory/'product-copy'
            for source, before in real.items():
                dest = repo/source.relative_to(ROOT)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(before)
            path = repo/'wordfreq'/name
            original = path.read_bytes()
            text = original.decode()
            assert old != new and text.count(old) == 1, (fault, old)
            mutated = text.replace(old, new).encode()
            ast.parse(mutated)
            delta = ''.join(difflib.unified_diff(text.splitlines(True), mutated.decode().splitlines(True), fromfile=name, tofile=name))
            (EVIDENCE/(fault+'-source.diff')).write_text(delta)
            selector = 'tests/test_word_first.py::'+test
            report = directory/'result.xml'
            command = [PYTHON,'-m','pytest','-q','-p','no:cacheprovider',
                       '--basetemp='+str(directory/'nested'),'--junitxml='+str(report),selector]
            collect_command = [PYTHON,'-m','pytest','--collect-only','-q','-p','no:cacheprovider',selector]
            collected = subprocess.run(collect_command,cwd=repo,env=env,capture_output=True,text=True)
            nodes = parse_collection(collected.stdout,collected.returncode)
            assert nodes == Counter({selector:1})
            (EVIDENCE/(fault+'-312.collect.stdout')).write_text(collected.stdout)
            runs, inputs = [], None
            for stage, code in (('baseline',0),('fault',1),('restored',0)):
                path.write_bytes(mutated if stage == 'fault' else original)
                started = datetime.datetime.now(datetime.timezone.utc).isoformat()
                tick = time.monotonic()
                result = subprocess.run(command,cwd=repo,env=env,capture_output=True)
                elapsed = time.monotonic()-tick
                label = fault+'-'+stage+'-312'
                (EVIDENCE/(label+'.stdout')).write_bytes(result.stdout)
                (EVIDENCE/(label+'.stderr')).write_bytes(result.stderr)
                shutil.copyfile(report,EVIDENCE/(label+'.xml'))
                cases, details = read_cases(report)
                assert cases['all'] == Counter({junit_key(selector):1})
                assert not cases['error'] and not cases['skipped']
                assert result.returncode == code, (fault,stage,result.stdout,result.stderr)
                if stage == 'fault':
                    assert cases['failure'] == cases['all']
                    failure = details[junit_key(selector)]
                    assert 'AssertionError' in failure['text'] and reason in failure['text']
                    assert 'assert_word_first_success' in failure['text'] or 'test_word_first_tracer' in failure['text']
                else:
                    assert not cases['failure'] and path.read_bytes() == original
                current_inputs = {str(p.relative_to(directory/'nested')):sha(p.read_bytes())
                                  for p in (directory/'nested').rglob('input.txt')}
                assert current_inputs
                if inputs is None:
                    inputs = current_inputs
                assert current_inputs == inputs, 'same input bytes and paths at every stage'
                meta = dict(stage=stage,command=command,cwd=str(repo),interpreter=PYTHON,
                            env={'PYTHONPATH':SITE,'PYTHONDONTWRITEBYTECODE':'1','PYTEST_ADDOPTS':None},
                            started=started,elapsed_seconds=elapsed,exit=result.returncode,
                            selector=selector,nodes=list(nodes),input_sha256=current_inputs,
                            source_sha256=sha(path.read_bytes()),xml_sha256=sha(report.read_bytes()))
                write_json(EVIDENCE/(label+'.meta.json'),meta)
                runs.append(meta)
            assert path.read_bytes() == original
            assert all((repo/p.relative_to(ROOT)).read_bytes() == b for p,b in real.items())
            all_runs.append(dict(fault=fault,runs=runs,restored_bytes=True,source_diff=delta))
    finally:
        for fault, name, *_ in FAULTS:
            dest = scratch/fault/'product-copy/wordfreq'/name
            if dest.exists():
                dest.write_bytes(real[ROOT/'wordfreq'/name])
        assert all(p.read_bytes()==b for p,b in real.items()), 'real checkout changed'
    result = dict(status='passed',scratch=str(scratch),faults=all_runs,real_checkout_unchanged=True)
    write_json(EVIDENCE/'p03-faults.json',result)
    return result


def legacy_audit():
    """Enumerate real child evidence without changing legacy producers/expectation25."""
    root = Path(os.environ['TMPDIR'])/'phase15-wave3-312'
    assert root.is_dir(), root
    pre_root = Path(os.environ['TMPDIR'])/'phase15-pre-312'
    assert pre_root.is_dir(), 'historical pre child evidence missing'
    raw_paths = sorted(root.glob('*/fault.xml')) + sorted(pre_root.glob('*/fault.xml'))
    # pytest leaves *current directory symlinks. They are aliases, not additional
    # mutation executions. Preserve their inventory but enumerate canonical files.
    aliases = {}
    for path in raw_paths:
        aliases.setdefault(str(path.resolve()), []).append(str(path))
    fault_xmls = [Path(path) for path in sorted(aliases)]
    records = []
    for fault_path in fault_xmls:
        directory = fault_path.parent
        faulty, details = read_cases(fault_path)
        assert faulty['failure'] and not faulty['error'] and not faulty['skipped']
        assert all('AssertionError' in details[k]['text'] for k in faulty['failure'])
        restored_path = directory/'restored.xml'
        if not restored_path.exists():
            restored_path = next((directory/n for n in ('result.xml','mutation.xml') if (directory/n).exists()),None)
        assert restored_path is not None
        restored, _ = read_cases(restored_path)
        assert faulty['all'] == restored['all'] and not any(restored[k] for k in ('failure','error','skipped'))
        runs_path = directory/'runs.json'
        runs = json.loads(runs_path.read_text()) if runs_path.exists() else None
        complete_triplet = False
        if runs:
            codes = [r['exitCode'] for r in runs]
            assert codes in ([0,1,0],[1,0]), 'unexpected legacy child exits'
            complete_triplet = codes == [0,1,0]
            states = [faulty,restored]
            if complete_triplet:
                baseline, _ = read_cases(directory/'baseline.xml')
                assert baseline['all']==faulty['all'] and not any(baseline[k] for k in ('failure','error','skipped'))
                states.insert(0,baseline)
            if all('command' in r for r in runs):
                assert all(r['command']==runs[0]['command'] for r in runs)
            for r, state in zip(runs,states,strict=True):
                assert r['tests']==sum(state['all'].values()) and r['failures']==sum(state['failure'].values())
        record = dict(stage='post' if directory.parent==root else 'pre',directory=str(directory),fault_xml=str(fault_path),restored_xml=str(restored_path),
                      nodes=list(faulty['all']),failed_nodes=list(faulty['failure']),
                      child_runs=runs,status='0/1/0' if complete_triplet else 'incomplete: fault/restored only; baseline absent; command absent unless runs.json records it')
        if 'test_exclude_parser_mutations_' in directory.name:
            families = {key.split('::')[1].split('[')[0] for key in faulty['all']}
            if families == {'test_exclude_parser'}:
                expected = {'tests.test_cli::test_exclude_parser[-\\uff15-space-'+flag+']'
                            for flag in ('--exclude','--e','--ex')}
                assert set(faulty['failure']) == expected
                record['boundary'] = 'runtime-exclusion: three fullwidth-negative space-form assertions; restored same72 nodes'
            elif families == {'test_exclude_legacy_parser_boundaries'}:
                assert len(faulty['all']) == len(faulty['failure']) == 4
                record['boundary'] = 'global-negative: four legacy --top diagnostic assertions; restored same4 nodes'
            else:
                assert families == {'test_exclude_help'}
                record['boundary'] = 'help-hyphens: exact help family preserved; restored same nodes'
        records.append(record)
    assert records, 'no legacy evidence'
    retry_dir = Path(os.environ['TMPDIR'])/'phase15-retry-wave1-312/test_reverse_faults_M5_0'
    retry_runs = json.loads((retry_dir/'runs.json').read_text())
    assert [r['exitCode'] for r in retry_runs] == [0,1,0]
    assert retry_runs[0]['command']==retry_runs[1]['command']==retry_runs[2]['command']
    assert retry_runs[0]['cwd']==retry_runs[1]['cwd']==retry_runs[2]['cwd']
    for name in SOURCES:
        assert (retry_dir/'product-copy/wordfreq'/name).read_bytes()==(ROOT/'wordfreq'/name).read_bytes()
    for stage in ('baseline','fault','restored'):
        cases, details = read_cases(retry_dir/(stage+'.xml'))
        assert cases['all'] == Counter({'tests.test_reverse::test_reverse_parser[S10---rev]':1})
        assert not cases['error'] and not cases['skipped']
        assert len(cases['failure']) == (1 if stage=='fault' else 0)
        if stage=='fault':
            assert 'assert_reverse_no_read' in details[next(iter(cases['all']))]['text']
    populations = Counter(r['stage']+':'+('reverse' if 'test_reverse_faults_' in r['directory'] else 'pre-reverse-legacy') for r in records)
    for boundary in ('runtime-exclusion:', 'global-negative:', 'help-hyphens:'):
        before = next(r for r in records if r['stage']=='pre' and r.get('boundary','').startswith(boundary))
        after = next(r for r in records if r['stage']=='post' and r.get('boundary','').startswith(boundary))
        assert before['nodes']==after['nodes'] and before['failed_nodes']==after['failed_nodes']
    result = dict(status='incomplete',expected_legacy_fault_population=25,observed_fault_xmls=len(records),populations=dict(populations),
                  raw_file_entries=len(raw_paths),canonical_file_entries=len(fault_xmls),path_aliases=aliases,
                  records=records,pre_post_boundary_sets_equal=True,
                  parent_meta={label:json.loads((EVIDENCE/(label+'.meta.json')).read_text()) for label in ('pre312','wave3-312')},
                  authorized_reverse_M5_retry=dict(directory=str(retry_dir),runs=retry_runs,verified=True),
                  reason='Historical expected25/observed population discrepancy and missing baseline/command records in legacy producers remain unresolved. No automatic acceptance.',
                  python314='unavailable/unverified')
    write_json(EVIDENCE/'p03-legacy.json',result)
    return result


def junit_audit():
    source = Path(os.environ['TMPDIR'])/'phase15-wave3-312.xml'
    assert source.is_file()
    shutil.copyfile(source,EVIDENCE/'wave3-312.xml')
    labels = (('pre312.collect','pre312'),('retry-collect312','retry-junit312'),
              ('p02-post312.collect','wave2-312'),('p03-post312.collect','wave3-312'))
    stages = []
    last, last_details = None, None
    for collect_label, xml_label in labels:
        nodes = collection(collect_label)
        cases, details = read_cases(EVIDENCE/(xml_label+'.xml'))
        assert Counter({junit_key(n):v for n,v in nodes.items()}) == cases['all']
        assert cases['failure'] == Counter({KNOWN:1})
        assert not cases['error'] and not cases['skipped']
        if last:
            assert not (last['all']-cases['all']), 'old nodes missing'
        stages.append(dict(collection=collect_label,junit=xml_label,nodes=sum(nodes.values()),
                           failures=list(cases['failure']),errors=0,skips=0,old_missing=0,new_regressions=0))
        last,last_details = cases,details
    assert last is not None and last_details is not None
    for label in ('exact-post312-final','wave3-312'):
        meta = json.loads((EVIDENCE/(label+'.meta.json')).read_text())
        text = (EVIDENCE/(label+'.stdout')).read_text()
        assert meta['exit']==1 and not (EVIDENCE/(label+'.stderr')).read_bytes()
        assert re.findall(r'^FAILED (\S+)',text,re.M)==['tests/test_reverse.py::test_reverse_scenario_traceability']
        assert f"1 failed, {len(last['all'])-1} passed, 10 subtests passed" in text
    quick = collection('p03-quick.collect')
    assert len(quick)==40 and not any('compatibility[wave_terminal' in n or 'test_word_first_compatibility' in n for n in quick)
    allowed = ('test_word_first_tracer','test_word_first_columns_percent','test_word_first_json_legacy',
               'test_max_length_compatibility','test_percent_help_contract')
    assert all(n.split('::')[1].split('[')[0] in allowed for n in quick)
    result = dict(status='new-regressions-zero-not-full-green',stages=stages,full_exit=1,
                  final_nodes=len(last['all']),known_failure=KNOWN,quick_nodes=len(quick),quick_compatibility_nodes=0,
                  subtests='10 passed separately, not ordinary collected nodes',python314='unavailable/unverified')
    write_json(EVIDENCE/'p03-junit.json',result)
    return result


def scenario_audit():
    items = json.loads((EVIDENCE/'p03-feature-items.json').read_text())
    collected = collection('p03-feature.collect-retry')
    assert Counter({r['node']:1 for r in items}) == collected
    full = collection('p03-post312.collect')
    assert not collected-full
    cases, details = read_cases(EVIDENCE/'wave3-312.xml')
    assert all(details[junit_key(n)]['result']=='passed' for n in collected)
    by_node = {r['node']:r for r in items}
    # Each rule expands the ENTIRE relevant callspec subset, never any-one-pass.
    def select(sid, r):
        family, node, p = r['family'], r['node'], r['params']
        tag = node.split('[',1)[-1]
        if sid=='C01':
            return False
        if sid=='C02':
            return family=='test_max_length_compatibility'
        if sid=='C03':
            return family=='test_percent_help_contract'
        if sid=='W22':
            return node in {'tests/test_word_first.py::'+f[4] for f in FAULTS}
        if sid=='W23':
            return family in {'test_word_first_parser','test_word_first_existing_arguments','test_word_first_help_contract',
                              'test_max_length_compatibility','test_percent_help_contract'}
        if sid=='W01':
            return family=='test_word_first_tracer'
        if sid=='W18':
            return family=='test_word_first_help_contract'
        if sid in ('W19','W20'):
            return family=='test_word_first_parser' and 'W19-W20' in tag and ('help-first' if sid=='W19' else 'value-first') in tag
        if sid in ('W15','O02','O04'):
            return family=='test_word_first_empty' and (sid=='W15' or (p['content']=='' and p['word_first']==(sid=='O04')))
        if sid=='W16':
            return family=='test_word_first_input_errors'
        if sid in ('P01','P03'):
            return family=='test_word_first_columns_percent' and 'W08-P01-P03' in tag and p['options'][-1]=='--percent' and (('--word-first' in p['options'])==(sid=='P03'))
        if sid in ('P02','P04'):
            return family=='test_word_first_columns_percent' and 'P02-P04' in tag and (('--word-first' in p['options'])==(sid=='P04'))
        if sid in ('O01','O03'):
            return family in ('test_word_first_columns_percent','test_word_first_json_legacy') and sid in tag
        return sid in tag and family!='test_word_first_compatibility'
    def contract(r):
        p, family = r['params'],r['family']
        result: dict = dict(parameters=p,stderr='',exit=0,read=1,input_unchanged=True)
        if family=='test_word_first_tracer':
            argv = ['{input.txt}']+['--word-first']*p['repeat']
            if p['output_format']:
                argv += ['--format',p['output_format']]
            result.update(input='apple apple banana',argv=argv,stdout='apple\t2\nbanana\t1\n')
        elif family=='test_word_first_parser':
            result.update(argv=p['options'],exit=p['code'],read=0,input_unchanged='no read/no created input',
                          stdout='same raw normal --help' if p['code']==0 else '',stderr=p['diagnostic'] or '')
        elif family=='test_word_first_existing_arguments':
            bad = p['content'] is None
            result.update(input=p['content'],argv=[*p['options'],'{-filename}' if '--' in p['options'] else '{input.txt}'],
                          stdout=p['expected'] if not bad else '',stderr=p['diagnostic'] or '',exit=2 if bad else 0,read=0 if bad else 1)
        elif family in ('test_word_first_columns_percent','test_word_first_json_legacy'):
            variants = [['{input.txt}',*p['options']]]
            if p.get('compare_flag'):
                variants.append([*variants[0],'--word-first'])
            result.update(input=p['content'],argv_variants=variants,stdout=p['expected'])
        elif family=='test_word_first_empty':
            argv = ['{input.txt}','--format',p['output_format'],*p['bounds']]
            if p['word_first']:
                argv.append('--word-first')
            if p['percent']:
                argv.append('--percent')
            if p['sort'] is not None:
                argv += ['--sort',p['sort']]
            result.update(input=p['content'],argv=argv,stdout='' if p['output_format']=='text' else '[]\n')
        elif family=='test_word_first_input_errors':
            result.update(input='apple\\xff bytes' if p['invalid_utf8'] else 'missing file',
                          argv=['{input.txt}','--word-first','--min-length','3','--max-length','2','--format',p['output_format']],
                          stdout='',stderr='path and utf-8' if p['invalid_utf8'] else 'path and No such file or directory',exit=1)
        elif family in ('test_word_first_help_contract','test_max_length_compatibility','test_percent_help_contract'):
            result.update(argv=['--help'],read=0,stdout='raw help; full existing descriptions preserved; six new meanings asserted',input_unchanged='no input read')
        else:
            result.update(argv='direct Python formatter/pipeline contract',stdout='literal oracle in test source',read='unit-specific')
        return result
    catalog = {}
    scenarios = []
    source_counts = {'W':('word-first-output',23),'O':('result-ordering',4),
                     'P':('word-frequency-percentage',4),'C':('cli-parser-test-compatibility',3)}
    coverage = (PHASE/'15-COVERAGE.md').read_text()
    for prefix,(spec,count) in source_counts.items():
        source = 'openspec/changes/r-4fa701dc/specs/'+spec+'/spec.md'
        text = (ROOT/source).read_text()
        headings = list(re.finditer(r'^#### Scenario: (.+)$',text,re.M))
        assert len(headings)==count
        for index,heading in enumerate(headings,1):
            sid = f'{prefix}{index:02d}'
            matches = [r for r in items if select(sid,r)]
            nodes = sorted(r['node'] for r in matches)
            assert nodes or sid=='C01',sid
            assert len(nodes)==len(set(nodes))
            for r in matches:
                catalog[r['node']] = dict(contract(r),junit=details[junit_key(r['node'])],
                                          junit_file='.planning/tmp/phase15-evidence/wave3-312.xml')
            row = next(line for line in coverage.splitlines() if line.startswith('| '+sid+' '))
            reqs = (['REQ-31','REQ-32'] if prefix=='C' or sid in {'W18','W19','W20','W21'} else
                    ['REQ-29','REQ-32'] if prefix=='P' else
                    ['REQ-28','REQ-30','REQ-32'] if prefix=='O' or sid in {'W12','W13','W14','W15','W16'} else
                    ['REQ-28','REQ-29','REQ-32'] if sid in {'W08','W09','W10','W11'} else
                    ['REQ-32'] if sid in {'W22','W23'} else ['REQ-28','REQ-32'])
            decisions = ['D-10'] + (['D-11','D-12','D-13'] if prefix=='C' else
                                   ['D-09'] if sid=='W18' else
                                   ['D-01','D-02','D-03'] if sid in {'W01','W02','W03','W04','W05','W06','W07','W19','W20','W21'} else
                                   ['D-07'] if sid in {'W12','W13','W14'} else ['D-05','D-06','D-08'])
            scenarios.append(dict(id=sid,title=heading.group(1),source=source,requirements=reqs,decisions=decisions,
                                  source_line=text[:heading.start()].count('\n')+1,
                                  source_scenario=text[heading.start():headings[index].start() if index<len(headings) else len(text)].strip(),
                                  planned_oracle=row.split('|',3)[-1].strip().rstrip('|').strip(),
                                  collected_nodes=nodes,node_count=len(nodes),full_parameter_set_equal=True,
                                  external_evidence=(['p03-scope.json','p03-junit.json','p03-legacy.json'] if sid=='C01' else ['p03-faults.json'] if sid=='W22' else []),
                                  actual_status='current_scope_and_junit_pass_legacy_incomplete' if sid=='C01' else 'passed'))
    assert len(scenarios)==34
    # Every non-unit CLI feature family is represented; supplemental unit/pipeline
    # and full omitted-flag matrix remain explicitly linked, not silently dropped.
    supplemental = [r['node'] for r in items if r['node'] not in catalog]
    assert all(by_node[n]['family'] in {'test_word_first_formatter','test_word_first_formatter_empty',
                                      'test_word_first_pipeline','test_word_first_compatibility',
                                      'test_word_first_columns_percent','test_word_first_json_legacy'} for n in supplemental)
    report = dict(status='34 source headings mapped; C01 legacy incomplete',interpreter=PYTHON,
                  python314='unavailable/unverified',scenarios=scenarios,node_catalog=catalog,
                  supplemental_nodes=[dict(node=n,junit=details[junit_key(n)],
                                           contract=contract(by_node[n]) if by_node[n]['family']!='test_word_first_compatibility' else
                                           dict(parameters=by_node[n]['params'],baseline=PIN,oracle='raw bytes/exit/stderr differential; literal examples separately asserted',input_unchanged=True),
                                           coverage='additional E1-E6/direct-API/pipeline or full compatibility matrix') for n in supplemental],
                  collection='p03-feature.collect-retry',full_collection='p03-post312.collect',
                  all_feature_nodes=len(collected),all_feature_nodes_passed=True,
                  human_needed=True,requirements_completed=[],
                  flags=dict(unclassified3='unresolved/null/flagged',prohibitions2='unverified/flagged',
                             inherited='human_needed; low OPEN2; medium OPEN1/WR-01; Nyquist PARTIAL'))
    write_json(PHASE/'15-SCENARIO-EVIDENCE.json',report)
    # Read our serialized artifact and independently check every set/JUnit record.
    saved = json.loads((PHASE/'15-SCENARIO-EVIDENCE.json').read_text())
    assert len(saved['scenarios'])==34
    for scenario in saved['scenarios']:
        expected = {r['node'] for r in items if select(scenario['id'],r)}
        assert set(scenario['collected_nodes'])==expected
        assert all(saved['node_catalog'][n]['junit']==details[junit_key(n)] for n in expected)
    assert set(saved['node_catalog']) | {r['node'] for r in saved['supplemental_nodes']} == set(collected)
    return dict(status=report['status'],headings=34,feature_nodes=len(collected),missing=0,all_parameter_sets_equal=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--faults',action='store_true')
    parser.add_argument('--scope',action='store_true')
    parser.add_argument('--junit',action='store_true')
    args = parser.parse_args()
    assert any(vars(args).values()), 'select an audit'
    assert Path.cwd()==ROOT and git('symbolic-ref','--short','HEAD').decode().strip()=='argonauts/line/r-4fa701dc'
    EVIDENCE.mkdir(parents=True,exist_ok=True)
    result: dict = {'started':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    if args.faults:
        result['faults']=faults_audit()
    if args.scope:
        result['scope']=scope_audit()
    if args.junit:
        result['junit']=junit_audit()
        result['legacy']=legacy_audit()
        result['scenarios']=scenario_audit()
    result['python314']='unavailable/unverified; explicit I1; no install'
    result['human_flags']='preserved; no requirements completion or acceptance'
    result['status']='incomplete' if args.junit else 'selected-current-checks-passed'
    write_json(EVIDENCE/'p03-audit.json',result)
    print(json.dumps({k:(v.get('status') if isinstance(v,dict) else v) for k,v in result.items()},ensure_ascii=False,indent=2))
    # Do not hide missing3.14/legacy or the known full failure behind exit0.
    return 1 if args.junit else 0


if __name__=='__main__':
    raise SystemExit(main())
