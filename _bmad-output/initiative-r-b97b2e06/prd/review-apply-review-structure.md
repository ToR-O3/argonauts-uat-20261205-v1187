本書は、設計・実装・検証の担当者が `--exclude WORD` の今回の追加範囲と、後続機能の導入に依存する要求を区別するための feature PRD である。

構成モデル：Strategic/Context（Pyramid）。人間の読者向けに、結論・対象範囲を先に示し、その後に根拠と要求の詳細を置く観点で確認した。適用スタイルは Microsoft Writing Style Guide。語数は `word_metrics.py` の計測値（文書全体 3,005 語）による。

| Pass | Original Text | Revised Text | Changes |
| --- | --- | --- | --- |
| structure | §MVP scope（108語、81〜83行）。今回の対象と条件付き要求の区別が、要求・規則・対象外の説明より後にある。 | MOVE：本文を変更せず、§Vision の直後、§Users and journeys の前に移す。目次も同じ順序にする。 | 今回仕様化する FR-101・FR-102 と、後続導入に依存する FR-103・`--sort` 併用の境界を、個々の要求を読む前に把握できる。§Document purpose の背景説明や §Features and requirements の局所的な注意書きは残し、対象範囲の要約だけを前倒しする。移動対象108語、削減0語。 |

提案は1件。すべて採用した場合の削減は0語（原文の0%）。長さの目標は指定されていない。内容の削除による理解上の損失はない。FR の端条件を確定・追加する提案は行わない。機械決定行・状態・日付と決定の記録を保持し、§Open questions は必ず末尾に残す。
