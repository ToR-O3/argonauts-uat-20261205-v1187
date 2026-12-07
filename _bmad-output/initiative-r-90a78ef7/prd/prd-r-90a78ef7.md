---
title: "CLI試験のPython 3.12・3.14互換性"
template: prd
version: 1.1.0
status: final
created: "2026-12-08"
updated: "2026-12-08"
---

# CLI試験のPython 3.12・3.14互換性

## Table of Contents

- [Document purpose](#document-purpose) — 入力と読み手
- [Vision](#vision) — Python版依存の試験失敗を解消
- [Users and journeys](#users-and-journeys) — 開発担当者の必要
- [Glossary](#glossary) — 境界試験と突然変異試験
- [Features and requirements](#features-and-requirements) — FR-201・FR-202
- [Rules](#rules) — RULE-201・RULE-202
- [Non-goals](#non-goals) — 製品仕様の変更はしない
- [MVP scope](#mvp-scope) — 対象の6件
- [Success metrics](#success-metrics) — SM-201・SM-202
- [Change boundary](#change-boundary) — 今回の文書と後続の修正
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証担当者が、試験だけを直す範囲と維持すべき検出能力を共有するためのfeature層の要求文書。

直接の根拠は `.argonauts-line/request.md`。入力一覧と番号割当は `.argonauts-line/inputs.json`、文書検査条件は `.argonauts-line/conditions.txt` に従う。`.argonauts-line/learnings.json` は空である。

既存製品の範囲は `_bmad-output/product/prd/prd-product.md` に従う。参照した仕様は `openspec/specs/` 内の `minimum-word-count`、`minimum-word-length`、`result-ordering`、`word-exclusion`、`word-frequency-percentage` の各 `spec.md`。本書はこれらを再定義しない。

## Vision

開発担当者が、Python 3.12と3.14のどちらでも、既存CLIの境界と誤った修正を検査できるようにする。依頼者は試験用mainで6件の失敗を報告している。負数形の引数を値として受け取るargparseの版差を、製品の不具合と混同する試験期待を取り除く。

これは製品機能の追加ではない。利用者向けの単語集計とCLIの振る舞いは変えない。

## Users and journeys

対象は試験を実行・保守する開発担当者。必要なのは、両Python版で境界試験が通り、突然変異試験が誤った修正を引き続き検出すること（FR-201・FR-202）。利用者の体験談を補作せず、この保守作業に必要な能力だけを定める。

## Glossary

| 用語 | 意味 |
|---|---|
| 対象6件 | 境界試験4件と突然変異試験2件。MVP scopeで識別する |
| 境界試験 | 除外指定の有無や省略形を含む条件で、既存の短縮形と負の値の扱いの境目を確かめる試験 |
| 突然変異試験 | 意図的に誤らせた実装を既存の検査が見つけることを確かめる試験 |
| 版依存の期待 | 同じ引数でもargparseのPython版差によって成立しなくなる診断の期待 |

## Features and requirements

### 既存境界の検証

- FR-201: 開発担当者がPython 3.12と3.14の両方で対象の境界試験を実行できる。確認結果は、既存の短縮形と負の値の境目を確かめる4件が両版で合格すること。

### 誤った修正の検出

- FR-202: 開発担当者がPython 3.12と3.14の両方で対象の突然変異試験を実行できる。確認結果は、誤った修正を見つける能力を保った2件が両版で合格すること。

置換値と検出能力の維持条件はRules・MVP scope・Success metricsに従う。アサーションの具体形は後続仕様に委ねるが、版ごとの診断を無条件に許容したり、検査を外したりして合格させない。

## Rules

- RULE-201: 後続の変更を許すのは、`tests/test_cli.py` の `test_exclude_legacy_parser_boundaries` の境界試験の値と、`test_exclude_parser_mutations` 内のtarget対応表だけとする。検出先の既存試験を利用してよいが、その試験自体（tracerを含む）、`wordfreq/`、依存関係と製品機能は変更しない。
- RULE-202: 既存の短縮形・負の値の境界と突然変異の検出意図を保つ。試験の削除・スキップ・期待の弱化で失敗を隠さない。

製品PRDの RULE-1〜RULE-7 は現状維持の参照先であり、本書では定義し直さない。最小単語長の省略形などの既存文書差分や先行工程の人確認待ちも、本件で解消済みとは扱わない。

## Non-goals

新オプション、引数解析の製品修正、Python版による製品の分岐、集計・並び順・割合・除外の仕様変更は対象外。他のPython版への対応保証、既存文書差分の訂正、先行工程の受入完了も含めない。

## MVP scope

依頼された次の6件を一括の最小変更とする。

- `test_exclude_legacy_parser_boundaries` の4件（`exclusion0`〜`exclusion3`）：FR-201。
- `test_exclude_parser_mutations` の2件（`wave_terminal-runtime-exclusion`・`wave_terminal-global-negative`）：FR-202。

`runtime-exclusion` は、`if False` の変異を入れてもPython 3.12では従来のtracerが通るため、`-1_0` の置換だけでは直らない。target対応表を、両版の既定argparseでは負数として扱われるが製品は空白区切りの除外値として拒む `--exclude -５` を検証する既存試験（例：`test_exclude_parser`）へ向ける。変異後の誤受理をその試験が検出することを確認する。

`global-negative` のASCII限定正規表現では負数と扱われず、両版の既定argparseでは負数と扱われる `-５` の行を境界試験に残す。`-1_0` を `-10` などに置き換えた後も、この行によって当該変異を両版で検出する。

## Success metrics

依頼者によれば、`--min-length -1_0` はPython 3.14では負数の値として扱われ、期待は `--min-length must be >= 1`。Python 3.12では `argument --min-length: expected one argument` となる。置換値は両版で整数として受理され、1以上かの検査に到達し、同じ `--min-length must be >= 1` を出す値とする（レビューで確認済みの例：`-10`・`-５`）。終了コード2・標準出力なし・入力未読も保持する。`-1e3` のように版によって値欠落と整数変換失敗に分かれる値では代用しない。これは既存境界の検証条件であり、新たな製品契約ではない。

- SM-201: FR-201・FR-202を検証する。依頼時の現状はPython 3.12で対象6件が失敗との報告。目標はPython 3.12・3.14それぞれで対象6件すべて合格すること。両版の実行結果を別々に記録し、一方だけの合格で代用しない。3.14側は下記のpytestを持つ実行ファイルを使い、突然変異試験の子プロセスも既存の `sys.executable` を維持する。pytest不在や子プロセスの起動失敗を、変異を検出した証拠としない。
- SM-202: SM-201の対抗指標として、検出能力と変更範囲の退行を確認する。目標は対象の誤修正を引き続き検出し、ほかの試験の新規失敗がなく、RULE-201に反する製品コード・ほかの試験の変更がないこと。全試験の結果と差分で確認する。

依頼されたPython 3.12の実行条件は `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`。本工程でこの条件のPython 3.12.15・pytest 9.0.3を確認した。レビュー時のpytest 7.4.3とは異なるため、後続の検証記録には実際の版を残す。

Python 3.14は、pytest 9.2.0を持つ実行ファイル `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`（Python 3.14.9）で `-m pytest -q` を実行する。pytestのない `~/.hermes/tools/python-3.14.9` を代用しない。環境が変わった場合は実行ファイルとpytestの存在・版を再確認する。本工程は起動環境の確認までで、試験修正・両版の試験合格は未検証である。

## Change boundary

本工程は本PRDとその作成・検証記録だけを作る。後続工程で対象試験を直す際も、製品コードを変更しないという依頼を守る。依頼者の「未決事項は無い」を保持し、技術的な置換値の選定を新たな依頼者判断にはしない。

AI動作、画面体験、複数チーム展開、運用連携、個人データ、公開API改版、性能保証、利用者移行、ハードウェア配備は本件に追加しない。開発者向け説明と受入条件は既存の各節に集約し、個別のストーリーや設計は後続へ委ねる。製品成果の新しい数値目標は設定しない。

後続で修正が完了した時点で本PRDを再照合し、実行結果と学びを反映する。要求の整理・精緻化はSofia、必要な設計はその後のアーキテクチャ工程へ渡す。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|
