# Phase 06: 最小単語長 — Pattern Map

**Mapped:** 2026-12-06（`date -I` 実測）
**Files analyzed:** 後続変更対象5ファイル（新設0、既存変更5）
**Analogs found:** 5 / 5（同一責務・同一データフロー exact 5、role-match 0、該当なし0）
**Status:** PATTERN MAPPING COMPLETE / 計画用。実装・新機能試験・受入は未実施。

## Scope / 判定基準

- 入力：同ディレクトリの `06-CONTEXT.md` 全66行、`06-RESEARCH.md` 全369行。独立に現コードとG2回答を照合した。
- G2方針E（`.argonauts-line/framework-answers.json:34`）と更新済みD-07を優先する。旧deltaの省略形受理・曖昧エラー、およびAD-101の矛盾箇所は採用しない。
- 本工程の書込みは本書のみ。以下の変更一覧は後続実装の割当であり、今回の変更済み一覧ではない。コード・試験・OpenSpecの編集、commit、board遷移は行わない。
- 今回の強いanalogは表の5パスで探索停止した。いずれも `git ls-files -- <exact path>` の出力で追跡を確認済み。インストール先・ミラーは参照しない。
- exact は「同じ責務・同じ流れの既存箇所」を意味し、新しい長さ機能が既に存在するという意味ではない。

## File Classification

| New/Modified File | 変更種別・割当 | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|---|
| `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md` | 既存変更：最初の後続実装タスクで省略形要件と2場面のみ訂正 | config（宣言仕様） | request-response（argv→診断・終了の契約） | 同ファイル:60–79,81–94 | exact |
| `wordfreq/aggregator.py` | 既存変更：独立した `filter_by_length` を追加 | utility / functional core | transform（正規化済みCounter→新Counter） | 同ファイル:2–3,16–23 | exact |
| `wordfreq/__main__.py` | 既存変更：import・長さ登録・候補制限・最終下限・help・配線 | controller / imperative shell | file-I/O + transform（argv→read→選別→stdout/exit） | 同ファイル:2–9,19–73 | exact |
| `tests/test_aggregator.py` | 既存変更：長さの独立契約・非破壊・境界・Unicode試験 | test | transform（Counter→期待Counter） | 同ファイル:2–39,42–51 | exact |
| `tests/test_cli.py` | 既存変更：長さE2E・構文・no-read・help・pipeline観測点 | test | file-I/O + request-response（subprocess/直接main→streams/exit） | 同ファイル:30–34,703–965 | exact |

### 変更しない参照対象

CONTEXT/RESEARCHに挙がる `wordfreq/tokenizer.py`、`wordfreq/sources.py`、`wordfreq/formatters.py`、`pyproject.toml` は依存境界・回帰対象であり、今回の将来変更ファイル数へ含めない。字句規則、casefold、入力取得、形式、依存の追加・変更は不要。親要求・親architecture・feature spine・PRD統合snapshot・`openspec/specs` も訂正対象にしない。本書以外の `.planning` 成果物はplanner等の別担当である。

## Pattern Assignments

### 1. `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md`（config, request-response）

**Analog:** 同ファイルの既存Requirement/Scenario構造。後続実装の先頭へ割り当てる。import・認証・実行時例外処理は宣言文書なので非適用。

**検証・診断の書式**（同ファイル:60–67、既存抜粋）：

```markdown
### Requirement: 最小長の不正引数の通知

システムは有効値 N が 1 未満の場合、標準エラーに `--min-length must be >= 1` を含む引数エラーを通知し、終了コード 2 で終了しなければならない（MUST）。重複時の有効値は後述の最後の値とする。非整数・値欠落も既存の整数引数と同じ引数エラーとする。いずれも正常結果を出力せず、入力ファイル読み込みより先に検出する。既存引数との複合エラーでは通知の優先順は規定しない。
出典：r-4cbf5335/FR-101

#### Scenario: 1 未満の値
- **WHEN** `--min-length 0` または `--min-length -1` を指定する
- **THEN** 標準出力は空、標準エラーに `--min-length must be >= 1` が含まれ、終了コードは 2 となる
```

**訂正する識別点**（同ファイル:81,86,91、既存見出し抜粋）：

```markdown
### Requirement: 長いオプション名の前方一致
#### Scenario: 一意な省略形
#### Scenario: 他機能追加後の曖昧な省略形
```

- 変更可能範囲は:81–94の要件説明とこの2場面の矛盾部分のみ。見出しも完全名限定の意味へ整合してよいが、他の要件へ波及させない。
- 長さも完全名だけ受理し、`--min 2`、`--min-c 2`、`--min-l 2` はstdout空・stderrに `unrecognized arguments`・終了2を契約にする。既存min-countとその他オプションの省略受理を維持する。
- 出典はG2方針E / D-07。古い `--min` 成功や曖昧エラーはコピーパターンではなく、置換対象である。
- :134–152のsort/percent条件付きシナリオは、現環境では導入済み分岐を試験へ割り当てる。「現行製品で非適用」という旧snapshot文言を今回広げて訂正しない。

### 2. `wordfreq/aggregator.py`（utility, transform）

**Analog / imports**（同ファイル:1–3）：

```python
"""Pure frequency counting, independent of input and output."""
from collections import Counter
from collections.abc import Iterable
```

**Core pattern**（同ファイル:16–23）：

```python
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})


def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

- 新設関数の確定契約は `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]`。新Counterを作り、採用キーと元の回数を残す様式を上の回数選別から写す。新しい条件は `len(word) >= min_length`。
- 引数は正規化済みキー・検証済み1以上という前提。再casefold、NFC、独自例外、閾値補正、入力取得は追加しない。auth/guardは非適用。
- **コピーしない変更:** `filter_min_count` の改名・一般化・条件修正をしない。`count_words` / `top_words` / `total_words` も変更しない。
- 試験の対応先は割当4。長さと回数の下限が違う責務であることを固定する。

### 3. `wordfreq/__main__.py`（controller, file-I/O + transform）

**Imports**（同ファイル:2–9）：

```python
import argparse
import re
import sys

from .aggregator import count_words, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens
```

aggregator importへ新関数を追加する。葉からCLIへ逆依存や、葉同士の依存を増やさない。

**完全名限定の局所拡張点**（同ファイル:19–24）：

```python
class WordfreqParser(argparse.ArgumentParser):
    """Keep existing abbreviations, but require the full new option name."""

    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] != "--min-count"]
```

現候補除外へ新しい `--min-length` の除外だけを追加する。既存 `--min-count` の候補除外は維持する。`allow_abbrev=False` の全体適用や、argv文字列ごとのエラー偽装は禁止。private hookなので構文回帰を割当5で守る。

**登録様式と差異**（同ファイル:30–35）：

```python
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument(
        "--min-count", type=ascii_integer, default=1, metavar="N",
        help="keep words with count >= N (default: 1)",
    )
```

長さは `type=int`, `default=1`, `metavar="N"` のstore引数として独立登録し、用途・1以上の整数・既定1・casefold後Unicode符号位置数をhelpへ記述する。既存ASCII変換器（:12–16）を長さへ流用しない。min-countの変換器・登録そのものは不変。

**Validation / error handling**（同ファイル:52–63）：

```python
def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    if args.min_count < 1:
        parser.error("--min-count must be >= 1")
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

既存下限のコードを変えず、長さの最終値に対する `parser.error("--min-length must be >= 1")` をreadより前へ追加する。型変換は各出現時、下限検査は最後の有効値だけ。helpはargparseの既存経路でfilename・read不要。新しい複合エラー順序を規定しない。認証は追加しない。

**Core pipeline / output**（同ファイル:64–73）：

```python
    counts = count_words(iter_tokens(text))
    total_count = total_words(counts) if args.percent else None
    filtered_counts = filter_min_count(counts, args.min_count)
    pairs = top_words(filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)
```

既存回数選別呼出しはそのままに、その出力とtopの間へ長さ選別を配線する。**full counts→full denominator→回数選別→長さ選別→頻度top→表示sort→既存formatter** を推奨順とする。長さ/回数の順序交換はD-09/D-10を満たす場合だけ許容されるが、既存配線の最小差分にはこの順が適する。

### 4. `tests/test_aggregator.py`（test, transform）

**Imports**（同ファイル:2–7）：

```python
from collections import Counter
import importlib
import importlib.util
import unittest
from collections.abc import Callable
from typing import cast
```

**独立contract / 非破壊確認**（同ファイル:12–22）：

```python
        aggregator = importlib.import_module("wordfreq.aggregator")
        function = getattr(aggregator, "filter_min_count", None)
        self.assertTrue(callable(function), "filter_min_count must provide nonmutating selection")
        function = cast(Callable[[Counter[str], int], Counter[str]], function)
        counts = Counter({"apple": 3, "banana": 2, "cherry": 1})
        original = counts.copy()
        result = function(counts, 2)
        self.assertIsInstance(result, Counter)
        self.assertIsNot(result, counts)
        self.assertEqual(result, Counter({"apple": 3, "banana": 2}))
        self.assertEqual(counts, original)
```

- 同様の長さ専用contractを追加し、既存回数試験の意味・期待値は変えない。subTestの反復様式は:24–39を利用できる。
- 長さのN未満・N一致・N超過、空Counter、既定相当1、全除外、新Counter、元回数・int型・元入力の保持を観測する。巨大回数を含めても回数で選別しない。
- 正規化済み `ss` と `s` の長さ、`é` と `e` の別キーを確認する。実テキスト `ß s SS` / `é e\u0301` の字句抽出とcasefold経由はCLI E2Eで補う。unit入力へ再正規化を要求しない。
- エラー試験で直接関数への未検証下限の新保証を足さない。auth・file-I/O・例外wrapperは非適用。

### 5. `tests/test_cli.py`（test, file-I/O + request-response）

**Imports / 実subprocess**（同ファイル:2–10にstdlib、:25に `import pytest`。core抜粋:30–34）：

```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

**出力の固定oracle**（同ファイル:717–722）：

```python
    path = tmp_path / "input.txt"
    path.write_text(content, encoding="utf-8")
    expected = ("".join(f"{count}\t{word}\n" for word, count in rows) if output_format == "text"
                else json.dumps([dict(word=word, count=count) for word, count in rows], ensure_ascii=True) + "\n")
    result = run_cli(path, "--min-count", minimum, "--format", output_format, *options)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

長さ用データとflagへ置き換えた別ケースを追加する。製品関数で期待値を再計算しない。既存casefold/Unicode/top/空の表は:703–726、省略/明示1の比較は:729–748、sort/percent直積と固定rowsは:428–448,535–561が同じ役割を持つ。

**入力取得前検出**（同ファイル:865–881）：

```python
    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
    if code == 0:
        assert result.stdout and result.stderr == ""
        assert result.stdout == run_cli("--help").stdout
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

長さ用にもsubprocessと直接mainの両面でstreams/終了/read未呼出しを検証する。既存 `assert_min_count_no_read` 自体の一般化・改名は不要。長さ専用helperまたは同等の直接テストでよい。

**pipelineのidentity追跡**（同ファイル:782–795）：

```python
        def select(counts, minimum):
            calls.append("filter")
            self.assertIs(counts, values["counts"])
            self.assertEqual(minimum, 2)
            values["filtered"] = filter_min_count(counts, minimum)
            return values["filtered"]

        def top(counts, limit):
            calls.append("top")
            self.assertEqual(calls, ["count", "filter", "top"])
            self.assertIs(counts, values["filtered"])
            self.assertEqual(counts, Counter({"apple": 3, "banana": 2}))
            self.assertEqual(limit, 1)
            return top_words(counts, limit)
```

- :775の元関数保存、:801–804の `patch.object(cli, ..., side_effect=...)`、:808–809のfull counts/別identity保持を踏襲する。
- 現 `top` が回数フィルタのCounterを直接受けるという仮定は、長さフィルタが既定1でも新Counterを返すと成立しない。既存試験を両選別のidentity追跡へ適応し、順序・各入力/出力・元counts非破壊を弱めず確認する。min-count製品コード変更ではない。
- percent有効時は全件総数が**両選別の前のcounts**から算出されることも追跡する。出力oracleは:751–755の全件分母様式を長さ併用へ拡張する。sortはtop結果だけを並べ替える。

**help guard**（同ファイル:823–829）：

```python
        with patch.object(FileSource, "read_text", side_effect=AssertionError("input must not be read")) as read, \
             redirect_stdout(stdout), redirect_stderr(stderr), self.assertRaises(SystemExit) as exited:
            main(["--help"])
        self.assertEqual(exited.exception.code, 0)
        read.assert_not_called()
        self.assertEqual((stdout.getvalue(), stderr.getvalue()), (result.stdout, ""))
        help_text = " ".join(result.stdout.split())
```

長さhelpの各意味を空白正規化後に確認する。usage、`--min-length N`、1以上の整数、既定1、casefold後のUnicode符号位置数を必要要素とする。既存help確認を削除しない。

**長さ用の新規テスト割当（既存テストの存在とは区別）**

| 検証対象 | 借りる既存箇所 | 長さ用の必須差異 |
|---|---|---|
| 正常・Unicode・top・空 | :703–726,490–513,516–532 | 境界一致、`ß s SS`、NFCなし、短い高頻度語をtop前に除外、同頻度Unicode順、既定top10 |
| 既定互換・併用 | :729–762,535–561 | 省略/明示1、text/JSON、percent有無、sort省略/count/word、min-count併用。全件分母・両選別前の総数 |
| 整数・重複 | :838–858,884–905 | 長さは全角２・単一引数 `' 2'`・+2・0_2を受理。0→3成功、3→0失敗、abc→3/途中欠落は救済なし。abc/2.5/2e0/0x2拒否 |
| 完全名・既存構文 | :891–893,933–942 | --min/--min-c/--min-lと等号省略をunknownで拒否。完全名・等号完全名は受理。--t/--f/--so/--percと`--`位置引数を維持 |
| 失敗・取得前検出 | :861–905,918–930 | 0/-1・非整数・欠落は終了2/readなし。有効長さ＋不存在/不正UTF-8は既存診断・stdout空・終了1 |
| help・pipeline | :765–835 | filenameなしhelpとreadなし、全counts→両選別→top→sort、非破壊とidentityを追跡 |

既存min-countのASCII文法拒否（:885–887,945–965）、下限・重複・unknown診断・他オプション省略はそのまま回帰対象として残す。古いdeltaの一意省略成功/曖昧診断を新しい期待値へ持ち込まない。

## Shared Patterns

### 検証責務と失敗分離

**Source:** `wordfreq/__main__.py:52–63`（割当3に実コード引用）。**Apply to:** CLI配線、CLI試験、delta契約。

型変換/最終下限は入力取得より前。引数不正はargparseのstderr/終了2、入力失敗はInputErrorのstderr/終了1。正常出力は成功経路のみ。汎用catch、ログ、独自エラーschemaは追加しない。認証・DB・通信は非適用。

### 純粋変換と全件分母の保存

**Source:** `wordfreq/aggregator.py:11–23`、`wordfreq/__main__.py:64–71`。**Apply to:** 長さ選別、CLI、unit/pipeline試験。

既存分母計算の引用（aggregator:11–13）：

```python
def total_words(counts: Counter[str]) -> int:
    """Return the full count sum without modifying counts."""
    return sum(counts.values())
```

full countsは残し、別Counterを順に渡す。分母を選別結果・top結果から再計算しない。選択は頻度top、表示sortは後。formatterには従来のpairsと既存のtotal_countを渡すだけとする。

### 試験基盤・副作用の隔離

**Source:** `tests/test_cli.py:15–23,30–34,797–805`、`tests/test_aggregator.py:10–39`。**Apply to:** 長さの全試験。

既存pytest/unittestを使い、依存・設定・fixtureファイルの新設は不要。`tmp_path` または `TemporaryDirectory(dir=os.environ.get("TMPDIR"))` を使う。scratchはTMPDIRまたは `.planning/tmp` のみ。実subprocessの結果と直接mainのreadガードを併用する。

後続の実行コマンド例（本工程では実行しない。研究の過去成功数を今回の実行結果とは呼ばない）：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-pattern-unit" -q tests/test_aggregator.py
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-pattern-cli" -q tests/test_cli.py
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-pattern-full" -q .
```

## No Analog Found

該当なし。分類表の5変更対象すべてに同一責務・同一データフローの追跡済みanalogがある。ただし新しい `filter_by_length` 自体は未実装である。省略形の旧仕様は正しい動作analogとして扱わず、文書構造のみ利用する。

## Metadata

- **Analog search scope:** `wordfreq/`、`tests/` の関数・parser・no-read・pipeline検索、および明示された対象delta。
- **Files scanned:** analog本文5ファイル（77/23/965/99/152行、各2000行以下を1回ずつ全読）。別途入力CONTEXT/RESEARCH・正規role・G2回答を全読。
- **Tracked gate:** 分類表の5パスすべて `git ls-files --` の正確なパス出力を確認。mirrorなし。
- **Project context:** workspaceへcd後に確認。`HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` は存在しなかった。関連する `gsd-plan-phase` skillを読んだが、本担当はmapperのみでplannerの生成・実行はしない。
- **Scope accounting:** 後続変更対象5、exact 5、role-match 0、no-analog 0。本工程の成果物は本書1件だけ。
- **Issue:** 最初の複合read-onlyコマンドは `python3 -c` を含むため承認ゲートに拒否された。Python実行を使わないshellの存在検査へ切り替え、pwd/status/追跡/存在/dateの確認に成功。承認設定の変更なし。
- **Verification boundary:** 新機能実装・試験追加・pytest実行・受入・commit・board操作なし。既存の作業ツリー差分は手を付けない。後続plannerは先頭に許可済みdeltaの狭い訂正を置き、以降の実装と検証へ本書の具体箇所を割り当てられる。
