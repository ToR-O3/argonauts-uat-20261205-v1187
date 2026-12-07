# 最大出現回数追加後の製品PRD — rubricレビュー・入力照合

## 判定

**PASS（文書レビューとして）。重要な欠落・矛盾なし。製品の人受入を意味しない。**

対象：`_bmad-output/product/prd/prd-product.md`。initiative層の現状一覧として、最大出現回数をFR-9・RULE-8へ追加し、細部をfeature PRDとOpenSpecへ委譲している。製品PRD・入力文書は変更せず、本記録のみ作成した。

## Rubric

| 観点 | 判定 | 根拠 |
|---|---|---|
| decision-ready | PASS | 目的・利用者・初回範囲は旧回答に依拠。今回の追加範囲をMVP scopeで分離し、製品方針の未決とマージ時の人確認を区別している（30、98〜107、129〜149行）。再承認の質問を増やしていない。 |
| earned | PASS | 最大出現回数の包含上限、省略時互換、上下限逆転、割合分母は入力PRDの規則に対応。架空の人物・利用実績・目標値は追加していない。旧OQ回答の意味を変更していない。 |
| testable | PASS | FR-9は「上限以下の語を候補に上位選択」という観察可能な結果。RULE-8とRULE-2・4・7が合算後の境界、選別順序、分母、逆転時の空結果を確定する。引数・通知・出力詳細の委譲は層に適合する（73〜88行）。 |
| honest scope | PASS | 技術検証と利用者成果・人承認を分離。成果指標はOQ-5により範囲外・未検証。human_needed、未分類flag、未検証禁止条件、先行未確認とsecurity OPEN2を保持している（111、121〜135行）。 |
| downstream usable | PASS | FR/RULEと依頼番号の対応、追加PRDのパス規約、上限の正本仕様、Phase09 VERIFICATION/UATへの参照がある。最大単語長など隣接機能の追加を防ぐ非目標も維持。新たな実装設計・試験シナリオの本文転記は不要。 |

## 入力ごとの欠落・矛盾照合

| 入力 | 照合結果 |
|---|---|
| run内 `.memlog.md` | 旧目的・利用者・初回既存機能のみ・OQ-4からOQ-5への経緯を維持。Phase08以前の人確認・未分類・禁止条件の保持方針も継続。欠落・矛盾なし。 |
| run内 `.template.md` | initiative層の能力一覧・横断規則・非目標・変更境界の構成に適合。単独CLIの流れを架空の人物体験談にせず、根拠のない任意節や数値目標も増やしていない。欠落・矛盾なし。 |
| `_bmad-output/initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md` | FR-201とRULE-201・202・204をFR-9/RULE-8へ、RULE-205をRULE-2へ、RULE-206をRULE-4へ反映。両形式対応・指定語除外との順序も維持。FR-202のhelp、FR-203の試験、RULE-203の整数条件・桁数・完全名限定は75行の追加PRD・下位仕様参照へ委譲しており、この層の欠落ではない。「実装完了未確認」は入力作成時点として129行で区別。矛盾なし。 |
| `_bmad/custom/facilitate-templates/argonauts-line-open-questions.md` | Open questionsが本文末尾にあり、指定5列の空表を保持。テンプレートの説明コメントを製品本文に混入させていない。新規未決なしとの記載は、人確認待ちを取り消していない。欠落・矛盾なし。 |
| Phase09 `09-VERIFICATION.md` | 本文human_needed、技術15/15、保存された両指定Pythonの各4265 passed・10 subtestsの記録と一致。人確認7項目、REQ-19/20/21のunclassified/unresolved/null/flagged、禁止条件unverified/flagged、先行受入継承を129行で保持。独立verifierの新規全suite実行は3.12のみ、3.14は保存原本監査であるが、製品PRDは両版を新規再実行したとは述べていない。欠落・矛盾なし。 |
| Phase09 `09-UAT.md` | complete・7件passと、末尾の「マージ時へ引継ぎ／回答代行・受入完了を行わない」を両方確認。製品PRDはpass/completeを人承認に変換せず、VERIFICATION本文のhuman_neededを保持。入力記録間の機械状態と人確認状態の差を隠していない。欠落・矛盾なし。 |

## 履歴・境界の確認

`git diff -- _bmad-output/product/prd/prd-product.md`と本文を照合した。既存FR-1〜FR-8、RULE-1〜RULE-7、OQ-1〜OQ-5は維持され、追加はFR-9・RULE-8。既存RULE-2・4・7の変更は上限との適用関係であり、旧規則の撤回ではない。「決定の記録」の個別回答表に差分はない。Phase08の技術数値の本文省略も、元記録への参照と未確認状態の維持を伴う適切な圧縮である。

重要指摘なし。既知の注意点は、VERIFICATIONのfrontmatter passedおよびUAT complete/passを人承認と誤読しないこと。これは対象PRDで既に対処済みのため、修正要求としない。

本レビューは文書・差分・既存検証記録の照合であり、製品試験の再実行、flag解除、禁止条件の人判断、マージ時受入の代行はしていない。
