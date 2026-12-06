# Adversary review — result-ordering architecture

## 判定

**既知の親 AD-2 衝突を除き、新規指摘なし。draft と質問ゲートを維持する。**

公式 `bmad-review` の解決済み `adversarial` lens（`references/lens-adversarial.md`）を使用した独立レビュー。対象は architecture spine（docs）。他レビューの指摘は参照していない。Q1 は依頼の統一予定名 **Q-1** と同一の既知質問として扱い、表記変更は行わない。

親 AD-2 を文字通り同時適用すると `word` 経路はそもそも許可されない。この既知衝突を追加指摘に数えず、Q-1 が正式解消された場合の子 AD-101 / AD-102 に対しても、同じ入力・引数で契約上異なる結果を返す二実装を構成できるか攻撃した。下記の差異候補はいずれも明示契約により排除される。これは実装試験の合格や final 化の承認ではない。

## 攻撃と棄却根拠

| 攻撃候補（二実装の差） | 差異を排除する契約 |
| --- | --- |
| 全語の語順先頭 N 件を選ぶ／頻度上位 N 件を語順表示する | AD-101 は既存 `top_words(count_words(iter_tokens(text)), args.top)` による選択を固定。並べ替え対象は選択済みペアのみ。 |
| 選択境界の同頻度で初出順／Unicode 符号位置順を使う | AD-101 は頻度降順・同頻度なら正規化語の符号位置昇順を明記。 |
| sort 省略／明示 count で異なる順序を使う | AD-101 は両方で選択列の順序を維持。AD-102 は default=count。 |
| word で locale・追加正規化・元の綴りを使う／casefold キーを使う | AD-101 と親 AD-2 がキー・表示語・符号位置順を拘束し、再正規化とロケール照合を禁止。 |
| top 省略で全語を出す／既定10件を出す | 既存引数維持と spec「上位選択と表示順の分離」により既定10件を固定。 |
| text と JSON で別々にソートする／同じ列を使う | AD-101 が形式分岐前の単一所有点と同じ表示用ペア列、formatter の順序保存を要求。 |
| 空結果に空行や null を出す／既存表現を使う | AD-101 は空リストと既存書式を維持。現行 formatter と spec が text 空文字列・JSON `[]\n` を特定。 |
| 新表示順のため aggregator API や formatter API を拡張する／CLI 内で処理する | AD-101 は選択用 API への表示順追加・formatter の sort 引数・新モジュールを禁止。 |
| 重複 sort の最初を採用する／最後を採用する | AD-102 の単一値 store、全指定値の検証、有効重複は最後という指定で排除。 |
| 後続の有効 sort が先行不正値を隠す／即座にエラーにする | AD-102 と参照 spec が全指定値の解析時検証を要求。 |
| 独自事前走査で help を常に優先する／argparse 到達順に従う | AD-102 が既存 parse_args と spec を拘束し、先読み・エラー集約を禁止。 |
| top の範囲検査や入力取得を sort 検証より先にする／解析成功後に行う | AD-102 の解析成功→top < 1 検査→入力取得で排除。top の型変換は解析時という spec の区別も取り込まれている。 |
| 等号形式・前方省略を拒否する／受理する | AD-102 が省略形許可を維持し、等号形式・値欠落・前方省略を spec の契約に明示委譲。 |
| word の入力失敗時に空の正常結果を出す／stderr と終了1にする | 親 AD-3 と AD-102 が stdout 空・終了1を要求。正常結果へのフォールバックは不適合。 |

## 新規 findings

```json
[]
```

lens の「少なくとも10件」という探索要求に対して上表の候補を再点検したが、有効な追加指摘は残らなかった。件数を満たすため、明示済み契約への違反例や既知 Q-1、裁量として許可されたヘルプ折返し・変数名・試験分割を欠陥として水増ししていない。

## 根拠と範囲

- 子 spine: `architecture-r-eb5d076e.md`（適用ゲート、Inherited Invariants、AD-101、AD-102、Deferred、Open Questions）。
- 親: `_bmad-output/product/architecture-product/architecture-product.md`（AD-1〜AD-4、Structural Seed、Deferred）。
- 仕様: `openspec/changes/r-eb5d076e/specs/result-ordering/spec.md` 全要件。
- 補助確認: feature PRD、`wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`tests/test_cli.py`。
- 実装コード・親文書・子 spine は変更していない。動作テストは本レビューの実施範囲外。
