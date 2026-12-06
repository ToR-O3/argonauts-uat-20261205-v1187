# Phase 01: wordfreq 割合表示 — Research

**Researched:** 2026-12-05 JST（実時計確認）
**Domain:** ローカル Python CLI、整数による百分率整形、互換性試験
**Confidence:** LOW（公式 fetch fallback に対する confidence seam の結果。実測・確定設計を否定する意味ではない）

<user_constraints>
## User Constraints (from CONTEXT.md)

以下は CONTEXT.md の固定決定・裁量・延期事項の原文。出典: [VERIFIED: .planning/phases/01-r-bf01ce20-wordfreq-text-json/01-CONTEXT.md:14-42,79-81]

<!-- DATA_b1b8c8ba_START -->
## Implementation Decisions

### CLI・両形式（REQ-01 / REQ-02）
- `--percent` は argparse の `store_true`、既定無効。重複は1回と同じ。一意な省略形 `--perc`・`--p` も受け付ける。値指定 `--percent=true` は入力取得前に stdout 空・stderr 診断・終了2。`--help` との優先順は左からとする。
- 分母は上位件数への絞込み前の全単語の回数総和。分子は各表示語の回数。100倍した百分率を小数点以下2桁に四捨五入し、中間は大きい側へ丸める。合計100への補正はしない。回答済みの OQ-101・OQ-102 は再質問しない。
- text は `回数\t単語\t百分率%\n`、列名・集計行なし。json は既存の `word`、`count` に続けて文字列 `percent` を追加し、%なし・ASCIIの小数点以下2桁固定とする。既存の語・回数の型、順序、ASCIIエスケープ、末尾改行を維持する。
- 空結果は指定の有無によらず text 空文字列、json `[]\n`、stderr 空、終了0。ゼロ除算・仮の行を作らない。

### 互換性（RULE-101 / REQ-04）
- 未指定時は両形式とも現行出力に文字列単位で一致し、項目を増やさない。抽出・casefold 正規化・集計・top・頻度降順/同頻度語昇順は変更しない。
- 入力失敗は stdout 空・stderr 診断・終了1。既存引数エラーは入力取得前に終了2。`--top 0` の `--top must be >= 1`、`--format xml` の `invalid choice: 'xml'` を維持する（usage の追加選択肢記載を除く）。

### ヘルプ（REQ-03）
- `--help` は値なし・既定無効、全単語分母の百分率、2桁四捨五入、text の%付き追加列、json の%なし文字列 `percent` を説明する。入力なしで stdout ヘルプ・stderr 空・終了0。`--percent=true --help` は終了2、`--help --percent=true` は通常ヘルプで終了0。

### 自動試験（REQ-04）
- 単体とサブプロセス試験で厳密な期待値を確認する。両形式の指定あり/なし、top に依存しない分母、1/32→3.13、201/20000→1.01、1/3→33.33、末尾ゼロ・型・合計非補正・空結果、正規化/同頻度順、重複・省略形・等号値・ヘルプ順、既存引数/入力失敗を網羅する。出力の存在だけでは合格にしない。

### 設計契約（AD-1〜AD-4 / AD-101 / AD-102）
- CLI が配線・I/O・終了、aggregator が計数・順位・全件総数、formatters が文字列化を所有する。葉同士や葉から CLI への依存を追加しない。
- `total_words(counts: Counter[str]) -> int` が全件総和を変更せず返す（空は0）。一度計数した同じ counts から総数と上位 pairs を得て、その間 counts を変更しない。
- 共通 pairs は既存 `list[tuple[str, int]]` の語・回数・順序を維持する。formatter は再集計・再選別・再ソートしない。
- formatter 入口は `format_text(pairs, *, total_count: int | None = None) -> str` と `format_json(pairs, *, total_count: int | None = None) -> str`。None は割合なし、非負整数はあり。CLI が非空 pairs に正かつ各回数以上の総数を渡す。空 pairs は計算しない。一引数呼出しを維持する。
- formatters 内の単一純粋 helper で `q, r = divmod(c * 10000, t)`、`2*r >= t` なら q を1増やし、q//100 と q%100 から2桁固定文字列を生成する。float や偶数丸めは使わない。
- 実行時は標準ライブラリのみ。新規データモデル、パッケージ、外部依存、DB、ネットワーク、共有キャッシュ、永続状態を追加しない。親のローカル単一同期プロセスを継承する。

### Claude's Discretion
- 内部 helper の名前、局所変数、試験の配置・パラメータ化、計画の分割は上記契約内で決める。
- CLI から渡らない不整合値への防御の追加保証は今回定義しない。
<!-- DATA_b1b8c8ba_END -->

<!-- DATA_8b00aae5_START -->
## Deferred Ideas

抽出・正規化、集計、選別、並び順、入力元拡張、新形式、分母/桁数の実行時切替、外部サービス、非同期化、大容量/ストリーミング/出力書込み失敗の追加保証、配布と対応環境保証は範囲外。利用者成果指標の目標値は設定しない。
<!-- DATA_8b00aae5_END -->
</user_constraints>

## Summary

採るべき計画は、既存の純粋計算部と CLI の境界を保った小さな追加である。設計の原文は「CLI が割合指定時だけ、この総数を両 formatter へ渡す」「第一引数の語・回数・順序と既存の一引数呼出しを維持する」。全件 Counter を一度保持し、総数と既存上位 pairs を分けて渡す。分母や桁数を再選定する工程ではない。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:50-60]

現物の CLI はまだ `pairs = top_words(count_words(iter_tokens(text)), args.top)` で計数結果を直接消費する。計画上の変更点はこの配線、総数 API、両 formatter のオプション引数、ヘルプ、自動試験。既存の sources/tokenizer を変更する必要は設計から生じない。責務マップを以下に先に固定し、その後に API・丸め・失敗境界を調査した。[VERIFIED: wordfreq/__main__.py:19-32] [VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:27-60]

実機 Python 3.14.9 / pytest 9.2.0 で既存全試験は `43 passed in 0.84s`。独立 parser probe は省略形・重複・等号値拒否・ヘルプ順を満たした。整数式は両中間値を期待どおりに丸め、float 表記は実際に誤った。製品へ百分率機能は実装していない。詳細な実行結果は Validation Architecture に記す。

**Primary recommendation:** 一引数 formatter の旧経路を保ち、単一の整数 helper と同一 Counter の全件総数を接続する。text/json をまとめた最小の縦切り試験の後、境界・失敗・互換性を拡張する（計画分割の提案であり固定決定ではない）。

## Architectural Responsibility Map

根拠となる固定値は `AD-1`、`AD-2`、`AD-3`、`AD-4`、`AD-101`、`AD-102`。以下はローカル CLI 内の責務であり、ブラウザ/API/DB 階層を追加しない。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:37-68]

| 能力 | Primary Tier | Secondary Tier | 配置理由・確認点 |
|---|---|---|---|
| 引数、ヘルプ、終了 | CLI / imperative shell | argparse | parse/既存 top 検証を入力取得より前に維持 |
| 入力・復号 | sources | CLI の InputError 捕捉 | 新機能で入力境界を変えない |
| 抽出・casefold | tokenizer | — | 既存の正規化をそのまま利用 |
| 全件計数・総数・順位 | aggregator | CLI の配線 | 同じ Counter を変更せず総数と pairs を得る |
| 正確な割合文字列・両形式 | formatters / functional core | CLI が総数を渡す | 単一 helper、再集計や再ソートは禁止 |
| 厳密な受入動作 | pytest の単体試験 | subprocess 統合試験 | 返却文字列と stdout/stderr/終了を分離検証 |

<phase_requirements>
## Phase Requirements

REQ 対応の原文は `REQ-01: r-bf01ce20/FR-101`、`REQ-02: r-bf01ce20/FR-102`、`REQ-03: r-bf01ce20/FR-103`、`REQ-04: r-bf01ce20/FR-104`（Markdown の装飾を除く識別子を引用）。[VERIFIED: .planning/REQUIREMENTS.md:5-8]

| ID | Description | Research Support |
|---|---|---|
| REQ-01 | 「CLI利用者が、text 形式で割合表示を選択できる」 | 全件総数、整数式、text 第3列、parser 実測、厳密文字列試験 |
| REQ-02 | 「CLI利用者が、json 形式で割合表示を選択できる」 | 同じ helper、既存キー後の文字列、ASCII/改行・型試験 |
| REQ-03 | 「CLI利用者が、`--help` で割合表示の使い方を確認できる」 | store_true、説明事項、help 内の %%、左右順 probe |
| REQ-04 | 「開発担当者が、追加した試験で割合表示と既存出力の互換性を確認できる」 | 全既存試験実行、Wave 0、不変性・失敗・互換性マトリクス |

説明原文: [VERIFIED: _bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md:55-64]。横断規則の原文は「RULE-101: 割合表示を指定しない時は、text・json とも現行と同じ出力を保つ。」[VERIFIED: _bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md:62-66]
</phase_requirements>

## Project Constraints (from HERMES.md)

- 本セッションの直接 read ではルート HERMES.md と .hermes/HERMES.md はともに `File not found`。これはその二つの対象パスでの発見結果であり、一般的な不存在や互換性の証明には使わない。
- .hermes/skills と .agents/skills も直接 read は `File not found`。`query agent-skills gsd-phase-researcher --skills-only` は成功・空出力で、追加読込み対象は返らなかった。
- 有効設定は原文で `"commit_docs": true`、`"branching_strategy": "none"`、`"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"agent_skills": {}`。したがって研究だけコミットし、分岐操作せず検証・セキュリティ節を含める。[VERIFIED: .planning/config.json:3-25,50-66]
- graphify status の実出力は `"disabled": true`。グラフ由来の関係性を根拠にせず、コードと正規仕様を直接確認した。設定を有効化していない。
- ROADMAP に残る「まだ決めていない」は旧依頼。統合 PRD と CONTEXT の「分母は数えた全単語の数、小数点以下は2桁と確定した」を優先する。STATE の `Phase: 0 of 0` は機能要件の変更根拠にしない。[VERIFIED: .planning/ROADMAP.md:15-18] [VERIFIED: .planning/argonauts/r-bf01ce20-prd.md:32-34] [VERIFIED: .planning/STATE.md:18-24]

## Standard Stack

| 部品 | 版・宣言（原文） | 使用方法・根拠 |
|---|---|---|
| Python | 実測 `Python 3.14.9` | 既存入口を用いる。対応 Python/OS 全体の保証ではない |
| wordfreq | `name = "wordfreq"`、`version = "0.1.0"`、`dependencies = []` | 既存パッケージだけを変更 [VERIFIED: pyproject.toml:5-8] |
| argparse / collections.Counter / json / 整数演算 | 検証 interpreter の標準ライブラリ | 既存 import と固定設計を継続 [VERIFIED: wordfreq/__main__.py:2-8] [VERIFIED: wordfreq/aggregator.py:2-13] [VERIFIED: wordfreq/formatters.py:2-13] |
| pytest（開発専用） | 実測 `pytest 9.2.0`、宣言 `dev = ["pytest"]` | 現在の環境を利用し依存を追加・再固定しない [VERIFIED: pyproject.toml:10-11] |
| build backend（変更対象外） | `requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"` | 今回 build/install は不要 [VERIFIED: pyproject.toml:1-3] |

**Installation:** 不要。新パッケージ提案ゼロ。パッケージ正当性ゲートは新規導入がないため対象外。既存ツールの実測を記録し、registry の最新版を依存更新の口実にしない。原文「新しいデータモデル・パッケージ・外部依存は導入しない」に従う。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:82-84]

**Alternatives:** float/round、Decimal、独自 parser、新しい JSON serializer を比較選定しない。固定設計に従って標準 argparse・整数式・既存 json.dumps を使用する。Decimal の精度文脈や新しい依存を持ち込む設計変更は不要。[VERIFIED: .planning/phases/01-r-bf01ce20-wordfreq-text-json/01-CONTEXT.md:32-38]

## Architecture Patterns

### System Architecture Diagram

```mermaid
flowchart TD
    ARGV[CLI arguments] --> PARSE[Parse and validate]
    PARSE -->|help| HELP[stdout help / exit 0]
    PARSE -->|argument error| ARGERR[stderr / exit 2]
    PARSE -->|valid| READ[Read local UTF-8 file]
    READ -->|InputError| INERR[stderr / exit 1]
    READ --> TOK[Extract and casefold]
    TOK --> COUNT[Count once: full Counter]
    COUNT --> TOTAL[Full count sum, only when enabled]
    COUNT --> TOP[Existing ranked top pairs]
    TOP --> FLAG{percentage enabled?}
    FLAG -->|no| OLD[Existing serialization]
    FLAG -->|yes| NEW[Shared integer percentage helper + text or JSON]
    TOTAL --> NEW
    OLD --> OUT[CLI stdout / exit 0]
    NEW --> OUT
```

出典は原文 `total_words(counts: Counter[str]) -> int`、`list[tuple[str, int]]`、`format_text(pairs, *, total_count: int | None = None) -> str`、`format_json(pairs, *, total_count: int | None = None) -> str`。非空 pairs の総数は正かつ各回数以上、空は割合計算せず戻す。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:50-60]

### Component Responsibilities / 推奨変更面

| 既存ファイル | 計画する追加 | 変更しないもの |
|---|---|---|
| wordfreq/__main__.py | フラグ・help・Counter 保持・総数配線 | parse→top 検証→入力取得、既存 I/O/終了の所有 |
| wordfreq/aggregator.py | 総数の純粋関数 | count_words / top_words の既存意味と並び |
| wordfreq/formatters.py | keyword-only total_count と単一 helper | pairs の型・順序、一引数の出力文字列 |
| tests/test_aggregator.py | 総数と不変性 | 既存順位試験 |
| tests/test_formatters.py | 割合・丸め・互換性・型 | 既存一引数試験 |
| tests/test_cli.py | 両形式・構文・help・失敗の統合試験 | 既存 subprocess 規約 |

これらは現在読んだファイルの変更先提案であり、ファイルを新設する命令や現在の機能実装済み宣言ではない。既存定義は `def count_words(tokens: Iterable[str]) -> Counter[str]`、`def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]`、`def format_text(pairs: list[tuple[str, int]]) -> str`、`def format_json(pairs: list[tuple[str, int]]) -> str`。[VERIFIED: wordfreq/aggregator.py:6-13] [VERIFIED: wordfreq/formatters.py:5-13]

**パターン:** optional metadata を pairs と分離する。None と 0 を同じ意味にしない。未指定は None、空の指定ありは 0。formatter は既存順序を変えず serializer だけを担当する。CLI 内で実際にファイルを読む前に引数エラーが完了することを維持する。[VERIFIED: .planning/phases/01-r-bf01ce20-wordfreq-text-json/01-CONTEXT.md:22-38]

## Don't Hand-Roll

| 問題 | 作らないもの | 使用する既存機構 |
|---|---|---|
| 真偽フラグ・重複・省略形・help 優先 | argv の手走査、独自 action、bool 型の値指定 | argparse の store_true / 現行 allow_abbrev 既定。公式文書と実機 probe で照合 [CITED: https://docs.python.org/3.14/library/argparse.html#action] |
| JSON の引用符・Unicode・型 | JSON 文字列の手結合 | 既存 `json.dumps(items, ensure_ascii=True) + "\n"` [VERIFIED: wordfreq/formatters.py:10-13] |
| 全件分母 | 上位 pairs からの再計算、二度の入力走査 | 同一 Counter の総和 API [VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:50-54] |
| 形式間の割合一致 | text 用と json 用の別丸め | 固定された単一整数 helper [VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:56-60] |

## Common Pitfalls

1. **分母を表示件数に依存させる。** top 1 で apple を 100% にする誤りを、原文 `apple apple banana cherry` → `2\tapple\t50.00%\n` で検出する。top 3 と同一語の割合も比較する。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:29-35,50-56]
2. **float / round の誤用。** 実測は `201/20000` が整数式 `1.01` 対 float `1.00`、`1/32` が `3.13` 対 `3.12`。独立計算 probe と原仕様の `1.005` → `1.01` を二重根拠にする。計算した結果を再び float にしない。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:37-48]（実測コードは後述）
3. **help の生の %。** 独立 probe の `help="text % column"` は `ValueError: badly formed help string`。`help="text %% column"` は正常で `%` を一つ表示した。公式文書も literal `%` を `%%` にするよう規定する。ヘルプの字面と Python ソースのエスケープを混同しない。[CITED: https://docs.python.org/3.14/library/argparse.html#help]
4. **help を先に全走査して強制終了。** `--percent=true --help` を正常にしてしまう。今回必要な左右順は標準 parser の観測結果で満たせた。独自前処理は追加しない。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:96-110]
5. **JSON 復号結果だけを比較。** 空白・キー順・ASCII escape・改行の互換性不良を見逃す。raw stdout の完全一致に加え `count` の int、`percent` の str を確認する。原文は `"word"`、`"count"`、`"percent"` の順、割合は `"50.00"`。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:62-69]
6. **空結果にゼロ除算／仮行。** 原文 `[]\n` と text 空文字列を指定あり/なしで維持する。空 pairs では helper を呼ばない。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:71-81]
7. **Counter の破壊と formatter 内の再選別。** 共通値の原文 `list[tuple[str, int]]` を拡張しない。counts と pairs のコピー比較を単体試験へ足す。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:45-49] [VERIFIED: tests/test_aggregator.py:17-23] [VERIFIED: tests/test_formatters.py:7-15,18-28]
8. **pytest を動かしたことで機能ができたとみなす。** 既存の全試験成功は現状の基準線だけ。新機能は未実装であり、下記 Wave 0 の受入ケースが必要。全入力保持・全件 sort の既存特性を streaming 対応済みと称さない。[VERIFIED: wordfreq/__main__.py:11-31] [VERIFIED: wordfreq/sources.py:17-22] [VERIFIED: wordfreq/aggregator.py:11-13]

## Code Examples

以下は製品に書き込んだ実装ではなく、計画に引用可能な scratch 上の検証済みパターン。全件総数 API と formatter の公開入口は上記の設計原文をそのまま採用する。内部 helper の名前は裁量事項。

### 単一整数 helper の中核

設計原文 `q, r = divmod(c * 10000, t)`、`2*r >= t`、`q//100`、`q%100`。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:56-60]

<!-- DATA_4f0b5405_START -->
```python
q, r = divmod(c * 10000, t)
if 2*r >= t:
    q += 1
result = f"{q//100}.{q%100:02d}"
```
<!-- DATA_4f0b5405_END -->

これは正の t が事前条件。公式 divmod は整数に対して `(a // b, a % b)` を返すと説明する。[CITED: https://docs.python.org/3.14/builtins/functions.html#divmod] 実行した probe も同じ式を使用した。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-bf01ce20-probes.py:28-35]

### 現行 parser への独立試験用追加

scratch 原文の `parser.add_argument("--percent", action="store_true")` を build_parser の返り値だけへ追加して parse_args を試験した。製品 parser を変更せず、下記の構文を調べた。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-bf01ce20-probes.py:12-26]

<!-- DATA_58b38e73_START -->
```python
parser = build_parser()
parser.add_argument("--percent", action="store_true")
```
<!-- DATA_58b38e73_END -->

製品では help 説明を追加すること。この短い probe 自体はヘルプの内容要件まで満たす完成実装ではない。

## Assumptions Log

| ID | 未検証の仮定 | 扱い |
|---|---|---|
| A1 | [ASSUMED] 将来の追加後も個別 requirement テスト群は30秒未満で完了する | 現在は全体0.84秒だが未来の試験時間は未実測。追加後に時間を再測定する。固定 SLO に昇格しない |

未解消の利用者判断を要求仕様へ混入していない。Python の対応範囲を metadata の欠如から推論していない。今後の対応 Python/OS、配布、大容量、出力失敗の追加保証は原文で延期されている。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:111-120]

## Open Questions

**利用者へ戻す未決なし。** 原文「依頼者だけが決められる未決、未解消の仮定、親決定との衝突はない。」に従い、回答済み OQ-101/OQ-102 を再質問しない。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:118-120]

実装後に確認すべき事項は、追加された試験の実行時間、ヘルプ本文の意味要件充足、両形式の統合経路。現時点の独立 parser/算術 probe を完成した製品機能の実証として代用しない。文書版は取得時に主に `3.14.10 documentation`、実機は `Python 3.14.9`。この差は実機 probe で補完したが、他版の互換性保証ではない。[CITED: https://docs.python.org/3.14/library/argparse.html]

## Environment Availability

外部サービス・DB・ネットワークは機能依存に追加しない。研究用の web fetch と本体の実行依存を混同しない。原文「ローカル単一同期プロセス」「DB・共有キャッシュ・ネットワーク・外部 provider なし」。[VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:43-46]

| ツール | 実プローブ結果 | 用途 / Fallback |
|---|---|---|
| python3 | `Python 3.14.9`、全43試験成功 | 製品と検証の現実のターゲット |
| python3 -m pytest | `pytest 9.2.0` | 追加 install 不要 |
| node | `v26.12.1`、init/research-plan 等の成功 | GSD 研究の seam 用。製品依存ではない |
| git | `git version 2.52.0` | 研究文書だけの commit |
| ctx7 | command -v はパスを返さなかった | 新規 install せず公式 web_extract へ |
| Context7 / jina MCP | tool discovery は matches 空 | seam 指示を試みたがこの runtime に露出せず公式 fetch fallback |

現環境で検証を止める missing dependency は観測されなかった。seam は Context7/jina を選んだが実際のツール availability と不一致だったため、その provider を使ったと偽らない。graphify は disabled のままとした。

## Validation Architecture

### Test Framework / 現在の基準線

`"nyquist_validation": true`。[VERIFIED: .planning/config.json:21-25]。既存 subprocess helper の原文は `[sys.executable, "-m", "wordfreq", *map(str, args)]`、`capture_output=True, text=True, timeout=10`。[VERIFIED: tests/test_cli.py:15-19]。pytest 用の専用設定は pyproject の全14行にはないが、推測に留めず実ターゲットで起動成功を確認した。[VERIFIED: pyproject.toml:1-14]

下記はリポジトリルートで実行。`$TMPDIR` は本セッションの指定 scratch（実行に使った絶対パスと同じ）を指す。`PYTHONDONTWRITEBYTECODE=1`、`-p no:cacheprovider`、scratch の `--basetemp` を必ず使用する。現行の書込み不変試験は隔離コピー内で環境変数を外して bytecode の影響も検査するので、その挙動を削らない。[VERIFIED: tests/test_cli.py:152-180]

```bash
# quick / 純粋部（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-unit" -q tests/test_aggregator.py tests/test_formatters.py
# CLI / integration（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py
# full / phase gate（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q
```

実出力（引用、作成した将来の結果ではない）:

<!-- DATA_5aa2dcca_START -->
```text
........                                                                 [100%]
8 passed in 0.01s
.....................                                                    [100%]
21 passed in 0.78s
...........................................                              [100%]
43 passed in 0.84s
```
<!-- DATA_5aa2dcca_END -->

### Phase Requirements → Test Map

下記コマンドは現在存在するテストファイル単位でそのまま実行でき、上記時間で成功した。追加機能の期待値は Wave 0 で同ファイルへ足す提案。今は割合試験があるとは主張しない。

| Req ID | Behavior | Test Type | Exact automated command | File / coverage |
|---|---|---|---|---|
| REQ-01 | text 列、全件分母、丸め、空、top | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req01" -q tests/test_aggregator.py tests/test_formatters.py tests/test_cli.py` | ファイル既存、割合 coverage は Wave 0 |
| REQ-02 | JSON 固定文字列、キー順、型、ASCII/改行 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req02" -q tests/test_formatters.py tests/test_cli.py` | ファイル既存、割合 coverage は Wave 0 |
| REQ-03 | 説明事項、入力なし help、左右順、構文 | integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req03" -q tests/test_cli.py` | ファイル既存、追加 help coverage は Wave 0 |
| REQ-04 | 未指定厳密互換・既存失敗境界・全正常境界 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req04" -q` | 既存基準線43件、追加契約は Wave 0 |

**Sampling:** 各 task commit で quick + 変更した CLI 群、wave 完了と phase gate で full。新機能の両形式統合ケースを通す前に層別の完了だけで合格にしない。特定 node ID はまだ作成されていないため発明せず、実在ファイルをコマンドに使用した。

### Wave 0 Gaps（計画へ必ず割り当てる）

- [ ] 総数 API: 空=0、各語合計、top 前の総数、Counter 不変。既存 aggregator 試験へ追加。
- [ ] 両 formatter: 一引数の旧文字列、None の旧経路、指定あり、pairs 順序・値の非変更、空 total_count=0。
- [ ] 中間値 `201/20000 → 1.01` と `1/32 → 3.13`、`1/3 → 33.33`、末尾ゼロ、100.00、各語33.33の合計非補正。expected は固定値にし製品 helper から計算しない。[VERIFIED: .planning/phases/01-r-bf01ce20-wordfreq-text-json/01-CONTEXT.md:29-38,73-75]
- [ ] CLI の両形式: top 1 と top 3 の同じ分母、default text、正規化/同頻度、Unicode JSON の ASCII escape、整数 count/文字列 percent、raw stdout 完全一致。
- [ ] 指定あり/なし × text/json × 空ファイル/単語なし。stderr 空・終了0も確認。
- [ ] 重複、省略 `--perc`/`--p`、値指定拒否、ヘルプ順を両形式の通常動作と関連付ける。help 単独は filename なしで試す。
- [ ] 既存 `--top 0` / `--format xml` の失敗を入力前に維持。missing path と invalid UTF-8 は指定あり/なしで終了1・stdout 空を維持。入力取得の非実行は missing file の終了2に加え、必要なら main へ monkeypatch した read の呼出し監視で正確に検査する（配置は裁量）。[VERIFIED: openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md:87-110]
- [ ] help 本文: 値なし、既定無効、分母、百分率、2桁四捨五入、text %列、json の %なし文字列を意味ごとに検査。改行幅まで固定する必要は仕様にない。生の % エラーを必ず防ぐ。
- Framework / conftest の新設は現状必要と認めなかった。既存 tmp_path と parametrization を利用する。[VERIFIED: tests/test_cli.py:86-100,137-142]

### Independent Probe Results（本体未変更）

実行コマンド:

```bash
PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 python3 "$TMPDIR/r-bf01ce20-probes.py"
```

観測表。parser は現行 build_parser の返却オブジェクトにフラグを追加した独立試験であり、製品に実装済みという意味ではない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-bf01ce20-probes.py:12-35,54-63]

| 入力 | 観測 |
|---|---|
| filename のみ | percent false、終了0、stdout/stderr 空 |
| --percent / 重複 / --perc / --p | percent true、終了0、stdout/stderr 空 |
| --percent=true | 終了2、stdout 空、`argument --percent: ignored explicit argument 'true'` |
| --percent=true --help | 同じ終了2、help なし |
| --help --percent=true | 終了0、help、stderr 空 |
| --help | filename 不要、終了0、help、stderr 空 |
| 201 / 20000 | `q 100 r 10000 exact 1.01 float 1.00` |
| 1 / 32 | `q 312 r 16 exact 3.13 float 3.12` |
| 1 / 3 | `q 3333 r 1 exact 33.33 float 33.33` |
| 2 / 4、2 / 2 | `50.00`、`100.00` |
| 巨大整数 10**100 / (3*10**100) | `33.33` |
| help="text % column" | `ValueError badly formed help string` |
| help="text %% column" | 正常、文字列 `text % column` が含まれる |

末尾は実際に `PROBES PASSED`。未指定文字列、空・句読点のみ、casefold/並び、Unicode escape、既存 top/format 引数診断・入力失敗も独立 probe で観測し、baseline 試験と突き合わせた。

## Security Domain

### スコープと標準の版

原文設定は `"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。[VERIFIED: .planning/config.json:50-52]。この作業は web セキュリティ製品の構築ではない。親契約の原文は「ファイルアクセスは実行ユーザーの OS 権限に従い、独自の認証・認可基盤を追加しない」。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:57-61]

公式 ASVS サイトは `ASVS 5.0.0`、`Published 30 May 2025` と表示した。role template の V2 Authentication / V3 Session / V4 Access / V5 Validation / V6 Crypto という番号を現行5.0と誤認しない。本節の旧番号は **v4.0.3 の明示的なラベル**として使用する。CLI へ関連する概念だけを適用し、ASVS 準拠認証・法的義務は主張しない。[CITED: https://asvs.owasp.org/]

### Applicable ASVS Categories

| v4.0.3 category | 適用 | この CLI の標準的制御 |
|---|---|---|
| V2 Authentication | 追加対象外 | 認証能力は導入しない（親 AD-4 の範囲） |
| V3 Session Management | 追加対象外 | 状態寿命は1呼出し。session/token 保存を追加しない |
| V4 Access Control | OS 境界のみ | 実行ユーザー権限で read-only open。特権実行・独自許可判定・サーバー経路を足さない |
| V5 Validation, Sanitization and Encoding | 適用する概念あり | argparse 型/choices/値なし検証、UTF-8 復号、json.dumps。Web の HTTP/XSS 条項をそのまま転用しない |
| V6 Cryptography | 新規対象外 | 暗号・鍵・通信の追加要求なし。独自暗号を作らない |
| V7 Error Handling and Logging | 適用する概念あり | InputError で stdout と診断を分離。新規に入力全文ログ・永続ログを作らない |

V4/V5/V7 の名称・最小権限・型/allowlist・文脈別 encoding・不要な機密ログを避ける趣旨は公式 v4.0.3 文書で確認した。[CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x12-V4-Access-Control.md] [CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x13-V5-Validation-Sanitization-Encoding.md] [CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x15-V7-Error-Logging.md]。V2/V3/V6 の詳細な準拠評価は行っていない。対象外の判断は不存在推測ではなく親契約の明示的な境界に基づく。

### Threat Patterns / 検証

| Pattern | STRIDE | 対策・検証 |
|---|---|---|
| 不正フラグ/型で入力へ進む | Tampering | parse_args と既存 top 検証を read 前に保つ。終了2と stdout 空を試験 |
| 不正 UTF-8 / 読取り失敗が正常 JSON に混ざる | Information Disclosure / Tampering | 既存 `except (OSError, UnicodeDecodeError)` → InputError を維持。新たな traceback/入力全文を出さない [VERIFIED: wordfreq/sources.py:17-22] |
| JSON の手結合による引用符/改行の破損 | Tampering | 既存 serializer と ASCII escaping を維持。Unicode と特殊文字 round-trip [VERIFIED: tests/test_formatters.py:38-46] |
| 追加計算が入力ファイルを書き換える | Tampering | aggregator/formatter 純粋、CLI stdout 所有。既存隔離 worktree/入力不変試験を残す [VERIFIED: tests/test_cli.py:152-180] |
| 全入力保持による資源消費 | Denial of Service（既存制約） | 新しい再読取りや再集計を足さない。大容量/上限/streaming 保証は今回要求に昇格しない [VERIFIED: _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md:97-97,115-116] |

SQL、HTTP、CSRF、API authorization、認証/session の新規機能は発明しない。入力文字列はデータであり eval/exec/shell へ渡す新経路は不要。現行ソースの経路は open→tokenizer→Counter→serializer で確認した。[VERIFIED: wordfreq/__main__.py:24-31] [VERIFIED: wordfreq/tokenizer.py:6-18] [VERIFIED: wordfreq/formatters.py:5-13]

## Sources

### Primary — 正規のローカル根拠（このセッションで全文読込み）

- .planning/phases/01-r-bf01ce20-wordfreq-text-json/01-CONTEXT.md — 固定決定、裁量、延期。
- .planning/argonauts/r-bf01ce20-prd.md — 統合 PRD / OpenSpec / 最終設計。古い ROADMAP の未決記述より優先。
- .planning/REQUIREMENTS.md、STATE.md、ROADMAP.md、config.json — ID 対応と工程設定。
- _bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md — FR-101〜104、RULE-101、回答済み判断。
- openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md — 厳密な出力、構文、失敗、help の外部契約。
- _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md — AD-101/102 と公開 API。
- _bmad-output/product/prd/prd-product.md、_bmad-output/product/architecture-product/architecture-product.md — 親の不変条件と範囲。
- wordfreq/__main__.py、aggregator.py、formatters.py、sources.py、tokenizer.py、__init__.py、pyproject.toml — 現物の全コード/宣言。
- tests/test_cli.py、test_aggregator.py、test_formatters.py — 現物の試験構造。その他の既存試験は baseline 実行で通過、全文レビューしたとは主張しない。

### Official Documentation — fetch fallback

- [CITED: https://docs.python.org/3.14/library/argparse.html] — store_true、allow_abbrev、終了、help、literal %%、3.14 の色/表示差。
- [CITED: https://raw.githubusercontent.com/python/cpython/3.14/Doc/library/argparse.rst] — 上記を公式ソースと照合。
- [CITED: https://docs.python.org/3.14/builtins/functions.html#divmod] — integer quotient/remainder。初回の抽出では肝心の段落が省略されたが、同ページを再取得し `(a // b, a % b)` の説明を直接読めた。
- [CITED: https://docs.python.org/3.14/library/json.html] — dumps と ensure_ascii、文字列/整数のシリアライズ。
- [CITED: https://asvs.owasp.org/] と上記公式 v4.0.3 V4/V5/V7 — 現行版の日付、版を混同しない security review。

### Lookup / confidence / cache の実記録

research-plan の JSON は scratch の r-bf01ce20-research-questions.json。seam は docs を `context7`、scrape を `jina` に選択した。MCP discovery に露出せず、ctx7 の PATH probe も空だったため公式 web_extract を使用した。自動 install はしていない。

`query classify-confidence --provider webfetch --verified` と verified なしは、どちらも `"confidence": "LOW"`。比較のため実行した `--provider websearch --verified` は `"confidence": "MEDIUM"` だったが、検索結果だけで実質の docs 取得を代替できなかったため、キャッシュの provider を websearch/context7 と偽らず webfetch/LOW とした。このため本文全体の conservative confidence も LOW とする。LOW は新たな未承認決定を正当化しない。実装判断は正規の固定設計と再現可能なローカル実測を根拠にする。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/gsd-core/bin/lib/research-provider.cjs:20-35,46-67]

次の3キーで research-store put を実行し、各 get で `"hit": true`、`"stale": false` と digest 内容を読み戻した:

- f9d14a0a1bce84e35ee01515dd26d4afda04e61fb8c90aab0d35c31ebde46d8a — parser/help。
- 444f99c6aadc32196be10ce52573781bfd41782f9b5282f44af9c8b4cb52cbf6 — 整数式/JSON（digest 作成時には初回の divmod 抽出欠落を正直に記録。その後の再取得で補完）。
- 5541f65f290f9140a7d8ac2ccd006c5fcd31e790fa52d2992df29680b254dfca — ASVS の版と CLI 適用。

取得障害: CPython functions.rst の2つの raw URL は404。公式 builtins/functions.html の再取得と実ターゲット probe に切り替えて解消。404を機能の不存在やバージョン非対応の証拠に使わない。

## Metadata

| Area | Confidence | 根拠と限界 |
|---|---|---|
| Standard stack | LOW（fetch seam の保守的な分類） | 既存宣言を読込み、Python/pytest と現行43試験を実機で確認。対応環境全体の保証はしない |
| Architecture | LOW（文書全体の分類） | 正規 PRD・OpenSpec・最終設計・親設計を相互照合。新規の設計決定は追加しない |
| Pitfalls | LOW（fetch seam の分類） | 重要な parser/丸め/help % はコードを読んだ上で実機で反証試行。製品への新経路は未実装 |
| Validation baseline | 観測事実 | 43 / 8 / 21 の既存試験を実行。未来の追加ケースの完了は含めない |

**Research date:** 2026-12-05 JST。
**Valid until:** 固定仕様・コード・実ターゲットが変わった時点で要再確認。期間保証は設けない。
**Scope:** additive feature の研究のみ。rename/refactor/migration ではないため Runtime State Inventory は対象外。
**Artifact policy:** この RESEARCH.md だけを公式 query commit の対象にする。製品コード・他工程文書・他 profile・branch/PR/push・Kanban lifecycle は変更しない。開始時からあった親の dirty worktree は保持する。
