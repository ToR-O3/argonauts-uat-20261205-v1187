# 製品PRD：prose 所見

本書は、設計・実装・受入担当が現行仕様と未検証・人受入待ちを区別するための文書である。先行する `review-word-first-structure.md` の所見を受け、未変更の `prd-product.md` を確認した。構成レンズにCUT・MERGE指定はなく、圧縮候補内も意味を保つ最小修正だけを提示する。

文体は簡潔な技術参照文。体言止め、FR/RULE/OQ参照、casefold、Unicode符号位置、human_needed等の状態識別子は意図的な表現として保持する。日本語化の好みだけでは直さない。前付け・構造記法・決定回答表・空Open questions表は編集対象外。

| Pass | Original Text | Revised Text | Changes |
| --- | --- | --- | --- |
| prose | §Features and requirements、FR-11：「選択済みの語・回数を変えず、表示順適用後の列を反転して読む」／§Rules、RULE-10：「最後に両形式の表示列を反転する」 | FR-11：「選択済みの語・回数を変えず、表示順適用後の行順を反転して読む」／RULE-10：「最後に両形式の結果の並びを反転する」 | 「列」が行内列順を変えるFR-12と衝突している。同じ問題を一件に集約。JSONをtextの行構造と同一視しないよう、両形式にまたがる箇所は「結果の並び」とする。選択・表示順適用・最終反転の順序は不変。 |
| prose | §Document purpose：「詳細は下位、未確認は Change boundary へ。」 | 「機能詳細は追加PRD・仕様へ、未確認事項は Change boundary へ。」 | 「下位」の参照先を本文に既にある文書種別で示す。冒頭の圧縮調は維持し、新しい根拠を足さない。 |
| prose | §Change boundary：「先頭passed・UAT pass/completeより本文human_needed・未確認を優先。」 | 「文書冒頭のpassed・UATのpass/completeより、本文のhuman_needed・未確認を優先する。」 | 位置・状態名・比較関係を分離。「合格なら人承認済み」という誤読を防ぐ。状態名は翻訳・統合しない。 |
| prose | §Change boundary：「07〜09/12/13/15は `human_needed`」 | 「Phase 07〜09・12・13・15は `human_needed`」 | Phase番号の範囲と列挙を明示。対象Phaseも状態も変えない。他の人数・比率に用いられる「/」を一律置換しない。 |
| prose | §Change boundary：「Phase15全試験の記録は12843 passed・既知1 failed・10 subtests passed、新回帰0であり全成功ではない。」 | 「Phase 15の全試験記録は12843 passed・既知1 failed・10 subtests passed。新回帰は0だが、全成功ではない。」 | 試験記録とその評価を分ける。数値・成功／未成功の境界はそのまま。既知失敗や旧監査を解消済みとしない。 |
| prose | §Features and requirements：「FR-4〜FR-11は両形式、FR-12はtextのみを変える。」 | Consider: 「FR-4〜FR-11はtext・JSONの両形式に適用し、FR-12はtextの列順のみを変える。」？ | 「両形式を変える」が任意指定時の出力変化なのか適用範囲なのか読み取りにくい。適用範囲の説明を意図する場合のみ採用する。新しい挙動は定義しない。 |

## 適用範囲

所見6件。最小の修正は、最初の一件だけで「行順」と「行内の列順」を分けること。構成レンズの目次圧縮と独立に採否を決められる。これは可読性の修正であり、削減量は構成側の概算に上乗せしない。原文の実測3,559語に対する圧縮見込みと約3,000語の達成留保は、structure報告を参照。

決定済みOQの再質問、新規の成功保証、human_needed・未検証・未受容の解除は提案していない。本文の直接変更はない。
