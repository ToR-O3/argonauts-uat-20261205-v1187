# Phase 15: wordfreq --word-first - Pattern Map

**Mapped:** 2026-12-10（`date -I` 実測）  
**Files analyzed:** 5（必須変更/追加4、任意の新規formatter試験分割1）  
**Analogs found:** 5 / 5 target assignments（同一role・flow）、独立した既存analogファイル5件

## Scope and Project Context

- 初回に `15-CONTEXT.md`、続いて `15-RESEARCH.md` を読んだ。正規ロール定義を読み、4差分仕様の本文と既存コードを照合した。本書は「何を既存コードから写すか」の対応表であり、実装・試験実行・受入承認ではない。
- `./HERMES.md`、`.hermes/skills/`、`.agents/skills/` は今回の直接探索でnot_found。プロジェクト内の `HERMES.md` / `SKILL.md` 名検索も一致なし。不在の規約を創作しない。profile側の `gsd-plan-phase` を参照したが、独立leafとして親workflowの再起動・nested launcherは行わない。
- 下記analogはすべて `git ls-files -- wordfreq/__main__.py wordfreq/formatters.py tests/test_reverse.py tests/test_formatters.py tests/test_cli.py` の非空出力で追跡を確認。ignored runtime/install mirrorは使わない。
- role+flow一致を優先し、CLIの値なし完全名限定flagには直近Phase13のreverseを選んだ。`wordfreq/__main__.py` の最終変更は `d255bf3`（2026-12-10）、formatterは `155ee1b`（2026-12-05）、formatter試験は `91a789a`（2026-12-05）。古い無関係なCLIライブラリ等へ探索を広げない。
- Deferredの配布・OS/CI保証・性能/streaming・成果指標は変更ファイル抽出から除外した。承認済みPRD/spec/architecture、sources/tokenizer/aggregator、依存宣言は実装変更対象ではない。

## File Classification

| New/Modified File | 状態・範囲 | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|---|
| `wordfreq/__main__.py` | 既存変更：parser/help・最終text配線だけ | controller | file-I/O → batch → transform | 同ファイルの `--reverse` / `--percent` と `main` | exact（role+flow、同所拡張） |
| `wordfreq/formatters.py` | 既存変更：`format_text` だけ | utility | transform | 同ファイルの `format_text` / `_format_percent` | exact（role+flow、同所拡張） |
| `tests/test_word_first.py` | 新規推奨：CLI・parser・配線spy・固定oracle | test | file-I/O / request-response / batch | `tests/test_reverse.py` | exact（role+flow） |
| `tests/test_word_first_formatters.py` | 任意の新規分割案：単体試験を分離する場合だけ。未作成 | test | transform | `tests/test_formatters.py` | exact（role+flow） |
| `tests/test_cli.py` | 既存変更：許可されたhelp期待4 nodeだけ | test | request-response | 同ファイルのhelpブロック比較・percent help | exact（role+flow、同所保守） |

任意ファイルを採用しない場合、その単体試験は `tests/test_word_first.py` に収容できる。RESEARCHの裁量により `tests/test_formatters.py` へ新規試験を追加する分割も可能だが、本対応表では既存試験本体を不変に保つ新規分離案を採用した。任意ファイルは追加必須要件ではない。`tests/test_word_first.py` / `tests/test_word_first_formatters.py` の `git ls-files` 出力は空であり、既存実装と誤認しない。

## Pattern Assignments

### 1. `wordfreq/__main__.py`（controller, file-I/O → batch → transform）

**Analog:** `wordfreq/__main__.py`（同所の完全名限定reverse flagとpercentage配線）。

**Imports / 責務境界 — lines 2-10:** stdlibを先、葉モジュールは相対import。既存 `argparse` と既存formatterだけで足りる。新ライブラリ・葉間依存を追加しない。

```python
import argparse
import re
import sys
import textwrap

from .aggregator import count_words, exclude_counts, filter_by_length, filter_max_count, filter_max_length, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens, normalize_exclusions
```

**Parser core — lines 87-89 / 143-148:**

```python
    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length", "--max-count", "--max-length", "--reverse"}]
```

```python
    parser.add_argument(
        "--reverse", action="store_true", default=False,
        help=("no value; disabled by default; full option name only; finally reverse "
              "after --exclude, --min-count, --max-count, --min-length, --max-length, "
              "--top and --sort; text and JSON; percent values and denominator unchanged"),
    )
```

`--word-first` を同じ候補除外集合に加え、同じ `store_true/default=False` の形で定義する。既存 `--reverse` を置換しない。`_parse_known_args` / `_parse_optional` のpending管理（lines 41-85）をコピー改造せず、全体 `allow_abbrev=False`、argv先走査、独自bool actionを導入しない。helpの `%` escapeは既存 `--percent` の `%%`（lines 137-142）を写し、表示時は単一 `%` にする。

**Validation / input error — lines 153-170:**

```python
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
```

```python
    excluded = normalize_exclusions(args.exclude)
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

境界検査の全順序は lines 155-164 のtop→min-count→min-length→指定max-count→指定max-length。その後で入力取得する。逆転した有効上下限でも取得・復号を省略しない。help/argparseエラーは既存の終了経路を使用する。

**Final transform / wiring — lines 171-185:**

```python
    counts = count_words(iter_tokens(text))
    remaining_counts = exclude_counts(counts, excluded)
    total_count = total_words(remaining_counts) if args.percent else None
```

```python
    pairs = top_words(maximum_length_filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    if args.reverse:
        pairs = list(reversed(pairs))
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
```

中間の選別（lines 174-177）とtop→sort→reverseは不変。同じ最終pairs/既存分母を使い、textかつ指定ありの場合だけ `word_first=True` を追加する。未指定textと全JSONは上記の従来呼出し形を保持し、明示FalseやJSON用新keywordも渡さない。

**対応試験analog:** `tests/test_reverse.py:189-213,240-312,461-583`。新flagの両順序help・不正値・未読監視とkwargs限定を、新規試験で固定する。

### 2. `wordfreq/formatters.py`（utility, transform）

**Analog:** `wordfreq/formatters.py`。現行importはline 2の `import json` のみ。出力文字列を返すpure関数で、I/O・終了判断は呼出側が持つ（line 1）。

**Core / reuse percentage — lines 5-20:**

```python
def _format_percent(count: int, total_count: int) -> str:
    """Format an exact percentage rounded half-up to two decimal places."""
    q, r = divmod(count * 10000, total_count)
    if 2 * r >= total_count:
        q += 1
    return f"{q // 100}.{q % 100:02d}"
```

```python
def format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format count-first tab-separated lines, or nothing for no pairs."""
    if total_count is None:
        return "".join(f"{count}\t{word}\n" for word, count in pairs)
    return "".join(
        f"{count}\t{word}\t{_format_percent(count, total_count)}%\n"
        for word, count in pairs
    )
```

追加後の**要求署名（未実装）**は `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str`。各 `(word, count)` から先頭2列だけを選び、割合suffixは既存helperで第3列へ出す。出力済み文字列のsplit/rejoin、pairsの反転・sort・破壊、独自割合計算はしない。

**Compatibility boundary — lines 23-29:**

```python
def format_json(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format ordered word/count objects as one ASCII-safe JSON line."""
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
```

これは変更禁止境界として参照するのであり、JSONへのword_first追加案ではない。例外wrapper・入力検証・認証guardはformatterには存在しない。非空pairsと不整合totalの新しい防御契約を作らず、空pairs/total_count=0ではhelperを呼ばない既存性質を守る。

**対応試験analog:** `tests/test_formatters.py:9-27,42-90,118-157`。True/False、None/正整数、空None/0、非破壊、意図的非頻度順、特殊文字を追加試験で検査する。

### 3. `tests/test_word_first.py`（test, file-I/O / request-response / batch）

**Analog:** `tests/test_reverse.py`。同じ値なし完全名限定flag・help順序・CLI最終段配線を扱う直近の同型試験。既存reverse試験は変更せず、必要な構造だけ新規ファイルに独立実装する。

**Imports / subprocess harness — lines 2-12 / 31-33:** `json/os/Path/re/subprocess/sys/Mock` と `pytest` を使い、`ROOT = Path(__file__).resolve().parents[1]` でcwdを固定する。

```python
def run_reverse_cli(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-m", "wordfreq", *map(str, args)],
                          cwd=cwd, capture_output=True, text=True, timeout=10)
```

**Fixed oracle — lines 36-52 / 61-68:** テスト固定データだけを直列化し、製品の選別・formatterから期待値を生成しない。tupleのstdout/stderr/exit検査を写す。

```python
    assert type(result.returncode) is int
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

word-firstでは `apple apple banana` → `apple\t2\nbanana\t1\n` を固定する。JSONはraw文字列の一致も必須で、`json.loads` の意味比較だけでは空白・escape・キー順・末尾改行の変化を見逃す。行順例は `beta\t2\nzebra\t3\n`、全条件の割合例は `bb\t2\t33.33%\n`、half-up例は `apple\t1\t3.13%\n`。正常入力の実read・入力bytes不変も合わせて検査する。

**Parse/help no-read guard — lines 189-213:**

```python
    read = Mock(side_effect=AssertionError("parse/help must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
```

```python
    with pytest.raises(SystemExit) as exited:
        main(list(map(str, options)))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (code, result.stdout, result.stderr)
    read.assert_not_called()
```

subprocessへ親processのmonkeypatchは伝播しないため、後半のin-process `main` 呼出しが未読の証拠。missing pathを渡しただけで未読を証明しない。既存parser case表（lines 240-312）の値付き/help両順序とprefix/help両順序を写す。ただし新flagの短縮形診断は全文固定せず、仕様に従う。`true` / `false` / 空は両形式、反復、後続filename、`--`、既存一意省略形、上下限完全名制約を含める。

**Real acquisition error — lines 421-454（特に443-450）:**

```python
    read = Mock(wraps=FileSource(str(path)).read_text)
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exited:
        main(argv)
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (1, "", result.stderr)
    read.assert_called_once_with()
```

欠落・不正UTF-8と逆転条件を併用し、入力失敗を空成功へ変えない。空結果の多軸構造は lines 385-414 を参照し、理由別×形式×percent×sortを仕様通り追加する。

**Pipeline spy / validation — lines 461-583（特に530-543,545-556,576-582）:**

```python
        assert kwargs == ({"total_count": 12} if percent else {})
        if percent:
            assert kwargs["total_count"] is values["total"]
        return formatter_real(pairs, **kwargs)
```

```python
    unused = Mock(side_effect=AssertionError("only the chosen common formatter may run"))
    monkeypatch.setattr(cli, "format_text" if output_format == "json" else "format_json", unused)
```

既存はkwargsが従来形だけであることを検査する。新試験ではtext指定時に限るTrueを期待へ加え、未指定/JSONはこの既存期待を維持する。wrapして本物の関数を呼び、分母・最終pairs・identity・snapshot不変・実readを確かめる。reverseの行順は既存のまま併用する。

**写さない部分:** `tests/test_reverse.py:586-692` の変異注入/証拠検査や、lines 730-737 のarchive前spec固定参照は新機能の実装patternにしない。既存試験・tracer・mutationは変更禁止。4差分仕様の全Scenarioとの対応はRESEARCHのW/O/P/C表を用い、固定oracleで列未交換・割合列移動・行順/選択集合変更・JSON/未指定変更を検出する。先行reverse traceabilityの既知失敗はscope外として残す。

### 4. `tests/test_word_first_formatters.py`（任意、test, transform）

**Analog:** `tests/test_formatters.py`。この新規分割を使わなければ以下を `tests/test_word_first.py` へ置く。既存期待の置換ではなく追加試験とする。

**Imports — lines 2-6:** `importlib` / `importlib.util` / `json` / `pytest`。必要な関数・`Mock` は試験内importも許容（lines 75-76,120）。新依存は不要。

**Parametrize / exact rounding — lines 9-27:** `(1, 32, "3.13")` などの固定丸め値、raw文字列、型、入力コピー不変を検査する。product helperから期待値を算出しない。

**Non-ranking order / serialization — lines 48-60:**

```python
    pairs = [("z", 1), (word, 2)]  # Deliberately not frequency-sorted.
    original = pairs.copy()
    assert formatter(pairs) == legacy
    assert pairs == original
    assert formatter(pairs, total_count=None) == legacy
    assert pairs == original
    output = formatter(pairs, total_count=3)
    assert output == with_percent
    assert pairs == original
```

True/False × total_count None/正整数へ展開し、keyword省略の旧出力も別に固定する。語中タブ・改行・非ASCIIを含む直接pairsを用い、split/rejoinによる誤交換を検出する。JSONの署名へ新keywordを渡す試験にはしない。JSONのraw escaping/order/type検査は lines 61-67,149-157 を参照する。

**Empty guard — lines 81-90:**

```python
    helper = Mock(side_effect=AssertionError("percentage calculation is forbidden"))
    monkeypatch.setattr(formatters, "_format_percent", helper)
```

```python
    for options in ({}, {"total_count": None}, {"total_count": 0}):
        assert formatter(empty, **options) == ("" if output_format == "text" else "[]\n")
        assert empty == []
    helper.assert_not_called()
```

word_first両値の空pairsに対しても0バイトとhelper未呼出しを固定する。例外catchや認証はN/A、formatterの検証は固定出力・順序・非破壊・helper呼出し条件で行う。

### 5. `tests/test_cli.py`（test, request-response）

**Analog:** 同ファイルの `test_max_length_compatibility` と `test_percent_help_contract`。import規約は lines 2-11 のstdlib→pytest。新helpブロックの処理には同関数内の `import re`（line 68）と既存ブロック抽出を再利用できる。

**許可された既存期待変更は次の4 nodeのみ:**

1. `tests/test_cli.py::test_max_length_compatibility[help-columns-20]`
2. `tests/test_cli.py::test_max_length_compatibility[help-columns-40]`
3. `tests/test_cli.py::test_max_length_compatibility[help-columns-80]`
4. `tests/test_cli.py::test_percent_help_contract`

3幅の定義はline 61、subprocess比較はlines 87-97。**Help block core — lines 100-105,111-116:**

```python
            sections = []
            for output in (old.stdout, new.stdout):
                blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", output.decode(), re.M | re.S)
                sections.append({block.split()[0]: " ".join(block.split()) for block in blocks})
            assert "--reverse" not in sections[0] and "--reverse" in sections[1]
            reverse = sections[1].pop("--reverse")
```

```python
            assert "--max-length" not in sections[0] and "--max-length" in sections[1]
            added = sections[1].pop("--max-length")
            assert "keep words with length <= N" in added
            assert sections[0] == sections[1]
            assert {"-h,", "--top", "--format", "--exclude", "--min-count", "--max-count",
                    "--min-length", "--sort", "--percent"} <= sections[0].keys()
```

既存reverse説明の全文意味検査（lines 106-110）とmax-length検査を残す。新 `--word-first` のみを追加で比較除外し、その存在・値なし・既定無効・完全名限定・text2列・percent3列・JSON不変を別途検査する。残余辞書の完全一致・必須キーを弱めない。

**Percent help — lines 2077-2091（特に2088-2091）:**

```python
    assert "%%" not in help_text
    assert help_text.count("%") == 2  # One literal sign for each format explanation.
    assert "[--percent]" in help_text
    assert "--percent PERCENT" not in help_text
```

全helpへの `%%` 禁止、lines 2081-2087の既存説明要素、usage・値なしを保持する。記号数2個だけは**新word-firstブロックのみ除いたhelp**へ適用する。help全体を3個等に変更する・検査削除・既存説明の変化を許容する更新は禁止。

**Error/guard:** helpは `(returncode, stderr) == (0, "")`（line 2079）、3幅比較ではold/new stderr空（line 97）。入力未読の強い証拠は新規試験に置く。runtime targetは検索で `tests/test_cli.py:1924-1926` に `runtime-exclusion: test_exclude_parser` / `global-negative: test_exclude_legacy_parser_boundaries` / `help-hyphens: test_exclude_help` を確認済み。既に正しい行の再修正を計画しない。

## Shared Patterns

1. **Imperative shell / pure leaves:** `wordfreq/__main__.py:165-185` だけが読込・配線・stdout/終了を所有し、`wordfreq/formatters.py:13-29` は文字列化のみ。認証・DB・network・service・新設定のanalogはN/A。既存葉の責務や依存方向を増やさない。
2. **Parse before acquisition:** `wordfreq/__main__.py:153-170` と `tests/test_reverse.py:189-213`。helpは0・stderr空、解析/境界不正は2・stdout空・未読、入力失敗は1・stdout空・実read到達を分ける。短縮/help両順序はhelp、値付き/helpは処理順で決まる。先走査で同一視しない。
3. **Shared denominator, unchanged row order:** `wordfreq/__main__.py:171-184`、`tests/test_reverse.py:514-543,576-582`。除外後・全選別前の分母、top→sort→reverse後の同じpairsを使う。列交換はその後のtext直列化だけ。空逆転を入力省略理由にしない。
4. **Exact serializer oracles / nonmutation:** `tests/test_formatters.py:42-90` と `tests/test_reverse.py:36-68`。単語と回数が同じ文字列にならないapple等を使い、固定stdout・stderr・exit、raw JSON、snapshotを併用。割合は `_format_percent`（`wordfreq/formatters.py:5-10`）のみ、ASCII2桁half-up、第3列固定。
5. **Compatibility evidence outside tests:** 4既存help node以外の変更・skip・期待弱化・版別製品分岐・mutation機構改変はしない。JUnit境界照合と前後失敗一覧比較は試験コード外の後続検証記録へ分離し、interpreter・コマンド・出力先を明示する。本mapperは試験/JUnit/検証補助scriptを生成しない。

## No Analog Found

ファイル単位では該当なし（5 target assignmentsすべてに同一role+flowの追跡済みanalogあり）。ただし既存に `word_first` 実装や「textだけ新kwargs、JSON/未指定は旧呼出し」の完成済み新機能はない。将来署名・列順・限定配線はCONTEXT D-04/D-05と4差分仕様を契約として組み立てる必要があり、既存reverseの動作を新機能成功の証拠にはしない。

## Metadata

- **Analog search scope:** `wordfreq/`, `tests/` のgit追跡済みsource。既存analogは5件で停止した。
- **Files scanned:** concrete pattern抽出したsource/test 5ファイル（`wordfreq/__main__.py`, `wordfreq/formatters.py`, `tests/test_reverse.py`, `tests/test_formatters.py`, `tests/test_cli.py`）。入力文書・ロール・skillはこの数に含めない。
- **Read discipline:** 2000行以下の4analogは各1回全文取得。3503行の `tests/test_cli.py` は先に検索し、非重複の1-125 / 2070-2094のみ取得。runtime target3行は検索結果で確認した。再読なし。
- **Contract references:** `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-CONTEXT.md:15-35`、同ディレクトリ `15-RESEARCH.md:110-152,184-240,300-304`、`openspec/changes/r-4fa701dc/specs/word-first-output/spec.md:9-135`、`result-ordering/spec.md:5-26`、`word-frequency-percentage/spec.md:5-23`、`cli-parser-test-compatibility/spec.md:5-23`（後3件も同じ `openspec/changes/r-4fa701dc/specs/` 配下）。
- **Pattern extraction date:** 2026-12-10。最終変更日による互換保証は主張しない。
- **Verification boundary:** 追跡ゲート、実コードの行番号付き引用、変更前 `git diff --check` 終了0を確認。本作業は製品・試験を変更/実行していない。RESEARCHの30 passedは先行の限定baselineであり今回の結果ではない。全suite成功・34 Scenario実装済み・人受入完了は主張しない。
- **Known unresolved:** `tests/test_reverse.py:730-737` の `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` 固定参照に由来する既知reverse traceability失敗は今回未再実行・未修正。先行human_needed、unclassified/unresolved/null/flagged、unverified/flagged、low security OPEN2、Phase13 medium OPEN1/WR-01、Nyquist PARTIAL/source-scope/UI hook保留、旧故障母集団の期待25対実在30、3.14 full-suite未検証を引き継ぎ、解除しない。
- **Only output:** 本 `15-PATTERNS.md`。製品/試験/依存/承認文書の変更、補助ファイル、commit/push/PR/branch switch/board操作なし。開始時から存在する他ファイルの作業差分には触れない。
