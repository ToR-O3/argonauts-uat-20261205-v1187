# Phase 07: wordfreq 除外語指定 — Pattern Map

**Mapped:** 2026-12-07 JST（実行環境の `date` で確認）  
**Files analyzed:** 6（変更候補6、新規ソース0）  
**Analogs found:** 6 / 6（exact 6、role-match 0、ファイル全体のanalogなし0）

## Scope and Evidence

これは planner 向けの参照地図であり、実装・接合仕様の承認ではない。CONTEXT D-01〜16、RESEARCH の責務表・試験表から、既存3モジュールと既存3試験ファイルへの追加を最小構成として抽出した。試験ファイル分割は裁量だが、新規 conftest や新規パッケージは必須ではない。各変更対象の現行内容を最優先の自己analogとする（exact は役割とデータフローの一致であって、除外機能が実装済みという意味ではない）。

先に CONTEXT、RESEARCH、指定 role 全文を読み、CONTEXT の canonical references をすべて確認した。`HERMES.md`、`.hermes/skills/`、`.agents/skills/` は存在しなかった。追加 project skill は得られていない。

`git ls-files -- wordfreq tests pyproject.toml HERMES.md .hermes/HERMES.md .hermes/skills .agents/skills` で、以下の全analog・境界参照の tracked 状態を確認した。gitignored install/runtime mirror は採用しない。既存責務内の強い一致で探索を終了し、別システムの類似 CLI へ拡大しない。3つの production anchor と2つの主要 test anchor（aggregator、CLI）に、必須読取りの tokenizer 専用試験を局所参照として付加する。

### Explicit / Implied File Disposition

| 入力に現れるファイル群 | 分類・扱い |
|---|---|
| `wordfreq/__main__.py`, `wordfreq/tokenizer.py`, `wordfreq/aggregator.py` | 明示された変更対象。引数・正規化・除外を既存所有者へ追加 |
| `tests/test_cli.py`, `tests/test_tokenizer.py`, `tests/test_aggregator.py` | 明示された試験所有者。API／実CLIの除外試験を追加。CLI identity試験の差分もここ |
| CLI parser境界判定・help formatter、help幅fixture | 暗黙の実装要素。独立ファイルを仮定せず、順に `wordfreq/__main__.py` と `tests/test_cli.py` 内へ分類 |
| `wordfreq/sources.py` | service/boundary、file-I/O。読取りと例外の維持対象で変更不要 |
| `wordfreq/formatters.py` | utility、transform/serialization。共通ペアを直列化するのみで変更不要 |
| `pyproject.toml` | config、build/runtime宣言。D-15により変更禁止 |
| CONTEXT の canonical references と RESEARCH | 仕様・調査・継承契約の読取り資料。ソース変更候補には数えない |
| 条件付き sort/percent、永続状態・ネットワーク・設定追加 | 新規ファイルを推定しない。G-01を未解決のまま保持 |

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `wordfreq/__main__.py`（modified） | controller / CLI shell | argv検証 → file-I/O → 同期batch配線 → stdout/exit | 同ファイル `WordfreqParser`, `build_parser`, `main`:19-81 | exact（局所parser/help拡張は未解決） |
| `wordfreq/tokenizer.py`（modified） | utility / normalization | Iterable[str] → 正規化文字列集合、pure transform | 同ファイル `iter_tokens`:14-18 | exact（casefoldのみ再利用、語抽出はコピーしない） |
| `wordfreq/aggregator.py`（modified） | utility / aggregation | Counter → 新Counter、pure transform | 同ファイル `filter_by_length`:21-23、`filter_min_count`:16-18 | exact |
| `tests/test_tokenizer.py`（modified） | test / core contract | 固定文字列・iterator → 純粋関数 → assert | 同ファイル:6-12,48-60 | exact |
| `tests/test_aggregator.py`（modified） | test / core contract | Counter → 純粋選別 → 値・identity・非破壊検証 | 同ファイル:10-46 | exact |
| `tests/test_cli.py`（modified） | test / integration + shell contract | 一時UTF-8入力＋argv → subprocess → exit/stdout/stderr、no-read guard | 同ファイル:13-47,1022-1044,1105-1124 | exact |

## Pattern Assignments

### 1. `wordfreq/__main__.py` — controller / synchronous CLI

**Analog:** 既存の同ファイル。標準ライブラリの後に相対importで葉を集約する（2-9行）。葉からCLIへの逆依存や葉同士の新依存を作らない。

```python
import argparse
import re
import sys

from .aggregator import count_words, filter_by_length, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens
```

**Parser extension**（19-24行）:

```python
class WordfreqParser(argparse.ArgumentParser):
    """Keep existing abbreviations, but require the full new option name."""

    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length"}]
```

既存parserに局所拡張を置くという形だけを倣う。新規 `--exclude` をこの省略拒否集合へ加えてはいけない。既存 min-count/min-length の完全名限定は保存し、除外の e/ex は受理する。`ascii_integer` の `re.fullmatch` / `argparse.ArgumentTypeError`（12-16行）は明示文法の近接例だが、除外値を整数へ変換するanalogではない。

**Validation / error**（57-70行）:

```python
def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    if args.min_count < 1:
        parser.error("--min-count must be >= 1")
    if args.min_length < 1:
        parser.error("--min-length must be >= 1")
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

**Core / shared output**（71-81行）:

```python
    counts = count_words(iter_tokens(text))
    total_count = total_words(counts) if args.percent else None
    filtered_counts = filter_min_count(counts, args.min_count)
    length_filtered_counts = filter_by_length(filtered_counts, args.min_length)
    pairs = top_words(length_filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)
```

この抜粋は**現在の配線**であり除外後の完成形ではない。D-03/04による正規化1回・計数後top前の非破壊除外を計画する際も、既存下限選別・sort・percentを消さない。総数をどのCounterへ接合するかはG-01の判断前に確定しない。help用の長文文字列連結は既存 `add_argument`（36-53行）を倣えるが、非分割formatterと除外限定の負数境界に完成analogはない。

**Testing:** `tests/test_cli.py:1022-1044` のno-read guard、`1330-1413` の順序・identity検査を参照。Auth/authorization guardはN/A（ローカルCLI）。

### 2. `wordfreq/tokenizer.py` — pure normalization utility

**Analog / imports**（3-6行）:

```python
import re
from collections.abc import Callable, Iterator

_WORD_RE = re.compile(r"\w+", re.UNICODE)
```

**Core**（14-18行）:

```python
def iter_tokens(
    text: str, tokenizer: Callable[[str], list[str]] = default_tokenizer
) -> Iterator[str]:
    """Yield normalized tokens in their input order."""
    return (token.casefold() for token in tokenizer(text))
```

`normalize_exclusions(values: Iterable[str]) -> frozenset[str]` はplanned API。`collections.abc` 由来の型注釈、短いdocstring、`casefold()` の純粋変換を倣う。ただし新関数は**指定値全体**を集合化し、本文 `tokenizer(text)` / `_WORD_RE` を使わない。trim・split・NFC/NFD追加処理を導入しない。Iterableのimport位置は既存 `wordfreq/aggregator.py:2-3` が補助になる。

**Validation / errors:** 現行utilityは引数を再解析せず、I/O・stderr・exit・通知もない。空文字や空白を値として保つ規範に反する拒否を足さない。Auth/guardはN/A。

**Testing:** 下記4の既存tokenizer試験。Unicode casefoldと本文語境界は維持し、指定値の非分割性は別assertで覆う。

### 3. `wordfreq/aggregator.py` — nonmutating Counter transform

**Imports**（2-3行）:

```python
from collections import Counter
from collections.abc import Iterable
```

**Closest core**（21-23行）:

```python
def filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]:
    """Select normalized keys at least the validated length without mutation."""
    return Counter({word: count for word, count in counts.items() if len(word) >= min_length})
```

`filter_min_count`（16-18行）も同形。新しい `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]` では新Counter構築・キーと回数の保存・引数非破壊を倣い、判定だけを集合完全一致の除外にする。in-place削除・再casefold・tokenizer import・再計数を追加しない。

**Ranking invariant**（26-28行）:

```python
def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

topを変えて除外を吸収せず、topへ渡す候補を先に除外する。Validation/errorは現行同様CLIの事前条件に依存し、pure utility内にstderr/exitを持たせない。Auth/guardはN/A。Testingは下記5。

### 4. `tests/test_tokenizer.py` — standalone normalization contract

**Analog:** 同ファイル。テスト関数内の絶対importと固定期待値（6-12行）:

```python
def test_casefolds_tokens_in_input_order():
    assert find_spec("wordfreq") is not None, "wordfreq package must exist"
    from wordfreq.tokenizer import iter_tokens

    assert list(iter_tokens("Hello hello HELLO world Straße STRASSE")) == [
        "hello", "hello", "hello", "world", "strasse", "strasse"
    ]
```

iteratorの振る舞いと入力の受渡しを結果と分離してassertする形（57-60行）:

```python
    tokens = iter_tokens("ignored by custom tokenizer", tokenizer=custom_tokenizer)
    assert iter(tokens) is tokens
    assert list(tokens) == ["custom-token", "strasse", "custom-token"]
    assert received == ["ignored by custom tokenizer"]
```

新API試験は固定の `frozenset`、空Iterable、generator入力、casefold重複、Straße、非分割値、空文字・前後空白、NFD/NFCの区別を直接比較する。既存の `iter_tokens` がiteratorを返すassertを新APIの戻り型へ流用しない。本文の抽出回帰は現行15-45行に残す。エラー通知・認証の試験はここではN/A。

### 5. `tests/test_aggregator.py` — type / identity / nonmutation contract

**Imports:** 2-7行の `Counter`, `importlib`, `unittest`, `Callable`, `cast`。既存はunittestとpytest形式を併用するので、フレームワークの全面統一を要求しない。

**REDしやすいAPI契約**（12-22行）:

```python
        aggregator = importlib.import_module("wordfreq.aggregator")
        function = getattr(aggregator, "filter_by_length", None)
        self.assertTrue(callable(function), "filter_by_length must provide nonmutating selection")
        function = cast(Callable[[Counter[str], int], Counter[str]], function)
        counts = Counter({"a": 7, "bb": 2, "ccc": 1})
        original = counts.copy()
        result = function(counts, 2)
        self.assertIsInstance(result, Counter)
        self.assertIsNot(result, counts)
        self.assertEqual(result, Counter({"bb": 2, "ccc": 1}))
        self.assertEqual(counts, original)
```

**Boundary / preserved values**（39-46行）:

```python
        counts = Counter(values)
        original = counts.copy()
        result = filter_by_length(counts, minimum)
        assert isinstance(result, Counter)
        assert result is not counts
        assert dict(result) == expected
        assert all(type(count) is int for count in result.values())
        assert dict(counts) == dict(original)
```

除外API用に引数型・期待値を変え、空集合、不一致、全除外、空Counterでも「同値」だけでなく新オブジェクトを確認する。巨大整数をfloatへ変換しない既存境界（28-37行）も形を倣える。順位の固定oracleは113-129行。入力取得・終了コード・認証はN/A。

### 6. `tests/test_cli.py` — real subprocess + shell guard

**Imports / setup:** 2-10行にjson/os/Path/subprocess/sys/tempfile/unittest、38行にpytest、40行でROOTを求める。既存helper（43-47行）:

```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

shell文字列を作らずargv配列で実CLIを呼ぶ。引数の `don't`、空白、空文字も1要素として渡す。

**Small vertical tracer**（15-23行）:

```python
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as directory:
            path = Path(directory) / "input.txt"
            path.write_text("a bb ccc bb", encoding="utf-8")
            for output_format, expected in (
                ("text", "2\tbb\n1\tccc\n"),
                ("json", '[{"word": "bb", "count": 2}, {"word": "ccc", "count": 1}]\n'),
            ):
                result = run_cli(path, "--min-length", "2", "--format", output_format)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, expected, ""))
```

この形で除外・top補充の両形式tracerを先行追加する。parametrizeの拡張は1105-1124行、固定oracleの直列化は1164-1181行を参照し、製品selector/formatterを期待値生成に呼ばない。

**Validation / no-read guard**（1026-1044行）:

```python
    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        assert result.stdout and result.stderr == ""
        normal = run_cli("--help")
        assert (normal.returncode, normal.stderr) == (0, "")
        assert result.stdout == normal.stdout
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

subprocessだけでは読取り未実行を証明できないため、同一argvのin-process guardを併用する。欠落値とfilename消費後の欠落を区別し、top 0/-1先行診断を除外有無で確認する。入力失敗のbaseline比較は1307-1326行を倣う。

**Help:** 109-128行の `" ".join(result.stdout.split())` と意味要素assert、no-read検査を倣う。ただし今回の例はusage全体ではなく除外説明欄から抽出して、2語例の出現回数も検査する。幅別env対応は既存 `run_cli` にない。既存1433-1441行の `env = os.environ.copy()` / `env=env` の渡し方だけを借り、D-12では他変数をpopせず **COLUMNSだけ**20/40/80へ上書きする。

**Pipeline regression:** 819-824行は `self.assertIs(counts, values["counts"])` を持ち、1330-1413行は元全件・分母・各Counterのidentityと順序を固定している。末尾の現行順序（1411行）は次の通り。

```python
    assert calls == ["count", "total", "min-count", "min-length", "top", "sort", "formatter"]
```

新しい非破壊段階を挿すと既存identity期待は更新候補になるが、全件不変や除外指定なしの分母oracleを削ってgreenにしてはいけない。G-01未解決の接合変更はこの地図では決めない。

**Read-only boundary:** 1419-1449行はcold packageを別repoへコピーし、入力bytes・隣接ファイル・git状態の前後を比較する。除外ありの副作用検証へ倣える。Tempは必ず `$TMPDIR` または `.planning/tmp/` を使う。Auth/authorizationはN/A。

## Shared Patterns

### Responsibility / lifetime

CLIだけが葉をimportし、解析・入力・純粋処理・整形・出力を同期配線する。coreは標準ライブラリと型注釈、短いdocstring、呼出し内の値だけを用いる。除外集合は1回の呼出しの値で、共有キャッシュ・設定・DB・通信を新設しない。

### Input errors remain at the boundary

変更不要の `wordfreq/sources.py:17-22`（tracked、全文読取り済み）:

```python
    def read_text(self) -> str:
        try:
            with open(self._path, "r", encoding="utf-8") as source:
                return source.read()
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"{self._path}: {error}") from error
```

CLIの上記catchと対で維持する。新しいutilityに広い例外catch・正常空結果への握りつぶしを追加しない。認証・session guardは不要、ファイル権限はOSに従う。

### Same pairs, passive serializers

変更不要の `wordfreq/formatters.py:15-16,25-29`（tracked、全文読取り済み）:

```python
    if total_count is None:
        return "".join(f"{count}\t{word}\n" for word, count in pairs)
```

```python
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
```

空ペアからtext空文字・JSON `[]\n` が得られるため、除外専用formatter経路は作らない。整数ペア・出力順・改行を保存する。既存percentage helperの変更や除外処理の移設は範囲外。

### Validation belongs to shell, data semantics to core

引数構文→top下限→既存下限→入力という順序を維持する。除外値の完全一致casefoldはtokenizer、正規化済みキーの集合照合はaggregator。parserの負数判定を全体で置換すると既存オプション文法へ波及するというRESEARCHの反例を保持し、局所方式を未検証のまま完成扱いしない。

### Test-first and acceptance boundary

単体API→実CLI両形式tracer→境界・help・指定なし回帰へ進める形を参照する。今回マッパーは試験を実行しておらず、RESEARCH記載のbaselineを本作業の合格件数として転記しない。後続の実行ではpycacheを抑制し、pytestのcacheを無効化、basetempを許可temp配下へ置く。

`pyproject.toml:8-11` は `dependencies = []` / `dev = ["pytest"]`。依存・設定変更は不要かつ禁止。Phase06 UATのpass表記と本文40行の人判断未実施を区別し、human_needed・unverified/flaggedを解除しない。

### G-01 is deliberately unresolved

現CLI41-53,72-79行にはsort/percentがある一方、追加PRD36,67行・AD-104・CONTEXT D-13/14は条件付きとしている。親AD-5（親architecture82行）は元全件分母、AD-8/9（100,106行）は既存下限前の分母を維持する。ここでは観測を併記するだけで、除外と割合の接合順・併用受入範囲・親文書の変更可否を選ばない。REQ-16と条件付きScenarioを完了や今回の実行受入へ昇格しない。

## No Analog Found

ファイル単位では該当なし（0 / 6）。ただし次の**局所機能**には完成した製品内analogがない。exactのファイル数とは別の欠落一覧である。

| File / missing local pattern | Role | Data Flow | Reason / plannerへの引継ぎ |
|---|---|---|---|
| `wordfreq/__main__.py` / 除外action限定の負数境界 | controller/parser | argv → value/error | 既存parserに限定負数matcherなし。明示ASCII文法と等号・省略形・既存負数構文を一緒にspike/回帰確認。方式は未確定 |
| `wordfreq/__main__.py` / トークン非分割help formatter | utility in CLI | help text → wrapped text | 既定formatterのみ。標準textwrapの両break設定を明示する方針はRESEARCH、完成codeはない |
| `tests/test_cli.py` / COLUMNS幅別の除外説明欄検査 | test | inherited env → subprocess help → section assertion | 環境継承と空白正規化は既存断片を組合せ可能だが、幅行列と説明欄抽出・2語例1個の検証は追加が必要 |

`normalize_exclusions` と `exclude_counts` 自体も未実装だが、それぞれcasefold変換・非破壊Counter選別という直接のcore analogがあるため、ファイル単位の「analogなし」には数えない。

## Metadata

- Phase: 07 / r-b97b2e06 wordfreq 除外語指定。
- Scope: CONTEXT + RESEARCH + 指定role + canonical references。対象製品 `wordfreq/` と `tests/` の既存構造を優先。Python内容検索でparser/help/append/API名を確認し、別システムの候補はanalogに採用しなかった。
- Files classified: 6 = modified 6 + new 0。
- Coverage: exact 6 + role-match 0 + no-file-analog 0 = total 6。局所欠落3は別集計。
- Source/test/config files fully read: 9 = `wordfreq/__main__.py`, `wordfreq/tokenizer.py`, `wordfreq/aggregator.py`, `wordfreq/sources.py`, `wordfreq/formatters.py`, `tests/test_tokenizer.py`, `tests/test_aggregator.py`, `tests/test_cli.py`, `pyproject.toml`。
- Tracked-source gate: 上記9パスは `git ls-files --` の出力にすべて存在。参照元はtracked製品ファイルのみ、mirrorなし。
- Pattern extraction date: 2026-12-07 JST。
- Write scope: この `07-PATTERNS.md` のみ。ソース・試験・設定・ボード・commitは変更しない。
- Ready for planning: yes。FR-101/102の計画で本地図を参照できる。G-01の判断や実装着手の承認を意味しない。
