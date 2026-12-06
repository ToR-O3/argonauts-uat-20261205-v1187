# Phase 07 — UI Review

**Audited:** 2026-12-07（JST）
**Phase:** 07-r-b97b2e06-wordfreq-exclude-word-top
**Role / Hook:** active profile の `gsd-ui-auditor` / `gsd-ui-review`
**Baseline:** UI-SPEC.md なし。abstract 6-pillar standards の適用範囲を確認した結果、frontend visual audit は非該当。
**Status:** NOT APPLICABLE — CLI-only（視覚品質の合格判定ではない）
**Screenshots:** not captured（対象製品にブラウザUIなし。撮影は実施していない）
**Interaction captures:** off（`workflow.ui_interaction_capture` の実効値 false）
**needs_human_review:** true（CLI help の明瞭性・理解。視覚監査の非該当とは別の未確認事項）

## Scope / 適用範囲の根拠

- active role 全文、skill、`workflows/ui-review.md`、`references/ui-brand.md`、agent-skills bootstrap を読んだ。Phase07 の PLAN 3件、SUMMARY 3件、CONTEXT 全文を確認した。
- installed `gsd-tools.cjs query init.phase-op 07` は phase_found=true、padded_phase=07、plan_count=3 を返した。SUMMARY 3件あり、既存 UI-REVIEW/UI-SPEC はなかった。
- `git diff --name-status f7bcb501d4061e21e8181685bd8c035b61d298f1..HEAD -- wordfreq tests` で実変更を確認した。製品は `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/tokenizer.py` の3ファイル、試験は `tests/test_cli.py` と新規 `tests/test_exclusion.py` の2ファイル。Python CLI の追加であり、HTML/CSS/frontend の変更はない。
- `wordfreq/` と `tests/` の frontend 拡張子検索は0件。追跡ファイルの HTML/CSS/SCSS/TSX/JSX/Vue/Svelte 検索も該当なし。`src`、`components.json`、root `HERMES.md`、`.hermes/skills`、`.agents/skills` は存在しない。configured agent-skills の `--skills-only` query は空だった。
- `pyproject.toml:5-14` は Python package `wordfreq`、runtime dependencies=[]、packages=["wordfreq"]。CLI は argparse と stdout のみ（`wordfreq/__main__.py:66-139`）。
- `.planning/config.json:21-56` には `ui_interaction_capture` の明示設定がない。installed `query config-get workflow.ui_interaction_capture --raw` は `false` を返した。設定は変更していない。

## Capture gates / 実施状況

- read-only の dev server 検出は実施。localhost:3000 は HTTP 200、5173 と8080 は000だった。3000の応答をこのCLI製品の画面と同定する根拠はなく、対象のfrontendが存在する証拠として扱わない。「dev serverがすべて不在」とも報告しない。
- 対象ブラウザUIがないため static capture を適用しなかった。Playwright/Chrome は起動せず、desktop/mobile/tablet の撮影、focus/hover 等の観測はしていない。
- `.gitignore` gate は撮影をしないため実行対象外。ユーザーの UI-REVIEW のみ書込み許可を優先し、`.planning/ui-reviews/` やその `.gitignore` を作っていない。未保護のキャプチャも作っていない。
- Interaction capture の状態は **off**。動的なブラウザ操作やコンソールの検証結果はない。
- `components.json` と UI-SPEC の第三者 registry 宣言がないため Registry Safety audit は実行条件不成立。registry のインストール・通信・取得はしていない。

## Pillar Scores

| Pillar | Score | Key Finding |
|--------|-------|-------------|
| 1. Copywriting | N/A | frontend copy なし。CLI help の機械検証と人の理解確認は後段に分離。 |
| 2. Visuals | N/A | 画面・視覚階層・画像・アイコンボタンなし。 |
| 3. Color | N/A | CSS、カラートークン、accent 配分の対象なし。 |
| 4. Typography | N/A | 製品が定義するブラウザfont size/weightなし。端末fontは未評価。 |
| 5. Spacing | N/A | DOM layout、spacing scale、responsive breakpointなし。 |
| 6. Experience Design | N/A | browser loading/error/empty/focus/disabled stateなし。CLIのエラー検証は別記。 |

**Overall: N/A（/24 は算出しない）**

非該当を4/4や24/24へ換算しない。未実施を0点の欠陥にも換算しない。公式テンプレートの1–4点・上位3修正枠はfrontend監査を前提とするため、このCLI-only scopeでは適用しない。

## Top 3 Priority Fixes

**視覚対象の優先修正: 0件。** 不在のfrontendについて3件の欠陥を作らない。

別枠の確認推奨は1件：人が `--help` を読み、繰返し指定、値の受理と一致の違い、NFC/NFD、先頭ハイフン値の修正方法を理解できるか確認する。これは製品の確定欠陥でも視覚スコアでもなく、既存の人確認待ちを保持するもの。ソースやhelp本文の修正は本監査で行っていない。

## Detailed Findings

### Pillar 1: Copywriting — N/A / CLI help の別枠確認

`wordfreq/__main__.py:72-82` の除外helpは、繰返し、値全体のcasefold完全一致、非分割・非trim、NFC/NFD非同一視、既存語境界、等号形式、受理と一致の違い、ASCII負数形、省略の曖昧化と完全形推奨、2語例を含む。`20-25` のformatterはトークン内を分割しない。

実行した80桁helpにもこれらの記述を確認した。ただし専門用語・正規表現を含む説明が人に明瞭かは、自動検査や本監査者のコード読解だけでは受入済みにできない。`07-02-SUMMARY.md:77-82,193-195` と `07-03-PLAN.md:143` の人確認待ちを維持する。

### Pillars 2–5: Visuals / Color / Typography / Spacing — N/A

変更製品は argparse、純粋Counter処理、casefold正規化。視覚用コンポーネント・CSS class・design tokenはない。画面のcontrast、60/30/10配分、font分布、8px scale、375/768/1440pxの描画品質は未評価であり、適合とは主張しない。CLI helpのCOLUMNS幅試験はブラウザのレスポンシブ試験ではない。

### Pillar 6: Experience Design — N/A / CLI診断の別枠確認

`wordfreq/__main__.py:109-135` は入力前引数検証、InputErrorのstderr/終了1、共通除外pipeline、stdout出力を実装する。`wordfreq/formatters.py:13-29` には空結果のtext空文字とJSON配列出力がある。これらはCLIの状態契約であり、ブラウザのerror boundaryやloading/focus stateの代替証拠ではない。

今回のfocused実行は以下のhelp/エラー範囲のみ。全suite、全除外出力、視覚/ブラウザinteractionは今回再実行していない。SUMMARY記載の過去の全suite成功を今回の測定値として転記しない。

## Real Execution Evidence

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider \
  --basetemp="$TMPDIR/07-ui-audit-help" -q \
  tests/test_cli.py::test_exclude_help tests/test_cli.py::test_exclude_errors

13 passed in 1.93s
exit 0
```

- help 3件（COLUMNS=20/40/80）とerror 10件。`tests/test_cli.py:610-646` は環境継承、説明欄の例数、意味要素、トークン非分割、入力なし終了0・空stderr、FileSource未読を検査する。
- `tests/test_cli.py:454-472` は除外有無のtop 0/-1の入力前診断、missing/invalid UTF-8/directoryの既存入力診断一致を検査する。
- `COLUMNS=80 PYTHONDONTWRITEBYTECODE=1 python3 -m wordfreq --help` を別途実行して実stdoutを読んだ（終了0）。これはテキスト出力の確認であり、スクリーンショットではない。
- 一時試験ファイルは指定 `$TMPDIR/07-ui-audit-help` のみ。bytecode/cache生成を抑止し、ソース・試験・仕様・設計・要求を変更していない。

## Files Audited / 読取り資料

- Phase07: `07-01-PLAN.md`、`07-02-PLAN.md`、`07-03-PLAN.md`、`07-01-SUMMARY.md`、`07-02-SUMMARY.md`、`07-03-SUMMARY.md`、`07-CONTEXT.md`（全読込み）。
- 製品: `wordfreq/__main__.py`、`wordfreq/tokenizer.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`pyproject.toml`（全読込み）。
- 試験: `tests/test_exclusion.py`（全読込み）、`tests/test_cli.py:454-472,610-646`（関連部分読込み・実行）。
- 設定: `.planning/config.json`（全読込み）。active profile のrole/workflow/reference/skillは監査手順の読取りのみ。

## Remaining Judgments / 権限境界

- CLI helpの明瞭性、値の受理と語への一致、エラー修正方法の理解は **human review pending**。視覚対象なしという結論で解除しない。
- REQ-14/15/16 の unclassified/flagged assumption、Phase07の未確認prohibitions、先行Phase01/02/04/06のhuman_needed・未確認判断はそのまま保持する。本レポートは人の受入・利用者成果・phase完了の証明ではない。
- 書込み成果物はこの `07-UI-REVIEW.md` のみ。設定の `commit_docs: true` にかかわらず明示指示に従いcommitしない。board、delegation、push/PR/merge、phase.complete、次工程は実施しない。
