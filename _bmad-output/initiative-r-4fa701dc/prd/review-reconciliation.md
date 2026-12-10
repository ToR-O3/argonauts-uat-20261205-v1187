# 元入力との reconciliation

## 判定

合格。元要求の欠落およびreview 4件の引継ぎ欠落に、重大な指摘なし。順位付け対象なし。PRDへの修正要求なし。

PRD単独の新規読者判定を `review-reader.md` に保存した後で本照合を実施した。本書は文書間の整合性レビューであり、実装・試験の合格、公式検査の実行、人の受入完了は判定しない。

## 読了した資料

- `.argonauts-line/inputs.json`、`request.md`、`review.json`、`conditions.txt`
- 本folderの `prd-r-4fa701dc.md`、`.memlog.md`
- `inputs.json` のproduct指定先 `_bmad-output/product/prd/prd-product.md`（参照のみ）
- `inputs.json` のspecs指定先8件（いずれも `openspec/specs/` 配下、参照のみ）:
  - `cli-parser-test-compatibility/spec.md`
  - `maximum-word-count/spec.md`
  - `maximum-word-length/spec.md`
  - `minimum-word-count/spec.md`
  - `minimum-word-length/spec.md`
  - `result-ordering/spec.md`
  - `word-exclusion/spec.md`
  - `word-frequency-percentage/spec.md`

## 元要求の照合

| request.mdの要求 | PRDの反映先 | 判定 |
|---|---|---|
| 値なしの `--word-first` を追加、既定無効 | FR-401、RULE-401 | 一致 |
| textを「単語<TAB>回数」にする | FR-401 | 一致 |
| percent併用は「単語<TAB>回数<TAB>割合%」 | FR-402 | 一致 |
| jsonは指定しても現行と同じ | FR-403、Change boundary | 一致。割合あり・なしの構造・値・順序・表現も保持 |
| 単語の選び方・並び・割合の値を変えない | RULE-403、親規則参照、Glossary | 一致。行の表示順と行内列順を区別 |
| 指定しないときの出力は現行と同じ | RULE-401、Change boundary | 一致 |
| 回数・長さ上下限と同様に完全名のみ | RULE-402 | 一致 |
| 他の既存選択肢とその短縮形を変えない | RULE-402、Non-goals、API contract and versioning | 一致。パーサー全体の省略無効化を防いでいる |
| helpに説明、試験を追加 | FR-404・FR-405、Developer experience | 一致 |
| 未決事項なし | 空のOpen questions表 | 一致 |

## review 4件の引継ぎ照合

番号はreview.jsonのfindings配列順。FRへ失敗詳細を追加させず、Developer experienceの引継ぎと `.memlog.md` の決定を合わせて照合した。

| 件 | 元指摘の要点 | PRDの引継ぎ／記録 | 判定 |
|---|---|---|---|
| 1 | 明示値 `--word-first=VALUE` の拒否と反復指定。提案は読込前・終了2・stdout空、反復は1回と同じ | Developer experience第1項（100行）は値付き・反復の扱いを後続で明記する。`.memlog.md` 最終decisionは拒否時の詳細と反復同一結果を明示して後続へ渡す | 欠落なし。詳細は未確定の技術仕様として保持 |
| 2 | helpと不正な明示値の処理順。先行エラーと先行helpを区別 | 第2項（101行）は両方の引数順と既存help処理順の互換性をシナリオ化する。memlogも左から順の処理を引継ぐ | 欠落なし |
| 3 | 数字語と回数が同じ文字列では列交換の不実装を検出できない | 第3項（102行）は異なる文字列の入力を要求し、同一文字列の数字語だけを列順判定の根拠にしない | 欠落なし |
| 4 | 短縮形拒否の診断をmax-count短縮形シナリオへ揃える。読込前・終了2・stdout空・短縮形誤りの通知 | 第4項（103行）は診断確認を最大出現回数仕様へ揃え、memlogは詳細な提案も保持する。完全名案内を新しい必須契約にしない | 欠落なし |

後続担当は `review.json` 原文、PRDの参照先、memlogの詳細を入力にしてシナリオを確定する。PRDだけで失敗の期待値を全て確定していないことは、conditions.txtの「端の場合や失敗時の細かい動きは次工程の仕様で決める」に適合し、引継ぎ消失ではない。

## 既存仕様・親文書との境界

- 割合表示仕様の値なしフラグ・反復・明示値拒否（9〜23行）とhelpの順序（96〜110行）が、指摘1・2の後続照合先になる。最大長仕様のhelp順序（155〜174行）と表示順仕様の優先規則（140〜158行）も整合する。これらは新たな依頼者判断ではない。
- 最大回数仕様の短縮形シナリオ（41〜43行）は、入力読込前・stderrへの短縮形誤り通知・stdout空・終了2を求めるが、完全名を診断に表示することは要求していない。PRDが完全名案内の必須化を避けるのは元契約に忠実。
- 最小長仕様の旧省略形（81〜94行）と未導入条件（134〜152行）を現在の基準に戻していない。親PRD Change boundary、最大長仕様の完全名限定・既存省略形維持（39〜54行）をPRD Change boundaryが明示的に維持している。
- 回数上下限・長さ上下限・除外・top選択・sort表示順・除外後の割合分母は、親規則と各仕様を参照して不変。textの従来列順は指定時のみ交換する追加契約であり、割合・表示順仕様の既定列順を無条件に破る要求ではない。空結果・改行・入力失敗等は「その他の出力表現を維持」「既存エラー契約を変えない」に含まれ、FRへの再掲は不要。
- parser互換性仕様は既存境界・変異検出・版別検証証拠と当該保守工程の狭い変更範囲を定める。PRDはその履歴を今回のコード変更許可へ流用せず、実装完了・先行の人確認待ち解消も主張していない。
- 親文書の人受入待ち、成果指標の範囲外・未検証を維持する。技術詳細の後続仕様化を人判断のOQにせず、review.jsonのask・assumptionsが空であることとも一致する。

## 条件・変更範囲

FRは利用者／開発担当の能力と確認結果に留まり、詳細な失敗シナリオを増設していない。割当範囲のFR-401〜405・RULE-401〜403を用い、親規則を再定義せず参照している。Open questionsは指定の5列の見出し・区切りのみ。memlogの既存decisionは変更していない。

今回の書込みは同folderの `review-reader.md` と本書のみ。PRD本文、既存product、既存specs、元入力は変更していない。C1の公式check_ids.pyやline checkは本レビューでは実行しておらず、機械検査の新たな合格を主張しない。
