# 製品PRDと更新spineの入力照合

## 判定

**整合（文書更新として合格）。** 製品PRDから更新された製品spineへの要求の抜け・矛盾は確認できない。初回範囲の履歴、割合表示の追加範囲、英語help明瞭性の人の受入待ちを保持している。これは機能の再検証や人の受入完了の判定ではない。

本レビューは設計・実装・受入担当が製品要求と製品spineの整合を確認するための入力照合であり、文章校正や製品コードの変更提案を目的としない。

## 対象と照合根拠

- 入力：`_bmad-output/product/prd/prd-product.md`（以下 PRD）。
- 対象：`_bmad-output/product/architecture-product/architecture-product.md`（以下 spine）。
- 補助照合：追加PRD、feature spine、採用済み `openspec/specs/word-frequency-percentage/spec.md`、`.argonauts-line/inputs.json`、Phase 01検証報告本文、現行CLI・aggregator・formatters。
- レビュー方法：要求対応の追跡と境界条件の確認。本文の行番号は今回読み込んだ状態に基づく。

## 要求の網羅性

| 入力 | spineでの対応 | 照合結果 |
|---|---|---|
| 製品目的・利用者（PRD 34–42行） | Design Paradigm 27行、Structural Seed 93–108行 | 頻出語を確認するローカルCLIを維持。教材説明を製品目的へ置き換えていない。 |
| FR-1 入力ファイル（PRD 60行） | AD-1・AD-3・AD-4、対応表114行 | 単一ローカルUTF-8入力、取得責務と失敗経路が対応。 |
| FR-2 頻度上位（PRD 61行） | AD-1・AD-2・AD-4、対応表115行 | 共通計数と上位選択を維持。 |
| FR-3 text / JSON（PRD 62行） | AD-1・AD-2・AD-3、対応表116行、AD-6 | 共通pairsから両形式を出力し、未指定時の文字列表現も維持。 |
| FR-4 任意の割合（PRD 63行） | AD-5・AD-6、対応表117行 | 同一countsから全件総数と上位pairsを分離し、両形式へ共通の意味で渡す。 |
| RULE-1 casefold（PRD 71行） | AD-2、対応表118行 | casefold後のキー、追加Unicode正規化なしを保持。 |
| RULE-2 順位（PRD 72行） | AD-2、対応表119行 | 頻度降順、同頻度は正規化後の語のUnicode符号位置昇順を保持。 |
| RULE-3 入力失敗（PRD 73行） | AD-3、対応表120行 | InputErrorからstderr・失敗終了へ分離し、正常結果をstdoutに出さない。 |
| RULE-4 全件分母・未指定互換（PRD 74行） | AD-5・AD-6、対応表121行 | top前の全件総和を使用し、未指定時の追加列・項目を禁止。 |
| helpと自動試験（PRD 65行） | 対応表122行、検証契約125行 | 追加PRD FR-103・FR-104と採用済みOpenSpecへ接続。helpの説明要素と明瞭性の受入を区別。 |
| Non-goals（PRD 76–80行） | AD-4、Structural Seed 108行、Deferred 129–133行 | GUI・入力拡張・外部基盤・大容量保証を追加せず、詳細仕様の下位所有を保持。 |
| 初回と追加の境界（PRD 82–86行） | Design Paradigm 27行、対応表123行 | 初回FR-1〜FR-3 / RULE-1〜RULE-3と、別依頼によるFR-4 / RULE-4を区別。 |
| 成果指標（PRD 88–92行） | 対応表123行、Deferred 134行 | 今回の受入範囲外、利用者成果未検証、数値未設定、再開時の基準設定を保持。 |
| 変更境界・人の受入（PRD 94–98行） | Design Paradigm 27行、検証契約125行、Open Questions 138行 | コード・依存・CLI動作の変更を要求せず、人の明瞭性確認を代行しない。 |
| 回答済み事項（PRD 100–119行） | Open Questions 138行 | OQ-1〜OQ-5を再質問せず、分母・桁数の確定も保持。 |

## 追加範囲・境界の反証確認

- **履歴と現状：** 追加PRD 32行の「割合表示の選択肢はなく」とfeature spine 109行の「設計のみ」は過去時点の記述。spine 125行が明示的に来歴と区別しており、現行機能なしという誤読を継承していない。
- **上位件数変更：** AD-5は全件countsの総和と上位pairsを分離する。現行 `__main__.py` 35–39行も同じcountsから総数・上位を取得し、割合指定時のみ両formatterへ総数を渡す。表示件数で分母が変わる経路を要求していない。
- **割合の有無・空結果：** AD-5・AD-6は `None` と非負整数を区別し、空pairsでは計算しない。現行formattersも未指定経路と空結果をその契約で扱う。不整合な内部値の防御はDeferredで明示的に範囲を分けており、公開APIの追加要求へ拡張していない。
- **両形式の精度と互換性：** AD-6の整数half-up・2桁ASCII文字列・合計非補正・JSONの文字列percentは、feature AD-102および採用済みOpenSpecに一致。未指定時の旧出力維持とも矛盾しない。
- **入力失敗と出力失敗：** RULE-3の入力取得・復号失敗をAD-3で扱い、stdout書込み失敗への追加保証は別途Deferredとする。PRDにない保証を受入条件に追加していない。
- **設計確定と人の受入：** spineの `status: final` は文書確定であり、help受入完了とはしていない。Phase 01検証報告はfrontmatterの `status: passed` と本文の `human_needed` が異なるが、PRD 98行・spine 125行は本文と人確認要求を参照している。本レビューでも明瞭性は未受入のまま扱う。
- **文書の参照経路：** feature spineの旧 `openspec/changes/r-bf01ce20/...` 参照はgit上で削除状態だが、更新対象の製品spineは採用済み `openspec/specs/word-frequency-percentage/spec.md` を直接参照する。AD-101・AD-102の本文も読めるため、製品PRDとの照合を妨げる欠落とはしない。feature文書の参照先更新は本レビューの書込み範囲外。

## 指摘

対象の製品spineについて、入力PRDとの不整合・要求欠落として修正を要する指摘はない。

```json
[]
```

## 保持する未受入・制限

- 英語helpの明瞭性は人の受入待ち。説明要素の自動確認、文書確定、過去の機能試験成功では代替しない。
- 成果指標による受入判定は今回の範囲外であり、利用者成果は未検証。
- 本作業は文書と参照コードの照合のみ。機能試験を再実行したとは主張しない。
- 変更は本レビューの保存のみ。PRD、spine、feature AD-101・AD-102、コード、既存検証記録は変更していない。
