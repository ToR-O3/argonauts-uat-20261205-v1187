# Editorial review

本書は設計・実装・試験の担当者が、割合表示の追加範囲と依頼者未決を区別するためのPRDである。読者は人、構成モデルは Strategic/Context (Pyramid)、文体基準は Microsoft Writing Style Guide。内容を変えず構成、次に文章の順で確認した。

## Structure

`word_metrics.py` の変更前計測は全体2208語相当、Document purpose 195、Downstream decisions 252、Open questions 295。日本語はこのスクリプト独自の分割による値である。

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | Document purpose の冒頭で用途を述べるが、未決による文書状態は後半まで分散 | 冒頭に「割合表示を追加し、未指定時の出力は維持する。分母・小数桁数の依頼者回答待ちの下書きである。」を置く | MOVE相当の状態要約を追加して、読み手が確定文書と誤読しないようにする。削減見積0語。 |
| structure | Downstream decisions の適用しない分野の列挙 | 条件付き節の省略理由は作業記録へ移す | CUT。仕様担当向けの実際の引継ぎだけを本文へ残す。 |

## Prose

構成の提案後に確認。CLI用語、番号、簡潔な日本語を保持する。理解を妨げる語法上の指摘はない。構成で削除対象とした箇所には文章修正を重ねない。

## Author disposition

構成提案を採用する。追加は既存の依頼と未決状態の要約であり、新しい主張ではない。新規要求や未決は増やさない。適用しない分野の理由はmemlogに保持する。文章の追加修正は不要。削除の文字数は編集後の実測で記録する。推奨2件、読者の理解を犠牲にする切捨てはない。
