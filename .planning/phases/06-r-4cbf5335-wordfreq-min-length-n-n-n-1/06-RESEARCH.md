# Phase 06: wordfreq --min-length N — Research

**Researched:** 2026-12-06（`date -I` 実測）
**Domain:** Python ローカルCLI／Unicode正規化後の長さ選別／既存引数契約との統合
**Confidence:** MEDIUM（`query classify-confidence --provider websearch --verified` の返値。実コードと実験の出典は個別に記載）
**Status:** RESEARCH BLOCKED — 公開引数契約の衝突について依頼者判断が必要。実装・PLAN作成の許可ではない。

<user_constraints>
## User Constraints (from CONTEXT.md)

<!-- DATA_7d29ac81_START -->
## Implementation Decisions

### 長さ・集計・出力
- D-01: 字句抽出後 casefold 済みキーの Unicode 符号位置数 `len(word)` が N 以上なら残す。境界一致を残し、NFC・書記素・バイト数・字句規則変更をしない。`a bb ccc bb`、N=2 は bb:2, ccc:1。`ß s SS`、N=2 は ss:2。`é e\u0301`、N=1 は é と e を別々に数える。
- D-02: 既定値1、省略と明示1は従来と同じ出力・終了。`A a bb` は a:2, bb:1。text/JSON 両形式を守る。
- D-03: 長さ選別→既存 top 選択、頻度降順・同頻度は語の Unicode 符号位置昇順。`a a a bb bb ccc`、N=2, top=2 は bb:2, ccc:1。`cc bb a`、N=2, top=1 は bb:1。
- D-04: text の回数・タブ・語・改行、JSON の word/count 配列・順序・末尾改行を保持する（導入済み percent 使用時はその既存拡張を保持）。空入力・全除外は text 空、JSON `[]\n`、stderr 空、終了0。読み込み失敗は stdout 空、既存 stderr、終了1。

### 引数とヘルプ
- D-05: 既存 argparse に `--min-length`, `type=int`, `default=1`, `metavar="N"` の store 引数を追加。最後の有効値が1未満ならファイル取得前に `parser.error("--min-length must be >= 1")`。非整数 abc/2.5/2e0/0x2・欠落は引数エラー、stdout 空、stderr 通知、終了2。既存引数との複合エラー優先順は規定しない。
- D-06: Python 十進 int の規則で全角２、単一引数の空白付き ' 2'、+2、0_2 を受理する。重複時は各値を変換し、最後の値だけ下限検査。0→3 は3、3→0 は終了2、abc→3 は救済しない。途中欠落も救済しない。
- D-07: 差分仕様は一意な長い引数前方一致を受理し、本件のみなら `--min` と `--min-l` は `--min-length` 相当、別途 `--min-count` 導入済みなら `--min` は曖昧で終了2と規定している。完全名だけ永続互換を保証。現行 WordfreqParser が min-count の前方一致候補を除外する事実との整合は研究で確認する。仕様の上書きや既存機能の破壊を独断で決めない。
- D-08: ファイル名なし `--help` は用途・`--min-length N`・1以上の整数・既定1・casefold後の Unicode 符号位置数を stdout に説明し、stderr 空、終了0。

### 所有責務・既存機能
- D-09: aggregator 所有の純粋 `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` は検証済み1以上を受け、条件一致キーと元の回数を新 Counter に残し入力を変更しない。再正規化しない。count_words/top_words の公開契約は不変。CLI が取得・配線・標準ストリーム・終了を所有し、葉間依存を増やさない。
- D-10: sort/percent は新規追加しない。導入済みの場合のみ、sort は長さ除外・top 後に表示順適用、percent は選別前の全出現数を分母にする。`a a bb bb ccc`, N=2, top=1, percent は bb の2/5、表記は既存規則。未導入引数のエラー試験は未導入環境のみ適用。今回の実作業環境には両者と min-count が存在するため条件付き併用を照合する。
- D-11: 親AD-1〜4の配線/純粋部品、正規化済みstrと共通ペア、入力失敗分離、同期ローカル・呼出し単位状態を保持。標準ライブラリのみ、依存・DB・ネットワーク・認証・GUI・新入力/出力形式を追加しない。
- D-12: 利用者成果は未検証。試験実行前の計画を実装合格としない。PRD補足前提を維持できない時は依頼者確認が必要。

### Claude's Discretion
- 試験ファイル・関数分割、具体データの配置、計画のタスク分割。ただし上記仕様の意味は変えない。
- min-count と長さ選別の内部順序は全計数を保持し、両条件を top 前に満たす範囲で設計する。既存 min-count の引数契約は独断で変更しない。

## Deferred Ideas

選別関数の前提を破る直接利用への追加保証、sort/percent 新規実装、他機能の内部API拡張、大容量/ストリーミング保証、対応OS/Pythonや配布運用拡張、成果数値化は範囲外。
<!-- DATA_7d29ac81_END -->

上記は `06-CONTEXT.md:14-36,63-65` の原文転記。研究結果によって変更していない。[VERIFIED: .planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md:14-36,63-65]
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|---|---|---|
| REQ-12 | `r-4cbf5335/FR-101`：「CLI 利用者が `--min-length N` で、結果に残す単語の最小文字数を指定できる」 | 正規化済みCounterの非破壊選別、top前配線、全件分母、整数変換、引数衝突の停止条件を調査。前方一致の契約は未解決。 |
| REQ-13 | `r-4cbf5335/FR-102`：「CLI 利用者が `--help` で最小単語長の指定方法を確認できる」 | ファイル名なしhelp・入力未取得の既存試験パターンを利用し、用途・下限・既定・長さ単位の説明を追加する方針。 |

対応IDは `.planning/REQUIREMENTS.md:19-20,37-38` の `REQ-12` / `REQ-13`、説明原文は `_bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md:55-56`。Phase依存は ROADMAP の `**Depends on:** Phase 4`。STATEの `current_phase: 04` / `status: completed` は過去位置でありPhase06合格ではない。[VERIFIED: .planning/REQUIREMENTS.md:19-20,37-38; .planning/ROADMAP.md:56-64; .planning/STATE.md:3-5]
</phase_requirements>

## Summary

**Primary recommendation: まず公開引数契約の衝突を依頼者に戻し、回答と正本仕様の整合が取れるまで計画を確定しない。** 現行 `WordfreqParser` は `return [item for item in candidates if item[1] != "--min-count"]` として回数引数を前方一致候補から除外している。通常の `--min-length` 登録だけでは `--min 2` が長さ指定として成功し、D-07の「曖昧で終了2」に反する。既存の回数仕様は同じ入力を「未知のオプション」として拒否し、既存試験は `unrecognized arguments: --min 2` を要求する。同一呼出しの未知エラー保持と曖昧エラーは同時に満たせない。[VERIFIED: wordfreq/__main__.py:19-24; openspec/specs/minimum-word-count/spec.md:69-76; openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md:81-94; tests/test_cli.py:884-905; scratch/r-4cbf5335-parser-probe.py 実行]

それ以外の実装境界は明確。全計数を保ち、独立した長さ選別を既存の回数選別とともに上位選択より前へ配線する。表示順と割合は**既存機能**として保持する。現行CLIの `--sort` / `--percent` 登録と配線を開いて確認し、既存CLI試験は `413 passed, 3 subtests passed in 18.66s`、全体は `460 passed, 7 subtests passed in 18.43s` を観測した。これは追加前の回帰基線であって長さ機能の合格ではない。[VERIFIED: wordfreq/__main__.py:36-48,64-72; 本セッション pytest 出力]

## Architectural Responsibility Map

以下は既決の所有を今の実コードへ当てはめた推奨であり、ブロッカー解除後の計画に使う。親は `CLI のみが入力取得→字句抽出・正規化→計数→回数選別→上位選択→表示整列→整形→出力を配線する` と規定する。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:49-59; feature architecture:50-66]

| Capability | Primary Tier | Secondary Tier | Rationale |
|---|---|---|---|
| 長さ引数・ヘルプ・下限検査・省略形 | CLI / imperative shell | — | 引数と終了方針の単独所有。省略形は回答待ち。 |
| 字句抽出・casefold | functional core / tokenizer | — | 正規化規則を変更しない。 |
| 語長選別・回数選別 | functional core / aggregator | CLIが配線 | 新Counterで候補だけを限定し元計数を保持。 |
| 全件総数・頻度上位選択 | functional core / aggregator | CLIが配線 | 分母と選択済みペアを分離する。 |
| top後のword表示順 | CLI | — | aggregatorやformatterへsort引数を増やさない。 |
| text/JSON・百分率表記 | functional core / formatters | — | 受け取った同一ペアを順序保存する。 |
| 読取り・復号エラー | sources | CLIが通知・終了 | 計算層は標準ストリームを触らない。 |

## Project Constraints (from HERMES.md)

実ファイル存在検査で `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` はすべて `ABSENT`。したがって抽出できるローカルHERMES指示・プロジェクトskillはない。設定の `"claude_md_path": "./.hermes/HERMES.md"` は存在の証拠ではない。`query agent-skills gsd-phase-researcher --skills-only` は空、`graphify status` は `"disabled": true` であり、グラフの不存在・鮮度は断定しない。無効のため関係検索には使用しない。[VERIFIED: 本セッション存在検査・agent-skills・graphify 出力; .planning/config.json:65-66]

作業制約は依頼に従い `.planning` のみ変更、プローブはHermes scratch、既存差分を保持、現在枝のみ、push/PR/実装/PLAN/kanban操作を行わない。検査条件の原文は `Gitが認識する変更の許可先は .planning`。研究キャッシュは指定seamのproject tierに保存し、commit対象は本書のみとする。[VERIFIED: .argonauts-line/conditions.txt:1-6; ユーザー作業指示]

## Standard Stack

### Core / Supporting

| Component | Verified version / declaration | Purpose / prescription |
|---|---|---|
| Python | 実行 `Python 3.14.9` | 標準ライブラリのargparse、Counter、lenを使う。対応版全体の保証ではない。 |
| ローカルwordfreq | `version = "0.1.0"` | このリポジトリの製品。PyPI同名パッケージを導入しない。 |
| pytest | 実行 `pytest 9.2.0`、宣言 `dev = ["pytest"]` | 既存pytest/unittest混在試験をそのまま実行。 |
| ビルド | `requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"` | 既存宣言を保持。ビルド・インストールを本phaseの前提にしない。インストール版のsetuptoolsは未調査。 |
| 実行時依存 | `dependencies = []` | 新規依存不要。 |

[VERIFIED: pyproject.toml:1-14; 本セッション python3 --version / python3 -m pytest --version]

公式Python文書の表題は `Python 3.14.10 documentation` であり実行中の3.14.9と区別する。追従文書を根拠に更新しない。外部パッケージの最新版や公開日は今回採用しないため調査対象外。[CITED: https://docs.python.org/3.14/library/argparse.html]

### Alternatives considered

- argparseの置換・独自整数パーサ・全体 `allow_abbrev=False` を採用しない。D-05は `type=int`、既存回数引数は `type=ascii_integer` と異なるため共通化しない。既存の `--t` 等も維持する。[VERIFIED: CONTEXT.md:23-25; wordfreq/__main__.py:12-16,30-34; tests/test_cli.py:847-858,933-942]
- Unicode書記素ライブラリやNFC変換を追加しない。D-01の `len(word)` に従う。[VERIFIED: CONTEXT.md:17; tokenizer.py:6-18]

### Package Legitimacy Audit

**非適用：インストール推奨なし。** 標準ライブラリと導入済み試験基盤だけで今回のメタデータ／Unicode実験と全体試験が完了した。したがってregistry照会・legitimacy check・公開日確認の対象パッケージはない。未照会の外部パッケージをverifiedとして推奨していない。[VERIFIED: pyproject.toml:8-11; プローブおよび全体pytest実行]

## Architecture Patterns

### Conceptual data flow（計画用、未実装）

```text
argv → CLI parse / validate ── help → stdout / exit 0
             │               └ invalid → stderr / exit 2
             ▼
local UTF-8 file → read ── InputError → CLI stderr / exit 1
             ▼
extract → casefold → full counts ───────────────┐
             │                                 │ percent selected
             ▼                                 ▼
min-count filter → length filter → top pairs   full total
                                    │          │
                                    ▼          │
                           CLI display order   │
                                    └────┬─────┘
                                         ▼
                                  text / JSON → stdout
```

回数→長さの順を推奨するが順序自体は裁量。両方とも元の回数を保持したキー選別である限り同じ候補集合になる。**全件分母だけはどちらの選別前のcountsから取得する。** 既存の `total_count = total_words(counts) if args.percent else None` と `pairs = top_words(filtered_counts, args.top)` の意味を保つ。[VERIFIED: wordfreq/__main__.py:64-71; aggregator.py:11-23; CONTEXT.md:29-36]

### Component responsibilities / patterns

| Component | 計画時の変更範囲 | 変えない境界 |
|---|---|---|
| `wordfreq/__main__.py` | 通常store、最終下限検査、長さ選別配線。省略形の扱いは回答後のみ。 | ASCII回数変換、既存top/min-count優先順、sort/percent、入力失敗の分離。 |
| `wordfreq/aggregator.py` | `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` を追加。 | `count_words` / `top_words` の公開契約、非破壊回数選別。 |
| tokenizer / sources / formatters | 原則変更不要。既存契約に対する試験を追加。 | 再正規化・再取得・再選別を導入しない。 |
| 既存unit / CLI試験 | 長さのunit、実subprocess、入力未読ガードを追加。 | 既存回数エラー期待値を無断更新しない。 |

関数契約原文は `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]`、条件原文は `len(word) >= min_length`。現在の構造を再編成する必要はない。[VERIFIED: _bmad-output/initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md:54-60,92; wordfreq/aggregator.py:6-23]

## Critical Contract Conflict / Falsification Evidence

### 正本間の要求

<!-- DATA_a961ef04_START -->
既存の回数仕様：
- **WHEN** `--min 2` または `--min-c 2` を指定する
- **THEN** 未知のオプションとして入力読込前に標準エラー出力へ通知し、標準出力なし・終了コード2で終了する

新しい長さ仕様：
- **GIVEN** 別途 `--min-count` が導入済みである（本件では追加しない）
- **WHEN** `--min 2` を指定する
- **THEN** 標準出力は空、標準エラーに曖昧なオプションの引数エラーが出て、終了コードは 2 となる
<!-- DATA_a961ef04_END -->

[VERIFIED: openspec/specs/minimum-word-count/spec.md:74-76; openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md:91-94]

### 実験と反証

実行：`PYTHONDONTWRITEBYTECODE=1 python3 "$TMPDIR/r-4cbf5335-parser-probe.py"`。scratchのスクリプトは実コードの `build_parser()` に引数メタデータを**メモリ内のみ**追加し、ファイル読取り・製品コード変更・長さ選別の実装は行っていない。下限検査前のparse結果と最終CLI結果を混同しない。[VERIFIED: scratch/r-4cbf5335-parser-probe.py; 実行出力]

<!-- DATA_4610bcda_START -->
```text
baseline ['--min', '2'] exit= 2 namespace= None stdout= '' last_stderr= ['wordfreq: error: unrecognized arguments: --min 2']
current subclass candidates: ['--min-length']
base argparse candidates: ['--min-count', '--min-length']
ordinary registration ['--min', '2'] exit= 0 namespace= {'filename': 'unused', 'top': 10, 'format': 'text', 'min_count': 1, 'sort': 'count', 'percent': False, 'min_length': 2} stdout= '' last_stderr= []
FAIL locked D-07: expected exit=2 and ambiguous option; observed exit=0, min_length=2
base-candidate diagnostic experiment ['--min', '2'] exit= 2 namespace= None stdout= '' last_stderr= ['wordfreq: error: ambiguous option: --min could match --min-count, --min-length']
base-candidate diagnostic experiment ['--min-c', '2'] exit= 0 namespace= {'filename': 'unused', 'top': 10, 'format': 'text', 'min_count': 2, 'sort': 'count', 'percent': False, 'min_length': 1} stdout= '' last_stderr= []
global abbreviation disabling experiment ['--t', '2'] exit= 2 namespace= None stdout= '' last_stderr= ['wordfreq: error: unrecognized arguments: --t 2']
```
<!-- DATA_4610bcda_END -->

この失敗は対象パーサへ直接帰属する。「単純追加で成立する」は反証された。候補除外を単に消すと回数省略形を受理して旧契約違反。全省略禁止は既存top等の互換性違反。仮に `--min` だけ曖昧通知にする実装が技術的に書けても、既存の未知通知契約と試験を変更する**仕様判断**であり無断採用不可。ブロッカーは実装不可能性一般ではなく、ロック済み両契約の無変更同時成立が不可能な点。[VERIFIED: 上記プローブ; tests/test_cli.py:891-905,933-942; CONTEXT.md:25,36]

### 条件付きsort/percentは衝突ではない

現在の `--sort` は `choices=["count", "word"]`、`--percent` は `action="store_true"`。top後sortと元counts由来の分母は既存実装でありD-10の導入済み分岐が適用される。PRDのseedにある「未実装」を理由に削除したり、未対応引数エラーをこの環境で期待したりしない。親も古い未実装記述を来歴と位置付けている。[VERIFIED: wordfreq/__main__.py:36-48,64-71; _bmad-output/product/architecture-product/architecture-product.md:34-37,73-95; minimum-word-length/spec.md:134-152]

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---|---|---|---|
| 長さの整数表記 | ASCII専用の新変換・base自動判定 | 長さ引数のみ `type=int` | 全角・空白・符号・下線を既決どおり扱う。 |
| 重複・値欠落 | argv先読みや救済 | argparse通常store + parse後の最終値下限検査 | 各変換はparse時、下限だけ最終値で判断。 |
| Unicode長 | bytes長・書記素分割・NFC | casefold済みキーの `len(word)` | 現行tokenizerの意味を変えない。 |
| 出力・割合 | 長さ専用formatter、float再計算 | 既存formatterと全件total | JSON型・末尾ゼロ・half-up規則を守る。 |
| 上位選択 | 最初にtop後に短い語を削除 | 既存topの前に候補選別 | 短い高頻度語に枠を消費させない。 |

根拠：`type=int` / `default=1` / `metavar="N"` はfeature AD-101、`len(word) >= min_length` はAD-102、百分率実装は `q, r = divmod(count * 10000, total_count)` と `if 2 * r >= total_count:`。[VERIFIED: feature architecture:54-60; wordfreq/formatters.py:5-10; aggregator.py:21-23] PythonのintはUnicode十進数字・空白・符号・下線と既定base10を明記する。[CITED: https://docs.python.org/3.14/library/functions.html#int]

## Common Pitfalls

1. **標準argparseと独自候補除外を混同する。** 原因：登録された文字列と実際の候補集合が異なる。予防：D-07を通常登録で満たせると決めず実パーサで実験する。警告：`--min` が終了0、または除外撤去で `--min-c` が成功する。[VERIFIED: __main__.py:19-24; scratch probe]
2. **min-countのASCII規則を長さにも適用する。** 原因：同種の閾値なので変換器を共用する。予防：長さは `type=int`、回数は `type=ascii_integer` のまま。全角・`+2`・空白・`0_2` の各受理を独立試験する。[VERIFIED: __main__.py:12-16,33; CONTEXT.md:23-24; scratch probe]
3. **正規化前長・NFCを導入する。** 原因：入力字形と集計キーを混同。予防：既存tokenizerの出力キーをそのまま使う。実測は `ß s SS` → `[('ss', 2), ('s', 1), ('ss', 2)]`、分解アクセント入力では `[('é', 1), ('e', 1)]`（括弧はキーと長さ）。[VERIFIED: tokenizer.py:6-18; scratch probe] casefoldが `ß` を `ss` にすることは公式記載にもある。[CITED: https://docs.python.org/3.14/library/stdtypes.html#str.casefold]
4. **分母を候補や表示行から再計算する。** 原因：filtered_countsを全件として使う。予防：現在の `total_words(counts)` 呼出しを選別前に保持、両フィルタ・top後sort・両形式の併用を試験する。[VERIFIED: __main__.py:64-71; aggregator.py:11-18; tests/test_cli.py:751-762]
5. **parse時点で下限検査する。** 原因：型変換器に範囲条件を混ぜる。予防：通常int変換に限定し、成功後だけ最後の値を検査する。実験で `0 → 3` は最終3、`3 → 0` はparse最終0、`abc → 3` はparse終了2。後者の0を拒否するのは今後CLIが持つ責務。[VERIFIED: scratch probe; CONTEXT.md:23-24]
6. **既存pipeline試験のidentityを壊す。** 原因：`MinCountPipelineTests` は回数選別の返却オブジェクトがそのままtopへ渡ることを `self.assertIs(counts, values["filtered"])` と検査する。新しい非破壊長さ段階を挿入すればidentityは変わる。予防：承認後の計画ではこの試験を両段階を追跡する意味検査へ拡張し、旧回数選別や元counts保持を削除しない。引数診断の仕様変更とは区別する。[VERIFIED: tests/test_cli.py:765-809; CONTEXT.md:29,36]
7. **整数桁数制限を独断解除する。** intの文書は変換長制限とValueErrorを記載する。今回はPython int規則を使う既決であり無制限保証を追加しない。独自巨大整数・上限の新仕様を研究だけで決めない。[CITED: https://docs.python.org/3.14/library/functions.html#int; VERIFIED: CONTEXT.md:23-24,65]

## Code Examples

以下は**既存コードの検証済み引用**であって最小長の実装ではない。

### 非破壊Counter選別の既存パターン

<!-- DATA_83db16f9_START -->
```python
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})
```
<!-- DATA_83db16f9_END -->

[VERIFIED: wordfreq/aggregator.py:16-18] 長さ部品も別Counter・元回数保持という形を使う。条件は既決の `len(word) >= min_length` とし、既存関数を改名・一般化しない。[VERIFIED: feature architecture:60]

### 読取り前検査・分母保持の既存パターン

<!-- DATA_f528b09c_START -->
```python
if args.top < 1:
    parser.error("--top must be >= 1")
if args.min_count < 1:
    parser.error("--min-count must be >= 1")
```
```python
counts = count_words(iter_tokens(text))
total_count = total_words(counts) if args.percent else None
filtered_counts = filter_min_count(counts, args.min_count)
pairs = top_words(filtered_counts, args.top)
```
<!-- DATA_f528b09c_END -->

[VERIFIED: wordfreq/__main__.py:55-58,64-67] 追加下限は `parser.error("--min-length must be >= 1")` を入力取得前に行う。既存top/min-count間の順序は変えない。長さとの複合エラーの新しい優先順は固定しない。[VERIFIED: feature architecture:54; CONTEXT.md:23; minimum-word-count/spec.md:101-129]

## Assumptions Log

技術判断を training-only の `[ASSUMED]` に依存して固定した箇所はない。ブロッカーは未知のAPI仕様ではなく開いた正本同士の衝突。PRD補足の既承認性は本研究で増補しない。PRD原文は「依頼者による単位の明示承認ではない」「依頼者の追加指定ではない」「いずれかの前提を維持できないと判明した場合は、依頼者に確認して本書を更新する」。CONTEXTのロックを研究担当の権限で承認済み回答に変換しない。[VERIFIED: _bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md:89-91; CONTEXT.md:31-32]

## Open Questions

### Q-06-01: 省略形の衝突 — REQUIRED HUMAN DECISION

**研究で新規検出した問い（既存の公式設問の転載ではない）：**
`--min-count` 導入済み環境の `--min 2` について、既存仕様の「未知のオプション」と新しい長さ仕様の「曖昧なオプション」のどちらを維持し、どの正本の変更を承認しますか。

**source.question:** 既存入力中にこの衝突についての公式質問文は見つからない。PRDの `Open questions` は見出し・空表のみ、architecture末尾は「新たな仮定、依頼者判断を要する未決、親の不変条件との衝突はない」とする。これは実コード照合で反証されたため未決を報告する。[VERIFIED: feature PRD:93-96; feature architecture:114-116; 本書Critical Contract Conflict]

**source.options:** `[]`（公式の選択肢・推奨番号は与えられていない。順序付きメニューや推奨回答を創作しない。）.argonauts-lineのreviewは修正案のデータであり依頼者の回答ではなく、assumptionsも `[]`。[VERIFIED: .argonauts-line/review.json:1-30; .argonauts-line/assumptions.json:1]

**Source of conflict:** `openspec/specs/minimum-word-count/spec.md:69-76` と `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md:81-94`。上のCritical Contract Conflictに原文を原順序で保存した。依頼者または親担当が公式設問・選択肢を提示した場合、後続担当はその文言・順序・出典をそのまま提示し、自動選択しない。

**Awaiting:** 依頼者の範囲判断と、承認された変更の正本／CONTEXTへの反映。`--min-c` は完全形限定を維持するのか、`--min-l` の受理は維持するのか、`--min` 診断変更の互換性をどこまで許容するのかを含め整合させる。特殊処理で曖昧エラーだけを生成しても承認の代わりにならない。既存スキャンの `"detected": false` もこの手動発見の解決証拠ではない。[VERIFIED: query assumption-delta scan 06 出力; CONTEXT.md:25,36]

## Environment Availability

| Dependency | Required by | Available / version | Fallback |
|---|---|---|---|
| Python runtime | CLIと試験 | `Python 3.14.9` | 現環境で実行成功。別環境の保証はしない。 |
| pytest | unit / subprocess / monkeypatch | `pytest 9.2.0` | 導入済みを使い追加インストールしない。 |
| 外部サービス／DB／認証 | なし | 対象外 | 導入しない。 |
| Context7 CLI | 文書参照のみ | `command -v ctx7` はパスを返さない | 指定seamのwebsearchと公式URL抽出を実行済み。 |

[VERIFIED: 本セッション availability / pytest / probe 出力; pyproject.toml:8-11; CONTEXT.md:31]

製品実行に追加の外部依存はない。調査用Node/GSDは `query init.phase-op 06` 等を実行済みだが製品依存に加えない。パッケージマネージャ・Docker・ネットワークサービスを実装前提にしない。知識グラフはdisabledのため代替は直接ソース読取り。[VERIFIED: init / graphify 出力; __main__.py:2-9; CONTEXT.md:31]

## Validation Architecture

`"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"` を確認したため検証・security節を省略しない。[VERIFIED: .planning/config.json:21-25,50-52]

### Test Framework / commands

- Frameworkは既存 `pytest 9.2.0`。pytest関数と `unittest.TestCase` が混在。root一覧にpytest.ini等はなく、pyproject全文にもpytest設定節はない。新framework/configの導入は不要。[VERIFIED: pyproject.toml:1-14; tests/test_cli.py:10-25; tests/test_aggregator.py:5-10; rootディレクトリ一覧; pytest --version]
- 実行cwd：`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4cbf5335/work`（セッション `pwd` 実測）。以下はここから実行する。

```bash
# CLI quick / per-task（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-4cbf5335-research-cli" -q tests/test_cli.py
# Full / wave / phase（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-4cbf5335-research-full" -q .
```

実測 quick `413 passed, 3 subtests passed in 18.66s`、full `460 passed, 7 subtests passed in 18.43s`。30秒以内は今回の基線実測であり、追加後の保証ではない。`PYTHONDONTWRITEBYTECODE=1`・`-p no:cacheprovider`・scratchのbasetempを保ち、製品ディレクトリのpycache・pytest cache書込みを避ける。既存CLIテストの隔離repoはscratch配下で生成される。[VERIFIED: 本セッションpytest出力; tests/test_cli.py:369-401]

### Requirements → behavior → test map

下表のコマンドは上記quickまたはfullを使う。未実装の関数名・test node名を実在すると偽らず、追加ケースはWave0とする。長さの全ケースを追加後、単独unit実行には同じpytestオプションで `tests/test_aggregator.py` を指定できる。[VERIFIED: tests/test_aggregator.py:1-99; tests/test_cli.py:1-965; minimum-word-length/spec.md:9-152]

| Req | Behavior | Test type | Command | Existing / Wave0 |
|---|---|---|---|---|
| REQ-12 | 境界一致、元Counter非破壊、新Counter、元回数・空・既定1 | unit | full | aggregator試験ファイル既存、長さ専用ケースはWave0 |
| REQ-12 | casefold後長、`ß s SS`、NFCなし `é e\u0301` | unit + CLI | quick / full | tokenizerパターン既存、長さケースWave0 |
| REQ-12 | 省略と明示1、text/JSON、既存min-count/sort/percent | CLI regression matrix | quick | `test_min_count_compatibility` を参考、長さ直積Wave0 |
| REQ-12 | 長さ除外→top、短い高頻度語、同頻度語、既定件数 | subprocess integration | quick | `test_min_count_outputs` 等既存、長さケースWave0 |
| REQ-12 | 空入力・全除外・句読点入力、両形式、percentありでも空正常 | subprocess integration | quick | 空基線既存、長さ全除外Wave0 |
| REQ-12 | sortは上位選択後、percent分母は両選別前、min-countと併用 | integration + pipeline spy | quick | `test_min_count_percent_denominator` / `test_min_count_sort_word` / `MinCountPipelineTests` 既存、長さ対応Wave0 |
| REQ-12 | 0/-1・非整数abc/2.5/2e0/0x2・欠落・未読検査 | CLI + monkeypatch read guard | quick | `assert_min_count_no_read` パターン既存、長さケースWave0 |
| REQ-12 | 全角・空白単一引数・+2・0_2、等号形式、重複0→3／3→0／abc→3／途中欠落 | parser + CLI | quick | 長さケースWave0、parse-only probeは受入試験の代わりでない |
| REQ-12 | 完全名・`--min-l`・`--min`衝突・`--min-c`拒否・既存省略 | parser + CLI regression | quick | 旧契約の試験既存、新しい期待値は回答待ちBLOCKED |
| REQ-12 | 有効値と入力不存在／UTF-8失敗は終了1、stdout空、既存通知 | subprocess integration | quick | `test_min_count_input_errors` 等既存、長さ併用Wave0 |
| REQ-13 | ファイルなしhelp、用途・`--min-length N`・1以上・既定1・casefold後符号位置数、stderr空、終了0、未読 | subprocess + monkeypatch | quick | `MinCountHelpTests` / `test_sort_help_contract` 既存、長さhelpケースWave0 |

### Sampling / Wave0

- Per task commit：quick。aggregator単独時は対象unitも実行し、その後CLI quickを通す。
- Per wave：full。Phase gate：full greenと全要求対応を確認してから `/gsd-verify-work`。今回のbaseline greenだけで通過しない。
- Wave0：frameworkやfixtureファイルの新設は不要。既存の `tests/test_aggregator.py` / `tests/test_cli.py` に長さ専用ケースを追加し、pipeline identity試験を拡張するタスクが必要。ブロッカー解除まで省略形の新期待値をロックしない。[VERIFIED: 上記実行; tests/test_cli.py:765-809; CONTEXT.md:32,35-36]
- help/エラー文の人による明瞭性確認と利用者成果の検証は機械試験から分離する。親は人の受入待ちを維持している。[VERIFIED: _bmad-output/product/prd/prd-product.md:108-112; CONTEXT.md:32]

## Security Domain

### ASVS applicability

ASVS公式はWebアプリの技術的セキュリティ検証基準である。本製品にWeb基盤を導入せず、設計上の対応観点としてのみ使う。**ASVS 5.0.0** の番号を明記し、旧テンプレートの `V2 Authentication` 等を混用しない。公式の5.0.0公開日は `30 May 2025`。[CITED: https://owasp.org/www-project-application-security-verification-standard/; https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en]

| ASVS 5.0 category | Applies | Local control / reason |
|---|---|---|
| V2 Validation and Business Logic | 適用観点あり | 2.2.1の型・範囲検査、2.3.1の処理順。CLI int変換→最終下限→read、選別→top→sortを試験。 |
| V5 File Handling | 限定 | 単一ローカル入力のOS権限とUTF-8失敗境界を保持。Web uploadを追加しない。 |
| V6 Authentication / V7 Session Management / V8 Authorization | 新規制御は対象外 | OS実行ユーザーの権限に従い、アプリ認証・session・roleを作らない。 |
| V11 Cryptography / V12 Secure Communication | 対象外 | 新規秘密・通信・暗号処理を要求しない。 |
| V16 Security Logging and Error Handling | 限定 | 引数・入力失敗のstdout/stderr分離、tracebackなしの既存試験を保持。監査基盤追加なし。 |

分類名の根拠：[CITED: https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en; https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md] ローカル適用根拠：[VERIFIED: wordfreq/__main__.py:52-73; sources.py:13-22; _bmad-output/product/architecture-product/architecture-product.md:61-71]

### STRIDE / mitigations

| Pattern | STRIDE | Standard mitigation / boundary |
|---|---|---|
| 不正閾値で入力副作用へ到達 | Tampering | argparse型検査とread前範囲検査、read mockのassert_not_called。 |
| CLIパラメータをOSコマンドとして評価する拡張 | Elevation of Privilege / Tampering | 現行の直接ファイルopenを保持。shell/evalを製品に追加しない。 |
| 入力失敗なのに正常集計を出す | Information Disclosure / Integrity | InputError経路でstdoutを出さない、stderrと終了をCLIが所有。 |
| 巨大入力によるメモリ・CPU使用 | Denial of Service | 現行は全読込み・全件ソート。新規ストリーミング保証やintガード解除を追加しない。残余リスクを保持。 |
| 分母の破壊や選別順序変更 | Tampering / Integrity | 非破壊Counter、分母保持、pipelineと出力の両面検証。 |

これは本phaseの脅威モデル推奨であり既存に侵害があるという主張ではない。直接読取りは `with open(self._path, "r", encoding="utf-8")`、全件順位は `return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]`、入力失敗捕捉は `except (OSError, UnicodeDecodeError) as error:`。[VERIFIED: sources.py:17-22; aggregator.py:21-23; CONTEXT.md:31,65]

## Sources

### Primary local sources（このセッションで本文を開いたもの）

- `06-CONTEXT.md:14-36,63-65` — ロック、裁量、範囲外。
- `.planning/REQUIREMENTS.md:19-20,37-38`、`ROADMAP.md:56-64`、`STATE.md:1-14`、`config.json:1-80` — 対象と設定。
- `.planning/argonauts/r-4cbf5335-prd.md:1-374` — PRD/OpenSpec/architecture全統合入力。
- `_bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md:1-96`、feature architecture `:1-116`、`openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md:1-152` — 正本との突合。
- `openspec/specs/minimum-word-count/spec.md:69-76,101-143` — 完全形・未知引数・既存順序。
- `_bmad-output/product/prd/prd-product.md:56-112`、親architecture `:49-95,155-170` — 導入済み機能と不変条件。
- `wordfreq/__main__.py:1-77`、`aggregator.py:1-23`、`tokenizer.py:1-18`、`formatters.py:1-29`、`sources.py:1-22`、`pyproject.toml:1-14` — 実装と依存宣言。
- `tests/test_cli.py:1-965`、`tests/test_aggregator.py:1-99` — 試験基盤・回帰契約・pipeline identity。
- `.argonauts-line/request.md:1`、`conditions.txt:1-7`、`review.json:1-30`、`assumptions.json:1` — 依頼境界・未承認のreviewデータ。

### Official documentation（MEDIUM: seam判定）

- https://docs.python.org/3.14/library/argparse.html#allow-abbrev — 標準argparseの前方一致。取得表題3.14.10。
- https://docs.python.org/3.14/library/functions.html#int — 十進変換表記・変換長制限。
- https://docs.python.org/3.14/library/stdtypes.html#str.casefold — Unicodeキーとß→ss。
- https://docs.python.org/3.14/library/collections.html#collections.Counter — 標準Counter。
- https://owasp.org/www-project-application-security-verification-standard/ — ASVS範囲・安定版。
- https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en — version固定のカテゴリ名。
- https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md — 入力検証・順序制御。

### Tool provenance / research protocol

- scratch JSON `r-4cbf5335-research-plan.json` は `ecosystem: pypi` とconfigの検索可否を設定。`query research-plan --input` は全項目cache miss・provider `websearch` を返したため各検索を実行し、公式URLの本文を追加取得した。
- `classify-confidence --provider websearch` は `LOW`、`--verified` 付きは `MEDIUM`。`webfetch` は未認識provider相当で `LOW`。公式突合済みwebsearchの `MEDIUM` を採用し、HIGHへ手動昇格しない。
- `research-store put` を `--source web --provider websearch --confidence MEDIUM --kind docs` で実行。キーは `cdee8bd78349df0c27d3e0c9eaf0f438a0d66acab9886fbcebccedef46b93c39`、`f3fb91a74650ce8de01b7f532f64d7a7f61aace595e3e951ef5f915c4e1e10a9`、`8bc2e595d63c357ce298c0fb4107bbe2fa0482962174b255c1291f12c9f3620e`。project cacheに保存し、他profileの技能・設定を更新していない。
- scratch probe `r-4cbf5335-parser-probe.py`：通常登録・基底候補・省略全無効の反例とUnicode/int変換を実行。製品の新機能は実装していない。

[VERIFIED: 本セッション query research-plan / classify-confidence / research-store / probe 出力]

## Metadata

| Area | Confidence | Reason |
|---|---|---|
| Standard stack | MEDIUM | seamの取得tier。ローカル版・依存宣言・既存実行を実測。 |
| Architecture | MEDIUM | 親・feature・現コードを突合。引数契約だけBLOCKED。 |
| Pitfalls / conflict | MEDIUM | 反証プローブと正本・既存試験の複数根拠。 |
| Validation | MEDIUM | quick/fullとも実行済み。新機能の試験は未追加。 |
| Security mapping | MEDIUM | ASVS5公式分類とローカル境界を分けた。認証等を追加しない。 |

**Research date:** 2026-12-06。[VERIFIED: date -I]
**Valid until:** 依頼者判断による契約変更、または現行コード／CONTEXT更新まで。ブロッカー解除時には省略形・既存試験・pipeline配線を再照合する。期限を理由に衝突を解決済みとしない。
**Missed-risk review:** int巨大桁の新保証、pipeline identity、等号省略形、help先着、min-count ASCII契約、filter前分母、未導入seed、過去STATEの完了表示、人の受入未済を区別した。rename/refactor/migrationではなく機能追加のためRuntime State Inventoryは非適用。
**Readiness:** NOT READY FOR PLANNING。調査文書は作成済みだが、Q-06-01の依頼者判断なしにPLAN確定・実装へ進まない。
