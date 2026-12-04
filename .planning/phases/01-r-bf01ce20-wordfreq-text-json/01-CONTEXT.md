# Phase 01: wordfreq 割合表示 - Context

**Gathered:** 2026-12-05
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-bf01ce20-prd.md)

<domain>
## Phase Boundary

既存 wordfreq CLI に値なし・既定無効の `--percent` を追加し、text と json で入力全体に対する百分率を表示する。REQ-01〜REQ-04（FR-101〜FR-104）と RULE-101 が範囲。ROADMAP の依頼原文に残る「未定」は回答前の文言であり、分母と桁数は下記の確定済みPRDを採用する。今回の工程は計画作成のみで、製品実装は行わない。
</domain>

<decisions>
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
- 入力 `a a b`（a が2回、b が1回）を `--percent --format text` と `--percent --format json` の双方で処理し、a が `66.67`、b が `33.33` となる厳密な期待出力を試験する。2/3 の切り上げを必須の受入条件とする（統合PRD末尾の依頼者指示）。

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
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### 要求・仕様・設計
- `.planning/argonauts/r-bf01ce20-prd.md` — 本工程の統合入力（PRD・OpenSpec・feature spine）。
- `.planning/REQUIREMENTS.md` — REQ-01〜REQ-04 の対応。
- `.planning/ROADMAP.md` — Phase 01 の範囲と要求割当。
- `_bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md` — FR-101〜FR-104、RULE-101、回答済み分母・桁数。
- `openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md` — 外部動作と全シナリオの正。
- `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md` — AD-101・AD-102、総数API・formatter入口・整数演算。
- `_bmad-output/product/prd/prd-product.md` — 親要求と規則。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親 AD-1〜AD-4。

### 既存コード・試験
- `wordfreq/__main__.py` — CLI と配線。
- `wordfreq/aggregator.py` — 集計・順位。
- `wordfreq/formatters.py` — 両形式の現行文字列表現。
- `wordfreq/sources.py` — 入力失敗境界。
- `wordfreq/tokenizer.py` — 正規化境界。
- `tests/test_cli.py` — サブプロセス試験の既存規約。
- `pyproject.toml` — 依存宣言・試験設定。
</canonical_refs>

<specifics>
## Specific Ideas

- `apple apple banana cherry` の top 1 は text `2\tapple\t50.00%\n`、json `[{"word": "apple", "count": 2, "percent": "50.00"}]\n`。top 3 でも apple の分母は変わらない。
- `apple apple` は100.00、各1回の3語は各33.33で合計補正しない。
- 未指定の `apple apple banana` は text `2\tapple\n1\tbanana\n` と json `[{"word": "apple", "count": 2}, {"word": "banana", "count": 1}]\n` を保つ。
</specifics>

<deferred>
## Deferred Ideas

抽出・正規化、集計、選別、並び順、入力元拡張、新形式、分母/桁数の実行時切替、外部サービス、非同期化、大容量/ストリーミング/出力書込み失敗の追加保証、配布と対応環境保証は範囲外。利用者成果指標の目標値は設定しない。
</deferred>

---
*Phase: 01-r-bf01ce20-wordfreq-text-json*
*Context gathered: 2026-12-05 via PRD Express Path*
