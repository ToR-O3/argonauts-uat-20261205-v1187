# Phase 13: wordfreq --reverse - Context

**Gathered:** 2026-12-09
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-53a5f190-prd.md)

<domain>
## Phase Boundary
wordfreqに値なし・既定無効・完全名限定の `--reverse` を追加する実装計画。REQ-25（逆順）、REQ-26（help）、REQ-27（自動試験）。このplan-phaseでは計画文書だけを作り、製品・試験コードを変更せず実装へ進まない。
</domain>

<decisions>
## Implementation Decisions

### 逆順と責務
- D-01: FR-401、RULE-401、AD-402。`--reverse` はstore_true・既定False、完全名限定。反復は冪等。`--reverse=1`・`--reverse=` は引数解析中エラー（stdout空・stderr通知・終了2・入力未取得）。先行helpで終了する場合のみ例外。
- D-02: FR-401、RULE-402、AD-401。除外→min-count→max-count→min-length→max-length→頻度top→sortを既存どおり行い、形式分岐前のCLI一か所で表示列全体を新しいlistとして反転する。省略/count・wordとも適用。同頻度語も反転。選択集合・実回数・元Counter・選択列を変更せず、低頻度語を再選択しない。親AD-1〜AD-12を継承し、葉同士の依存・API拡張・formatter内の反転を追加しない。
- D-03: RULE-403、AD-401。textの行順・jsonの配列順だけを変える。既存構造・改行・エスケープ・percentの整数half-up小数2桁表現を保持。分母は除外後かつ回数/長さ選別・top前の総回数で不変。空・1件は不変、空textは0バイト、jsonは `[]\n`、stderr空・終了0。

### パーサと終了互換
- D-04: RULE-404、AD-402。既存WordfreqParserの局所完全名解決を拡張。全体allow_abbrev=False、全argv事前拒否、既存exclude値・max-length負数の局所分類変更は禁止。`--t`・`--f`・`--s`・`--so`・`--p`・`--e`・`--ex` を維持。回数/長さ上下限の完全名限定も維持。
- D-05: 短縮形 `--r`・`--rev`・`--revers`・`--rev=1` は未認識。解析中の型/選択肢/値欠落/helpの処理位置と優先順を維持。解析後は必須filename→未認識→top→min-count→min-length→指定時max-count→指定時max-length→入力。`--rev --help` と逆順はhelp終了0。`--rev --sort bad` と逆順はsortエラー2。filenameなしの `--rev` / `--rev --top 0` は `the following arguments are required: filename`、未認識/top下限は通知しない。filenameありの `--rev --top 0` と逆順は未認識を先に通知する。
- D-06: `--reverse=1 --help` / `--reverse= --help` は値付きエラー2、help先行は正常help終了0。いずれも入力未取得。`--exclude --reverse`、`--max-length --reverse`、`--exclude --rev` は前オプションの `expected one argument`。`--exclude=--reverse` は除外値であり反転しない。`-- --reverse` はファイル名。入力取得・UTF-8復号失敗は逆転上下限でも隠さずstdout空・stderr通知・終了1。

### helpと試験
- D-07: FR-402、REQ-26。入力なしhelpに値なし・既定無効・完全名限定・全選別/top/sort後の最終反転・両形式・percentの値/分母不変を説明。既存説明とhelp終了優先順を維持する。
- D-08: FR-403、REQ-27、AD-403。仕様差分の全Scenarioを固定期待値で照合。両形式×sort省略/count/word、同頻度・top境界・既定10件、全絞り込み、非ASCII、percent、空/1件、反復、値付き、短縮、help両順序、必須filename、型/選択肢/値欠落、既存省略形・終端・入力/復号失敗を含む。stdout語/回数/順序/割合/構造/改行、stderr、終了コード、入力未取得を検証。出力の存在だけを合格にしない。
- D-09: 省略互換は変更直前の製品コードを固定した基準と比較し、実装後コードを基準にしない。既存 `test_max_length_compatibility[help-columns-*]` の幅20/40/80ではreverseブロックと説明契約を先に検証し、その追加ブロックだけも既存max-lengthと同様に旧版比較から除外。既存max-length確認と残り全説明の正規化後完全一致を維持。既存試験の削除/skip/他期待値の弱化、target対応表/変異注入/証拠検査変更は禁止。
- D-10: top前反転・sort前反転・二重反転・分母変更・短縮受理・一律早期拒否・既存省略形拒否を検出する期待値を設ける。具体oracleは正本差分の全Scenarioから採る（例：top2のbeta2/zebra3、全選別ddd2/cc2、除外後分母8のcc/bb各25.00%、Unicode逆順éclair/ångström/zebra/alpha）。

### 範囲と承認境界
- D-11: 新依存、GUI、ネットワーク入力、DB、永続化、別sortキー/形式、ロケール照合、再計数/正規化、性能保証を追加しない。親文書・既存正本への採録は後続工程で事実照合後に行う。先行human_needed・禁止flags・未分類・低risk OPEN2等を承認済みに読み替えない。利用者成果の数値目標を補完しない。

### Claude's Discretion
- 反転構文、helperの抽出、変数名、試験名/ファイル分割、波とタスク分割。共通list境界・処理位置・非破壊・引数意味・固定期待値は裁量に含めない。

### G2明示解決 — 待時間の評価範囲
- 根拠: `.argonauts-line/framework-answers.json` のG2 choice=1とnotes。指定された代替案は「短時間の確かめと、全回帰の関所を別々に評価する」。30秒基準はこの依頼の試験範囲の局所確認だけに適用する。
- 各wave末のPython3.12/3.14両方のfull regressionは必須のまま保持する。追加前3.12 fullの480.09秒とfullの30秒超WARNINGは明示了承済みで、全回帰の省略・高速化調査・新PLAN追加を認める解決ではない。
- 新局所selectorは未作成・未計測。Python3.14はpytest未導入の観測を保持し、必須gateを3.12だけへ縮小せず、3.14環境不足なら停止して親へ実行準備不足を返す。無断install・合格捏造・版対応保証はしない。D-01〜D-11、全30 Scenario、未分類/禁止/先行人受入等の承認境界は変更しない。
</decisions>

<canonical_refs>
## Canonical References
**Downstream agents MUST read these before planning or implementing.**
- `.planning/argonauts/r-53a5f190-prd.md` — 本工程のPRD・仕様差分・feature spineを集約した入力。
- `_bmad-output/initiative-r-53a5f190/prd/prd-r-53a5f190.md` — FR-401〜403、RULE-401〜404、UJ-401。
- `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` — 全Scenarioの規範、具体出力と診断。
- `openspec/changes/r-53a5f190/proposal.md` — 変更境界。
- `_bmad-output/initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md` — AD-401〜403。
- `_bmad-output/product/architecture-product/architecture-product.md` — 継承AD-1〜12。
- `_bmad-output/product/prd/prd-product.md` — 親要求と承認境界。
- `openspec/specs/result-ordering/spec.md` — reverse省略時に維持する既存契約。
- `.planning/ROADMAP.md` — Phase 13、依存Phase 12、REQ-25/26/27。
- `.planning/REQUIREMENTS.md` — 要求追跡。
- `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`tests/test_cli.py`、`pyproject.toml` — 既存実装と試験の実測根拠。参照は実装変更の許可ではない。
</canonical_refs>

<specifics>
## Specific Ideas
仕様差分の全Scenario名を試験nodeへ対応付ける。過去の試験保守工程限定ファイル制限を今回の機能追加禁止へ転用しない。旧版help比較は新ブロックだけを除去し既存検証を保持する。
</specifics>

<deferred>
## Deferred Ideas
配布・Python/OS対応範囲・CI・性能保証・親文書/正本への採録・利用者成果の実証・既存の人受入はこの計画工程で実行しない。PRDの過去工程限定の文書編集制限はその工程に限定する。
</deferred>
