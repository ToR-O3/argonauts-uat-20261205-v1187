# 製品PRD UPDATE 入力照合・rubric評価

## Verdict

**PASS（今回の文書UPDATEとして判定）**。現在の能力一覧への割合表示の追加、旧番号・回答履歴の保持、下位仕様への詳細委譲を確認した。欠けていた旧決定のmemlog回収は実施済み。製品の成果指標達成や、人によるhelpの明瞭性の受入を認定する判定ではない。

## 評価対象・読んだ根拠

- 対象: `_bmad-output/product/prd/prd-product.md`
- 追加要求: `_bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md`
- 拡張: `_bmad/custom/facilitate-templates/argonauts-line-open-questions.md`
- マージ済みテンプレート: `_bmad-output/product/prd/.template.md`
- 回収前の記録: `_bmad-output/product/prd/.memlog.md`
- 現行コード: `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`
- 引継ぎ根拠: `.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md`
- 補助確認: `tests` 配下の割合・互換性試験定義の検索結果、`_bmad/scripts/memlog.py`

README、回答JSON、OpenSpec本文など、対象PRDが参照していても今回読んでいない入力の内容は独立に検証したと扱わない。旧回答の回収根拠は対象PRDの「決定の記録」であり、回答JSON原本の再検証ではない。追加PRDの現状記述（32行）は追加前の来歴として読み、現行実装の有無は上記コードで判定した。

## Rubric

評価尺度: `strong` / `adequate` / `thin` / `broken`。

| 観点 | 評価 | 根拠・留保 |
|---|---|---|
| decision-ready | strong | 目的とCLI利用者、初回の既存機能のみという回答、現在の追加済み能力が区別されている（Vision、Users and journeys、MVP scope）。OQ-1〜OQ-5を再質問せず、成果指標を今回範囲外とした決定を維持。helpの人による確認は別の受入待ちとして残す。 |
| earned | strong | FR-4とRULE-4は追加PRDおよび現行3コードに対応する。割合を任意に選び、top前の全件を分母として両形式に渡す経路を直接確認。実在人物・利用実績・数値目標は創作していない。旧回答のmemlog欠落は下記のとおり回収済み。 |
| testable | adequate | FR-1〜FR-4に能力単位の確認結果がある。FR-4は両形式で回数と全単語に対する割合を得る結果で確認できる。詳細な型・丸め・空結果は下位へ委譲され、initiative高度として妥当。試験定義と既存検証報告を確認したが、本レビューでテストは再実行しておらず、helpの理解しやすさも未実施。 |
| honest scope | strong | 文書更新と製品実装の変更を分離し、旧初回範囲を遡及変更しない（94行、112行）。成果指標の未検証を維持し、機械検査合格を利用者の成果としない。検証報告のfrontmatter `passed` に依存せず、本文の `human_needed` を維持している（114行）。 |
| usable downstream | strong | FR-1〜FR-3、RULE-1〜RULE-3、OQ-1〜OQ-5が残り、追加はFR-4・RULE-4。追加PRDおよび下位仕様への参照があり、分母・桁数の再質問や詳細仕様の複写を避けている。最終節に指定列のOpen questions表を空でも維持し、テンプレートの指示文は混入していない。 |

## 入力照合と取りこぼし

| 入力・制約 | 照合結果 |
|---|---|
| 製品現状をinitiative高度で一覧化 | FR-4は利用者の能力と確認結果のみを一覧へ追加。新たなCLI綴り・JSON型・丸め方等の詳細要求は書き起こしていない。旧Glossary・Rulesの具体的記述は既存記録として残っており、本レビューで削除・改訂しない。 |
| text/json双方の割合 | 追加PRD FR-101・FR-102を製品FR-4へ集約。`__main__.py:35-39`で同じ総数を選択されたformatterへ渡し、`formatters.py:13-29`で両形式に割合を付加する。 |
| 全単語分母と同一の意味 | `aggregator.py:11-13`で総和を返し、`__main__.py:35-37`でtopより前に取得する。製品GlossaryとRULE-4に整合。2桁の回答履歴は追加PRDに保持し、製品では詳細の参照先とした。 |
| 未指定時の出力互換 | `__main__.py:36-39`と`formatters.py:15-16,25-29`は未指定時に従来経路を使う。製品RULE-4に記録。互換性試験の定義も存在する。 |
| helpと試験 | 製品71行に両者を記載。`__main__.py:16-20`にhelp説明があり、割合・互換性の試験定義がある。FR-103・FR-104を新たな詳細要求として重複させず、能力一覧を補う記述にしている。 |
| help明瞭性のhuman_needed | 製品114行は人の確認を代行せず受入済みとしない。検証本文34行および180〜192行に整合。文書上の未決なしと、人の受入未完了を混同していない。 |
| 旧識別子・旧回答 | 製品66〜68行、77〜79行、124〜128行にFR-1〜FR-3、RULE-1〜RULE-3、OQ-1〜OQ-5を保持。初回範囲とその後の追加も分離。 |
| merged templateと拡張 | `.template.md`と拡張の指示どおり、Open questionsが最終節にあり、指定の5列と空表を保持。CLI単一利用者の能力中心整理で、架空の人物ジャーニーを作っていない。 |
| 成果指標 | OQ-4の候補選択履歴を残しつつ、OQ-5の後続回答を優先し、今回は範囲外・利用者成果未検証・数値未設定を維持。 |
| memlogの旧決定 | 回収前はevent/changeのみで、旧回答のdecisionエントリが欠けていた。下記4件を追記して解消。 |

**本文への入力取りこぼし: 読んだ入力と今回の範囲では、追加修正を要する欠落なし。**

## 旧決定のmemlog回収

指定コマンド `uv run _bmad/scripts/memlog.py append --workspace _bmad-output/product/prd --type decision --text '...'` により、旧決定の回収であり新規決定ではないことを明記して追記した。

- OQ-1: 製品目的は頻出語を確認する道具。
- OQ-2: 主な利用者はローカルのテキストを調べるCLI利用者。
- OQ-3: 初回は既存機能のみ（旧FR・RULEの範囲）。後の割合追加で初回回答を遡及変更しない。
- OQ-4・OQ-5: 指標候補の選択履歴を保持し、後続回答を優先して成功の目安と成果指標による受入判定を今回範囲外とする。利用者成果は未検証、数値は決めない。

実行結果はすべて終了コード0・`ok: true`。各追記後のエントリ数は順に3、4、5、6と返った。既存エントリは置換していない。

## Top fixes

**なし。** 旧決定のmemlog欠落は本レビュー内で回収済み。helpの明瞭性は既に期末UATへ引き継がれており、PRD更新の修正事項や受入済み項目に置き換えない。

## 変更・検証範囲

- 変更: `_bmad-output/product/prd/.memlog.md`へのdecision追記のみ。
- 作成: 本ファイル `_bmad-output/product/prd/review-rubric.md`。
- 対象PRD、追加PRD、テンプレート、製品コード、試験本文は変更していない。
- コード照合・試験定義検索・既存検証本文の読解を実施。製品テストの再実行、人によるhelp評価、成果指標の測定は実施していない。
