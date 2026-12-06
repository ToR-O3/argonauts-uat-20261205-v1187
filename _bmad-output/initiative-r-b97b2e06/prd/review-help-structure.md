# Editorial structure review

本書は、設計・実装・検証の担当者が `wordfreq` の除外語指定の要求と受入条件を特定し、今回の対象と後続機能への依存を区別するための文書である。

- 対象: `prd-r-b97b2e06.md`。構成評価と提案の範囲は FR-102 の変更行（64行目）のみ。他の行・節の再構成は対象外。
- 構成モデル: Strategic/Context (Pyramid)。要求は Features and requirements に集約し、受入条件を該当要求と同じ行に置く既存構成を維持する。
- 読者: humans（設計・実装・検証担当者）。長さ目標は指定なし。
- 計測: `word_metrics.py` の実測で文書全体 2716 words、Features and requirements 節 299 words。日本語を含むスクリプトの計数値であり、文字数ではない。
- 差分確認: PRD の git diff は FR-102 の1行のみ。既存の説明要件を残し、2語除外の help 例 `--exclude the --exclude a` を1つ載せる受入条件が追加されている。

## 所見

修正を要する構成上の問題はない。

| Pass | Original Text | Revised Text | Changes |
| --- | --- | --- | --- |
| structure | Features and requirements / FR-102（64行目）: `--exclude` の説明に2つの単語を外す例 `--exclude the --exclude a` が1つ載っている | PRESERVE — FR-102 の「確認できる結果」セル内に維持する | 具体例を help の受入条件の直近に配置しており、繰り返し指定の説明を実例で補強する。冗長な重複ではなく、別節への移動や新節追加は不要。節の実測 299 words に対する削減は 0 words。 |

## 集計

変更提案 0件、維持所見 1件。全所見を受け入れた場合の削減は 0 words（原文 2716 words の 0%）。長さ目標は未指定のため達否判定なし。削除に伴う理解上のトレードオフはない。PRD 本文は変更していない。
