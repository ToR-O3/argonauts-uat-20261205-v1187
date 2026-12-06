# 製品PRD更新 structure

目的：設計・実装・受入担当向けのinitiative層の現状一覧。Strategic/Context（Pyramid）モデル、humans向け。

独立レビュー初稿実測：word_metrics全文3549、frontmatter・目次・Assumptions除外3325。約3000の目安を超過。

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | Document purpose 309 words | MOVE / CONDENSE：文書間の相違はChange boundaryへ移す | 採用。冒頭の検証経緯を減らす。 |
| structure | Change boundary 270 words | CONDENSE：変更境界と人の受入状態を整理 | 採用。根拠パス・human_needed・unverified/flagged・UAT passを人の承認としない条件は維持。 |
| structure | MVP scope 207 words | CONDENSE：依頼とFR/RULEの対応を一覧へ | 採用。旧回答の遡及変更は禁止のまま。 |
| structure | Glossary / Features / Rules | PRESERVE | 定義・能力・横断規則の役割差があるため保持。 |
| structure | 決定の記録 | PRESERVE | 個別回答とOQ-4/5の前後関係を維持。 |
| structure | Open questions | PRESERVE | 指定の空表と末尾位置を維持。 |

レビュー時の3変更案の削減見込みは336wordsであり実測値ではない。根拠と旧回答を維持して圧縮後、独立proseレビューは修正不要・提案0件。簡潔な常体、技術用語、ID参照、現状と対象外・未検証の区別を保持する。最終全文はword_metricsで3221words。frontmatter・目次・Assumptionsを除いた本文は親の最終検査で再計数する。

テンプレート入力reconciliation：目的・利用者・既存能力・RULE・対象外と指定未決表の重要欠落なし。CLI単一操作者のため架空のjourneyを足さず、詳細要求を下位へ委譲。OQ-5による成果指標除外を維持。AI/API/SLO/移行/ハードウェア/複数チーム等の追加節は今回の根拠がなく追加不要。
