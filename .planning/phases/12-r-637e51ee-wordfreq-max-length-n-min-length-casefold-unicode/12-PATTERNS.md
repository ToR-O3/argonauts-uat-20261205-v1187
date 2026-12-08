# Phase 12: 最大単語長 — Pattern Map

**Mapped:** 2026-12-08
**Files analyzed:** 実装時の変更対象4ファイル、維持境界4ファイル（計8ファイル）。製品の新規ファイルは不要。
**Analogs found:** 変更対象4 / 4。強い類例はtrackedな4ファイル内で確保し、探索を終了した。

本書は計画用の読取専用分析。以下のコード抜粋は現行コードであり、最大長を実装済みという意味ではない。「適用」は後続実装への指示を表す。今回の唯一の作成物は本書。

## File Classification

### 変更対象（CONTEXT D-01〜10 / RESEARCH Summary・Test / Mutation Migration Points）

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `wordfreq/aggregator.py`（変更） | utility / functional core | transform / batch | 同ファイル `filter_max_count`:26-29 と `filter_by_length`:32-34 | exact：同じ責務・Counter変換。包含上限と長さ尺度を合成 |
| `wordfreq/__main__.py`（変更） | controller / parser hook / imperative shell | argv→parse→file-I/O→transform→stdout・終了 | 同ファイル `WordfreqParser`:38-73、`build_parser`:94-107、`main`:124-153 | exact：同じCLI境界・配線。ただし最大長の負整数分類そのものは新設 |
| `tests/test_aggregator.py`（変更） | test | 純粋変換の固定oracle・identity照合 | 同ファイル `test_max_count_contract`:10-32、最小長境界:50-71 | exact：None・独立コピー・包含境界・長さキーの組合せ |
| `tests/test_cli.py`（変更） | test / fixture | subprocess＋direct main / file-I/O / spy / 隔離変異 | 同ファイル固定baseline:14-86、配線:320-419・649-739・2621-2736、負値/help:2314-2394、変異:89-179 | exact：同じ実行方式・副作用境界・回帰証拠 |

### 参照のみ・変更しない境界

| File | Role | Data Flow | 維持する契約 |
|---|---|---|---|
| `wordfreq/tokenizer.py` | utility | text→抽出→casefold Iterator | :6,14-23の語抽出・正規化を変更しない。最大長のための再抽出やNFCを足さない |
| `wordfreq/sources.py` | provider / file-I/O boundary | UTF-8読取り→textまたはInputError | :17-22の読取りとエラーを維持。逆転条件でも入力を読む |
| `wordfreq/formatters.py` | utility / serializer | 選択済みpairs＋任意分母→text/JSON | :5-29のhalf-up・空出力・共通整形を維持。最大長引数を追加しない |
| `pyproject.toml` | config | build / package metadata | :1-14の標準ライブラリ製品・既存pytest dev依存・buildを維持 |

研究のscratch prototype・auditは参考実験であり製品類例ではない。新fixture・新selectorは既存testファイル内に置ける。`conftest.py`・新parserモジュール・CI設定・依存変更・保存層は要求されていない。仕様・親文書・STATE・boardは本分析の変更対象ではない。

## Pattern Assignments

### 1. `wordfreq/aggregator.py` — 包含上限＋正規化済み長さ

**Analog:** `wordfreq/aggregator.py:1-3,26-34`。他の葉・CLIをimportしない標準ライブラリ型付き関数をコピー元にする。

```python
from collections import Counter
from collections.abc import Iterable
```

**Core pattern**（:26-34、別関数の抜粋）:

```python
def filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]:
    """Copy counts at most the validated maximum, or all counts for None."""
    return Counter({word: count for word, count in counts.items()
                    if maximum is None or count <= maximum})


def filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]:
    """Select normalized keys at least the validated length without mutation."""
    return Counter({word: count for word, count in counts.items() if len(word) >= min_length})
```

**適用:** 確定署名 `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` を追加し、最大回数のNone条件・包含上限・新Counter生成と最小長の `len(word)` を組み合わせる。条件は `maximum is None or len(word) <= maximum`。空でもNoneでも新Counter、元回数を保持する。`return counts`、元Counterの削除、再casefold、バイト長・書記素長は不可。`count_words`・`filter_by_length`・`top_words` の署名を変えない。

**Validation / errors:** :22,27,33のdocstringどおりCLI検証済み値が前提。下限エラー・I/O・終了コードを純粋関数に持ち込まない。

### 2. `wordfreq/__main__.py` — parserの局所状態・検査・共通経路

**Imports**（:7-10）:

```python
from .aggregator import count_words, exclude_counts, filter_by_length, filter_max_count, filter_min_count, top_words, total_words
from .formatters import format_json, format_text
from .sources import FileSource, InputError
from .tokenizer import iter_tokens, normalize_exclusions
```

**適用:** aggregatorの新関数だけを同系統で追加importし、葉同士の依存を作らない。

**Parse単位の状態復元**（:41-47）:

```python
def _parse_known_args(self, arg_strings, namespace, *args, **kwargs):
    previous = getattr(self, "_pending_exclusion", False)
    self._pending_exclusion = False
    try:
        return super()._parse_known_args(arg_strings, namespace, *args, **kwargs)
    finally:
        self._pending_exclusion = previous
```

**次tokenだけの分類**（:49-58、:62-69）:

```python
pending = getattr(self, "_pending_exclusion", False)
self._pending_exclusion = False
candidates = super()._parse_optional(arg_string)
```

```python
if pending and arg_string.startswith("-") and (
    candidates is None or all(item[0] is None for item in candidates)
):
```

```python
if candidates and len(candidates) == 1:
    action, _, _, explicit = candidates[0]
    self._pending_exclusion = (
        action is not None
        and action is self._option_string_actions.get("--exclude")
        and explicit is None
    )
return candidates
```

**適用:** 除外用pendingを残し、最大長用の独立したpendingもparse開始reset・finally復元する。先に親分類を呼び、最大長action identity＋等号なしの場合だけ次の1 tokenに作用させる。等号後・parse再利用へ漏らさない。実option・help・曖昧候補・未知 `--unknown`・終端 `--` を値化しない。既存除外のASCII負数条件（:59-61）を広げない。上記 `if pending ...` は既存mutation anchorでもある。

最大長の `-1_0` を両版でintへ届ける局所分類だけが新設部分。RESEARCH:155-183のprototypeは実現可能性の参考で、完成した製品類例ではない。候補regex `r'-\d(?:_?\d)*\s*'` は分類補助、最終変換は `int`。全体の負数matcher置換・argv一括等号化は禁止。

**完全名と型変換のコピー元**（:71-73、:103-107）:

```python
def _get_option_tuples(self, option_string):
    candidates = super()._get_option_tuples(option_string)
    return [item for item in candidates if item[1] not in {"--min-count", "--min-length", "--max-count"}]
```

```python
parser.add_argument(
    "--min-length", type=int, default=1, metavar="N",
    help=("keep words with length >= N; integer >= 1; default: 1; "
          "Unicode code points after casefold"),
)
```

**適用:** prefix除外集合へ `--max-length` を追加し `allow_abbrev` 全体設定は変えない。登録は長さ系 `type=int` と最大回数系 `default=None` の組合せ。回数用 `ascii_integer` / `max_count_integer`（:13-27）を最大長へ転用しない。各反復を変換し最後だけ下限検査するため、独自actionで途中の0を拒否しない。

**Validation / error handling**（:124-140）:

```python
args = parser.parse_args(argv)
if args.top < 1:
    parser.error("--top must be >= 1")
if args.min_count < 1:
    parser.error("--min-count must be >= 1")
if args.min_length < 1:
    parser.error("--min-length must be >= 1")
if args.max_count is not None and args.max_count < 1:
    parser.error("--max-count must be >= 1")
```

```python
try:
    text = FileSource(args.filename).read_text()
except InputError as error:
    print(error, file=sys.stderr)
    sys.exit(1)
```

**適用:** 最大回数の後、入力前に指定時のみ `--max-length must be >= 1` の `parser.error` を追加する。parse失敗・help処理はargparseに任せ、argv全体の事前int変換をしない。top→min-count→min-length→max-count→max-lengthの順序を保つ。上下限逆転をread前の正常空判定に使わない。

**共通pipeline**（:141-151）:

```python
counts = count_words(iter_tokens(text))
remaining_counts = exclude_counts(counts, excluded)
total_count = total_words(remaining_counts) if args.percent else None
filtered_counts = filter_min_count(remaining_counts, args.min_count)
maximum_filtered_counts = filter_max_count(filtered_counts, args.max_count)
length_filtered_counts = filter_by_length(maximum_filtered_counts, args.min_length)
pairs = top_words(length_filtered_counts, args.top)
if args.sort == "word":
    pairs = sorted(pairs, key=lambda wc: wc[0])
formatter = format_json if args.format == "json" else format_text
output = formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)
```

**適用:** 最小長とtopの間に最大長を一度、Noneでも常時接続。topへ新Counterを渡す。分母取得位置・sort位置・formatterの引数は変えない。形式別の最大長選別や条件外の補充は作らない。

### 3. `tests/test_aggregator.py` — 純粋API契約

**Imports:** :2-7の `Counter`・`importlib`・`unittest`、:10-13の動的取得方式が既存。pytest関数とunittestが共存し、新frameworkは不要。

**Testing pattern**（:24-32）:

```python
counts = Counter(values)
original = counts.copy()
result = function(counts, maximum)
assert type(result) is Counter and result is not counts
assert dict(result) == expected
assert all(type(count) is int for count in result.values())
assert dict(counts) == dict(original)
result["independent"] += 1
assert dict(counts) == dict(original)
```

**適用:** :15-22のtable方式に最大長の境界一致・超過・None・空・全除外・大きいmaximum・実回数保持を固定辞書で並べる。:55-62の長さキー（a/bb/ccc、ss/s、e/é）を利用するが、ここは正規化済みキーを受ける試験。`ß` が `ss` になることと結合文字の抽出境界はCLI側で実証する。None/空もidentity assertと結果変更後の入力不変を省かない。

### 4. `tests/test_cli.py` — 実CLI・固定baseline・identity・変異

**Imports / runner:** :2-11の標準ライブラリ＋既存pytest、:561-565の `run_cli` がコピー元。

```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```

**入出力oracle:** :186-198のtracer方式で最初に `a bb ccc bb` / max2をtext `2\tbb\n1\ta\n` と固定JSON＋改行へ照合する。:2456-2473の `assert_min_length_rows` は固定rowsだけをserializeし製品selector/formatterを呼ばない。両形式・語/回数/順序/割合/改行・stdout/stderr/exitを同時照合する。

**未読保証 / help順序**（:2318-2336、抜粋）:

```python
read = Mock(side_effect=AssertionError("input must not be read"))
monkeypatch.setattr(FileSource, "read_text", read)
result = run_cli(*options)
```

```python
with pytest.raises(SystemExit) as exited:
    main(list(options))
assert exited.value.code == code
read.assert_not_called()
captured = capsys.readouterr()
assert (captured.out, captured.err) == (result.stdout, result.stderr)
```

subprocessへのmonkeypatch伝播を仮定しない。実CLIでstreams/exitを、direct mainでread回数を確認する。同版 `sys.executable` の方式を両指定runnerで実行する。:2339-2354,2387-2394のtableを最大長用へ展開し、0/-1を独立の下限試験、-1_0を単独/反復/両形式、helpと下限・abc・欠落を両順序で照合する。既存最小長の版差を最大長の仕様へ流用しない。

**help説明:** :202-225の幅20/40/80、ファイル名なし、実CLI＋direct main、read0、option説明部分を抽出する方式を使う。新optionの隣接見出しは実際の登録順に合わせる。最大長の6意味（用途/包含境界、整数1以上、casefold後Unicodeコードポイント、省略上限なし、完全名限定）を自身の説明で照合し、usage tokenだけで成功させない。6要素の数え方はCONTEXT D-08に従い用途と包含境界を別要素として確認する。

**Pipeline identityの必須移行**（:330-337,349-366、抜粋）:

```python
predecessors = {"exclude_counts": "count_words", "filter_min_count": "exclude_counts",
                "filter_max_count": "filter_min_count", "filter_by_length": "filter_max_count",
                "top_words": "filter_by_length"}
```

```python
assert args[0] is values[predecessors[name]]
```

```python
assert all(result is not prior for prior in values.values() if isinstance(prior, Counter))
```

| 既存試験・範囲 | 更新する接点 | 変えてはいけない照合 |
|---|---|---|
| `test_max_count_pipeline`:320-419 | expected/originals/predecessorsへ新関数、最大長引数、top前段identity、:415-416のcall list | :370-387の除外後分母・sort対象・共通formatter、:417-419の非破壊・入力bytes |
| `test_exclude_pipeline`:649-739 | :656-679のexpected/predecessors、None引数、:737-738のcall list | :702-719の分母8とsort後pairs、既存出力oracle |
| `test_min_length_full_pipeline`:2621-2736 | 新spyとmonkeypatch、:2688のtop内部calls、:2689のtop入力、:2734の末尾calls、最終Counter不変確認 | 元Counterと選択結果・分母12・固定割合 |

Noneでも新Counterなので、同値を理由に上記identity移行を省けない。新しい配線試験では最大長未指定/明示×percent有無×両形式、各段一回、非選択formatter未呼出し（:395-418）も確かめる。

**固定baseline fixture**（:14-29、抜粋）:

```python
for name in ("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py"):
    relative = "wordfreq/" + name
    result = subprocess.run(
        ["git", "show", "d1dca5c0a6d6c62fd1157b0b00c3993666a080e1:" + relative],
        cwd=ROOT, capture_output=True, timeout=10,
    )
    if result.returncode != 0:
        pytest.fail(f"Pinned prefeature source unavailable: {relative}: {result.stderr!r}")
```

**適用:** コピーするのは6tracked source限定・Git固定object・取得失敗時failの仕組み。旧fixtureのhashは最大回数追加前なので変更も転用もしない。最大長用に別fixtureを同ファイルへ追加し、研究が指定した追加前 `01868c4398b998b50a87d174fffe99bd16ca996e` をpinする。調査現在のHEADは `2c329f09a54a07deb4859a81f4524642e1105712` に進んでいるが、今回 `git diff --stat <固定hash> HEAD -- wordfreq tests pyproject.toml` は空で、固定objectは `commit` と確認済み。動くHEADへ置換しない。

:69-86の同じ `sys.executable` / 入力bytes保持 / stdout・exit比較 / usage以外の診断一致をコピーする。最大長省略時に最大回数指定も含む既存組合せ・Unicode・空・両形式を比較する。help/usageの追加だけが許容差。巨大な直積はwave-terminalへ分離し、件数を実装計画時に機械集計する。

**旧mutation anchorsの移行（削除・skip・期待値弱化不可）**:

| 定義箇所 | 現在のanchor | 維持する故障と検出先 |
|---|---|---|
| :150-157 `test_max_count_mutations` M2 | 最大回数→最小長→ `pairs = top_words(length_filtered_counts, args.top)` の3行block | 最大回数をtop後へ誤移動 → `test_max_count_composition` / `S24-filter-before-top` |
| :162-165 同M4 | `pairs = top_words(length_filtered_counts, args.top)` | 全候補word順から選択 → 同test / `S25-top-before-word` |
| :749-753 `test_exclude_integration_mutations` word-first | 同じ旧top行 | 選択集合変更 → `test_exclude_integration` |

新段階挿入と同時に新top行・blockへanchorを移す。M2の置換先でも最大長段階を保持し、最大回数だけを壊す意図を保つ。M4/word-firstも新top入力Counterをword順選択する故障へ更新する。anchor未発見assertだけの失敗は故障検出ではない。

parser変異は:1229の `if pending and arg_string.startswith("-") and (` → `test_exclude_parser`、:1231のfilename登録行を使うglobal-negative → `test_exclude_legacy_parser_boundaries`、:1234の `break_on_hyphens=False` → `test_exclude_help` を保持する。局所hook追加で壊す必要があれば、一意性と同じ故障意図を保って注入点を更新する。

**故障証拠の最強類例**（:104-106,129-140、抜粋）:

```python
assert old != new and original.count(old) == 1
mutated = original.replace(old, new)
ast.parse(mutated)
```

```python
assert result.returncode == expected_exit, result.stdout + result.stderr
assert cases and not evidence.findall(".//error") and not evidence.findall(".//skipped")
```

:115-140は同じcommand・node集合でfault exit1 / restored exit0、AssertionError、JUnit failures、復元一致を検査し、:141-142で実製品bytesを保持する。新8故障もこの方式を基準にし、起動障害・構文エラー・anchor欠落を検出成功に数えない。

## Shared Patterns

### 責務・データフローの固定

CLIが解析・I/O・終了・配線、aggregatorが純粋選別を所有する。入力→抽出/casefold→計数→指定語除外→percent時だけ分母→最小回数→最大回数→最小長→最大長→頻度top→表示sort→既存formatter。認証guard・DB・network・永続化・追加loggerは非適用で、新設しない。

正規化の維持境界 `wordfreq/tokenizer.py:23`:

```python
return (token.casefold() for token in tokenizer(text))
```

入力エラーの維持境界 `wordfreq/sources.py:19-22`:

```python
with open(self._path, "r", encoding="utf-8") as source:
    return source.read()
```

```python
except (OSError, UnicodeDecodeError) as error:
    raise InputError(f"{self._path}: {error}") from error
```

ここからCLIのInputError処理へ渡す。最大長<最小長でもread/復号失敗をexit1として隠さない。

### 出力形式・割合を作り直さない

`wordfreq/formatters.py:7-10` は整数 `divmod(count * 10000, total_count)` によるhalf-up、:16-20はpairsからjoin、:25-29はitemsからASCII JSON＋改行。空pairsならtext 0バイト / JSON `[]\n`、百分率の仮行を作らない。分母はCLIの除外後Counterからのみ取得し、最大長後に再計算しない。

### 固定oracleと8故障の対応

RESEARCHの31 Scenario台帳を全て後続test nodeへ対応付ける。以下は必須の具体期待値であり、新機能の試験済み宣言ではない。

| 故障 | 必須oracle |
|---|---|
| 境界一致を除外 | `a bb ccc bb` max2 → `2\tbb\n1\ta\n` |
| casefold前に判定 | `ß s SS` max1 → `1\ts\n`。ss合算2は残らない |
| top後に最大長 | `long long long z z b b a` max1/top2 → b2,z2 |
| sortが選択集合を変更 | `long long long long z z z b b a` max1/top2/word → b2,z3、aなし |
| 最大長後に分母 | 除外THE後の `long long long bb bb a`、各併用条件 → bb2の33.33%（分母6） |
| 0を正常空にする | 0と-1それぞれで下限文字列、stdout空、exit2、read0。両Python版 |
| 省略時有限上限 | longword2と固定baseline比較。注入した有限値を超える長さの語も用意 |
| help欠落 | 当該option説明の6意味・幅別token保持・既存説明。usageだけで通さない |

加えて `é e\u0301` max1のe1,é1順、全AND、逆転・空・入力失敗、既定top10/no-refill、整数桁数設定不変、全反復値の変換を固定oracle化する。

### 実行・証拠・一時物の境界

研究では両版の追加前suiteと既存変異成功が報告されているが、本マッピングは再実行していない。既存fullは30秒を超えるためquick成功と同一視しない。後続ではRESEARCHの指定Python3.12/3.14 runnerと環境をそのまま用い、全回帰はwave/phase gateに置く。`tmp_path` / `tmp_path_factory` のbasetempを `$TMPDIR` に固定し、子pytestもその配下へ置く。新機能の合格・人受入・公開をこの文書で宣言しない。

## No Analog Found

**ファイル単位の欠落: 0 / 4。** 全変更先に同じrole/data flowのtracked類例がある。

ただし「最大長actionだけで空白区切り `-1_0` を両版とも値へ分類する完成コード」は現製品にない。最も近いのは `WordfreqParser` の除外pending・親分類先行・action identity・finally復元（:41-69）。RESEARCH:155-183のprototypeを補助根拠にし、production hookへ合成した本番CLI/direct main試験で検証する。完成済み類例と偽らず、既存最小長の版差まで統一しない。

## Metadata

- **Phase:** 12 / REQ-22〜24 / FR-301〜303、AD-301〜304。
- **初期必読順:** `12-CONTEXT.md` → `12-RESEARCH.md` → 指定 `gsd-pattern-mapper.md` 全文。統合PRD（変更仕様・feature architectureを含む）も全文確認。
- **Project instructions discovery:** ルート `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills/`、`.agents/skills/` は今回の存在検査でも全てなし。存在しない規則は補わない。関連する `gsd-plan-phase` skillを確認したが、委譲範囲はpattern mapのみでありplan作成・遷移は行わない。
- **Analog search scope:** `wordfreq/aggregator.py`、`wordfreq/__main__.py`、`tests/test_aggregator.py`、`tests/test_cli.py`。同ファイル内で4つの強い類例を得て停止。
- **Files scanned:** 製品・試験・configは計8（類例4、維持境界4）。CONTEXT/RESEARCH/統合PRD/role/skillはこの数に含めない。
- **Tracked gate:** `git ls-files -- wordfreq tests pyproject.toml HERMES.md .hermes/HERMES.md .hermes/skills .agents/skills` により、全4類例および4維持境界の追跡を確認。ignored install/runtime mirrorを類例に使用していない。
- **Read discipline:** `tests/test_cli.py` は2795行。先にsearchで識別子・anchorを特定し、1-231、320-441、561-569、649-784、785-788、1215-1258、2290-2400、2456-2473、2621-2736を重複なしで読んだ。小さい製品/試験ファイルは各一回の全文read。
- **Snapshot:** 現HEAD `2c329f09a54a07deb4859a81f4524642e1105712`。研究baseline `01868c4398b998b50a87d174fffe99bd16ca996e` はcommitとして存在し、対象製品・試験・pyprojectのHEADとの差分は空。作業ツリーの同対象diffも空だった。
- **Pattern extraction date:** 2026-12-08（実行時刻観測 `2026-12-08T17:51:21+09:00`）。
- **変更範囲:** 本書のみ。既存のplanning等の作業差分に触れない。製品・試験・board・外部システムへの書込み、実装、commit、全suite再実行は行っていない。
- **Coverage:** 変更対象4、exact類例4、role-matchのみ0、ファイル単位類例なし0。局所最大長分類の新規性は上記に明記。人確認・未分類仮定・禁止flag・未確認事項を維持する。
