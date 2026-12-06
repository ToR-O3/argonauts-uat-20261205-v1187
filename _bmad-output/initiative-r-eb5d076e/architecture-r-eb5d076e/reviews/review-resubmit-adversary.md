# Resubmit review — finalize_reviewers / adversary

## 判定

**新規指摘なし（findings: `[]`）。** 公式 customization の adversary lens「全 AD を字義通り満たす下位二実装が互換不能になる組」を独立に再確認した。既存 `review-adversary.md` の結論を変更する反例は構築できなかった。

## 再確認した境界

- **共有値・選択:** 親 AD-2 と子 AD-101 が casefold 済みの `(word, count)` のリスト、頻度と Unicode 符号位置による上位選択、空リストを固定する。generator、逆ペア、辞書順からの top 選択、追加正規化は適合実装にならない。
- **所有・状態経路:** CLI の形式分岐前一か所で表示順を決定し、両 formatter は同じ値と順序を既存書式で保存する。formatter ごとのソート、aggregator の表示順 API、状態の持越しは AD-101 または親 AD-1/AD-4 に反する。count の同順コピーと元リストの差は共有契約上の非互換ではない。
- **解析・失敗:** 子 AD-102 と参照仕様が通常 store/choices、全値検証、最後の有効値、help の処理順、解析→top 検査→入力取得、通知先・終了値を拘束する。独自先読み、最後の値のみ検証、入力失敗後の正常結果は適合しない。

## Q-101 と変更範囲

今回の変更範囲として指定された Q-101 の選択肢は、承認時に「権限のある工程で親 AD-2 を正式改訂し、子を再確認」、否認時に「親 AD-2 を維持し、word 表示要求を再検討」と明記する（対象104行）。いずれも現時点の親契約を暗黙に上書きせず、未承認の word 実装を許可しない。選択肢の明確化による新しい共有形・所有・状態遷移の穴は見つからない。

Q-101 自体は既知の衝突として未解決のまま扱った。word 案は承認と親子契約の整合化を前提に条件付きで評価しており、現状で親子すべての AD が同時充足できる、という判定ではない。**partial / draft を維持し、word 経路の実装開始と final 化は引き続き停止する。**

## 根拠と制限

対象・親 spine、既存 adversary review、feature PRD、参照 result-ordering spec、既存 CLI・aggregator・formatters・sources・tokenizer・CLI 試験を静的突合した。公式 `finalize_reviewers` は customization resolver の実行出力で確認した。対象フォルダは Git 未追跡のため、変更が Q-101 選択肢のみであること自体は Git 差分から証明できない。テスト実行や実装動作の検証は本再レビューでは行っていない。

書込みは本レビューのみ。親・子 spine、既存レビュー、製品コード、仕様、ステータスは変更していない。
