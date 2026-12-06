# Phase 01: wordfreq 割合表示 — Pattern Map

**Mapped:** 2026-12-05 JST（実時計確認）
**Files analyzed:** 6（変更6、新規製品・試験ファイル0）
**Analogs found:** 6 / 6（すべて既存対象自身への additive change、role + flow 一致）

## Scope and Decisions

最初に `01-CONTEXT.md` と `01-RESEARCH.md`、続いて active `gsd-pattern-mapper.md` を全文確認した。本書は計画用の参照パターンのみであり、実装ではない。

変更先の根拠は `01-RESEARCH.md:136-147` の6ファイルと `01-CONTEXT.md:16-38` の固定契約。参照として挙がる sources/tokenizer/config 等を変更対象へ拡張しない。AD-1〜AD-4 / AD-101 / AD-102、REQ-01〜04、RULE-101 を維持する。Deferred の機能は割り当てない。ROADMAP の旧「未定」記述より CONTEXT と確定仕様を優先する。

### Project context discovery

- `HERMES.md` のファイル検索は結果なし。ルート `HERMES.md` と `.hermes/HERMES.md` の直接読込みも File not found。
- `.hermes/skills` と `.agents/skills` は File not found。プロジェクト内の追加 skill index/rules は今回の対象パスでは発見されなかった。全量 AGENTS.md は読み込んでいない。
- 類例は `git ls-files -- <paths>` で追跡を確認したローカル製品・試験のみ。runtime/install mirror は使用しない。

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `wordfreq/__main__.py`（変更） | controller（CLI composition） | file-I/O → batch → transform → stdout / exit | 同ファイル:2-32 | exact（同じ role + flow） |
| `wordfreq/aggregator.py`（変更） | service（純粋集計） | iterable → Counter → aggregate / ranked batch | 同ファイル:2-13 | exact（同じ role + flow） |
| `wordfreq/formatters.py`（変更） | utility（純粋文字列化） | ordered pairs → text / JSON transform | 同ファイル:2-13 | exact（同じ role + flow） |
| `tests/test_aggregator.py`（変更） | test（単体） | Counter / iterable → 純粋計算 → 値・不変性 assert | 同ファイル:7-42 | exact（同じ role + flow） |
| `tests/test_formatters.py`（変更） | test（単体） | pairs → serialization → 文字列・型・不変性 assert | 同ファイル:7-46 | exact（同じ role + flow） |
| `tests/test_cli.py`（変更） | test（統合） | tmp file → subprocess → stdout / stderr / returncode | 同ファイル:15-180 | exact（同じ role + flow） |

### Referenced but unchanged

以下も入力に登場するファイルとして役割・flow を区別するが、変更6件の分母には含めない。

| File / group | Role | Data Flow | 扱い |
|---|---|---|---|
| `wordfreq/sources.py` | service（入力境界） | UTF-8 file-I/O → str / InputError | 変更なし。入力失敗境界を維持 |
| `wordfreq/tokenizer.py` | utility | str → extracted / casefold iterable transform | 変更なし。語の意味・正規化を維持 |
| `wordfreq/__init__.py` | config（package marker） | パッケージ初期化、データ処理なし | 変更なし |
| `pyproject.toml` | config | build / dependency 宣言 → tooling | 変更なし。実行時依存追加なし |
| `README.md` | documentation | CLI の入力 fixture / 利用説明 | 変更指示なし。既存 CLI smoke test が入力として参照 |
| `tests/test_sources.py`, `tests/test_sources_boundary.py`, `tests/test_tokenizer.py` | test | file-I/O 境界 / token transform の回帰検証 | 変更指示なし。今回全文抽出した類例ではない |
| `.planning/argonauts/r-bf01ce20-prd.md`, `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md`, `.planning/STATE.md`, `.planning/config.json` | documentation / config | 要求・工程情報 → planning | 読取り参照のみ。工程や設定を変更しない |
| `01-CONTEXT.md`, `01-RESEARCH.md`, `01-VALIDATION.md`（本 phase 配下） | documentation | 固定決定 / 調査 / 検証契約 → planning | 本書の上流・関連成果物。変更しない |
| `_bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md`, `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md` | documentation | feature 要求 / 設計 → planning | 正規参照、変更しない |
| `_bmad-output/product/prd/prd-product.md`, `_bmad-output/product/architecture-product/architecture-product.md` | documentation | 親要求 / 設計 → constraints | 正規参照、変更しない |
| `openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md` | documentation | 外部シナリオ → acceptance | 正規参照、変更しない |

RESEARCH に引用された workspace 外の scratch probe / GSD provider コードは調査の出典であり、製品変更先でも類例でもない。本書ではそのパスを実装参照先に採用しない。

## Pattern Assignments

### `wordfreq/__main__.py`（controller / file-I/O + batch）

**Analog:** 対象自身。追加変更なので同じ CLI shell が最優先。Web controller の類例を探す必要はない。

**Imports — `wordfreq/__main__.py:2-8`:**

```python
import argparse
import sys

from .aggregator import count_words, top_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens
```

標準ライブラリ→空行→相対 import の規約を維持し、総数 API の import は aggregator からだけ追加する。葉同士の import を増やさない。

**Validation — `wordfreq/__main__.py:11-16,20-23`:**

```python
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="wordfreq")
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    return parser
```

```python
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
```

同じ build_parser に `--percent` の `store_true` と説明を足す。既定無効・重複・省略形・等号値拒否・help 左右順は argparse に任せる。help 文字列中の literal `%` は `%%` にする（RESEARCH:160-165）。独自 argv 前処理は作らない。

**Core / errors — `wordfreq/__main__.py:24-32`:**

```python
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    pairs = top_words(count_words(iter_tokens(text)), args.top)
    output = format_json(pairs) if args.format == "json" else format_text(pairs)
    sys.stdout.write(output)
    sys.exit(0)
```

この配線を追加変更する。Counter を一度保持し、割合指定時のみ同じ counts の総数を formatter に渡す。既存 top と形式の検証は read より前、失敗時は計数・整形・stdout に進まない。総数を top 後の pairs から復元しない。正常出力・終了の所有を CLI に残す。対応試験は `tests/test_cli.py:40-45,63-69,95-100,119-142`。

### `wordfreq/aggregator.py`（service / batch aggregate）

**Analog:** 対象自身。`Counter[str]` を受ける既存の純粋関数を踏襲する。

**Imports / core — `wordfreq/aggregator.py:2-13`:**

```python
from collections import Counter
from collections.abc import Iterable


def count_words(tokens: Iterable[str]) -> Counter[str]:
    """Count a token iterable without acquiring text."""
    return Counter(tokens)


def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

同じ型注釈・短い docstring・値を返す形式で `total_words(counts: Counter[str]) -> int` を追加する。総数は全 Counter の回数総和、空は0、入力を変更しない。既存 sort key / slice を触らない。ファイル取得、formatter import、stderr、exit を追加しない。CLI 外の不整合値への新たな防御保証は定義しない。試験パターンは次節。

### `wordfreq/formatters.py`（utility / serialization transform）

**Analog:** 対象自身。順序済み pairs をそのまま文字列へ写す。

**Imports / core — `wordfreq/formatters.py:2-13`:**

```python
import json


def format_text(pairs: list[tuple[str, int]]) -> str:
    """Format count-first tab-separated lines, or nothing for no pairs."""
    return "".join(f"{count}\t{word}\n" for word, count in pairs)


def format_json(pairs: list[tuple[str, int]]) -> str:
    """Format ordered word/count objects as one ASCII-safe JSON line."""
    items = [{"word": word, "count": count} for word, count in pairs]
    return json.dumps(items, ensure_ascii=True) + "\n"
```

入口へ固定の keyword-only `total_count: int | None = None` を追加し、None は引用した旧表現を維持する。JSON は serializer・区切り空白・キー順・ASCII escape・改行を変えず、指定時のみ count 後に文字列 percent を追加する。text は指定時のみ第3列と `%`。空 pairs は計算しない。再取得・再計数・再ソート・sys.exit は禁止。

**新規算術部分の限界:** 現行ソースに整数四捨五入の類例はない。既存の類例と偽らず、固定設計 `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:54-60` を適用する。単一の内部純粋 helper で `divmod(c * 10000, t)`、`2*r >= t` の場合に1加算、整数部と余りの2桁固定表示を行う。float / round / Decimal / 合計補正を新たに選定しない。実装コードの生成は本書の対象外。

### `tests/test_aggregator.py`（test / pure aggregate）

**Analog:** 対象自身。モジュール先頭の `Counter` / `importlib` import（2-4行）と関数内 import（9,27行）が現行規約。

**Core / immutability — `tests/test_aggregator.py:20-23`:**

```python
    counts = Counter({"zoo": 5, "rare": 1, "middle": 3, "apple": 5})
    original = counts.copy()
    assert aggregator.top_words(counts, 3) == [("apple", 5), ("zoo", 5), ("middle", 3)]
    assert counts == original
```

**Empty / integer — `tests/test_aggregator.py:29-33,39-42`:**

```python
    counts = Counter({"zoo": 5, "apple": 5})
    assert top_words(counts, 10) == [("apple", 5), ("zoo", 5)]
    assert top_words(counts, 2) == [("apple", 5), ("zoo", 5)]
    assert top_words(counts, 1) == [("apple", 5)]
    assert top_words(Counter(), 10) == []
```

```python
    huge = 10**100
    assert top_words(Counter({"zoo": huge, "apple": huge + 1}), 2) == [
        ("apple", huge + 1), ("zoo", huge)
    ]
```

同じ固定期待値と copy 比較で総数の空・全件和・top 非依存・Counter 不変を追加する。入力 fixture や subprocess はこの純粋単体層に持ち込まない。既存順位・巨大整数試験を残す。

### `tests/test_formatters.py`（test / serialization transform）

**Analog:** 対象自身。`importlib` / `json` の標準 import（2-4行）、関数内公開関数 import（9,32,39行）を維持する。

**Exact output / non-mutation — `tests/test_formatters.py:11-15`:**

```python
    pairs = [("hello", 3), ("world", 1)]
    assert format_text(pairs) == "3\thello\n1\tworld\n"
    assert pairs == [("hello", 3), ("world", 1)]
    assert format_text([]) == ""
    assert format_text([("日本語", 1)]) == "1\t日本語\n"
```

**JSON encoding — `tests/test_formatters.py:41-46`:**

```python
    word = '日本語"\\\n'
    output = format_json([(word, 3)])
    assert "\\u65e5" in output
    assert output.isascii()
    assert output.count("\n") == 1
    assert json.loads(output) == [{"word": word, "count": 3}]
```

既存 `json.loads`・改行・順序・不変性検証（18-35行）に加えて、JSON raw 文字列も完全一致させる。既存 JSON 試験だけでは空白・キー順の互換性まで保証しない。公開 formatter を通して None / 一引数旧経路、指定時の型、末尾ゼロ、空 total_count=0、pairs 不変を試験する。丸め期待値は仕様の固定値 `3.13`、`1.01`、`33.33`、`100.00` を使い、製品 helper から expected を計算しない。各1回の3語をすべて `33.33` とし合計補正がないことも検証する。

### `tests/test_cli.py`（test / subprocess + file-I/O）

**Analog:** 対象自身。標準 import + pytest（2-10行）、`ROOT = Path(__file__).resolve().parents[1]`（12行）を利用する。

**Execution — `tests/test_cli.py:15-19`:**

```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

**Fixtures / parametrization / exact streams — `tests/test_cli.py:137-142`:**

```python
@pytest.mark.parametrize("output_format,expected", [("text", ""), ("json", "[]\n")])
def test_empty_file_is_success(tmp_path, output_format, expected):
    path = tmp_path / "empty.txt"
    path.write_bytes(b"")
    result = run_cli(path, "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

**Fail before file read — `tests/test_cli.py:40-45`:**

```python
def test_top_zero_is_usage_error_before_input_read(tmp_path):
    result = run_cli(tmp_path / "missing", "--top", "0")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "--top must be >= 1" in result.stderr
    assert "Traceback" not in result.stderr
```

同じ helper と tmp_path で両形式の指定あり/なし、default text、top 1 / top 3 の同じ分母、casefold / 同頻度順、ASCII JSON・型・raw stdout を確認する。空ファイルと `!!!`、重複・`--perc`・`--p`、等号値拒否、help 単独と左右順、missing / invalid UTF-8、既存 top / format 診断へ拡張する。help 本文は固定契約の意味を確認し、折返し幅の一致までは要求しない。

missing file と終了2は既存の入力前検証パターンだが、read 非呼出し自体の厳密検証が必要なら main の read 呼出し監視を追加する（RESEARCH:283）。現行に monkeypatch 類例があるとは主張しない。隔離コピーによる入力 / worktree 不変検証（152-180行）は削除せず、設定依存試験（183-189行）も維持する。

## Shared Patterns

### 1. 依存方向と純粋 core / imperative shell

**Apply to:** CLI・aggregator・formatters と対応試験。

`wordfreq/__main__.py:5-8` の相対 import が唯一の組立境界。aggregator:6-13 と formatters:5-13 は値を返すだけ。CLI:31-32 の `sys.stdout.write(output)` / `sys.exit(0)` を葉へ移さない。全件 counts と選択済み pairs は別物として渡し、pairs の形を拡張しない。

### 2. 入力例外と引数検証の分離

**Source:** `wordfreq/sources.py:17-22`（追跡確認済み、変更対象外）。
**Apply to:** CLI と CLI 回帰試験。

```python
    def read_text(self) -> str:
        try:
            with open(self._path, "r", encoding="utf-8") as source:
                return source.read()
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"{self._path}: {error}") from error
```

CLI の既存捕捉（__main__:24-28）と合わせ、入力失敗1・引数失敗2・正常とhelp 0を維持する。新しいログ、入力全文出力、広域例外捕捉は足さない。認証・DB・HTTP のパターンはローカル CLI に適用しない。

### 3. 順序・Unicode・整数・空結果の保持

**Apply to:** 集計・整形・CLI の全境界。

`wordfreq/tokenizer.py:18` の `return (token.casefold() for token in tokenizer(text))`、aggregator:13 の `(-wc[1], wc[0])`、formatters:13 の `json.dumps(items, ensure_ascii=True) + "\n"` を維持する。総数を渡しても再正規化・再ソートしない。None と0を区別し、空 pairs では helper に入らない。試験は `tests/test_aggregator.py:20-23`、`tests/test_formatters.py:11-15,41-46`、`tests/test_cli.py:137-142` の固定値・不変性形式に従う。

### 4. 依存・副作用の最小化

**Source:** `pyproject.toml:5-14` の `dependencies = []`、開発専用 `dev = ["pytest"]`、`packages = ["wordfreq"]`。
**Apply to:** 全変更先。実行時依存や新パッケージを追加しない。`tests/test_cli.py:168-180` の env コピー、bytecode 抑制変数除去、before/after 比較による隔離検証を弱めない。本 mapper 自体はテストを実行していない。RESEARCH の既存43件成功は研究時点の観測であり、割合機能完成の証明ではない。

## No Analog Found

### ファイル単位

| File | Role | Data Flow | Reason |
|---|---|---|---|
| なし（0 / 6） | — | — | 変更6件すべてが既存対象内の追加であり、自身が role + flow の最も近い類例 |

### ファイル内の新規 concern（ファイル未対応件数には含めない）

| 対象 | 現行類例のない concern | 採る根拠 |
|---|---|---|
| `wordfreq/formatters.py` | 整数による百分率の中間切上げ・2桁固定 helper | 固定 AD-102、feature architecture:56-60。既存実装として引用しない |
| `wordfreq/__main__.py` | `store_true` と百分率 help 説明 | 固定 CONTEXT:16-27、RESEARCH:190-201 の独立 parser 調査。製品内に既実装とは扱わない |
| `tests/test_cli.py` | 必要時の read 非呼出し監視 | RESEARCH:283 の提案。既存 subprocess 失敗境界試験を主に使い、監視方法は配置裁量 |

## Metadata

- **Scope:** Phase 01、REQ-01〜04 / RULE-101 の追加計画向け mapping のみ。
- **Analog search scope:** `git ls-files` で製品 `wordfreq/` と `tests/`、`pyproject.toml` を列挙。対象自身が一致するため外部・別ツールの類例探索へ拡大しなかった。role + flow → role → flow → recency の順位で、今回 recency による同順位解消は不要。
- **Files scanned:** 製品・試験・config の全文読込み10件（変更対象6件、変更なし境界4件）。文書・active role・skill 読込みはこの件数の外。
- **Coverage:** 変更6、新規0、exact6、role-match0、未対応0。追加 artifact は本書1件のみ。
- **Tracked-source verification:** `git ls-files --` に分類した6対象と sources/tokenizer/__init__/pyproject の各パスが非空で返った。mirror は0。
- **Pattern extraction date:** 2026-12-05 JST。
- **Read strategy:** 小ファイルは各1回全文読込み。重複 range の再読込みなし。
- **Limitations:** 初回の補助 discovery コマンドは `python3 -c` 承認ゲートで実行前に拒否された。read_file / search_files / 通常の git・date コマンドで置換し、発見作業は完了。製品実行・将来の割合試験成功を本書では主張しない。
- **Write policy:** 本書だけを write_file で作成。既存 dirty worktree は保持し、製品編集・commit/push・branch 操作・Kanban lifecycle 更新は行わない。
