# Phase 02: wordfreq --sort - Context

**Gathered:** 2026-12-05
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-eb5d076e-prd.md)

<domain>
## Phase Boundary

既存 wordfreq に --sort count|word を追加し、頻度で上位を選んだ後の表示順だけを変える。CLI、help、試験の変更を計画する。実装・公開はこの工程では実施しない。
</domain>

<decisions>
## Implementation Decisions

### 表示・選択（REQ-05〜REQ-07 / FR-101〜FR-103）
- D-01: --sort の省略と count は従来の頻度降順・同頻度なら casefold 済み語の Unicode 符号位置昇順を維持する。
- D-02: word は選択済みの語と回数だけを Unicode 符号位置昇順に並べる。再正規化、ロケール照合、逆順は追加しない。
- D-03: top_words(count_words(iter_tokens(text)), args.top) による上位選択を先に行う。--top 省略時は10件。同頻度境界を含め、選択集合と回数を表示順で変えない。
- D-04: CLI の形式分岐前の一か所で表示順を決め、両 formatter に同じ列を渡す。aggregator の API と formatter の引数・非ソート契約を変えず、新モジュール・葉間依存を作らない。親AD-2の入力順条項の限定改訂は既存Q-1回答で承認済み、他機能へ一般化しない。
- D-05: text の行順と JSON 配列順の両方へ適用し、既存構造・末尾改行・空結果を保持する。既存の割合表示も回帰させない。入力失敗時の stderr、stdout 空、終了1を保持する。

### 引数・help（REQ-08〜REQ-09 / FR-104〜FR-105）
- D-06: build_parser の argparse へ choices=["count", "word"]、default="count" の単一値 store として追加する。全指定を検証し、有効な重複指定は最後を採用する。独自の先読みやエラー集約を行わない。
- D-07: 不正値（大文字も含む）、値欠落、--sort= の空値、ファイル名の値消費、必須ファイル欠落は仕様どおり stderr/終了2/stdout空で入力取得前に処理する。等号形式と一意な --so を受理する。
- D-08: parse_args 成功→既存 top<1 検査→入力取得の順を維持する。help と選択肢/整数変換エラーは引数順で先に到達したものを優先し、sort不正値はtop範囲検査より先に処理する。help/引数エラーで入力を読まない。
- D-09: --help は入力なしで終了0。count/wordの意味、既定count、既定10件、上位選択後に並べ替える関係、正規化語のUnicode符号位置順でロケール照合でない旨を明示する。

### 検証と変更境界
- D-10: 両形式、既定/count互換、選択境界、既定10件、非ASCII、top過大、空、入力失敗、引数表記・優先順を検証する。仕様の全Scenarioを追跡し、既存試験で回帰確認する。試験を先に失敗させてから実装する計画とする。
- D-11: 抽出・正規化・集計・入力方式・出力構造・既存引数・親文書を変更しない。依存やビルド宣言、外部API、永続化、ネットワーク、配備、移行、AI機能、人向け追加文書を追加しない。
- D-12: 利用者成果の数値や環境・性能・容量の新保証を設定しない。FR-101〜105を一括の変更として届け、追加リリースや将来機能を計画しない。

### Claude's Discretion
関数内変数名、help文の折返し、試験ファイルの局所構成。固定済みの意味・責務・ペア形・順序は変更不可。
</decisions>

<canonical_refs>
## Canonical References
**Downstream agents MUST read these before planning or implementing.**
- `.planning/argonauts/r-eb5d076e-prd.md` — PRD・仕様・設計をまとめた入力全文。
- `_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md` — FR-101〜105と範囲。
- `openspec/changes/r-eb5d076e/specs/result-ordering/spec.md` — 全Scenarioと引数優先順。
- `_bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md` — AD-101/102と承認済み限定改訂。
- `_bmad-output/product/prd/prd-product.md` — 親要求、割合表示を含む現行契約。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親ADと責務。
- `.planning/ROADMAP.md` — Phase 1依存、Phase 2 REQ-05〜09。
- `.planning/REQUIREMENTS.md` — 要求ID対応。
- `wordfreq/__main__.py`, `wordfreq/aggregator.py`, `wordfreq/formatters.py`, `tests/test_cli.py`, `pyproject.toml` — 現行API・試験・環境。
</canonical_refs>

<specifics>
## Specific Ideas
- zebra×3,beta×2,alpha×1 に --top 2 --sort word → (beta,2),(zebra,3)、alphaを選ばない。
- zebra×2,beta×1,alpha×1 に --top 2 --sort word → (alpha,1),(zebra,2)。
- a×1,b〜k各2 に --sort word、top省略 → b〜kの10件。
- 非ASCIIは alpha,zebra,ångström,éclair の順。
- 引数表記・help優先順の完全な期待値はcanonical specを読み、抜粋だけで代替しない。
</specifics>

<deferred>
## Deferred Ideas
ロケール順、逆順、第三のsort値、GUI、新入力方式、配布・容量保証、成果計測、追加機能は今回対象外。別依頼時に再検討する。
</deferred>
