# Phase 08: CLI試験のPython 3.12・3.14互換性 — Pattern Map

**Mapped:** 2026-12-08 JST（端末 `date -Iseconds`: `2026-12-08T02:48:08+09:00`）  
**Files analyzed:** 変更対象1ファイル、局所変更2か所、新規ソース0  
**Analogs found:** 1 / 1 ファイル（同ファイル内の強い参照パターン4件）

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_cli.py`（既存変更） | test：CLI統合・境界・mutation回帰試験 | file-I/O + request-response + batch。argv→CLI子プロセス/直接main→終了コード・stdout/stderr、隔離コピー→変異→pytest→JUnit→復元 | 同ファイル `test_exclude_legacy_parser_boundaries`:533-554、`test_exclude_parser`:453-473、`test_exclude_parser_mutations`:693-736、`assert_min_count_no_read`:1666-1686 | exact（同じ責務・データフロー） |

### 変更箇所と型・責務の対応

| 箇所 | 入出力・型の分類 | 許可する変更 | 変更しないもの |
|---|---|---|---|
| `tests/test_cli.py:543` | `(flag: str, value: str, diagnostic: str)` の既存タプル。CLIへ渡す値は整数そのものではなく文字列で、parserによる整数変換を経て下限検査へ進む | `--min-length` の文字列 `-1_0` → `-10` のみ | 4組のexclusion、`--top -５`、診断、未読helper、略記JSON・引数終端検査 |
| `tests/test_cli.py:718` | `dict[str, str]` 相当のmutation名→pytest検出関数名対応表（型注釈の追加を意味しない）。`mutation` をキーに1つの `target: str` を選び、既存node selectorへ連結 | `runtime-exclusion` の値 `test_exclude_parser_tracer` → `test_exclude_parser` のみ | 他の2つのtarget、変異文字列、旧tracer、新検出先本体、子実行・XML検査・復元 |

`wordfreq/__main__.py` は製品の入力分類・整数変換・下限検証の正本、`pyproject.toml` は依存設定で、ともに参照専用・変更対象外。要求・仕様・設計文書も参照入力であり、本工程の変更ファイルへ追加しない。検証記録は試験コード外の文書責務で、試験・helper追加を暗黙に推論しない（CONTEXT D-01〜D-12、RESEARCH「Don't Hand-Roll」「Validation Architecture」）。

### Tracked-source gate

作業場所で `git ls-files -- tests/test_cli.py wordfreq/__main__.py pyproject.toml` を実行し、以下の追跡済み正本を確認した。

```text
pyproject.toml
tests/test_cli.py
wordfreq/__main__.py
```

採用analogのパスは全て追跡済み `tests/test_cli.py` のみ。隔離コピーは試験の実行データでありanalogではない。インストール先・runtime mirror・別profileをパターン正本として採用しない。

## Pattern Assignments

### `tests/test_cli.py`（test、file-I/O / request-response / batch）

**方針:** 新しいファイルへコピーするのではなく、以下の既存構造を保持したまま固定の2か所だけを変更する。抜粋は変更前の現行原文であり、適用patchではない。

#### Imports / 実行境界

**Source:** `tests/test_cli.py:2-7,38-47`。標準ライブラリはモジュール先頭、pytestも既存の配置を維持。局所importは各使用関数内にある。import追加・並べ替え不要。

```python
# tests/test_cli.py:2-7
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
```

```python
# tests/test_cli.py:38-47
import pytest

ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

親と同じPythonでargvリストを実行する。シェル文字列実行、新しいrunner、Python版別の製品分岐へ置き換えない。

#### Pattern 1 — 同一関数内の4境界と既存成功経路

**Analog:** `tests/test_cli.py:533-554`。role/data flow完全一致。局所 `from wordfreq.__main__ import build_parser` は535行。変更許可は下記543行の値だけ。

```python
# tests/test_cli.py:533-544
@pytest.mark.parametrize("exclusion", [(), ("--exclude", "absent"), ("--e", "absent"), ("--ex", "absent")])
def test_exclude_legacy_parser_boundaries(tmp_path, monkeypatch, capsys, exclusion):
    from wordfreq.__main__ import build_parser

    path = tmp_path / "input.txt"
    path.write_text("a a b", encoding="utf-8")
    result = run_cli(path, "--t", "1", "--f", "json", *exclusion)
    assert (result.returncode, result.stdout, result.stderr) == (
        0, '[{"word": "a", "count": 2}]\n', "")
    for flag, value, diagnostic in (("--top", "-５", "--top must be >= 1"),
                                     ("--min-length", "-1_0", "--min-length must be >= 1")):
        assert_min_count_no_read([str(path), *exclusion, flag, value], 2, diagnostic, monkeypatch, capsys)
```

545-554行は `parse_args([*exclusion, "--", "-filename"])` のfilename/exclude確認と、`pear` を含む実ファイルの子実行を保持する領域。最後の期待値は `(0, "1\tpear\n", "")`。`-10` は整数変換後の下限エラーを狙う入力であり、値欠落・整数変換エラーへ期待を変更しない。全角 `-５` の独立した境界を残す。

#### Pattern 2 — 既存のruntime検出先を再利用

**Analog:** `tests/test_cli.py:453-473`。旧tracer（394-406行）はASCII負数と指数表記だけを対象にし、指定Unicode証拠の代用にはしない。既存の新target本体は変更しない。

```python
# tests/test_cli.py:453-471
EXCLUDE_ACCEPTED_NEGATIVES = ("-5", "-0", "-12", "-.5", "-0.5")
EXCLUDE_REJECTED_NEGATIVES = ("-word", "-1e3", "-1_000", "-0x5", "-inf", "-1.", "-５")


@pytest.mark.parametrize("flag", ["--exclude", "--e", "--ex"])
@pytest.mark.parametrize("equals", [False, True], ids=["space", "equals"])
@pytest.mark.parametrize("value", EXCLUDE_ACCEPTED_NEGATIVES + EXCLUDE_REJECTED_NEGATIVES)
def test_exclude_parser(tmp_path, monkeypatch, capsys, flag, equals, value):
    from wordfreq.__main__ import build_parser

    path = tmp_path / "input.txt"
    path.write_text("5 pear", encoding="utf-8")
    options = [flag + "=" + value] if equals else [flag, value]
    if not equals and value in EXCLUDE_REJECTED_NEGATIVES:
        assert_min_count_no_read([str(path), *options], 2,
                                 "argument --exclude: expected one argument", monkeypatch, capsys)
    else:
        parsed = build_parser().parse_args([str(path), *options])
        assert parsed.exclude == [value]  # Raw value, not evaluated or rewritten.
```

472-473行は `run_cli(path, *options)` と `(0, "1\t5\n1\tpear\n", "")` の比較。検出先に既にある全角負数・space・3つのflagを利用するだけであり、パラメータ増設や検出先の期待弱化は不要。

#### Pattern 3 — 隔離mutation、JUnit RED、復元GREEN

**Analog:** `tests/test_cli.py:693-736`。697行の局所importは `import xml.etree.ElementTree as ET`。699-705行は `tmp_path / "product-copy"` へwordfreqと試験をコピーし、原文を読む。707-712行には既存のruntime `if False`、global ASCII限定matcher、help変異があり、714-716行は置換対象が1個であることをassertしてコピーだけに注入する。この実行時書込みは既存試験の責務であり、mapperや計画工程によるソース変更の許可ではない。

```python
# tests/test_cli.py:717-729
    report = tmp_path / "result.xml"
    target = {"runtime-exclusion": "test_exclude_parser_tracer",
              "global-negative": "test_exclude_legacy_parser_boundaries",
              "help-hyphens": "test_exclude_help"}[mutation]
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    fault = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    evidence = ET.parse(report).getroot()
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure") and not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") for failure in evidence.findall(".//failure"))
```

```python
# tests/test_cli.py:730-736
    shutil.copy2(report, tmp_path / "fault.xml")
    (tmp_path / "fault.log").write_text(fault.stdout + fault.stderr, encoding="utf-8")
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    (tmp_path / "restored.log").write_text(restored.stdout + restored.stderr, encoding="utf-8")
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")
```

**エラー処理:** 例外を握りつぶすのではなく、終了1・JUnit failureあり/errorなし・全failureにAssertionErrorを要求する。起動失敗やpytest不在をRED成功にしない。復元後に上書きされる `result.xml` と故障を保存する `fault.xml` の所有時点を区別する。既存assertとtimeoutはそのまま保持。

#### Pattern 4 — 入力未読とstderr一致の既存helper

**Analog:** `tests/test_cli.py:1666-1686`。境界関数と新targetの双方から使われる共通パターン。import・helper・検査を変更しない。

```python
# tests/test_cli.py:1666-1673
def assert_min_count_no_read(options, code, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
```

以下は同helperの異常系・直接呼出し側。

```python
# tests/test_cli.py:1677-1686
    else:
        assert result.stdout == ""
        assert result.stderr.splitlines()[-1] == "wordfreq: error: " + diagnostic
        assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    assert exited.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, result.stderr)
```

子プロセスにMockが伝播するとは推論しない。未読を保証するのは同一プロセスでの `main(list(options))` と `read.assert_not_called()`、実CLIとの出力一致を保証するのは末尾の比較である。

## Shared Patterns

- **入力検証と出力契約:** `tests/test_cli.py:542-544,1677-1686`。両変更箇所は同じ未読helperに到達する。終了2・stdout空・診断末尾一致・Tracebackなし・直接mainのSystemExitと未読を保持する。
- **実行環境の継承:** `tests/test_cli.py:43-47,721-725,733`。親の `sys.executable` とargvリストを使う。版別環境の切替えは試験コード外で行い、製品や試験へ分岐を追加しない。
- **隔離と復元:** `tests/test_cli.py:699-716,730-736`。追跡正本を変異せずコピーのみを書き換え、故障証拠を保存してから原文を復元する既存順序を維持。
- **認証・DB・ネットワーク:** 対応する新機能はない。認証guardや永続化パターンを追加しない。ローカル入力と隔離実行の範囲を広げない。

### 試験コード外へ置く検証記録（後続工程向け、今回は未実行）

1. `08-RESEARCH.md` のEvidence Ledger E1〜E6とValidation Architectureを既存の変更前基準として継承する。今回全試験を再実行していない。修正前観測は3.12が対象6件失敗、3.14が対象6件合格で、変更後の合格証拠ではない。
2. 後続実装で指定2環境の実行ファイル・Python/pytest版・cwd・関連環境・コマンド・終了コード・ログを版別に記録する。原本はHermes Scratchまたは許可された未追跡 `.planning/tmp/`、版・前後・全体/対象ごとにbasetempを分離する。
3. runtimeの各版の `fault.xml` から全失敗testcase名を列挙し、原文 `test_exclude_parser[-\uff15-space---exclude]`、`test_exclude_parser[-\uff15-space---e]`、`test_exclude_parser[-\uff15-space---ex]` を全て照合する。XMLのname属性と表示上の追加エスケープを区別する。旧tracerの別値失敗だけで代用しない。
4. globalでは失敗testcase名とfailure本文を照合し、`--top -５` が期待する `--top must be >= 1` に対して `argument --top: expected one argument` となるAssertionErrorを確認する。下限違反の原因を別入力の失敗へ置き換えない。
5. 各版で対象6件GREEN、復元GREEN、全試験の `post_failures - pre_failures` が空、既存失敗の別記を確認する。error/skipの増加も免除しない。差分が固定2か所だけであることも併せて確認する。
6. これらの照合・記録を `tests/test_cli.py` へ追加しない。新試験・fixture・helper・依存は不要。検証記録名だけは後続の裁量であり、本mapperは記録ファイルを作成していない。

## No Analog Found

該当なし。変更対象1ファイルと2か所はすべて同ファイル内のexact analogで被覆した。試験外記録は受入作業として扱い、既存analogがないことを理由に新しい検証基盤やソースファイルを提案しない。

## Metadata

- **Phase:** `08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si`
- **Primary inputs:** 同dir `08-CONTEXT.md`、`08-RESEARCH.md` を最初に読み、続いて指定の公式 `gsd-pattern-mapper.md` 全文を読んだ。
- **Project guidance:** `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills/`、`.agents/skills/` は存在しなかった。HERMES.mdのファイル名探索も0件。`gsd-plan-phase` skillを読込み、委譲されたmapper範囲だけを実行。
- **Analog search scope:** `tests/test_cli.py` 内の境界・検出先・mutation・XML・未読helper。強い4パターンで停止し、広域analog探索は行わなかった。
- **Files scanned:** analogソース1ファイル。`wc -l` で2249行を確認したため先に検索し、非重複範囲 `1-52`、`394-473`、`533-554`、`693-736`、`1666-1686` だけを読んだ。同範囲の再読なし。
- **Coverage:** 変更対象1/1ファイルexact、変更箇所2/2、強い参照4件、role-matchのみ0、analogなし0。
- **Tracked-source evidence:** `git ls-files` が `tests/test_cli.py` を出力。製品正本・依存宣言も追跡済みを確認したが、編集先や追加analogにしていない。
- **Working-tree boundary:** 開始時の既存planning変更・未追跡ファイルはそのまま扱い、ソース変更・commit・branch/switch/push・install・kanban操作は行わない。本mapperの唯一の書込みはこの `08-PATTERNS.md`。
- **Verification status:** パターンは追跡正本の実読みによる。試験実行・変異注入・修正後受入は今回未実施。後続の結果を先取りして合格とは記載しない。
- **Unresolved:** パターン割当てに未解決事項なし。実装後の両版JUnit照合・対象6件・全試験前後比較は後続責務として残る。
