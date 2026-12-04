# Phase 02: wordfreq --sort — Pattern Map

**Mapped:** 2026-12-05
**Files analyzed:** 変更候補2ファイル（新規製品モジュールなし）
**Analogs found:** 2 / 2（同一ファイル内の既存機能が最適analog）

本書はpattern mappingのみ。計画・実装・試験追加・受入判定を行わない。CONTEXTとRESEARCHを起点にcanonical refsを実読し、割合表示を含む現行コードを基準とした。以下のコードブロックはすべて既存コードの抜粋であり、sort実装済みを意味しない。

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `wordfreq/__main__.py`（変更候補） | controller / composition root | file-I/O → batch → transform → stdout/stderr | 同ファイルの`build_parser`と`main`（11–41行） | exact：同じCLI引数・配線・終了責務 |
| `tests/test_cli.py`（変更候補） | test | subprocess request-response + file-I/O、直接呼出しでread境界検証 | 同ファイルのpercent試験群（22–221行）、既定CLI試験（224–262行） | exact：同じCLI契約・両形式・割合・引数優先順 |

変更候補の根拠は`02-CONTEXT.md:17–31`、`02-RESEARCH.md:39–41,208–212,256–258`、feature architectureの27–29,48–64,96行。helpはCLI内の責務であり別文書は追加しない。試験の局所配置には裁量があるが、現時点では既存`tests/test_cli.py`が最も近く、新規試験ファイルを必須とはしない。

### Referenced but unchanged（言及ファイルの分類と変更除外）

| File | Role | Data Flow | 今回の扱い |
|---|---|---|---|
| `wordfreq/aggregator.py` | service / pure utility | batch transform：tokens → counts → total / top pairs | 選択API・全件分母・順位キーを維持。変更候補ではない |
| `wordfreq/formatters.py` | utility / serializer | transform：ordered pairs + optional total → str | 入力順保存・割合丸め・既存引数を維持。変更候補ではない |
| `wordfreq/sources.py` | provider | file-I/O：UTF-8 file → text / InputError | 入力方式と例外変換を維持 |
| `wordfreq/tokenizer.py` | utility | transform：text → casefold token iterable | 正規化を単独所有。変更しない |
| `tests/test_aggregator.py` | test | pure batch transform assertions | 総数・選択不変の既存回帰oracle（7–16,39–55行） |
| `tests/test_formatters.py` | test | pure serialization assertions | 非ソート・非破壊・空・割合の既存回帰oracle（48–90行） |
| `pyproject.toml` | config | packaging / dependency declaration（実行データ経路なし） | `dependencies = []`、既存pytest宣言を維持。install・lock生成・宣言変更なし |
| canonical PRD/spec/architecture、`.planning/ROADMAP.md`、`.planning/REQUIREMENTS.md`、CONTEXT/RESEARCH | specification / metadata | 文書参照（実行データ経路なし） | 制約入力。変更候補ではない |

## Pattern Assignments

### `wordfreq/__main__.py`（controller, file-I/O / batch / transform）

**Primary analog:** `wordfreq/__main__.py:2–41`。別controllerより同一の現行CLIが最適。補助analogは`wordfreq/aggregator.py:16–18`（ペア語キー）と`wordfreq/formatters.py:13–29`（順序保存）。

**Imports / dependency direction — `wordfreq/__main__.py:2–8`:**

```python
import argparse
import sys

from .aggregator import count_words, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens
```

CLIから葉への相対importのみ。表示順のための新モジュール・葉間依存・外部packageは不要。

**Validation / standard store — `wordfreq/__main__.py:11–15`:**

```python
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordfreq")
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
```

`--format`がchoices/default/単一値storeの最も近い実例。sortの固定契約は`choices=["count", "word"]`、`default="count"`（feature architecture:64）。独自Action、argv先読み、複数値保持、エラー集約へ置換しない。既存parserの省略形許可を変えない。

**Helpの配置とliteral `%` — `wordfreq/__main__.py:16–21`:**

```python
    parser.add_argument(
        "--percent", action="store_true", default=False,
        help=("no value; disabled by default; percentage of all counted words before top, "
              "rounded half up to 2 decimal places; extra text column with %%; "
              "JSON percent string without %%"),
    )
```

説明は`add_argument`のhelp内。percent説明は保持する。sort説明の拘束はcanonical spec:83–89にある許容値・意味・既定count・既定10件・選択後・正規化語のUnicode符号位置順・非ロケール照合。

**Core / failure / output — `wordfreq/__main__.py:25–41`:**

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
    counts = count_words(iter_tokens(text))
    total_count = total_words(counts) if args.percent else None
    pairs = top_words(counts, args.top)
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
    sys.exit(0)
```

**表示順の責務位置:** 現行37行の上位選択後、38行の形式分岐前の一か所（承認済みAD-101）。同一counts・全件total_count・percent時だけkeywordを渡す配線を維持する。CONTEXT中の合成式へ巻き戻すと割合機能を落とすため、実コードのこの形を基準にする。

**Closest sorting idiom — `wordfreq/aggregator.py:16–18`:**

```python
def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

語はペア先頭`wc[0]`、既存idiomは`sorted(..., key=...)`。これは上位選択の実装であり変更しない。表示順への再利用は語キーの形だけで、全countsのソート・追加slice・再計数を流用しない。選択済み列だけを対象とする。

### `tests/test_cli.py`（test, subprocess / file-I/O / request-response）

**Primary analog:** 現行percent機能のCLI契約試験。外部CLI試験と`main`直接呼出し試験を併用する既存構成を再利用できる。

**Imports / helper — `tests/test_cli.py:10–19`:**

```python
import pytest

ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

同ファイル2–8行で`json`、`Path`、`subprocess`、`sys`等をimport済み。console scriptやinstallを前提にしない。

**両形式・厳密な出力oracle — `tests/test_cli.py:22–35`:**

```python
@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\ta\t66.67%\n1\tb\t33.33%\n"),
    ("json", '[{"word": "a", "count": 2, "percent": "66.67"}, {"word": "b", "count": 1, "percent": "33.33"}]\n'),
], ids=["text", "json"])
def test_percent_two_thirds_e2e(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a b", encoding="utf-8")
    result = run_cli(path, "--percent", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
    if output_format == "json":
        items = json.loads(result.stdout)
        assert [(item["word"], item["count"]) for item in items] == [("a", 2), ("b", 1)]
        assert all(type(item["count"]) is int for item in items)
        assert all(type(item["percent"]) is str and "%" not in item["percent"] for item in items)
```

完全文字列比較でtab・改行・JSON構造を保持し、JSONのペア列比較で順序と回数を検査する。format×percentの直積と空・Unicodeの既存analogは140–176行、上位選択後も全件分母を使うanalogは38–51行。新sortの期待値を製品のsort処理自身で生成しない。

**Helpの折返し非依存assert — `tests/test_cli.py:81–84`:**

```python
def test_percent_help_contract():
    result = run_cli("--help")
    assert (result.returncode, result.stderr) == (0, "")
    help_text = " ".join(result.stdout.split())
```

同試験85–95行のpercent説明要素・`%`個数・値なし構文検査は既存契約。sort説明を追加してもこれを弱めない。helpと不正値の到達順をparametrizeするanalogは98–111行。

**Read未呼出しの直接検証 — `tests/test_cli.py:120–137`:**

```python
def test_percent_invalid_before_read(monkeypatch, capsys, options, code):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    with pytest.raises(SystemExit) as exit_info:
        main(list(options))
    assert exit_info.value.code == code
    read.assert_not_called()
    captured = capsys.readouterr()
    if code == 0:
        assert captured.out.startswith("usage:")
        assert captured.err == ""
    else:
        assert captured.out == ""
        assert "argument --percent: ignored explicit argument 'true'" in captured.err
        assert "Traceback" not in captured.err
```

sortの無効値・help・引数優先順にも同じ境界検証を利用できる。診断の対象オプションを区別する必要があり、終了2だけでは優先順のoracleにならない。既存196–221行はsubprocessと直接呼出し両方で診断・未readを確認するanalog。

**入力失敗の互換性 — `tests/test_cli.py:179–193`:**

```python
@pytest.mark.parametrize("output_format", ["text", "json"])
@pytest.mark.parametrize("invalid_utf8", [False, True], ids=["missing", "invalid-utf8"])
def test_percent_input_errors(tmp_path, output_format, invalid_utf8):
    path = tmp_path / "input.txt"
    if invalid_utf8:
        path.write_bytes(b"hello\xff")
    diagnostics = []
    for options in ((), ("--percent",)):
        result = run_cli(path, "--format", output_format, *options)
        assert (result.returncode, result.stdout) == (1, "")
        assert len(result.stderr.splitlines()) == 1
        assert str(path) in result.stderr
        assert "Traceback" not in result.stderr
        diagnostics.append(result.stderr)
    assert diagnostics[0] == diagnostics[1]
```

存在しない入力と不正UTF-8は入力失敗（終了1）、不正sortは入力前の引数失敗（終了2）。両者を混ぜない。

## Shared Patterns

### 一度だけ計数・全件分母・順序保存

適用先はCLI変更候補とCLI試験。データフローは次の責務境界を持つ。

```text
argv → argparse → top範囲検査 → FileSource → tokenizer/casefold → 同一counts
                                  │                          ├→ total_count（percent時）─┐
                                  └ InputError → stderr/1    └→ top pairs              │
                                                                → CLI表示順 → formatter → stdout/0
help/引数エラー → 入力なしでstdout/0 またはstderr/2
```

`wordfreq/aggregator.py:11–13`の全件総数：

```python
def total_words(counts: Counter[str]) -> int:
    """Return the full count sum without modifying counts."""
    return sum(counts.values())
```

`wordfreq/formatters.py:13–20`の入力順で文字列化する契約：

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

`wordfreq/formatters.py:23–29`のJSONも同じ列を保存する契約：

```python
def format_json(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format ordered word/count objects as one ASCII-safe JSON line."""
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
```

`tests/test_formatters.py:51–60`は非頻度順の入力を意図的に使う最も近い非ソートoracle：

```python
    word = '日本語"\\\n'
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

空pairsとtotal_count=0で割合helperを呼ばない既存検証は同ファイル74–90行。上位選択でcounts/総数を変えない検証は`tests/test_aggregator.py:7–16`。どちらも今回変更する理由はない。

### Validation / auth / stateの境界

- 値のallow-listとhelp/型エラーの到達順は既存argparseが所有。範囲検査は解析成功後（CLI:27–29）。
- 入力失敗の通知と終了はCLI:30–34が所有。sources:17–22はUTF-8読取りと`InputError`への変換のみ。
- 正規化はtokenizer:14–18のみ。表示順でcasefold/NFC/localeを重ねない。
- Auth/Guardは追加しない。ローカル実行のOS権限を維持する（親architecture:59–63）。DB・network・永続状態・logging基盤のanalogは非適用。

### Coverage lookup（試験計画ではなく、仕様から既存analogへの索引）

canonical specは`openspec/changes/r-eb5d076e/specs/result-ordering/spec.md`。全Scenarioの期待値と同一Scenario内の両方向は同文書を正とする。

| 契約群 / spec行 | 要求 | 既存analog |
|---|---|---|
| 既定/count一致、単語順、非ASCII（9–30） | REQ-05/06 | CLI:140–176,224–262の厳密出力・正規化・JSON順序 |
| 低頻度除外、同頻度境界、既定10件、top過大（32–54） | REQ-06/07 | CLI:38–51,224–239,274–285、aggregator試験:39–55 |
| 両形式・空・入力失敗（56–81） | REQ-05/06/07 | CLI:140–193,339–344 |
| help（83–89） | REQ-08 | CLI:81–95,114–137 |
| 不正値/name/COUNT、欠落、ファイル名消費、必須filename欠落、重複（91–120） | REQ-09（正常重複は05/06も） | CLI:114–137,196–221,305–310；storeの直接analogはCLI製品:15 |
| 等号count/word、空値、一意な--so（122–138） | REQ-05/06/09 | CLI:69–78の引数variant構成；percent自体はstore_trueであり採用値規則は転用しない |
| help先/後、top範囲とsort、整数変換とsortの両順（140–158） | REQ-08/09 | CLI:98–137,196–221,288–294 |

既存percent×format・全件分母oracleは維持対象。RESEARCH記載の過去baselineを今回実行した結果とは扱わない。本mappingでは試験を実行しておらず、新sortの受入済み・RED/GREENを主張しない。CONTEXT D-10の試験先行制約と、人による英語help明瞭性確認の未受入境界を変更しない。

## No Analog Found

変更候補ファイルにanalog欠落なし。ただし**選択後の表示順分岐そのものの既存実装はない**。CLIの選択→形式分岐のseamとaggregatorの語キーidiomが部分analogであり、sort専用の完成済み機能・試験が存在するとはしない。挿入位置・意味は承認済みAD-101/102とcanonical specによる。

## Metadata

- **Analog search scope:** git trackedの`wordfreq/`と`tests/`。強いanalogは`wordfreq/__main__.py`、`tests/test_cli.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`tests/test_formatters.py`。境界確認としてsources/tokenizer、aggregator試験、pyprojectも実読。
- **Tracked-source gate:** workspaceで`git ls-files`を実行し、上記すべての製品・試験・設定source pathの出力を確認。install/runtime mirrorやprofile配下のagent定義は製品analogにしない。
- **Canonical refs read:** 集約入力`.planning/argonauts/r-eb5d076e-prd.md`、feature PRD、result-ordering spec全文、feature architecture、親PRD/architecture、ROADMAP、REQUIREMENTS、CONTEXT、RESEARCHと指定の現行コード・試験・pyproject。集約入力は未追跡だが仕様入力でありsource analogとして使用していない。
- **Project discovery:** rootに`CLAUDE.md`なし、`.claude/skills`と`.agents/skills`もなし。存在しないローカル指令を補わない。
- **Pattern extraction date:** `date +%F`の実測2026-12-05。
- **Write scope:** 本`02-PATTERNS.md`のみ。既存dirty変更を保持。branch変更・commit・公開・Kanban操作・依存install・lock生成・一時ファイル作成なし。
- **Questions/gates:** canonical feature architecture:100–102は未決なし。既存Q-1を再選択・再承認せず、help明瞭性の人の受入も代行しない。新たな回答必須gateは検出していない。
