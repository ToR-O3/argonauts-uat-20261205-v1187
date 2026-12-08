# PRD rubric評価

## 判定

本PRDは、小規模CLI機能追加の能力・既存契約との境界・次工程への引継ぎが揃っており、仕様化へ進める（必須修正なし）。依頼で決まった細部はChange boundaryに保持され、FRを細分化せずに検証可能性を確保している。

## 最も重要な修正（最大3件）

必須修正は0件。3件に合わせるための指摘は追加しない。

## 評価対象と基準

- 対象：`prd-r-637e51ee.md`、`.memlog.md`、`.template.md`。
- 基準：指定の`rubric-planning.md`の5観点とテンプレートのDone when。
- 根拠照合：`.argonauts-line/request.md`、`.argonauts-line/inputs.json`、`_bmad-output/product/prd/prd-product.md`。
- 評価範囲：日本語・headless・機能単位の小規模変更。実装や下位仕様の正しさを検証したものではない。

## 観点別所見

| 観点 | 評価 | 重大度 | 箇所 | 所見・修正 |
|---|---|---|---|---|
| Decision-ready | strong | なし | Vision L32–34、MVP scope L69–71、Change boundary L77–92 | 最大単語長の追加と省略互換が主題として明確。上下限逆転、完全名限定、既存省略形維持を依頼どおり固定し、実装判断と製品判断を分離。修正不要。 |
| Earned | strong | なし | Users and journeys L36–38、Non-goals L65–67、Success metrics L73–75、.memlog.md L9–10 | 架空ペルソナ・数値目標・一般的NFRを追加していない。helpと自動試験も依頼由来。不要な任意節の省略理由が記録されている。修正不要。 |
| Testable | adequate | なし | FR表 L51–57、Rules L61–63、Change boundary L81–88 | FR-301は対象語の結果、FR-302は説明の確認、FR-303は具体的期待結果との合否で確認できる。説明中の「指定条件」と試験範囲はChange boundaryで補われる。具体的入力・期待出力・引数処理細部は次工程で定めればよく、FRへの追加は不要。 |
| Honest scope | strong | なし | Document purpose L28–30、Non-goals L65–67、Change boundary L79–92、Open questions L94–97 | 親の最大長対象外を今回変更すること、親文書更新は後工程であること、先行human_neededを解消しないことを明記。未決なしは依頼と一致し、空のOpen questions表もカスタム指示に適合。修正不要。 |
| Usable downstream | strong | なし | Glossary L40–47、FR・RULE L49–63、Change boundary L77–92 | Unicodeコードポイント、候補語、割合の分母が定義され、親の参照IDも解決する。FR/RULEは割当範囲301–400内。旧仕様と現行方針の差を注意書きに残し、下位工程で旧契約へ戻すリスクを抑えている。小規模変更として適量。修正不要。 |

## テンプレートのDone when確認

| 条件 | 判定 | 根拠 |
|---|---|---|
| 各FRをその高度で確認でき、journeyまたはneedに対応する | 適合 | L38でFR-301〜303に対応する利用順を示し、L51–57で依頼由来の能力と確認結果を定義。 |
| 製品を必要とする各journey beatがFRを持つ | 適合 | 最大長指定・help確認・開発者の試験実行の各行為がFR-301〜303に対応。実名の利用物語は本件では不要。 |
| Non-goalsと対象外が明示される | 適合 | L65–71とL79–92で非対象、今回範囲、文書更新と先行受入の境界を明示。 |
| hobby超の成果指標は対抗指標を持つ | 適用除外の根拠あり | 親PRDのOQ-5で成果指標による受入を範囲外と決定済み。本書L75もその境界を保持し、試験合格を成果実証に置換していない。対抗指標や数値を新設しない。 |
| 文書の形が製品に合う | 適合 | 単一CLI機能の能力仕様として整理。任意節を機械的に追加せず、理由は.memlog.mdに記録。 |
| 決定が利用者由来であり、節を埋める創作がない | 照合範囲で適合 | 依頼本文と親PRDに主要判断の根拠がある。headless評価なので利用者本人の記憶・承認を取得したとは扱わない。 |

Done when外のテンプレート末尾案内も、L92で実装後の再照合と学び・変更の更新を明記している。必須修正はないため、仕様工程で引継ぎ条件を具体化し、本PRDのFRを詳細化しない。
