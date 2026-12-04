---
phase: "02"
slug: "r-eb5d076e-wordfreq-sort-count-word-2-top-arg"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-05"
---

# Phase 02 — Validation Strategy

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0（調査実測） |
| Config file | pyproject.toml |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` |
| Runtime evidence | plannerの既存baseline再実行: Quick 81 passed in 3.49s、Full 127 passed in 3.54s。sort受入は未実装・未実行、追加後の時間は未測定 |

## Sampling Rate

- 毎task commit後はQuick command。
- 毎wave完了後はFull suite command。
- verify-work前はfull green必須。ただし今回の工程は計画で止まり、実装・verify-workへ進まない。
- 目安の最大feedback latency: 30秒。保証値ではなく、追加後実測する。
- 全runnable verifyへ直後にfails_whenを付ける。非ゼロ終了または試験0件収集を失敗とする。

## Per-Task Verification Map

確定planは02-01-PLAN.md（wave1、3 tasks直列）。最初のtracerがRED→GREEN→回帰を通るまでexpansionへ進まない。以下は実行設計でありsort試験は未作成・未実行。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 02-01-01 | 02-01 | 1 | REQ-06, REQ-07, REQ-09 | T-02-01, T-02-03, T-02-SC | choices/storeと選択済みtop2のword順をtext/JSONの実CLIまで通す | E2E tracer | Quick command → Full suite command | tests/test_cli.py既存、test_sort_selected_pairs_e2e追加予定 | pending |
| 02-01-02 | 02-01 | 1 | REQ-05, REQ-06, REQ-07 | T-02-02, T-02-03, T-02-04, T-02-SC | 省略/count互換、Unicode、選択境界、percent全件分母、入力失敗stdout空、入力/worktree不変 | CLI integration / mutation sensitivity | Quick command → Full suite command | 同既存ファイルに6新test関数と既存隔離試験の直積拡張予定 | pending |
| 02-01-03 | 02-01 | 1 | REQ-05, REQ-06, REQ-08, REQ-09 | T-02-01, T-02-SC | help終了0/引数エラー終了2、全表記と診断優先順、全case未read | parser boundary + CLI | Quick command → Full suite command | 同既存ファイルに4新test関数追加予定 | pending |

## Threat → Validation Map

| Threat Ref | Task | Planned evidence | Status |
|---|---|---|---|
| T-02-01 | 02-01-01, 02-01-03 | test_sort_argument_errors_before_read / test_sort_help_error_precedenceでchoices・全値検証・read未呼出し | pending |
| T-02-02 | 02-01-02 | test_sort_input_errorsでmissing/invalid-UTF8×format×percent、stderr/1/stdout空 | pending |
| T-02-03 | 02-01-01, 02-01-02 | test_sort_selected_pairs_e2e / test_sort_word_selection_boundaries / test_sort_percent_format_matrixで固定出力・集合・分母・JSON構造 | pending |
| T-02-04 | 02-01-02 | 既存全件保持境界をaccept、新保証・再read/再計数を増やさない差分review | pending |
| T-02-SC | 全task | installなし、pyproject/lockfile/依存変更なし、製品・試験変更2pathのみの差分review | pending |

ASVS L1選別 / block high。未解消high以上はphase通過を阻止。Web認証/session/cryptoはこのローカルCLI差分には非適用。脅威IDはphase内一意（SCのみ予約ID）。

## Coverage and Unresolved Flags

- 02-01-PLAN.mdのScenario表S01〜S25はcanonical spec全Scenarioを具体的test関数・入力・argv・期待値へ対応付ける（計画coverage、実行済みcoverageではない）。
- requirements frontmatter: REQ-05, REQ-06, REQ-07, REQ-08, REQ-09。D-01〜D-12は同PLANのmust_havesとtask actionへ対応。
- edge fallback: 17 surfaced = 16 explicit must_haves truths + 1 flagged unresolved（REQ-07/unclassified、A-02-01）。backstop/dismissedは0。通常top試験成功でも分類不能を解消しない。
- prohibition fallback: raw50 = routine40 + canon9 + kept1。projectProhibitionsで投影したP-02-01はdescriptor-less unresolved、実dispositionはunverified/flagged=true。check_*は創作しない。kept1 = authored1 + 別掲のみ0。
- P-02-01: 試験成功を利用者成果の実証として説明しないというtransparency制約、人の確認未実施。英語help明瞭性も未承認。新ケース追加後のlatencyと他Python/OS互換は未検証。
- 製品・試験の新pathなし、既存wordfreq/__main__.pyとtests/test_cli.pyのみ変更予定。今の工程で受入試験を追加しない。

## Wave 0 Requirements

- [ ] tests/test_cli.py にsort受入ケースをtest-first追加し、新機能欠落でREDを観測してから実装する。
- 既存helper/monkeypatch/tmp_pathを使う。新fixture基盤・依存・configは不要。
- 全Scenarioとpercent×sort×formatを対応付ける。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 英語helpの明瞭性 | REQ-08・親の既存受入待ち | 機械assertで理解しやすさを承認できない | 将来の実装後、helpだけを読みcount/word、既定count、top後整列、Unicode非localeの区別ができるか人が確認。今回は承認しない |

## Validation Sign-Off

- [ ] 全taskにautomated verify
- [ ] 連続3task無検証なし
- [ ] Wave 0で必要試験を先に追加
- [ ] watch-modeなし
- [ ] feedback latency実測
- [ ] nyquist_compliant: true は実行監査後のみ

**Approval:** pending
