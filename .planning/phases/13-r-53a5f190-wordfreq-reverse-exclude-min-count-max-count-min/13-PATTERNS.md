# Phase 13 - Pattern Map

**Mapped:** 2026-12-09
**対象:** wordfreq `--reverse`（REQ-25 / REQ-26 / REQ-27）
**Files analyzed:** 変更対象2件＋裁量の分割候補1件＝3件（分割候補は必須新設ではない）
**Analogs found:** 3 / 3、同role＋同dataflow。強い類例はgit追跡済み5ファイルに限定。

## Scope and Project Rules

- CONTEXTとRESEARCHを最初の自身のreadで全文確認。D-01〜D-11は固定決定、試験分割・命名・反転構文のみ裁量。延期事項は変更対象へ含めない。
- `HERMES.md` は直接readでも不存在。`.hermes` / `.agents` も直接readで不存在のため、プロジェクト固有SKILL.md・rulesは取得なし。巨大AGENTS.mdや無視されたruntime mirrorは参照していない。
- 今回書く物は本ファイルだけ。以下の変更対象表は**後続実装**向けであり、製品・試験の編集許可ではない。
- 現HEADは `f053a70a4645efdf2348b0a32fe95833869ee5c8`。RESEARCH記載の `e6f647f3a1c830c064dbf3ab39de910323cdba5f` とは異なる。ただし同commitと作業ツリーの6製品sourceの `git diff --exit-code` は差分なし。実装開始直前にも一致を確認して固定基準を確定する。研究時HEADを無条件に現HEADと呼ばない。

## File Classification

| target | role | dataflow | closest analog | quality |
|---|---|---|---|---|
| `wordfreq/__main__.py`（変更） | controller / imperative shell / parser hook | argv解析→検証→file-I/O→batch変換→stdout | 同ファイル `WordfreqParser._get_option_tuples`:87-89、percent登録:137-142、sort→formatter:172-176 | exact：同role＋同flow、現行の局所拡張点 |
| `tests/test_cli.py`（変更必須） | test / CLI integration・旧版差分比較 | subprocess実行→stdout/stderr/code比較、同プロセスspy | 同ファイル `test_max_length_compatibility`:67-118、help:237-299、pipeline:579-682 | exact：同role＋同flow、既存help結合箇所そのもの |
| `tests/test_reverse.py`（新規の任意候補名） | test / CLI integration・parser・配線・固定基準 | 固定入力→子CLI／main→固定oracle・identity・未読検査 | `tests/test_cli.py`:14-29,1234-1241,2635-2667,3144-3161 | exact：同role＋同flow。名称と分割は未確定、既存ファイルへ同居してもよい |

明示参照されたが変更しないファイルも分類して境界を固定する：

| reference-only file | role | dataflow | 扱い |
|---|---|---|---|
| `wordfreq/aggregator.py` | pure service / selector | tokens→Counter→非破壊選別→頻度top list | 類例・不変条件。reverse APIを追加しない |
| `wordfreq/formatters.py` | pure utility / serializer | ordered pairs＋任意総数→text/json | 類例・順序保存。reverse引数や形式別反転なし |
| `wordfreq/sources.py` | input adapter | UTF-8 file-I/O→str / InputError | 類例・失敗境界。空結果への早期終了で迂回しない |
| `wordfreq/tokenizer.py` | pure utility | text→単語抽出/casefold、除外値→frozenset | 支持資料。再正規化・再計数なし |
| `pyproject.toml` | config | package / dev dependency宣言 | 支持資料。新依存なし、変更不要 |
| `wordfreq/__init__.py` | package marker / 基準snapshot構成要素 | import / 固定source復元 | 6source fixtureに含めるだけ。製品変更は不要 |

CONTEXTのCanonical ReferencesとRESEARCHの仕様・PRD・architecture・ROADMAP・REQUIREMENTS・STATE・configは計画根拠であり実装ターゲットではない。親文書・正本への採録、CI・配布・対応版変更、既存変異target／注入／証拠検査の変更は対象外。任意のScenario対応表は試験内のID等で保持でき、別の製品ファイルや文書を新設必須とはしない。

## Analog Selection and Tracked Gate

探索は `git ls-files -- wordfreq tests pyproject.toml HERMES.md .hermes .agents` と `tests/test_cli.py` の定義・help・未読assert検索から開始。優先順位は同role＋同flow > 同role > 同flow。過去fixtureの実装より、現在の最大長対応済みpipelineを第一候補とした。

| 強い類例 | 選定根拠 | git追跡確認 |
|---|---|---|
| `wordfreq/__main__.py` | parser・配線の責務所有者そのもの | `git ls-files -- wordfreq/__main__.py` の出力に存在 |
| `tests/test_cli.py` | 最新最大長の固定基準、help保守、未読、共通配線が揃う | 同コマンドの対象出力に存在 |
| `wordfreq/aggregator.py` | 選択と非破壊の不変条件を示す | 同コマンドの対象出力に存在 |
| `wordfreq/formatters.py` | 最終列をそのまま直列化する下流境界 | 同コマンドの対象出力に存在 |
| `wordfreq/sources.py` | 入力失敗の単一境界 | 同コマンドの対象出力に存在 |

5件で類例探索を停止。`tokenizer.py` と `pyproject.toml` は参照境界の確認資料で、類例数には加えていない。任意新規候補 `tests/test_reverse.py` は実在する類例ではない。

## Pattern Assignments

### 1. `wordfreq/__main__.py`

**Imports — 同ファイル:2-10。** 標準library＋同packageの相対import。新しい依存や葉間importは不要。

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

**局所完全名hook — 同ファイル:87-89。** この集合の拡張が最も近い類例。完全名の登録はargparseに任せ、短縮候補だけ除く。

```python
    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length", "--max-count", "--max-length"}]
```

後続実装では `"--reverse"` を同じ局所集合へ追加する。全体 `allow_abbrev=False` やargv事前拒否へ置き換えない。`_parse_known_args`:41-50 の状態退避、`_parse_optional`:52-85 のexclude値・max-length負数分類はそのまま保つ。短縮名は未認識であり、解析中のhelp・型・choices・値欠落を先回りして拒否しない。

**値なしフラグ／help登録 — 同ファイル:137-142。** 既存percentの方式をreverseへ適用する。

```python
    parser.add_argument(
        "--percent", action="store_true", default=False,
        help=("no value; disabled by default; percentage of all counted words before top, "
              "rounded half up to 2 decimal places; extra text column with %%; "
              "JSON percent string without %%"),
    )
```

`action="store_true", default=False` をコピーし、reverse固有説明を登録する。反復回数のカウントやtoggle actionは不要。末尾percent後の登録を推奨するが、固定決定ではなく既存help範囲を壊さない配置上の推奨。説明には値なし・既定無効・完全名・全選別/top/sort後・text/json・percent値と分母不変を含める。新説明では `%` 記号を増やさず `percent` と記す（下記help結合）。

**Core／sort-to-formatter seam — 同ファイル:165-177。** 既存コードの引用：

```python
    counts = count_words(iter_tokens(text))
    remaining_counts = exclude_counts(counts, excluded)
    total_count = total_words(remaining_counts) if args.percent else None
    filtered_counts = filter_min_count(remaining_counts, args.min_count)
    maximum_filtered_counts = filter_max_count(filtered_counts, args.max_count)
    length_filtered_counts = filter_by_length(maximum_filtered_counts, args.min_length)
    maximum_length_filtered_counts = filter_max_length(length_filtered_counts, args.max_length)
    pairs = top_words(maximum_length_filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
```

追加位置は現174行と175行の間だけ。reverse有効時に新listへ反転、無効時は既存列を同identityで下流へ渡す。`list(reversed(pairs))` はRESEARCHの挿入提案であり現行コードの引用ではない。count昇順で代用、top前／sort前反転、formatter別反転、in-place反転は禁止。空・1件でも共通経路を使い、入力を先に取得する。

**Validation / error handling — 同ファイル:146-164。** `parser.parse_args(argv)` 後の検査はtop→min-count→min-length→指定max-count→指定max-length。必須filename・未認識はparse_argsに任せる。下限エラーは `parser.error(...)`、入力失敗だけ次の既存境界を使う：

```python
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

解析失敗は入力前の終了2、正常はstdoutと終了0、入力失敗はstdout空と終了1。authは適用外で、OSのファイル権限を使う既存CLIのまま。

### 2. `tests/test_cli.py`（既存help比較は必ずここで限定保守）

**Imports — 同ファイル:2-11。** `json/os/Path/shutil/subprocess/sys/tomllib/tempfile/unittest/pytest`。Mockや製品mainは必要なテスト内でimportする例が:238-240,278-279にある。

**helpの旧版比較 — 同ファイル:96-109。** 既存の正規化後完全一致を維持する。

```python
            sections = []
            for output in (old.stdout, new.stdout):
                blocks = re.findall(r"^  (\S.*?)(?=^  \S|\Z)", output.decode(), re.M | re.S)
                sections.append({block.split()[0]: " ".join(block.split()) for block in blocks})
            assert "--max-length" not in sections[0] and "--max-length" in sections[1]
            added = sections[1].pop("--max-length")
            assert "keep words with length <= N" in added
            assert sections[0] == sections[1]
```

幅20/40/80は:61に既存parameterがある。後続変更では新版reverseブロックの存在・全説明要素を**先に検証**し、そのブロックだけも新版辞書から除く。max-length確認、残余辞書完全一致、:108-109の既存key包含を残す。他の説明を削除したり一致判定を部分一致へ弱めたりしない。

**help範囲・文字数の隠れた結合 — 同ファイル:252,2073-2084。**

```python
    section = result.stdout.split("\n  --max-length N", 1)[1].split("\n  --sort", 1)[0]
```

```python
    assert "%%" not in help_text
    assert help_text.count("%") == 2  # One literal sign for each format explanation.
    assert "[--percent]" in help_text
    assert "--percent PERCENT" not in help_text
```

reverseをmax-lengthとsortの間に挿入すると旧max-lengthの抽出範囲へ混入する。旧期待値を弱めず登録位置と新文言で避ける。新reverseにも値metavarを出さず、幅ごとのトークン非分割を `test_max_length_help_contract`:237-261と同様に確認する。

**最新配線spy — 同ファイル:639-653。**

```python
    def display_sort(pairs, *, key):
        calls.append("sort")
        assert pairs is values["top_words"]
        values["display"] = builtins.sorted(pairs, key=key)
        assert values["display"] == ([("bb", 2), ("long", 3)] if maximum is None else [("bb", 2), ("zz", 2)])
        assert values["display"] is not pairs
        return values["display"]

    def formatter(pairs, **kwargs):
        calls.append("formatter")
        assert pairs is values["display"]
        assert kwargs == ({"total_count": 12} if percent else {})
        if percent:
            assert kwargs["total_count"] is values["total"]
        return formatter_real(pairs, **kwargs)
```

新reverse用spyはこの方式を別途採り、sort済み列・top列・元Counterを保持し、最終listの別identityと固定順を検証する。省略時の既存 `is` assertは変更しない。:678-682の呼出順・非破壊・unused formatter未呼出し・入力byte不変も継承する。古い最小長試験:3382-3393にも同identity契約があるため、全ケースの無条件listコピーは不適合。

### 3. `tests/test_reverse.py`（分割する場合だけ。以下は同居案にも共通）

**実CLI harness — `tests/test_cli.py`:1234-1241。**

```python
ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

同一interpreter・repo cwd・分離stream・timeoutを保つ。分割時は独立した小helperを持つ等、現在存在しない `tests` のpackage/import構造を仮定しない。同居なら既存helperを再利用できる。

**固定oracle — `tests/test_cli.py`:3144-3154。** 製品関数を期待値生成へ使わない。

```python
def assert_min_length_rows(result, output_format, percent, rows):
    """Serialize fixed test data only; never call a product selector or formatter."""
    if output_format == "text":
        expected = "".join(f"{count}\t{word}" + (f"\t{share}%" if percent else "") + "\n"
                           for word, count, share in rows)
    else:
        expected = json.dumps([
            dict(word=word, count=count, **({"percent": share} if percent else {}))
            for word, count, share in rows
        ], ensure_ascii=True) + "\n"
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

:3155-3161のASCII・単一改行・key順・整数count・文字列percent確認も採用。新試験のrowsは仕様差分から固定する。最初のoracleはtext `2\tbeta\n3\tzebra\n`、jsonはbeta2/zebra3の固定配列＋改行（仕様:105-107）。wordはzebra3/beta2（:33-36）、同頻度反転beta2/alpha2/zebra3（:14-17）、全選別ddd2/cc2（:88-90）、分母8のcc/bb各25.00（:109-111）、Unicode逆順éclair/ångström/zebra/alpha（:38-40）。製品結果をreversedして期待値にする自己照合はしない。

**解析／help優先順と入力未読 — `tests/test_cli.py`:281-299,319-335。**

```python
    read = Mock(side_effect=AssertionError("help and parse errors must not read input"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
```

```python
    with pytest.raises(SystemExit) as exited:
        main(list(options))
    captured = capsys.readouterr()
    assert type(exited.value.code) is int
    assert (exited.value.code, captured.out, captured.err) == (code, result.stdout, result.stderr)
    read.assert_not_called()
```

subprocessは実際のstream/code、同プロセスMockは未読の証拠を担う。存在しないファイルだけでは未読証明としない。choices診断は:2655-2661のように原因・対象を照合し、interpreter版ごとのsuffixを固定しない。値付き完全名と短縮の処理位置の違い、help両順序、filename欠落、未認識とtop0の順、前option値欠落を固定caseにする。`assert_min_count_no_read`:2888-2908も同flowだが、現行最大長版を第一候補とする。

**変更直前の固定baseline — `tests/test_cli.py`:14-29。**

```python
    for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
        relative = "wordfreq/" + name
        result = subprocess.run(
            ["git", "show", "01868c4398b998b50a87d174fffe99bd16ca996e:" + relative],
            cwd=ROOT, capture_output=True, timeout=10,
        )
        if result.returncode != 0:
            pytest.fail(f"Pinned maximum-length baseline unavailable: {relative}: {result.stderr!r}")
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(result.stdout)
```

コピーするのは6sourceのimmutable復元・失敗時fail・別cwd比較の仕組みだけ。引用のhashは**最大長導入前**なのでreverse省略互換の新基準に流用しない。旧fixtureを保持し、新fixtureには実装変更直前に照合済みの別pinを埋め込む。本調査では研究時pinとの6source一致を確認済みだが、実装直前の再確認は必要。比較本体:85-118と同様にstdout/stderr/codeを照合し、usage追加以外を無条件免除しない。

**故障検出の類例 — `tests/test_cli.py`:120-189。** 既存関数は変更しない。新側が必要なら隔離copy→baseline GREEN→故障で意図したAssertionError RED→同node復元GREENという検証方式のみ参照する。

```python
        for stage, expected_exit in (("baseline", 0), ("fault", 1), ("restored", 0)):
```

```python
            assert current_names == names
            if stage == "fault":
                assert len(failures) == expected_cases
                assert all((failure.text or "").rstrip().endswith("AssertionError") for failure in failures)
```

上記は:153,181-184。原本byte不変は:188-189。旧target対応表・置換文字列・証拠検査へreverseを足して作り変えない。既存試験の失敗をskipや対象縮小で隠さない。

## Shared Patterns

### 選択・表示・直列化の単独所有

適用先：CLI変更、reverse出力／配線試験。`wordfreq/aggregator.py`:43-45 は選択だけを所有する。

```python
def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

表示反転はここへ入れずCLI seamへ入れる。非破壊は同ファイル:11-13,21-40の新Counterと同じ方向性だが、reverseはCounterではなく新listを返す。`wordfreq/formatters.py`:25-29 は既に入力順を保持する。

```python
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
```

text側:13-20もpairsを順番どおりjoinする。葉へreverse APIを追加しない。

### 割合分母・丸めは順序列と独立

適用先：CLI配線、percent固定oracle。分母はCLI:167の除外後・全選別前。`wordfreq/formatters.py`:5-10 の整数half-upを維持する。

```python
    q, r = divmod(count * 10000, total_count)
    if 2 * r >= total_count:
        q += 1
    return f"{q // 100}.{q % 100:02d}"
```

新しいfloat計算や選択後総数、formatter別計算は不要。空結果も既存空反復経路に乗せ、text0byte/json `[]\n` を固定検査する。

### 失敗と正常空結果を分離

適用先：CLI、parser・入力失敗試験。`wordfreq/sources.py`:17-22：

```python
    def read_text(self) -> str:
        try:
            with open(self._path, "r", encoding="utf-8") as source:
                return source.read()
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"{self._path}: {error}") from error
```

上下限逆転でも入力／UTF-8復号が先行し、失敗はCLIのstderr・終了1へ出す。auth、DB transaction、network retry、永続loggingの類例は不要／対象外。

### 実行・追跡・保守境界

- pytest＋標準libraryを維持。`pyproject.toml`:8-11は実行依存なし、devだけpytest。新frameworkや外部の同名wordfreq packageは導入しない。
- 全ScenarioはRESEARCHのS01〜S30対応表と仕様差分を用い、後続で実nodeへ結び付ける。本マップは新nodeや新試験の合格を主張しない。
- 今回suite再実行なし。RESEARCHのPython3.12の実行証拠とPython3.14のpytest不足は既存研究の観測としてのみ扱い、今回の再測定やreverse実装合格へ読み替えない。
- 入力byte不変、counter／top列不変、片方formatterのみ実行、無効時identity保存を同時に確認する。旧helperや変異文字列の変更に逃げない。

## No Analog Found

| target / gap | role | dataflow | reason / planner action |
|---|---|---|---|
| 対象ファイル全体として該当なし | — | — | 3 / 3に同role＋同flowの追跡済み類例あり |
| reverse最終反転そのもの（既存ファイル内の新能力） | CLI transform | sorted list→新しい逆順list | 現製品にreverse処理は未実装。CLI:172-176の非破壊sort類例＋AD-401／RESEARCH挿入例を使い、既存実装と混同しない |
| reverse変更直前pin（新fixtureの値） | test baseline | immutable git sources→旧CLI比較 | 旧最大長fixtureのhashは対象時点が異なる。機構は類例あり、値は実装直前に確定する |

上記の能力・値のgapは対象ファイルの類例欠落数には含めない。任意分割候補名は未確定で、実装計画が同居を選べば変更ファイルは2件だけになる。

## Metadata

- **Scope:** Phase 13 `--reverse`、REQ-25〜27。locked D-01〜D-11を維持、Deferredを除外。
- **Analog search scope:** git追跡された `wordfreq/`、`tests/`、`pyproject.toml`。大きな `tests/test_cli.py` は定義検索後、重複しない範囲のみread。
- **Files classified:** 後続変更2＋任意新規1＝3。参照専用の境界表は変更件数に加算しない。
- **Coverage:** exact 3、role-only 0、no-file-analog 0。選定した強い類例5ファイルすべて `git ls-files` で確認。
- **Files read for code/config evidence:** 7（`__main__.py`, `aggregator.py`, `formatters.py`, `sources.py`, `tokenizer.py`, `tests/test_cli.py`, `pyproject.toml`）。`__init__.py` の内容は読まず、fixtureのsnapshot構成要素としてのみ分類。
- **Pattern extraction date:** 2026-12-09（`date -I` で確認）。
- **Verification:** 類例の追跡確認、現HEAD確認、研究時pinと6製品sourceの差分なし、旧最大長pinのmainオブジェクト存在をread-only commandで確認。製品・試験の実行／変更、commit、branch、push、PRはしていない。
- **Only artifact written:** `.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-PATTERNS.md`。
- **Ready:** plannerは各対象の引用位置・seam・help保守・固定baselineの機構をPLANへ割り当て可能。実装完了・人受入・先行flags解消は宣言しない。
