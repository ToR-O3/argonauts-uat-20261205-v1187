# Phase 04 - Pattern Map

**Phase:** 最小出現回数（REQ-10 / REQ-11）
**Mapped:** 2026-12-06（`date -I` 実測）
**Files analyzed:** 4（将来の変更対象。新規製品・試験ファイルなし）
**Analogs found:** 4 / 4（exact: 4、role-match: 0、no-analog: 0）

本書は計画用の対応付けのみ。製品・試験コードは変更していない。既存ファイル内の同じ責務・データフローを直接の手本とする。抜粋は現行ソースの原文であり、新機能の実装例とは区別する。

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `wordfreq/__main__.py`（変更） | controller | file-I/O | 同ファイルの `build_parser` / `main`、11–50行 | exact（同責務・同フロー） |
| `wordfreq/aggregator.py`（変更） | utility | transform | 同ファイルの `count_words` / `total_words` / `top_words`、6–18行 | exact（同責務・同フロー） |
| `tests/test_cli.py`（変更） | test | file-I/O | 同ファイルの subprocess・引数検査・help 試験、15–19、339–344、567–589、628–678行 | exact（同責務・同フロー） |
| `tests/test_aggregator.py`（変更） | test | transform | 同ファイルの非破壊性・Counter 型・順位試験、7–64行 | exact（同責務・同フロー） |

`file-I/O` は CLI の同期ローカル入力→変換→出力を示す。HTTP request-response、認証 controller、DB model ではない。`tokenizer`、`sources`、`formatters`、依存・設定は変更対象に含めない。ヘルプは CLI parser 内で完結させ、README や新しい設定ファイルの追加を推論しない。

## Pattern Assignments

### `wordfreq/__main__.py` — controller / file-I/O

**Analog:** `wordfreq/__main__.py`。同じ既存 CLI を拡張するのが最も近い。

**Imports — 2–8行:** 標準ライブラリ、空行、パッケージ相対 import。配線を CLI だけに集める。

```python
import argparse
import sys

from .aggregator import count_words, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens
```

新しい純粋選別関数を aggregator から import する。厳密字面検査に `re` を使うなら標準ライブラリ側に置く。葉から CLI への逆 import や葉同士の import を増やさない。

**Parser 登録 — 11–15行:**

```python
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordfreq")
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
```

追加予定の `--min-count` も `build_parser` で登録し、既定1・`metavar="N"`・意味と既定値を示す help を持たせる。ただし既存 `--top` の `type=int` をそのまま流用すると ASCII 字面契約を満たせない。

**Validation / Guard / Error — 32–41行:**

```python
def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

既存の副作用前ガードを使い、全引数解析→top 下限→採用 min-count 下限→入力読取の順にする。新 `type` は各出現の ASCII `[0-9]+|-[0-9]+` 全体一致と整数化だけを担当し、下限検査はしない。全解析成功後の最後の値だけを下限検査する。表記不正は argparse の解析エラー、下限不正は `parser.error`、入力失敗は既存 `InputError` 経路に分離する。認証・権限 guard は非適用。

**Core / 出口 — 42–50行:**

```python
    counts = count_words(iter_tokens(text))
    total_count = total_words(counts) if args.percent else None
    pairs = top_words(counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)
```

全件 `counts` を残し、新しい選別結果を別変数で受けて `top_words` に渡す。選別は正規化・合算後かつ上位選択前。既存 `total_words(counts)` は全件を参照したままにする。上位選択後の既存表示順・formatter 分岐・終了処理を保持する。

**ローカル類例のない詳細:** 厳密 ASCII `type` と新オプションだけ exact-only にする仕組みは、この類例には存在しない。`04-RESEARCH.md:100–112,152–186` の推薦を補助にする。parser 全体の `allow_abbrev=False` や独自 argv lexer は使わない。研究の `_get_option_tuples` hook 案は private API 依存の提案であり、現行コードのパターンでも版横断の保証でもない。実装時に完全形・`=`・prefix 拒否・既存短縮・`--` 後 filename・help 順を専用試験する。

**Testing:** 下記 `tests/test_cli.py` の subprocess と `main(argv)` の両面試験を適用する。

### `wordfreq/aggregator.py` — utility / transform

**Analog:** `wordfreq/aggregator.py`。

**Imports / 純粋な生成 — 2–8行:**

```python
from collections import Counter
from collections.abc import Iterable


def count_words(tokens: Iterable[str]) -> Counter[str]:
    """Count a token iterable without acquiring text."""
    return Counter(tokens)
```

**Core / 非破壊参照 / 順位 — 11–18行:**

```python
def total_words(counts: Counter[str]) -> int:
    """Return the full count sum without modifying counts."""
    return sum(counts.values())


def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

新しい選別関数も型付きの小さい純粋関数にする。CLI 検証済み N と `Counter[str]` を受け、条件 `count >= N` を満たす mapping から別の `Counter[str]` を作る。名前 `filter_min_count` は研究の提案で未実装。既存に条件選別そのものの類例はないため、`04-RESEARCH.md:188–198` を補助にする。ペア iterable を Counter に直接渡して tuple を数えない。元 Counter の削除・書換えや `most_common` への順位置換は禁止。

**Guard / Validation / Error:** この層に argparse、ファイル読取、stderr、`sys.exit`、auth を持ち込まない。下限は CLI 所有であり、別の下限規則や新しい例外体系を作らない。

**Testing:** `tests/test_aggregator.py:7–16,29–36,39–64` の Counter・非破壊・境界試験を拡張し、結果が別インスタンスであることも追加確認する。

### `tests/test_cli.py` — test / file-I/O

**Analog:** `tests/test_cli.py`。

**Imports / 共有 helper — 2–19行:** 既存 import には `json`、`Path`、`subprocess`、`sys`、`pytest` があり、`ROOT = Path(__file__).resolve().parents[1]` を使用する。新しい framework・conftest は不要。

```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

**Core / 空結果の両形式試験 — 339–344行:**

```python
@pytest.mark.parametrize("output_format,expected", [("text", ""), ("json", "[]\n")])
def test_empty_file_is_success(tmp_path, output_format, expected):
    path = tmp_path / "empty.txt"
    path.write_bytes(b"")
    result = run_cli(path, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

これを空入力・全除外に適用する。正常系は同ファイル224–239行の固定 stdout、250–262行の JSON 配列・改行確認を手本とし、下限境界・casefold 後判定・top 併用・同数語順・候補不足を覆う。JSON の ASCII 出力・count 型・キー順は既存169–174行も参照できる。省略と明示1の比較だけでなく、追加前の固定期待値との一致を確認する。

**Validation / 読取前ガード / Error — 628–643行:**

```python
def test_sort_argument_errors_before_read(monkeypatch, capsys, options, diagnostic):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert (result.returncode, result.stdout) == (2, "")
    assert diagnostic in result.stderr.splitlines()[-1]
    assert "Traceback" not in result.stderr
    with pytest.raises(SystemExit) as exit_info:
        main(list(options))
    assert exit_info.value.code == 2
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == ("", result.stderr)
```

これは既存 sort 試験の**構造**の手本であり、sort の新規試験を追加する指示ではない。新 min-count 試験で値と診断を置き換える。subprocess のストリーム・終了値と、同一プロセスの read 未呼出しを別々に検証する。表記不正、値欠落、prefix、重複各値、採用値の下限、top との優先順、missing file との優先順を表にして parametrization する。両 argv 順序での型エラー優先は646–678行の形式を使える。

**Help — 567–581行:**

```python
def test_sort_help_contract(monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    with pytest.raises(SystemExit) as exit_info:
        main(["--help"])
    assert exit_info.value.code == 0
    read.assert_not_called()
    captured = capsys.readouterr()
    assert (captured.out, captured.err) == (result.stdout, "")
    help_text = " ".join(result.stdout.split())
```

help 折返しを空白正規化してから `--min-count N`、N以上を残す意味、既定1を検査する。filename は渡さない。既存 help 順序試験を壊さない。

**入力失敗:** 265–271行（missing）と321–328行（invalid UTF-8）の終了1・stdout空・単行診断・Tracebackなしの構造を、有効 min-count 付きで使う。

**局所的な新規検証:** 選別→top の composition spy はこのファイルに直接の類例がない。既存 `monkeypatch` の方式を利用し、CLI が参照する選別関数と `top_words` を包み、呼出し順と top に渡る Counter を記録する（研究138行の推薦）。通常の頻度順では出力だけで順序違反を検出できないため、単なる E2E 期待値で代替しない。auth/web 試験は非適用。

### `tests/test_aggregator.py` — test / transform

**Analog:** `tests/test_aggregator.py`。

**Imports — 2–4行:**

```python
from collections import Counter
import importlib
import importlib.util
```

**非破壊性 — 7–16行:**

```python
def test_total_words_nonmutating_full_count():
    from wordfreq.aggregator import top_words, total_words

    counts = Counter({"apple": 2, "banana": 1, "cherry": 1})
    original = counts.copy()
    assert total_words(counts) == 4
    for n, expected in [(1, [("apple", 2)]), (3, [("apple", 2), ("banana", 1), ("cherry", 1)])]:
        assert top_words(counts, n) == expected
        assert total_words(counts) == 4
        assert counts == original
```

**Counter 型・内容・空 — 29–36行:**

```python
def test_count_words_counts_an_iterator():
    assert importlib.util.find_spec("wordfreq.aggregator") is not None, "aggregation module is required"
    from wordfreq.aggregator import count_words

    result = count_words(iter(["hello", "world", "hello"]))
    assert isinstance(result, Counter)
    assert result == Counter({"hello": 2, "world": 1})
    assert count_words(iter([])) == Counter()
```

選別試験ではこの構造を踏襲し、N未満を除く・N一致を残す・N超を実回数のまま残す・全除外・空を確認する。`original = counts.copy()` と等価性確認に加え、`result is not counts` を確認する。非破壊だけでは同じ Counter の返却を排除できない。

大きい正の回数を保持する確認は58–64行の `huge = 10**100` と固定ペア期待値が手本。入力は整数 Counter であり、argv 字面やエラー終了の試験をこの純粋層に置かない。Guard / Error は非適用、検証済み N を前提とする。

## Shared Patterns

### 配線と純粋処理の境界

`wordfreq/__main__.py:5–8,32–50` が解析・読取・各部品呼出し・終了を所有し、`wordfreq/aggregator.py:6–18` が純粋変換を所有する。選別は aggregator に一度だけ置き、CLI が全件 Counter と選別後 Counter を分けて渡す。formatter で再選別・再ソートしない。設計根拠は feature architecture 25–46、50–68行。

### 例外と検証順

CLI 32–41行の既存パターンを保つ。解析失敗→終了2、解析後 top→min-count 下限失敗→終了2、有効値での InputError→終了1、正常・空→終了0。stdout と stderr は混ぜない。`tests/test_cli.py:628–643` の read Mock で副作用境界まで確かめる。認証・session・web middleware は存在を仮定せず、追加しない。

### 既存 sort / percent を保持

文書の「未実装」と異なり、実コードには CLI 16–28行のオプション登録と42–48行の配線が既にある。これらを削除・再実装せず、全件 `counts` を参照する総数計算も保持する。既存試験は回帰に含めるが、今回 sort / percent の新機能・新組合せ試験を追加しない。

### 既存基盤で検証する

pytest の関数試験、`tmp_path`、`monkeypatch`、`capsys`、`unittest.mock.Mock`、既存 subprocess helper を再利用する。新依存・fixture 基盤・設定ファイルは不要。差分仕様の全シナリオは `04-RESEARCH.md:251–283` の対応表と照合して planner が受入試験へ割り当てる。既存成功は min-count の確認済みを意味しない。本マッピングでは試験実行・製品実装をしていない。

### 手本で覆えない細部

ファイル単位の no-analog はなし。ただし厳密 ASCII type、exact-only hook、選別そのもの、composition spy は新規の局所ロジックであり、研究の推薦と専用 RED/GREEN 検証で補う。研究の極端な桁数受理（A1）は未解決の受入意図である。独自上限、無制限受理保証、グローバル int ガード解除をこのマップから決定しない。

## No Analog Found

該当ファイルなし（0）。上記の局所不足を「既存に実装済み」と解釈しない。

## Metadata

- **Analog search scope:** リポジトリ追跡一覧から `wordfreq/` と `tests/` の対象責務を特定し、変更対象自身の現行実装を優先。強い類例4ファイルで探索停止。
- **Files scanned:** ソース・試験4ファイルを全文読取（54 / 18 / 685 / 64行）。CONTEXT、RESEARCH、差分仕様、feature architecture は契約資料でありこの件数に含めない。
- **Tracked-source gate:** `git ls-files -- wordfreq/__main__.py wordfreq/aggregator.py tests/test_cli.py tests/test_aggregator.py` で全4パスを確認。ignored runtime mirror を類例に使用していない。
- **Recency:** 対象4パスに対する `git log -1` は `b501d6d 2026-12-05 feat(02-01): explain sort selection defaults and Unicode display order`。役割・フロー一致を優先し、最新の作業ツリーを抜粋した。
- **Project context discovery:** `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` はすべて存在せず。
- **Pattern extraction date:** 2026-12-06。
- **Write scope:** この `04-PATTERNS.md` のみ。既存 dirty files は保持。製品・試験編集、コミット・push、ブランチ切替、Kanban 遷移なし。
