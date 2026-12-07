# 製品PRD prose確認

本書は、設計・実装・受入担当者が、wordfreqの現行の製品範囲と今回の試験互換性保守の境界・未確認事項を把握するための文書として読む。

- 対象：`prd-product.md`。人間の読者を想定し、理解を妨げる表現のみを確認した。
- 維持する文体：短い常体、表と列挙による一覧性、FR・RULE・OQの参照、casefoldやUnicode符号位置などの技術用語、技術確認と人の承認を区別する状態値の明記。簡潔さや英日混在そのものは問題としない。
- 前段の構造モデル：Strategic/Context（Pyramid）。`review-maintenance-structure.md`を参照し、採用済みの状態先出し・Glossary／FR共通条件／Success metrics／Change boundaryの圧縮を再提案しない。RULE、旧OQ回答表、空の未決表を保持する。
- `word_metrics.py`による現対象の実測は全文3207語、Features and requirementsは358語。前段所見の3455語は改稿前の値であり、今回の基準には用いない。

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| prose | §Features and requirements、FR-7（L70）：「下限以上の長さを候補に上位選択する」 | 「下限以上の長さの語を候補に上位選択する」 | 候補になるのは「長さ」ではなく「語」。省略された集計対象を補い、FR-6と同じく語を候補にすることを明示する。最小単語長の定義・処理順は変えない。 |

所見は1件。その他に理解を妨げるprose上の問題は認めない。語数削減は目的とせず、削減量・削減率は算定しない。長さ目標の達否や構造提案の再評価は本確認の対象外。提案に伴う理解上の代償はなく、対象PRDは編集していない。
