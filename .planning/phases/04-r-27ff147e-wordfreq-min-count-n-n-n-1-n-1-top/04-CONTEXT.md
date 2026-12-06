# Phase 04: 最小出現回数 — Context

**Gathered:** 2026-12-06
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-27ff147e-prd.md)

<domain>
## Phase Boundary

wordfreq に `--min-count N` を追加する。REQ-10 は r-27ff147e/FR-101、REQ-11 は r-27ff147e/FR-102 に対応する。今回の工程は調査と実行可能な計画の作成まで。製品・試験コードの変更や実装工程の開始は行わない。
</domain>

<decisions>
## Implementation Decisions

### 最小出現回数・順序・互換性
- D-01: REQ-10 / FR-101 / RULE-101〜102: `--min-count N` は既定1。抽出と casefold 合算後の回数が N 以上の語を残す。境界と一致する語は残す。省略時と明示1は追加前の stdout・stderr・終了コードを維持する。
- D-02: RULE-103: 回数選別を既存 `top_words` より先に行う。`--top` の既定10件、頻度降順・同数時の casefold 後の語の Unicode 符号位置昇順を維持する。候補不足を除外語で補わない。
- D-03: text は回数・タブ・語・改行、JSON は既存 `ensure_ascii=True` の順序付き word/count 配列と末尾改行。空入力・全除外とも text は空文字、JSON は `[]\n`、正常0、stderr 空。

### 引数の形式と検査
- D-04: 新オプション名は `--min-count` 完全形のみ。`--min`、`--min-c` 等の前方一致は拒否するが、既存オプションの文法・省略形は変更しない。N の字面は ASCII `[0-9]+|-[0-9]+` 全体一致、先頭ゼロは許し、`+`・空白・非ASCII数字・下線は拒否する。
- D-05: 重複時も各指定の字面を解析する。全解析成功時だけ最後の整数を採用して下限検査する。`2,3` は3、`0,2` は2、`abc,2` は解析エラーとする。
- D-06: RULE-105: 表記不正・値欠落等の解析エラー、`--top` の1以上検査、採用 N の1以上検査、入力読込の順。引数エラーは stdout 空・stderr 通知・終了2。N の下限エラーは `--min-count` と1以上の条件を示す。存在しない入力と不正 N の併存でも2。両下限不正なら top、top不正と min-count 字面不正・欠落の併存なら解析エラーを優先する。
- D-07: 有効な引数での読込・UTF-8 復号失敗は既存 InputError 経路で stdout 空・stderr 通知・終了1。抽出、正規化、集計対象、入力方式、既存オプションの意味は変更しない。

### ヘルプ
- D-08: REQ-11 / FR-102: 入力ファイルなしの `--help` は stdout に `--min-count N`、N以上の語を残す意味、既定1を示す。stderr 空、終了0。

### 設計・変更境界
- D-09: 親 AD-1〜4 を継承する。CLI のみが配線・解析・副作用・終了を所有し、葉同士と葉からCLIへの依存を禁止する。aggregator が計数・回数選別・順位を所有し、formatter の再選別・再ソートを禁止する。共通値は `list[tuple[str, int]]`。単一同期ローカル処理、呼出し限りの状態、読取のみとし、永続化・ネットワーク・外部 provider は追加しない。
- D-10: AD-101〜102: CLI 検証済み N と全件 `Counter[str]` から回数 N 以上のみの新 `Counter[str]` を返す純粋な選別段階を aggregator に設け、入力 Counter を変更しない。CLI は `count_words` →回数選別→ `top_words` →既存 formatter とする。実際の正の回数を保持する。
- D-11: 新依存・starter・基盤を導入せず標準ライブラリの argparse を維持する。PRDの全規則と差分仕様の全シナリオを試験計画へ対応付け、既存試験の成功を新機能の確認済みと扱わない。
- D-12: RULE-104 と元の変更境界では未実装の `--sort` と `--percent` の追加・試験追加は対象外。最新の「依頼者の計画への指示」は組合せ試験2件を明示的に要求しているため、試験追加禁止については D-15 を優先する。ただし両オプションの実装そのものは変更しない。将来 percent を追加する際の分母は絞り込み前の全語の出現回数合計、合計0時の出力は別依頼で定める。今回の元計数保持を割合機能実装済み保証としない。

### 記録済みの回答（G2）
- D-13: `.argonauts-line/framework-answers.json` の極端な桁数への回答に従い、4300桁を超える N を必ず受理する契約は作らない。値は既存 `--top` と同じ Python の `int` の既定の扱いに従い、変換できない値は引数エラー・終了2でよい。新しい桁数制限の仕様化、独自の巨大整数パーサ、全体の制限解除、この点の試験追加は行わない。
- D-14: 今回のタスクの明示指示に従い、既存計画の扱いは Replan from scratch とする。以前の既存2計画再利用の回答は今回の計画作成には適用しない。

### 最新PRDの追加試験指示
- D-15: `--min-count` で除外しても `--percent` の分母が除外前の全単語数のままであることを確かめる試験を1件計画する。入力 `a a a b b c`、`--min-count 2 --percent` で a は50.00、b は33.33、c は出ない。また入力 `b b b a a c`、`--min-count 2 --sort word` で a、b の順を確認する組合せ試験を1件計画する。`--sort` と `--percent` の実装そのものは変更しない。両機能が現行コードに存在しない場合は、それを実装済みと仮定せず依存衝突として扱う。試験を無断で skip/xfail・mock・将来へ延期して合格とはしない。

### Claude's Discretion
- 純粋な回数選別関数の名前、既存引数文法を保って新オプションだけ完全形に制限する方法、具体的エラー・ヘルプ文面、試験名と配置は実装詳細として下位で決める。上記契約に反する裁量はない。
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**
- `.planning/argonauts/r-27ff147e-prd.md` — 今回のPRD・差分仕様・設計を収録した入力。
- `.planning/ROADMAP.md` — Phase 04、REQ-10/REQ-11、Phase 2への依存。
- `.planning/REQUIREMENTS.md` — 要求ID対応。
- `_bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md` — FR-101/102とRULE-101〜105。
- `openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md` — 最小回数、順序、出力、指定形式、重複、検査、ヘルプの規範と全シナリオ。
- `_bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md` — AD-101/102と親拘束。
- `_bmad-output/product/prd/prd-product.md` — 親のFR-1〜3とRULE-1〜3。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親AD-1〜4。
- `wordfreq/__main__.py`, `wordfreq/aggregator.py`, `wordfreq/tokenizer.py`, `wordfreq/sources.py`, `wordfreq/formatters.py`, `tests/`, `pyproject.toml` — 現行コード・試験・依存が形の正。
</canonical_refs>

<specifics>
## Specific Ideas

`apple apple apple banana banana cherry` に下限2なら apple3・banana2、top1併用ならapple3。`banana banana apple apple cherry` に下限2・top10ならapple2・banana2の順。`Apple apple BANANA` の下限2はapple2のみ。字面不正の例は `abc`, `1.5`, `２`, ` 3 `, `1_0`, `+2`。具体例は差分仕様の全シナリオとともに計画で試験へ落とす。
</specifics>

<deferred>
## Deferred Ideas

`--sort`・`--percent`、別の絞り込み、新たな入力方式、配布・運用・対応環境保証、出力書込失敗、大容量・性能保証、利用者成果測定は対象外。親文書の番号・履歴は変更しない。新たな事業目標・実績・期限を補わない。
</deferred>
