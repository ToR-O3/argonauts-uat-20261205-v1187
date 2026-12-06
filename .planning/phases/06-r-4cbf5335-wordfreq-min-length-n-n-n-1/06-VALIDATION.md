---
phase: "06"
slug: "r-4cbf5335-wordfreq-min-length-n-n-n-1"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-06"
---

# Phase 06 — Validation Strategy

実装後のNyquist監査（入力State A）。3 PLAN・3 SUMMARY・実ソース・実試験を照合し、全suiteを再実行した。自動契約はCOVERED、coverage gapは0。人の明瞭性・受入・利用者成果・2 prohibitionsはhuman_needed / flagged-unverifiedのまま。nyquist_compliantは自動検証網の充足だけを意味し、phase verifierや人の受入の合格ではない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0、既存 unittest / pytest |
| Config file | pyproject.toml（既存dev依存、追加設定不要） |
| Quick run command | 下記Command Registry C（成功済みprior commandを逐語再利用） |
| Full suite command | 下記Command Registry F（成功済みprior commandを逐語再利用） |
| Estimated runtime | 実行後監査の全suite101.11秒。焦点実行と全体実行を分離 |

## Sampling Rate

- 毎タスクコミット後：対象CLIまたはaggregator試験と既存min-countの焦点回帰。
- 毎wave後：全試験。実装後の検証に渡す前に全試験green。
- 目標feedback latency：30秒。新規追加後に再計測し、超過時は焦点実行と全体実行を分離する。
- 各自動コマンドの直後にXMLの失敗条件を置く。非ゼロ終了、0件収集、期待したstdout/stderr/終了の不一致を失敗とする。

## Per-Task Verification Map

3 plans / 3 waves / 7 tasks。06-01-01はframework-answers I1で明示skip、実装6 tasksは完了。以下の実在試験をFの全suite実行で再検証。承認済みspecの元81–94行との相違は06-01-SUMMARYに記録済みで、訂正Dは実行しない。

| Task | Wave | Requirement | Tests (existing files) | Command | Status |
|---|---|---|---|---|---|
| 06-01-01 | 1 | REQ-12 | 文書訂正なし、I1/06-01-SUMMARY参照 | D非適用 | SKIP (explicit I1) |
| 06-01-02 | 1 | REQ-12 | tests/test_cli.py: MinLengthTracerTests, MinLengthGuardTests, MinCountPipelineTests; tests/test_aggregator.py: MinLengthContractTests | F | COVERED / green |
| 06-01-03 | 1 | REQ-12 | test_min_length_outputs; test_filter_by_length_boundaries | F | COVERED / green |
| 06-02-01 | 2 | REQ-13 | tests/test_cli.py: test_min_length_help_contract (説明要素/未読) | F | COVERED / green; 人明瞭性human_needed |
| 06-02-02 | 2 | REQ-12 | test_min_length_syntax, usage_errors, exact_option_names, existing_grammar, help_error_order（全てmin_length接頭） | F | COVERED / green |
| 06-03-01 | 3 | REQ-12 | test_min_length_combined_tracer, default_compatibility, default_compatibility_canonical, combination_matrix, percent_half_up | F | COVERED / green |
| 06-03-02 | 3 | REQ-12,REQ-13 | test_min_length_empty_single, default_ten, input_errors, full_pipeline, leaves_input_and_git_worktree_unchanged; help全回帰 | F | COVERED / green; 人判断human_needed |

### 実行後監査証拠

- 再実行: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-gates-nyquist-full" -q .`
- 実結果: **1551 passed, 10 subtests passed in 101.11s、exit0**。PARTIAL/MISSING自動契約0、COVERED要件REQ-12/REQ-13。
- ソース: __main__.py:24の候補制限、37の通常int/default1、64–65のread前下限、71–79のfull分母/両選別/top/sort/formatter。aggregator.py:21–23の包含境界・別Counter。固定oracleと実subprocess/直接main read guardの双方を照合。
- 初回RED/隔離mutation証拠は各SUMMARYにあり、本監査では再実行したGREENと区別する。gapなしのためStep4/5の質問・gap-filling auditor spawnは非適用。試験・製品の追加変更なし。
- 導入済みsort/percentに関する「未導入時」シナリオは非適用（06-03-SUMMARY）。他OS/Python・大容量性能は保証しない。

### Command Registry（全てcheckout rootで実行）

<automated>git diff --check HEAD -- openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md</automated>
<fails_when>非ゼロ終了または空白エラー。Dは当該タスク未コミット差分に対して意図的に実行し、差分が空または元81-94行の要件/2場面以外を変更していれば内容レビューでも不合格。</fails_when>
D — [VALIDATED: bash -n exit 0]。機能試験でなく文書の差分/範囲確認。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py</automated>
<fails_when>非ゼロ終了、no tests collected/0件収集、担当する新試験未収集、または固定stdout/stderr/終了/未読oracle不一致。</fails_when>
C — [VALIDATED: prior_verify_commands]。既存の成功コマンドを逐語再利用。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-unit" -q tests/test_aggregator.py</automated>
<fails_when>非ゼロ終了、0件収集、担当する新unit未収集、Counter内容/identity/非破壊oracle不一致。</fails_when>
U — [VALIDATED: bash -n exit 0]。研究にある実在ファイル対象。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .</automated>
<fails_when>非ゼロ終了、0件収集、新規長さ試験未収集、既存min-count回帰失敗、固定oracleまたは入力/作業ツリー不変の不一致。</fails_when>
F — [VALIDATED: prior_verify_commands]。waveごと・phase gateに使用。

### Plan-time audit evidence

- canonical frontmatter.validate/verify.plan-structure: 3 plansともvalid=true。全taskにread_first/files/action/acceptance_criteria/verify/doneと失敗方向を付与。
- 新規試験symbolと全将来変更ファイルは各PLANの「Artifacts this phase produces」に列挙。構造成功は実装合格ではない。
- API coverage: canonical api-coverage.cjsにROADMAP Phase6節＋3plansを入力し、exit1 / detected=false / signals=[]。skipではない。外部API統合なし、COVERAGE matrix不要。
- assumption-delta scan 06 --json: detected=false / signals=[]。generalized noun/no-change、追加providerやoptional既定へ変えない。
- ORM/schema-push: wordfreq全ソース検索一致0、実ソースはローカルCounter CLI。DB/migration非適用。
- edge-probe: featurePRDで解決した要求＋確認結果の本文でapplicable8/unclassified0。8件全てD決定からexplicit受入条件に解決し、PLAN must_haves.truthsへlift（8=8+0、dismiss0）。短縮入力でのunclassified診断を正本入力の結果と混同しない。対応表は06-03-PLAN.md。
- prohibition recallは20 raw候補、routine14/canon-referral3をdrop、bespoke3から重複1を統合し2 retained。projectProhibitions実出力を06-02/03へdescriptorなしで保存。dispositionはunverified/flagged=true。人の確認までhuman_needed、false pass禁止。
- estimate-calibrationはfactor1/sample0/confidence low。全commandをbash -nで構文確認済み。計画中にpytest/新機能試験は実行していない。

## Wave 0 Requirements

- [x] tests/test_aggregator.pyの長さ境界、一致、既定1、非破壊、Unicode・空結果を実試験で確認。
- [x] tests/test_cli.pyのtracer、Unicode、整数/欠落/重複、完全名限定、help、未読、直積を確認。
- [x] 既存pipeline試験の両選別identity・元counts・回数選別保証を確認。
- [x] 各SUMMARYの自然RED/GREENと初回GREEN時の隔離mutationを区別。本監査は全suite GREENを再実測。

依存・framework・fixtureファイルの新設なし。scratchは `$TMPDIR`。I1により仕様訂正タスクはskipし、承認済みOpenSpecは変更しない。上のPlan-time audit evidenceは計画時点の履歴であり、当該訂正の許可/実行を現在の主張にしない。

## Manual-Only Verifications

全機能契約に自動検証を用意する。通知・helpの読みやすさの人の受入と、利用者成果の実証は未実施であり、自動試験や計画合格から推定しない。

## Validation Sign-Off

- [x] 適用される全実装タスクに実在するautomated verifyがある。文書タスクのI1 skipを明示。
- [x] 3タスク連続で自動検証が抜けない。
- [x] MISSING自動契約0、PARTIAL自動契約0。
- [x] watch-modeなし。
- [x] 全suite101.11秒、焦点実行との分離を維持。
- [x] 実装・実試験監査後に限りnyquist_compliant=true。

**Approval:** 自動検証網のみvalidated。help/通知明瞭性・受入・成果・2 prohibitionsはhuman_needed / flagged-unverified。phase verifier本体は未実行。

## Validation Audit 2026-12-06

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
