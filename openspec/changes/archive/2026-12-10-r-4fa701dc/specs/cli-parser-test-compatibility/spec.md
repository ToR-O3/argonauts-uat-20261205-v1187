# Spec Delta

## MODIFIED Requirements

### Requirement: 試験保守の変更範囲を守る

後続の変更は対象境界試験の値と、target対応表の `runtime-exclusion` を `test_exclude_parser_tracer` から `test_exclude_parser` に変える1行だけに限定しなければならない（MUST）。ただし単語先頭表示の追加では、新機能の製品コード・追加試験と、下記の既存help試験4件の期待更新を許可する。それ以外の2行、検出先の試験・tracer・変異注入・証拠検査・他の試験・依存関係を変更してはならない（MUST NOT）。試験の削除・スキップ・期待の弱化や版別の製品分岐で合格させてはならない（MUST NOT）。既存製品契約と先行工程の人確認待ちを維持する。

出典：r-90a78ef7/FR-201、r-90a78ef7/FR-202、r-4fa701dc/FR-404、r-4fa701dc/FR-405

#### Scenario: 差分で保守範囲を確認する
- **WHEN** 後続の修正差分と全試験の結果を確認する
- **THEN** 先行の境界保守は `tests/test_cli.py` の対象境界値とtarget対応表の `runtime-exclusion` 1行だけとし、今回の新機能と下記help期待更新以外に変更がない。`global-negative` は `test_exclude_legacy_parser_boundaries`、`help-hyphens` は `test_exclude_help` の現行値を保ち、変異注入と証拠検査、無関係な試験と製品機能も保持されている。JUnitの境界照合と修正前後の失敗一覧比較は試験コード外の検証記録で行い、既存文書差分や人確認待ちを解消済みと扱わない

#### Scenario: 3幅のhelp比較は追加ブロックだけを免除する
- **GIVEN** 既存のhelp-columns試験が表示幅20・40・80で既存説明の完全なブロックを比較する
- **WHEN** 単語先頭表示の追加に伴い、この3件の期待条件を更新する
- **THEN** 既存の `--max-length` 追加ブロックの検証を残し、比較先だけにある `--word-first` ブロックを新たに免除する。その存在と値なし・既定無効・完全名限定・text列順・percent列順・json不変を別途検証し、既存の各選択肢の説明全体の一致比較と必須キー検査を維持する。新ブロック以外の相違を許容しない

#### Scenario: 割合helpの記号数検査を既存説明に限定する
- **GIVEN** 既存の `test_percent_help_contract` はhelp全体の `%` が2個であることを検査している
- **WHEN** 単語先頭表示の列順説明にも `%` が追加される
- **THEN** 新しい `--word-first` ブロックだけを除いたhelpに対して `%` が2個という既存期待を維持する。既存の説明要素・`[--percent]`・値なしの検査を残し、help全体の `%%` 禁止も維持する。新ブロックの列順はword-first-outputのhelp契約で別途検証する。help全体の記号数を理由なく増やす、記号数検査を削除する、既存説明の変化を許す更新は認めない
