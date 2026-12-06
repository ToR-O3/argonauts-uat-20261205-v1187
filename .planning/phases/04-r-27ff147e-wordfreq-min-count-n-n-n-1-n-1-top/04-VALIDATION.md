---
phase: "04"
slug: "r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-06"
---

# Phase 04 — Validation Audit

公式 `gsd-validate-phase 04`、State A。verify:postのnyquist stepがactive、onError=haltを実コマンドで確認。両PLAN・両SUMMARY・実装・既存試験を照合し、REQ-10/REQ-11をCOVEREDと判定した。仕様・設計・要件文面は変更していない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | 既存pytest、unittest併用。追加installなし |
| Config file | pyproject.toml（既存dev=[pytest]） |
| 今回の対象試験 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/04-post-nyquist" -q tests/test_cli.py tests/test_aggregator.py -k min_count` |
| 実測 | exit0、103 passed, 317 deselected, 7 subtests passed in 4.83s |
| Quick契約 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full契約 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .` |
| 先行実測（04-02-SUMMARY） | CLI413 passed +3subtests、Full460 passed +7subtests、py_compile exit0。本フックでは親の後続regressionと重複する全体実行をしない |

## Per-Task Verification Map

全行のAutomated Commandは上記「今回の対象試験」。各taskにPLANのautomated/fails_whenがあり、連続3taskの欠落なし。

| Task ID | Plan | Wave | Requirement | Threat Ref | Test Type | Existing tests | Status |
|---|---|---|---|---|---|---|---|
| 04-01-01 | 04-01 | 1 | REQ-10 | T-04-06, T-04-SC | unit/real CLI E2E | MinCountTracerTests.test_min_count_tracer、MinCountContractTests.test_filter_min_count_contract | green / COVERED |
| 04-01-02 | 04-01 | 1 | REQ-10 | T-04-06, T-04-07, T-04-SC | unit/E2E/composition spy | test_min_count_outputs、compatibility、percent_denominator、sort_word、MinCountPipelineTests.test_min_count_pipeline | green / COVERED |
| 04-02-01 | 04-02 | 2 | REQ-11 | T-04-09, T-04-SC | real CLI E2E/read禁止 | MinCountHelpTests.test_min_count_help_tracer | green / COVERED |
| 04-02-02 | 04-02 | 2 | REQ-10, REQ-11 | T-04-08, T-04-09, T-04-10, T-04-SC | parser/E2E/read禁止 | test_min_count_syntax、usage_errors、input_errors、help_error_order、existing_grammar、MinCountValidationContractTests | green / COVERED |

## Requirement / Scenario Cross-Reference

- REQ-10: シナリオ1は実ファイルtracer、2〜9はoutputs/compatibilityとCounter/pipeline。10〜21はsyntax/usage_errors、22はinput_errors。percent全件分母とsort wordの指定追加2件も実行green。
- REQ-11: シナリオ23はfilenameなしhelp、stdout/終了0/stderr空/read未呼出し。包含下限・既定1の説明をN0/1/2、回数1/2/3、02→2の実結果と照合。
- 境界一致、casefold後計数、別Counter/元不変、整数保持、filter→topの順序/同一性、既定top10、同数Unicode順、text/JSON/空、ASCII JSON/改行を既存試験が検証。
- 字面ASCII fullmatch、完全形/equals、先頭ゼロ、重複全値解析/最後値下限、解析→top下限→min下限→read、InputErrorの終了1を実試験が検証。
- 既存--top等の略記、-- terminator、help-first/invalid-firstも確認。D-13に従い極端桁数試験は追加しない。
- REQ-10/11各boundary/precisionの4explicit truthsを実挙動へ追跡した。設計・仕様を新設/再解釈していない。

## Gap Analysis / Dispatch

MISSING=0、PARTIAL=0、COVERED=2 requirements。追加試験0、実装変更0。公式Step3の「No gaps → Step6」を適用したためStep4の人へのgap選択質問とStep5のspawnは不要。framework-answers.jsonの既回答（D-13等）を照合し再質問なし。subagentツールはこのtoolkitにないが、今回はgapなしのためspawn分岐自体が非該当。gsd-nyquist-auditor roleを読んで同roleの照合をinline fallbackで行った（独立subagent実行とは主張しない）。

## Sampling / Wave 0

- 各taskのRED/GREEN・mutation感度/復元は両SUMMARYの実証へ参照。今回REDを再生成/捏造しない。
- 試験基盤は既存、参照ノードは実在し今回収集・実行された。watch-modeなし。
- 今回対象実行4.83秒。60秒のfeedback目標内であり性能保証ではない。

## Manual-Only Verifications

機能要件のmanual-only gapなし。禁止「機能試験の成功を利用者成果の実証または人の受入済みと表示してはならない。」はdescriptor未配線、unresolved / unverified / flagged:trueを保持。理解しやすさ、人の受入、利用者成果の実証は未実施。nyquist_compliantは自動試験coverageの判定でありUAT承認ではない。

## Validation Sign-Off

- [x] 全taskのautomated/fails_whenを確認
- [x] 連続3taskの試験欠落なし
- [x] Wave0に未作成基盤なし
- [x] watch-modeなし
- [x] 今回対象試験103件+7subtests成功、先行Full460件+7subtestsの証拠を区別
- [x] 実測監査後のみnyquist_compliant=true

**Technical audit:** validated / nyquist-compliant。人の受入: 未実施。phase.complete・次phase・milestone完了は行わない。

## Validation Audit 2026-12-06

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
