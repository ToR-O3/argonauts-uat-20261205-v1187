# Proposal

## Why

依頼PRDに従い、argparseのPython版差による試験の誤失敗を解消し、既存CLIの境界と誤修正の検出能力をPython 3.12・3.14で維持する。製品機能は変更しない。

出典：r-90a78ef7（_bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md）

## What Changes

- `test_exclude_legacy_parser_boundaries` の4条件で、`--min-length -1_0` を両版で整数変換と下限検査に到達する負の値（`-10`）へ置き換える。終了コード2、空の標準出力、同じ下限診断、入力未読の検査を維持する。
- 境界試験の既存の `--top -５` を保持し、ASCII限定の負数判定への誤変更を検出する。
- `test_exclude_parser_mutations` のtarget対応表は `runtime-exclusion` の1行だけを既存の `test_exclude_parser_tracer` から `test_exclude_parser` に変更し、空白区切りの `--exclude -５` の誤受理を両版で検出する。`global-negative` と `help-hyphens` の対応は現行値を保持する。
- 修正前に同じ作業場所で両版の全試験の失敗一覧を記録し、修正後の版別一覧との差分で新規失敗がないことを確認する。対象6件も両版で実行する。
- 既存の証拠検査を変更せず、版ごとの `fault.xml` の失敗testcase名を検証記録で照合し、起動失敗ではなく意図した境界のアサーション失敗であることを確認する。`runtime-exclusion` では両版で全角負数の空白区切り3件の失敗を必須とする。

## Capabilities

### New Capabilities

- `cli-parser-test-compatibility`: CLI境界試験と突然変異試験が、Python 3.12・3.14の双方で既存契約を検査できる開発者向け能力。

### Modified Capabilities

なし。`word-exclusion`・`minimum-word-length` を含む既存製品仕様は変更せず、試験の入力と検出先の互換性だけを定める。既存文書と現行実装の差や先行工程の人確認待ちは解消済みとしない。

## Impact

- 後続の実装変更は `tests/test_cli.py` の対象境界試験の値と突然変異試験のtarget対応表の `runtime-exclusion` 1行に限定する。検出先の試験・tracer・変異の注入と証拠検査は変更しない。失敗一覧とJUnitの照合は試験コード外の検証記録で行う。
- `wordfreq/`、依存関係、他の試験、CLI機能・引数仕様には変更なし。試験の削除・スキップ・期待の弱化やPython版別の製品分岐は行わない。
- 本工程はこの提案と差分仕様のみを作成する。設計と作業計画はそれぞれ後続のBMAD・GSD工程が担当し、`design.md`・`tasks.md` は作成しない。
