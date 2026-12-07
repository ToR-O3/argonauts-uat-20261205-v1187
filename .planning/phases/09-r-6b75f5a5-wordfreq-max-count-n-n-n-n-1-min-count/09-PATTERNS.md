# Phase09 Pattern Map

**Mapped:** 2026-12-08 (JST)
**Phase:** 09 — wordfreq `--max-count N`
**Files analyzed:** 4（今後変更する製品・試験ファイル。新規製品ファイルなし）
**Analogs found:** 4 / 4（分類対象の対応率。参照した一意なanalogソースは5ファイル）

本書は計画者向けの既存コード対応表であり、実装案の実行済み表示ではない。抜粋は今回読み取った実ソース。固定契約は `09-CONTEXT.md` D-01〜18 と正本 `.planning/argonauts/r-6b75f5a5-prd.md` のAD-201〜204・差分仕様に従う。今回の書込みは本書だけで、コード・試験の追加や実行、人の受入、Kanban更新はしていない。

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| Modified `wordfreq/aggregator.py` — `filter_max_count`追加 | utility | transform | 同ファイル `filter_min_count` L21–23、`exclude_counts` L11–13 | exact（同role・同flow。None分岐のみ新契約） |
| Modified `wordfreq/__main__.py` — 型変換・完全名・help・範囲・配線 | controller | file-I/O（内部transformの同期合成） | 同ファイル `ascii_integer` L13–17、parser L61–92、`main` L109–135 | exact（同role・同flow。桁数原因保持は拡張必要） |
| Modified `tests/test_aggregator.py` — 上限純粋契約 | test | transform | 同ファイル `MinCountContractTests` L49–78、長さ境界 L25–46 | exact（同role・同flow） |
| Modified `tests/test_cli.py` — 公開CLI・配線・互換・故障検出 | test | file-I/O（subprocessと直接呼出し） | 同ファイル tracer L26–47、pipeline L129–217、下限試験 L1478–1747 | exact（同role・同flow） |

**抽出根拠と対象外の区別:** CONTEXT D-11〜14、RESEARCH Summary / Wave 0 Gaps、結合PRD L427が上記4ファイルを明示・含意する。parser hook、整数型callable、実runtime桁数fixture、故障検出targetは既存CLI・試験内の局所追加で足り、新しいroute/service/config/fixtureファイルを仮定しない。`wordfreq/formatters.py` はAPI保持の参照専用analog、`pyproject.toml` は依存維持の確認専用。`wordfreq/sources.py`、`wordfreq/tokenizer.py`、`tests/test_exclusion.py`、他既存tests、README、親文書、既存仕様、計画状態は変更対象にしない。既存suite成功は人の受入待ちを閉じない。

## Pattern Assignments

### `wordfreq/aggregator.py` (utility, transform)

**Analog:** `wordfreq/aggregator.py` L2–3、L11–13、L21–33。新しい独立ファイルではなく同じ純粋モジュールへ追加する。

**Imports pattern — L2–3:**
```python
from collections import Counter
from collections.abc import Iterable
```

**Core selection — L21–23:**
```python
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})
```

**別条件でも同じ非破壊コピー — L11–13:**
```python
def exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]:
    """Copy nonexcluded normalized keys and their counts without mutation."""
    return Counter({word: count for word, count in counts.items() if word not in excluded})
```

**Apply:** この辞書内包→新Counterの形を上限の `count <= maximum` に使う。固定APIは `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]`。`None` は全件の独立コピーで、入力そのものを返す最適化は禁止。空も新Counter。正規化・計数済みキーと元の整数回数を保持する。

**Validation / errors / guards:** 既存下限helperと同様にCLI検証済み値が前提。引数範囲エラー・I/O・終了処理・認証は置かない。Noneコピーの専用既存helperはないため、分岐の意味はD-11を正とする。

**Tests:** `tests/test_aggregator.py` L49–78を基点に、包含上限、合算済みキー、None独立コピー、入力不変、空、変換可能な大きな整数を検査する（次の対応節参照）。

### `wordfreq/__main__.py` (controller, file-I/O)

**Analog:** 同ファイルの既存整数引数・選別配線。CLIが葉を直接importして単独で副作用と終了を所有する。

**Imports pattern — L2–10:**
```python
import argparse
import re
import sys
import textwrap

from .aggregator import count_words, exclude_counts, filter_by_length, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens, normalize_exclusions
```

**Validation: 表記と範囲を分離 — L13–17:**
```python
def ascii_integer(value: str) -> int:
    """Parse an ASCII integer spelling without imposing a lower bound."""
    if re.fullmatch(r"[0-9]+|-[0-9]+", value) is None:
        raise argparse.ArgumentTypeError("expected an ASCII integer")
    return int(value)
```

**Apply / limitation:** 文法全体一致はコピー元になるが、この関数を新上限にそのまま流用すると整数変換失敗の原因保持を満たさない。上限側の変換境界で文法不正と `int(value)` の桁数超過を区別し、`argparse.ArgumentTypeError` に原因を残す。既存min-countの診断を変えず、制限解除・独自の数値上限・argv全走査を追加しない。型変換中に1以上の範囲判定をしない。既定storeの各出現変換と最終値採用を利用する。

**完全名限定の局所hook — L61–63:**
```python
    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length"}]
```

**Argument / help declaration — L84–92:**
```python
    parser.add_argument(
        "--min-count", type=ascii_integer, default=1, metavar="N",
        help="keep words with count >= N (default: 1)",
    )
    parser.add_argument(
        "--min-length", type=int, default=1, metavar="N",
        help=("keep words with length >= N; integer >= 1; default: 1; "
              "Unicode code points after casefold"),
    )
```

**Apply:** 候補除去集合に上限完全名を含める局所拡張が最も近い。`allow_abbrev=False` による全体変更は不可。L31–59の除外次値分類・状態復元hookを保持する。宣言は `default=None` と `metavar="N"` を明示し、helpで整数1以上・N超過除外・一致保持・上限なし・`default: none` を説明する。既存L20–25のHelpFormatterを維持し、CLIトークンの途中折返しを持ち込まない。

**Parse → range → input/error boundary — L109–123:**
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
    excluded = normalize_exclusions(args.exclude)
    try:
        text = FileSource(args.filename).read_text()
    except InputError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
```

**Apply:** 指定時のmax-count下限検査を既存3条件の後・入力取得の前へ追加する。全解析失敗が範囲より先、範囲はtop→min-count→min-length→max-countの最初の1件だけ。`max < min` は引数エラーにせず有効入力を読む。入力失敗のstderr/終了1、引数失敗のparser.error/終了2はCLI内に留める。

**Core composition — L124–134:**
```python
    counts = count_words(iter_tokens(text))
    remaining_counts = exclude_counts(counts, excluded)
    total_count = total_words(remaining_counts) if args.percent else None
    filtered_counts = filter_min_count(remaining_counts, args.min_count)
    length_filtered_counts = filter_by_length(filtered_counts, args.min_length)
    pairs = top_words(length_filtered_counts, args.top)
    if args.sort == "word":
        pairs = sorted(pairs, key=lambda wc: wc[0])
    formatter = format_json if args.format == "json" else format_text
    output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
    sys.stdout.write(output)
```

**Apply:** 下限と長さの間に常に上限段階を挿入する（省略もNoneで通す）。分母は除外後Counterのまま、topは上限後候補に適用し、sortは選択後だけ。formatterにmax引数や再選別は足さない。

**Tests:** `tests/test_cli.py` L1643–1710の各表記・重複・複合優先順、L849–868の入力なしhelp、L129–217のidentity付き配線を拡張する。新上限専用の桁数原因保持試験が必要。

### `tests/test_aggregator.py` (test, transform)

**Analog / imports:** 同ファイルL2–7はCounter、importlib、unittest、Callable/castを用い、L49–78では実モジュールから公開関数を取得して契約を検査する。既存pytest形式L25–46も利用可能で、新しい試験基盤は不要。

**Concrete contract assertions — L55–61:**
```python
        counts = Counter({"apple": 3, "banana": 2, "cherry": 1})
        original = counts.copy()
        result = function(counts, 2)
        self.assertIsInstance(result, Counter)
        self.assertIsNot(result, counts)
        self.assertEqual(result, Counter({"apple": 3, "banana": 2}))
        self.assertEqual(counts, original)
```

**Table-driven boundary assertions — L70–78:**
```python
            with self.subTest(values=values, minimum=minimum):
                counts = Counter(values)
                original = counts.copy()
                result = function(counts, minimum)
                self.assertIsInstance(result, Counter)
                self.assertIsNot(result, counts)
                self.assertEqual(dict(result), expected)
                self.assertTrue(all(type(count) is int for count in result.values()))
                self.assertEqual(dict(counts), dict(original))
```

**Apply:** 期待値は上限契約から固定する。既存下限の期待値を逆向きに読み替えず、一致・超過・未満を同時に区別する。Noneと空を各表へ加え、内容同値だけでなく独立identityと元Counter不変を検査する。合算済みキーを直接渡し、helper側にcasefoldを混入させない。

**Validation / errors:** 公開契約外の不正内部入力を防御する新要件は追加しない。CLIの不正引数・桁数通知はCLI試験の責務で、ここでは純粋Counter変換を検査する。

### `tests/test_cli.py` (test, file-I/O)

**Analog / imports:** 同ファイルL2–10、L38–47。既存のjson、Path、shutil、subprocess、sys、pytestとtmp_path/monkeypatch/capsysを再利用する。

**同じPythonによる実CLI — L43–47:**
```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

**固定期待値・両形式・全ストリーム — L50–58:**
```python
@pytest.mark.parametrize("output_format,expected", [
    ("text", "2\tb\n2\tc\n"),
    ("json", '[{"word": "b", "count": 2}, {"word": "c", "count": 2}]\n'),
], ids=["text", "json"])
def test_exclude_tracer(tmp_path, output_format, expected):
    path = tmp_path / "input.txt"
    path.write_text("a a a b b c c d", encoding="utf-8")
    result = run_cli(path, "--exclude", "a", "--top", "2", "--format", output_format)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, "")
```

**Apply:** 上限一致/超過、casefold合算、省略、上下限、除外・長さ、top前上限、top後sort、分母、空、入力失敗を固定期待値で照合する。差分仕様の全ScenarioをテストID/対応表へ追跡する（既存RESEARCHのScenario索引を利用）。製品helperから期待値を生成しない。

**入力未読と実CLIの診断一致 — L1666–1673、L1677–1686:**
```python
def assert_min_count_no_read(options, code, diagnostic, monkeypatch, capsys):
    from unittest.mock import Mock
    from wordfreq.__main__ import FileSource, main

    read = Mock(side_effect=AssertionError("input must not be read"))
    monkeypatch.setattr(FileSource, "read_text", read)
    result = run_cli(*options)
    assert result.returncode == code
```
```python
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

**Apply:** subprocessだけでは読込未発生を直接証明できないため、直接main呼出し＋Mockも維持。L1689–1710の表記/等号/重複/途中失敗/優先順テーブルの構造を上限へ使う。`--max`/`--max-c`と等号短縮は拒否、旧引数短縮は保持。桁数試験はruntimeの有限上限を実取得し、正負の実変換失敗を前提確認して同じPythonの子へ渡す。固定4300・制限解除・起動障害を合格扱いにしない。

**Helpを意味要素で検査 — L863–868:**
```python
    help_text = " ".join(result.stdout.split())
    for meaning in (
        "usage:", "--min-length N", "keep words with length >= N",
        "integer >= 1", "default: 1", "Unicode code points after casefold",
    ):
        assert meaning in help_text
```

**Apply:** 同試験L849–862の入力なしsubprocess＋read mockを使い、上限側の意味要素に置換する。特に「上限なし」と `default: none` の両方を必須化し、単なるusageの出現で終わらせない。

**既存identity試験の変更点（削除・弱化禁止）:**
- L129–217 `test_exclude_pipeline`: expected、originals、predecessors、引数検査、呼出し順にmax段階を追加する。
- L1540–1614 `MinCountPipelineTests`: L1584の下限→長さ直接identity、L1593/L1612の順序を下限→上限→長さへ更新する。
- L2087–2190 `test_min_length_full_pipeline`: L2145の直接identity、L2154/L2188の順序に同じ段階を加える。

**現在のidentityと分母の具体例 — L158–165、L180–184:**
```python
    predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                    "filter_by_length": "filter_min_count", "top_words": "filter_by_length"}

    def wrap(name):
        def spy(*args):
            calls.append(name)
            if name in predecessors:
                assert args[0] is values[predecessors[name]]
```
```python
    def total(counts):
        calls.append("total")
        assert percent and counts is values["exclude_counts"]
        assert total_real(counts) == 8
        return 8
```

上限省略時も新Counterなので旧直接identityのままでは固定契約と矛盾する。上限出力の内容同値・別identity、入力不変、各段階1回、割合時だけ除外後Counterからtotal取得を検査する。

**隔離故障検出と復元 — L245–257、L260–264:**
```python
    old, new = replacement
    assert original.count(old) == 1
    path.write_text(original.replace(old, new), encoding="utf-8")
    report = tmp_path / "result.xml"
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target, "-k", "not wave_terminal"]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    fault = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    evidence = ET.parse(report).getroot()
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure") and not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") for failure in evidence.findall(".//failure"))
```
```python
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    (tmp_path / "restored.log").write_text(restored.stdout + restored.stderr, encoding="utf-8")
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")
```

**Apply / limitation:** 既存L234–244はtmp_pathへ製品パッケージと当該試験ファイルをコピーし、変異先を `wordfreq/__main__.py` に限定する。CLI配線・help等の故障には再利用できるが、aggregatorの包含境界変異を試す場合は隔離コピー内の対象指定を局所拡張する必要がある。実作業treeを変異させない。D-14の包含逆転・top後除外・上限後分母・word順top・省略有限上限・桁数原因不明・help上限なし欠落をそれぞれ実assertion失敗として検出し、復元GREENを確認する。新target名は未固定。

## Shared Patterns

### 純粋な選別と決定的順位

**Source:** `wordfreq/aggregator.py` L21–23、L31–33。
**Apply to:** aggregator新helper、CLI配線、両試験ファイル。

```python
def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```

上限はこの関数の前段で適用し、同頻度を初出順へ変えない。`Counter.most_common`への置換や表示順を選択条件へ渡す変更は不要。

### 分母と共通pairsの分離・空出力維持

**Source:** `wordfreq/__main__.py` L124–134（上掲）、`wordfreq/formatters.py` L13–29。
**Apply to:** CLI、CLI正常/空/割合試験。formatter本体は変更対象外。

**Text — formatter L13–20:**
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

**JSON — formatter L23–29:**
```python
def format_json(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
    """Format ordered word/count objects as one ASCII-safe JSON line."""
    items = [{"word": word, "count": count} for word, count in pairs]
    if total_count is not None:
        for item in items:
            item["percent"] = _format_percent(item["count"], total_count)
    return json.dumps(items, ensure_ascii=True) + "\n"
```

空pairsでは割合helperを呼ばない構造を保持する。上限後の分母再計算、形式別の選択・丸め・max引数は追加しない。共通half-upはformatter L5–10が既に所有する。

### 検証・通知・副作用はCLIだけ

**Source:** `wordfreq/__main__.py` L109–123（全文抜粋は対応節）、`tests/test_cli.py` L1666–1686（上掲）。
**Apply to:** CLI新引数とCLI引数/入力失敗試験、aggregatorの責務境界。

解析と範囲検査を完了してから入力を読み、入力失敗を正常な空結果へ変換しない。ローカルCLIであり、Web認証・HTTPレスポンス・middleware・DB・トランザクション・新logging基盤の共有パターンは該当しない。新設しない。

## No Analog Found

ファイル単位ではなし（4 / 4にexact analog）。ただし次の新契約には、そのままコピーできる完成形がない。

| File | Role | Data Flow | Reason / 計画時の補完 |
|------|------|-----------|----------------------|
| `wordfreq/__main__.py`（部分パターン） | controller | transform | 正負の整数変換桁数超過を原因付きArgumentTypeErrorへ変換する既存実装なし。L13–17の文法検証を基点にD-03〜05とRESEARCH Pitfall 1を適用する |
| `tests/test_cli.py`（部分パターン） | test | file-I/O | 実runtimeの有限桁数上限を取得するfixtureの直接analogは今回の対象検索・既読箇所では未検出。D-13とRESEARCH Pitfall 4に従い局所追加する |
| `wordfreq/aggregator.py`（部分パターン） | utility | transform | `maximum=None`専用分岐の完成analogなし。既存非破壊新CounterとD-11のコピー契約を組み合わせる |

これはファイル全体の未対応件数を増やす意味ではない。製品方針の新たな未決・人判断を仮定しない。

## Metadata

- **Analog search scope:** 指定workspace内の`wordfreq/`、`tests/`、`pyproject.toml`。CONTEXT/RESEARCHから候補を絞り、強い同role・同flow一致で探索を終了。
- **Files scanned:** 6（ソース/試験/設定の一意ファイル：`wordfreq/aggregator.py`、`wordfreq/__main__.py`、`wordfreq/formatters.py`、`tests/test_aggregator.py`、`tests/test_cli.py`、`pyproject.toml`。契約文書・role promptはこの数に含めない）。
- **Unique analog sources:** 5（上記のうちpyproject以外）。分類対象への対応は4 / 4、exact 4、role-match 0、partial-file-match 0、ファイル単位missing 0。
- **Read strategy:** 小ファイルは各1回全読。2249行の`tests/test_cli.py`は内容検索後、L1–265、L849–870、L1478–1802、L2087–2190を重複なしで対象読取。全ファイル読込・範囲再読なし。
- **Tracked-source gate:** `git ls-files -- wordfreq/aggregator.py wordfreq/__main__.py wordfreq/formatters.py tests/test_aggregator.py tests/test_cli.py`で全5パスの出力を確認。ignored mirror・インストール先をanalogとして使用していない。対象にsubmodule内ソースなし。
- **Recency:** `git log`で`tests/test_cli.py`を含む最新の試験保守`92f165d`、CLI `f642922`、aggregator `45e7e1e`、aggregator tests `9b5552b`、formatter `155ee1b`を確認。歴史文書より現在のtrackedソースを優先した。
- **Project instructions discovery:** root `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills/`、`.agents/skills/`は各指定パスをreadしてnot_found。該当trackedパス検索も空。大きなAGENTSの読込みなし。
- **Required context:** 初めにCONTEXT→RESEARCHを順に全読、installed role promptを全読。CONTEXT canonical_refsのfeature PRD、差分spec、feature architecture、親PRD/architecture、ROADMAP、REQUIREMENTS、現行対象コード・設定を読取済み。
- **Preservation:** 調査時の`git status`には既存の計画文書変更・未追跡ファイルあり。`git diff --numstat -- wordfreq tests pyproject.toml`は空。これらを修正・復元・commitせず、本書だけを出力する。
- **Verification boundary:** 本マッピングで新機能の試験実行はしていない。RESEARCH記載の両Python baselineは上限追加前の別調査結果であり、今回の実行・機能完成・人の承認と混同しない。
- **Pattern extraction date:** 2026-12-08 JST（`date -Iseconds`実測）。

**Ready for Planning:** 変更対象4ファイルの責務・flow・具体的analog・局所gapを特定済み。plannerは全差分Scenarioの追跡、旧identity spy更新、桁数原因保持、7種の指定故障検出を計画へ落とし込み、既存の人受入待ちと未検証事項を保持すること。
