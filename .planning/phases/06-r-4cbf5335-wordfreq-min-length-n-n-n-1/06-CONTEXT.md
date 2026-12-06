# Phase 06: 最小単語長 - Context

**Gathered:** 2026-12-06
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-4cbf5335-prd.md)

<domain>
## Phase Boundary

REQ-12（FR-101）と REQ-13（FR-102）として `--min-length N` とヘルプを追加する計画を作る。今回は計画のみ。製品・試験コードは変更せず、実装へ進まない。
</domain>

<decisions>
## Implementation Decisions

### 長さ・集計・出力
- D-01: 字句抽出後 casefold 済みキーの Unicode 符号位置数 `len(word)` が N 以上なら残す。境界一致を残し、NFC・書記素・バイト数・字句規則変更をしない。`a bb ccc bb`、N=2 は bb:2, ccc:1。`ß s SS`、N=2 は ss:2。`é e\u0301`、N=1 は é と e を別々に数える。
- D-02: 既定値1、省略と明示1は従来と同じ出力・終了。`A a bb` は a:2, bb:1。text/JSON 両形式を守る。
- D-03: 長さ選別→既存 top 選択、頻度降順・同頻度は語の Unicode 符号位置昇順。`a a a bb bb ccc`、N=2, top=2 は bb:2, ccc:1。`cc bb a`、N=2, top=1 は bb:1。
- D-04: text の回数・タブ・語・改行、JSON の word/count 配列・順序・末尾改行を保持する（導入済み percent 使用時はその既存拡張を保持）。空入力・全除外は text 空、JSON `[]\n`、stderr 空、終了0。読み込み失敗は stdout 空、既存 stderr、終了1。

### 引数とヘルプ
- D-05: 既存 argparse に `--min-length`, `type=int`, `default=1`, `metavar="N"` の store 引数を追加。最後の有効値が1未満ならファイル取得前に `parser.error("--min-length must be >= 1")`。非整数 abc/2.5/2e0/0x2・欠落は引数エラー、stdout 空、stderr 通知、終了2。既存引数との複合エラー優先順は規定しない。
- D-06: Python 十進 int の規則で全角２、単一引数の空白付き ' 2'、+2、0_2 を受理する。重複時は各値を変換し、最後の値だけ下限検査。0→3 は3、3→0 は終了2、abc→3 は救済しない。途中欠落も救済しない。
- D-07: 方針E（`.argonauts-line/framework-answers.json` の G2 回答・notes）を最優先する。マージ済み `--min-count`（PR #3、main a7cea12）の契約とコードを変更しない。`--min-length` も完全名だけを受理し、`--min 2`・`--min-c 2`・`--min-l 2` は stdout 空、stderr に `unrecognized arguments`、終了2とする。既存のその他のオプションの省略受理は維持する。前回の一意前方一致・曖昧エラーという差分仕様の記述はこの回答で置換された。正本変更の許可は `openspec/changes/r-4cbf5335` の該当場面だけで、マージ済み `openspec/specs`、機能骨格、親文書を変更しない。今の計画工程は `.planning` だけを変更し、正本の最小訂正は実装計画の最初に明記して後続工程へ渡す。AD-101 の前方一致記述もこの回答に反する部分のみ適用しない。
- D-08: ファイル名なし `--help` は用途・`--min-length N`・1以上の整数・既定1・casefold後の Unicode 符号位置数を stdout に説明し、stderr 空、終了0。

### 所有責務・既存機能
- D-09: aggregator 所有の純粋 `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` は検証済み1以上を受け、条件一致キーと元の回数を新 Counter に残し入力を変更しない。再正規化しない。count_words/top_words の公開契約は不変。CLI が取得・配線・標準ストリーム・終了を所有し、葉間依存を増やさない。
- D-10: sort/percent は新規追加しない。導入済みの場合のみ、sort は長さ除外・top 後に表示順適用、percent は選別前の全出現数を分母にする。`a a bb bb ccc`, N=2, top=1, percent は bb の2/5、表記は既存規則。未導入引数のエラー試験は未導入環境のみ適用。今回の実作業環境には両者と min-count が存在するため条件付き併用を照合する。
- D-11: 親AD-1〜4の配線/純粋部品、正規化済みstrと共通ペア、入力失敗分離、同期ローカル・呼出し単位状態を保持。標準ライブラリのみ、依存・DB・ネットワーク・認証・GUI・新入力/出力形式を追加しない。
- D-12: 利用者成果は未検証。試験実行前の計画を実装合格としない。PRD補足前提を維持できない時は依頼者確認が必要。

### Claude's Discretion
- 試験ファイル・関数分割、具体データの配置、計画のタスク分割。ただし上記仕様の意味は変えない。
- min-count と長さ選別の内部順序は全計数を保持し、両条件を top 前に満たす範囲で設計する。既存 min-count の引数契約は独断で変更しない。
</decisions>

<canonical_refs>
## Canonical References

Downstream agents MUST read these before planning or implementing.

- `.planning/argonauts/r-4cbf5335-prd.md` — PRD・差分仕様・機能骨格の統合入力（全要件の原文）。
- `.planning/ROADMAP.md` — Phase 06、Phase 04への依存。
- `.planning/REQUIREMENTS.md` — REQ-12/REQ-13。
- `_bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md` — FR-101〜102、RULE-101〜106。
- `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md` — 引数表記・重複・前方一致・出力・全シナリオ。
- `_bmad-output/initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md` — AD-101〜103、filter_by_length の責務。
- `_bmad-output/product/prd/prd-product.md` — 親要求。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親の不変条件。
- `wordfreq/__main__.py`, `wordfreq/aggregator.py`, `wordfreq/tokenizer.py`, `wordfreq/formatters.py`, `wordfreq/sources.py` — 現行実装。
- `tests/test_cli.py`, `pyproject.toml` — 既存試験と実行基盤。
</canonical_refs>

<specifics>
## Specific Ideas

PRDの全シナリオを計画の試験対応に落とす。とくに Unicode・空結果・不正引数の入力取得前検出・重複・省略形と導入済み機能の衝突を省略しない。
</specifics>

## I1 実行時回答による計画との差分

`.argonauts-line/framework-answers.json` の I1 回答により、06-01-01 の仕様訂正は実施せずスキップする。承認済み仕様・要求・設計および PLAN は変更しない。元仕様 `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md` の81–94行は、一意省略形の受理と曖昧エラーを要求したまま残るが、この依頼ではその文を訂正しない。製品と試験は G2 方針Eおよび I1 に従い、`--min-length` は完全形のみ受理し、`--min 2`・`--min-c 2`・`--min-l 2` はすべて `unrecognized arguments`、stdout空、終了2とする。既存 min-count のコードと契約は維持する。この回答で前回の権限停止点は解消し、06-01-02 から実装する。

<deferred>
## Deferred Ideas

選別関数の前提を破る直接利用への追加保証、sort/percent 新規実装、他機能の内部API拡張、大容量/ストリーミング保証、対応OS/Pythonや配布運用拡張、成果数値化は範囲外。
</deferred>
