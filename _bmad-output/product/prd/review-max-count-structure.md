# 製品PRD：structureレビュー

本書は、設計・実装・受入担当がwordfreqの現行機能と変更・受入の境界を確認するためのinitiative層の現状一覧である。

対象：`prd-product.md`。本体は編集していない。モデルはStrategic/Context（Pyramid）。冒頭の現状・状態、機能・横断規則、範囲、根拠・受入履歴という順と、人向けの見出し・一覧・参照は維持する。structureを完了してから、その提案をproseに引き渡す。新方針・新要求は加えない。

指定の`word_metrics.py`による総数は3492。preamble 21、目次147、Assumptions 40。日本語文字を個別に数える指標である。本文は見出し・preamble・目次を除いた節本文合計で評価し、Assumptions算入・除外を併記する。目次や回答表の削除で削減量を稼がない。

## Findings

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | §Change boundary、L115–131（590） | CONDENSE：S1へ置換。先行技術合格数・試験箇所数は下位記録に委譲。 | initiativeに必要な受入境界は維持。状態・未分類・禁止・先行受入待ちは削らない。削減量は実測欄。 |
| structure | §Glossary、L51–52（節全体291） | CONDENSE：S2の2行へ置換。 | 最小・最大それぞれの名称と上下限の意味を維持し、機能表・Rulesと重なる言い回しを短縮。削減量は実測欄。 |
| structure | §Features and requirements、L75（節全体374） | CONDENSE：S3へ置換。 | 下位委譲先を維持し案内文を短縮。削減量は実測欄。 |
| structure | §Users and journeys、L42（節全体119） | CONDENSE：「コードに基づく流れで、体験談ではない。」→「コード由来の流れ。」 | 実装由来という根拠区分を維持。削減量は実測欄。 |
| structure | §決定の記録、§Rules、§Non-goals、§MVP scope、§Open questions | PRESERVE：旧回答表全文、全ID、現行例外・対象外・未決なしを維持。 | 削減0。Rulesは現行一覧の意味を失いやすいため削減対象にしない。 |

## S1：Change boundaryの置換案

```text
変更は本PRDと作成・検証記録のみ。製品コード・試験・CLI・依存関係・追加PRD・承認済み仕様は変更しない。

旧追加PRDの「sort・percent未実装」は古い（現コード、Phase 04・06・07検証、`07-CONTEXT.md` G2・決定17〜19）。併用は承認済み、除外後分母は追加PRD回答による。Phase 06 CONTEXTのG2方針E・I1回答（最小単語長の完全名限定）と旧省略形仕様の差は維持。

`.planning/phases/` の先行受入待ちを保持する。
- Phase 01・02・04・06：人確認待ち。06はhelp・エラー・成果の区別3項目、禁止条件2件が未検証。
- Phase 07：`human_needed`。人確認7項目、未分類仮定3件、禁止条件3件。
- Phase 08：`human_needed`。人確認4項目（未分類2件、06・07/先行受入の引継ぎ）、先行禁止条件、06のlow security OPEN2。
- Phase 09：`human_needed`。人確認7項目（help・通知の理解、未分類3件、禁止条件1件、先行受入の継承）。

07〜09の未分類はunclassified/unresolved/null/flagged、07・09の禁止条件はunverified/flaggedのまま。先行未確認も保持。技術結果は各SUMMARY・VERIFICATION、08の互換性保守詳細は `08-ACCEPTANCE.md`、09の人確認詳細は `09-VERIFICATION.md`・`09-UAT.md`を参照。09追加PRDの「実装完了未確認」は作成時点の記録。

実装確認・各UATのpass/completeは人承認ではない。人確認はマージ時の受入で、製品方針の未決ではない。他環境・性能・利用者成果は未検証。全Python対応保証・製品の版別分岐は追加せず、追加実装後は本PRDを再照合する。
```

## S2：用語2行の置換案

```text
| 最小出現回数 | 候補語の出現回数の下限 |
| 最大出現回数 | 候補語の出現回数の上限 |
```

## S3：機能表後の置換案

```text
使い方は `--help`、互換・組合せは自動試験を参照。詳細は追加PRDと `openspec/specs/`（上限は `maximum-word-count/spec.md`）、試験保守は `cli-parser-test-compatibility/spec.md`、文書差分は Change boundary に委ねる。
```

## 実測と判定

4件の圧縮案と1件の保持判断。提案をメモリ上で適用し、同じ計数関数で再計測した。

| 提案 | 元 | 案 | 削減 |
|---|---:|---:|---:|
| S1 Change boundary | 590 | 479 | 111 |
| S2 用語2行 | 54 | 40 | 14 |
| S3 機能表後 | 60 | 50 | 10 |
| 利用の流れ末尾 | 19 | 9 | 10 |
| 合計 | — | — | 145 |

総数3492→3347、145削減（元総数の4.15%）。本文は3273→3128、Assumptions除外なら3233→3088。structureだけでは3000以内に届かない。proseで追加128超の削減が必要（Assumptions算入基準）。この不足を隠すために旧回答表・状態を削らない。

## 理解面のトレードオフ

先行Phaseの技術合格数を一覧から外すため、数値比較には下位記録の参照が必要になる。現行機能・制約・未受入状態は本書で確認できる。旧回答表と状態ラベルを温存し、削減によって承認済みと誤読させない。
