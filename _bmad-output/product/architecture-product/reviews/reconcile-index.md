# docs/index.md と Architecture Spine の照合レビュー

## 対象・制約

- 入力: `docs/index.md`（全5行）。
- 照合先: `_bmad-output/product/architecture-product/architecture-product.md`（全113行）。
- 補助確認: index が指す `_bmad-output/product/prd/prd-product.md`（リンク先の実在・文書用途のみ確認）。
- 入力、spine、PRD は変更しない。本記録のみを追加する。
- 照合観点は参照先、文書の役割・階層、範囲、入口からの到達性。不足を推測で要求に変えず、index 自体にない機能詳細の網羅性やコードの正しさは判定しない。

## 結論

index に明記された製品要求文書、initiative 層、担当者向けの用途に対する spine の明示的な矛盾・要求の取りこぼしは確認できない。一方、文書入口から spine に直接到達できるリンクはない。これは **index 側の導線不足**であり、spine が入力要求を欠落させたという指摘とは分ける。入力の「実装設計を作らない」は紹介先 PRD の用途説明であり、別成果物である architecture spine の存在自体との矛盾とは扱わない。

## 照合表

| 入力の根拠 | spine の根拠 | 判定 |
| --- | --- | --- |
| index:5 の `product-requirements` と PRD リンク | spine:13 の `../prd/prd-product.md`、101・109・113 の PRD 参照 | 整合。両者の相対リンクは同じ PRD を指す。役割名の文字列を spine に重複記載する必要はない。 |
| index:5 の「wordfreq 製品要求整理」 | spine:2、21 の `wordfreq` | 製品名は一致。architecture spine と製品要求整理の題名の違いは成果物の役割差であり、不整合ではない。 |
| index:5 の「initiative 層」 | spine:5 の `altitude: initiative` | 階層は一致。 |
| index:5 の「現在ある機能と依頼者の判断が必要な事項を区別」 | spine:25 の既存機能のみ、103〜109 の Deferred、111〜113 の Open Questions | 現行の拘束と将来の判断・再開条件を区別している。未決がないことは、将来の判断条件がないという意味ではない。 |
| index:5 の「細かい要求、実装設計、ストーリーの受入条件は作らない」 | spine:75〜89 の Structural Seed、105〜109 の下位への委譲 | PRD の用途を説明する文であり、spine 全体に設計禁止を課す入力とは読めない。spine の契約・構造記述を、この一文だけで違反と断定しない。 |
| index 全文の掲載文書一覧 | spine:15 の index 参照 | spine から index への参照はあるが、index から spine への直接リンクはない。下記 R-1。 |

## 指摘

### R-1 — 文書入口に architecture spine への直接導線がない

- **観点:** 参照・到達性（adversarial）。
- **箇所:** `docs/index.md:5`、`architecture-product.md:15,21`。
- **発生条件:** 設計・実装・受入の担当者が `docs/index.md` を入口として設計上の共通契約を探すとき。現状の掲載は PRD のみであり、architecture spine は列挙されていない。
- **根拠:** index は5行で、唯一の文書リンクは `../_bmad-output/product/prd/prd-product.md`。spine は index を sources に含めるが、逆方向の直接導線は入力にない。
- **影響:** 文書入口だけを参照した担当者が、AD-1〜AD-4、Capability → Architecture Map、Deferred を見落とし得る。別経路で到達できないとまでは断定しない。
- **対応案:** 文書一覧を更新する権限・工程で、architecture spine へのリンクと役割説明を追加するか、一覧に載せない方針を明示する。index:3 に `Argonauts: policy/documents.yaml` の注記があるため、手動追記の可否は別途確認する。注記だけでは自動生成の仕様や登録必須性は確定できない。
- **今回の扱い:** 記録のみ。入力・spine は変更しない。これは spine 本文への追記要求ではない。

## 非指摘・判定限界

- index は案内文であり FR-1〜FR-3、RULE-1〜RULE-3、技術スタック、依存方向等を列挙していない。これらが index にないことを spine の過剰設計・入力違反とは断定しない。個々の技術判断の妥当性は本照合の対象外。
- index が PRD のみを掲載することから、一覧が必ず全成果物を網羅すべきという規約までは導けない。R-1 は観測できる直接導線の不足であり、規約違反の断定ではない。
- PRD の Document purpose:30 は index:5 の紹介文と一致する。紹介文の制約を別文書に拡張しない判断の補助根拠とした。PRD 全要求に対する独立レビューを実施したという意味ではない。
- 実在する差分以上に指摘を水増ししない。入力の短さを理由に要求・承認・受入条件を補完していない。
