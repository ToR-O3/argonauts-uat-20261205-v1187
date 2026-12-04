---
phase: "02"
slug: "r-eb5d076e-wordfreq-sort-count-word-2-top-arg"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-05"
---

# Phase 02 — Validation Strategy

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest（既存環境、installなし） |
| Config file | pyproject.toml（pytest専用設定なし） |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-audit" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-audit" -q` |
| Runtime evidence | 2026-12-05独立audit実行: Full **357 passed in 26.95s**, exit 0。CLIを含む全suite、skip/xfailなし。Quickの別実行は今回なし。SUMMARYの実装時最終Quickは311 passed in 26.79s、Fullは357 passed in 33.49s。 |

## Sampling Rate

- 毎task commit後はQuick、毎wave完了後とverify-work前はFull greenを要求する。
- 目安のfeedback latencyは30秒。今回Full 26.95秒、実装時最終Full 33.49秒。最大30秒の保証ではなく、環境依存の観測値。
- 全taskにautomated verifyとfails_whenがある。非ゼロ終了または試験0件収集を失敗とする。
- 本監査はphase.complete/transitionを実行しない。

## Per-Task Verification Map

全PLAN/SUMMARY・実コード・canonical全25 Scenarioを照合。1 plan / wave 1 / 3 tasks。既存試験をFullで実行し、未作成・失敗の自動検証gapは0。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 02-01-01 | 02-01 | 1 | REQ-06, REQ-07, REQ-09 | T-02-01, T-02-03, T-02-SC | 標準choices/store、選択済みtop2だけをword順で両形式へ | E2E tracer | Full suite command | tests/test_cli.py:402 test_sort_selected_pairs_e2e | green |
| 02-01-02 | 02-01 | 1 | REQ-05, REQ-06, REQ-07 | T-02-02, T-02-03, T-02-04, T-02-SC | 互換・Unicode・top境界・全件分母・入力失敗・入力/worktree不変 | CLI integration | Full suite command | tests/test_cli.py:354-564（6新関数と既存不変試験拡張） | green |
| 02-01-03 | 02-01 | 1 | REQ-05, REQ-06, REQ-08, REQ-09 | T-02-01, T-02-SC | help意味要素、全表記・診断優先順・Mock未read | parser boundary + CLI | Full suite command | tests/test_cli.py:567-678（4新関数） | green（機械部分） |

## Requirement Coverage

| Requirement | Existing behavioral tests in tests/test_cli.py | Audit classification |
|---|---|---|
| REQ-05 | test_sort_default_count_compatibility、test_sort_empty_and_single、test_sort_percent_format_matrix | COVERED |
| REQ-06 | test_sort_word_selection_boundaries、test_sort_unicode_codepoint_order、test_sort_empty_and_single、test_sort_input_errors | COVERED |
| REQ-07 | test_sort_selected_pairs_e2e、test_sort_word_selection_boundaries、test_sort_percent_format_matrix | COVERED |
| REQ-08 | test_sort_help_contract、test_sort_help_error_precedence（必須説明と終了/未read） | COVERED（人の明瞭性承認は別） |
| REQ-09 | test_sort_valid_parser_variants、test_sort_argument_errors_before_read、test_sort_help_error_precedence | COVERED |

自動契約5/5、Scenario 25/25を既存テストに対応付け、全体357件成功。行/分岐coverage測定は未実施。SUMMARYのRED/GREEN・mutation履歴はcommit記録として参照し、今回再mutationはしていない。

## Threat → Validation Map

| Threat Ref | Task | Observed evidence | Status |
|---|---|---|---|
| T-02-01 | 01, 03 | choices/store、parser全値検証・診断優先順・Mock未read | green |
| T-02-02 | 02 | test_sort_input_errors: missing/不正UTF-8×format×percent×sort、stderr/1/stdout空 | green |
| T-02-03 | 01, 02 | 固定出力・選択集合・全件分母・JSON構造/escape | green |
| T-02-04 | 02 | main:38-46、1 read/1 countのまま、選択済み列だけ追加sort | accepted at plan time; evidence confirmed |
| T-02-SC | 全task | base9724f2f..実装HEADの製品/試験変更は指定2pathのみ。pyproject/依存/lockfile変更なし | evidence confirmed |

ASVS L1選別 / block high。セキュリティ正式判定は後続secure-phaseで記録する。

## Coverage and Unresolved Flags

- D-01〜D-12はPLANのmust_haves/taskへ追跡。変更はwordfreq/__main__.pyとtests/test_cli.pyのみ。監査で製品・試験の変更なし。
- edge fallback: 17 surfaced = 16 explicit + 1 flagged unresolved（REQ-07/unclassified、A-02-01）。backstop/dismissed=0。機能試験成功でも分類不能は解消しない。
- prohibition fallback: raw50 = routine40 + canon9 + kept1。P-02-01はdescriptor-less unresolved、unverified/flagged=true。kept1 = authored1 + 別掲のみ0。check_*は創作しない。
- 他Python/OS互換（A-02-02）は未検証。latency（A-02-03）は本環境観測のみ。disabled graphへ依存しない。

## Wave 0 Requirements

- [x] 既存tests/test_cli.pyへsort受入試験を先行追加。SUMMARYとtask commitのRED/GREEN記録あり。
- [x] 既存helper/monkeypatch/tmp_pathを使用。全Scenario・percent×sort×formatを網羅。新fixture基盤・依存・config不要。
- 追加gap用testの生成は不要。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 英語help明瞭性 | REQ-08・親の既存受入待ち | 意味要素のassertでは人の理解を承認できない | helpだけを読みcount/word、既定count/10件、top後整列、Unicode非localeを区別できるか人が確認。human_needed、未実施・未承認。 |
| 成果主張の禁止に関する記述確認 | P-02-01 / D-12 | 試験成功は利用者の効率向上・誤集計削減の実証ではない | 人がhelp/成果説明を確認。unverified/flagged=true、未実施・未承認。 |

これらは既知の人の判断項目であり、新たな自動試験欠落ではない。nyquist_compliantは自動契約の網羅のみを表し、人のUAT合格を意味しない。

## Validation Sign-Off

- [x] 全taskにautomated verify
- [x] 連続3task無検証なし
- [x] Wave 0に未充足の自動試験参照なし
- [x] watch-modeなし
- [x] feedback latency実測（今回26.95秒、過去33.49秒も保持）
- [x] nyquist_compliant: true（自動契約5/5、gap0）

**Approval:** automated audit validated 2026-12-05; human approval pending

## Validation Audit 2026-12-04

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
