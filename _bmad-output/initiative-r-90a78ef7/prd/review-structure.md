# 構成レビュー

本書は、設計・実装・検証担当者が、対象6件だけをPython 3.12・3.14の両版に対応させ、製品とほかの試験を変えずに既存の検出意図を維持するための内部feature PRDである。

- 対象: `prd-r-90a78ef7.md`
- レンズ: structureのみ。人が読む文書として評価し、Microsoft Writing Style Guideを基準とする。
- 構成モデル: **Strategic/Context (Pyramid)**。結論・変更範囲・制約を先に示し、背景と根拠を後に置く。
- 計測: 指定の `uv run …/scripts/word_metrics.py` で全文 **1,946 words**。日本語を含む同スクリプトの計測値であり、文字数ではない。
- 以下は構成の提案のみ。原文・要求内容は変更していない。

| Pass | Original Text | Revised Text | Changes |
|---|---|---|---|
| structure | §Document purpose（125 words）が§Visionに先行し、§Rules（179 words）と§MVP scope（161 words）が要求・用語・非目標の後にある。 | **MOVE** — 目次後を `Vision → Rules → MVP scope → Users and journeys → Glossary → Features and requirements → Non-goals → Success metrics → Document purpose → Change boundary → Open questions` の順にする。目次も同順に合わせる。各節の本文は保持する。 | 変更の結論と「対象6件のみ／wordfreq・ほかの試験不変／検出意図維持」を先に読めるようにする。直接の入力・参照仕様は削除せず後段へ移し、読み手が範囲を把握する前に出典一覧を読む負担を避ける。両Python版の条件はVisionと後段のSuccess metricsに保持する。各節の計測値は左欄のとおり。移動のみのため削減 **0 words**。 |
| structure | §MVP scope最終段落（83行目）。`--min-length -1_0` の版別診断・終了コード・入力未読と、後続での具体化を説明している。節全体は161 words。 | **MOVE** — この段落を§Success metricsの冒頭に、既存の報告根拠としてそのまま移す。§MVP scopeには対象6件の識別と一括の最小変更という説明を残す。 | 対象範囲の一覧と、検証の背景となる観測事実を分ける。先の提案でMVP scopeを前に出しても、細かな診断例が要求より先行しない。新しい製品契約を作らないことと後続具体化の留保も段落ごと維持する。節単位の計測値を基準とし、段落単独の語数は未計測。移動のみのため削減 **0 words**。 |

## 集計と保持条件

- 推奨は **2件**。両方を採用しても削減は **0 words（0%）**、全文は **1,946 words** のまま。長さの目標指定はない。
- 人向けの目次・用語集・要求と成功指標の反復は、案内・定義・受入判断という別の役割があるため削除しない。可読性を犠牲にする短縮は提案しない。
- 対象6件のみ、`wordfreq/`とほかの試験は不変、Python 3.12・3.14の両版、検出意図の維持、未決なしという境界はすべて保持する。空のOpen questions表から新しい未決事項を作らない。
- 具体置換値・アサーション・端ケースの追加や選定は行わず、原文どおり後続工程へ委ねる。
