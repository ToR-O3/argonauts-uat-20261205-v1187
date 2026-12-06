# 構成・文章レビュー

本書は設計・実装・検証担当者が、最小単語長の追加要求と既存動作の維持条件を共有するためのPRDである。構成モデルは Strategic/Context（Pyramid）、読者は人間、スタイル基準は Microsoft Writing Style Guide。構成、次に文章の順で独立レビューした。

レビュー時の公式 word_metrics.py 実測は総語数1955、Vision 111、Non-goals 127、Change boundary 189。日本語の分割を含む同スクリプトの計測値である。

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | Vision | MOVE: 目次より前へ | 不採用。標準の節構成と目次からの参照性を保つ。現行でも目次が冒頭で価値の位置を示す。提案の削減語数は0。 |
| structure | Non-goals と Change boundary | MERGE: 変更範囲と非対象 | 不採用。追加しない機能と既存製品の互換境界を分け、次工程から独立に引用できる形を保つ。提案の削減語数は0。 |
| prose | 対抗する確認として、省略時の結果、 | 既存動作の維持を確認するため、省略時の結果、 | 採用。回帰試験の目的を明確化し、確認対象は変えない。 |

構成の提案は2件、採用0件、削減0語。文章の提案は1件、採用1件。内容の追加や依頼者判断の変更はない。
