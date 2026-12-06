---
phase: 04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top
plan: "02"
subsystem: cli
tags: [python, argparse, min-count, help, tdd]
requires:
  - phase: "04-01"
    provides: exact-only ASCII parser and minimum-count filtering before top selection
provides:
  - Input-free help explaining inclusive count threshold and default 1
  - Real CLI syntax, duplicate, validation-priority and input-error contract tests
affects: [phase-04-verification]
actuals:
  tokens: 2370.75
  tasks: 2
  commits: 3
plan_head_before: 719dff2b723e5a5c2930f5222020590b7d3cbe6f
plan_head_after: 8a2fa5407a46ec849c30e79e9b03c0cdacc92f2c
tech-stack:
  added: []
  patterns: [real-subprocess-contracts, no-read-validation-boundary]
key-files:
  created: [.planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-02-SUMMARY.md]
  modified: [wordfreq/__main__.py, tests/test_cli.py]
key-decisions:
  - "Task 2は04-01の既実現回帰として初回GREENを記録し、指定3mutationの実REDと復元GREENを分離する。"
  - "既存sort/percent・formatter・sources・依存宣言は変更しない。人の受入と利用者成果は未検証のまま。"
patterns-established:
  - "Subprocess stream/exit/last-error-line oracle plus main(argv) read.assert_not_called"
requirements-completed: [REQ-10, REQ-11]
coverage:
  - id: D1
    description: "入力ファイル不要のhelpに指定法・包含下限・既定1を表示する契約"
    requirement: REQ-11
    verification:
      - kind: e2e
        ref: tests/test_cli.py#MinCountHelpTests.test_min_count_help_tracer
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_syntax
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_min_count_usage_errors
        status: pass
    human_judgment: false
  - id: D2
    description: "完全形/ASCII・重複・検査優先順・読取禁止・既存InputErrorの失敗境界"
    requirement: REQ-10
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_syntax
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_min_count_usage_errors
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_input_errors
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_help_error_order
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_existing_grammar
        status: pass
    human_judgment: false
duration: 7min 42s
completed: "2026-12-06"
status: complete
---

# Phase 04 Plan 02: 入力なしhelpと失敗境界 Summary

**`--min-count N` の包含下限・既定1をhelpに表示し、引数失敗2・入力失敗1・help0と読取禁止を実CLIで固定した。**

## Performance

- Started: 2026-12-06T11:13:08Z（最初の実行時計測）
- Completed: 2026-12-06T11:20:50Z（SUMMARY前の最終検証・actuals計測）
- Duration: 462秒 / 7min 42s
- Tasks: 2/2。製品/試験変更ファイル: 2。
- Actuals: git-dirの `gsd-plan-head-before-04-02` ledger基点からHEADまで実測3コミット。対象2ファイルの実現diffは9483文字、chars/4=2370.75。SUMMARY・後続進捗更新のコミットはこの計測区間外。

## Accomplishments

- D1: filenameなしの本物のCLIとmain(argv)で、stdout非空、`--min-count N` / `keep words with count >= N` / `default: 1`、stderr空、終了0、read未呼出しを確認。既存sort/percentの説明とhalf-up2桁説明を維持。
- D2: 完全形とequals、02、各重複値の解析、最後の値の採用と下限検査、両argv順の優先診断、全引数失敗の読取禁止、missing/不正UTF-8の既存単行InputErrorを確認。

## Task Commits

1. 04-02-01 RED: `933259c` — failing input-free help tracer.
2. 04-02-01 GREEN: `bbb5131` — inclusive minimum-count/default help.
3. 04-02-02: `8a2fa54` — syntax and failure-boundary regression tests; all mutations restored.

不要な製品修正・空のfeat・REFACTORコミットは作成しなかった。各commit前に親提供literalのroot pinと指定branchを確認。通常hooksを迂回せず個別pathのみstage。

## Test Evidence

### Task 1 RED → GREEN

- 実行: `PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 python3 -m unittest -v tests.test_cli.MinCountHelpTests.test_min_count_help_tracer`。
- RED: exit1、Ran 1 test、FAILED(failures=1)。`keep words with count >= N` が実help stdoutにないというassertIn失敗。subprocess/main/read禁止まで実行済み。import/syntax/fixture/ランナー引数失敗ではなく、計画した説明不足の機能assertionである。
- 無加工report/command/exitCode/expected/actual/semanticAssessmentはcanonical自己ignore済み `.gsd/tdd-evidence/04-02/task1-help.json`。公式 `check tdd-red-evidence` は `RED_EVIDENCE_OK / target_test_failed`。
- GREEN: stdlib unittest Ran 1 / OK。CLI342 passed in 15.30s、Full389 passed +4 subtests in 15.58s。
- commit後tracer feedback gate再実行: CLI342 passed in 15.20s、Full389 passed +4 subtests in 15.32s。自動検証のみ/end-of-phaseのため人の中間承認を捏造せず拡張へ進んだ。

### Task 2 既実現GREEN → mutation RED → 復元GREEN

- 新試験の初回は製品変更前に71 passed, 342 deselected, 3 subtests passed in 3.66s。04-01ですでに実現された契約の回帰であり、新しい不足のREDとは主張しない。
- `type=int`へ一時緩和: 非ASCIIの２が通り、禁止readのAssertionErrorを検出。exit1 / FAILED(failures=1)。即座にascii_integerへ復元。
- min_count下限をtopより先へ一時移動: 期待top診断に対しmin-count診断となるassertEqual失敗。exit1 / FAILED(failures=1)。即座にtop→min_countへ復元。
- 解析直後の一時read先行: top0/min0とmin0で禁止readのAssertionError。exit1 / FAILED(failures=2)、同一unittestのsubTests。即座に早期readを除去。
- 3reportは `task2-ascii-mutation.json` / `task2-priority-mutation.json` / `task2-read-mutation.json`。公式classifierは全件 `RED_EVIDENCE_OK / target_test_failed`。いずれも本物の契約assertion失敗を確認した意図的欠陥であり、未実装を装ったREDではない。
- 復元後 `git diff --exit-code -- wordfreq/__main__.py` はexit0。stdlib contract unittest Ran 1 / OK。Task 2差分はtests/test_cli.pyのみ。

### 最終acceptance / plan / wave verify（commit後、全てexit0）

- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py`
  - **413 passed, 3 subtests passed in 18.56s**。
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .`
  - **460 passed, 7 subtests passed in 18.57s**。
- `PYTHONPYCACHEPREFIX="$TMPDIR/04-02-pycache" python3 -m py_compile wordfreq/__main__.py tests/test_cli.py`: exit0。
- `git diff --check`: exit0。変更ファイルのstub/TODO/FIXME/skip/xfail/mutation残留検索は0件。
- 初期388件+4subtestsと、新しいhelp/境界試験の成功を区別。指定percent分母/sort word組合せもFullで回帰成功。

## Acceptance / traceability audit

04-01-PLANの23シナリオ+指定2件との対応:

| 対象 | 実行された試験 |
|---|---|
| 1〜9 | 既存04-01 tracer / outputs / compatibility / pipeline / aggregator contractをFullで再実行 |
| 10〜12 | usage_errorsの--min/--min-cおよびequals省略拒否、字面abc/1.5/２/空白/1_0/+2/空/末尾改行、syntaxの02/=02成功 |
| 13〜15 | syntaxの2→3/0→2、usage_errorsのabc→2/2→0 |
| 16〜18 | usage_errorsの0/-1/-01/-0/欠落/missing+不正N、全件subprocessとmain/read禁止 |
| 19〜21 | usage_errorsの両下限0、top0とabcの両順、top0と欠落の両順。stderr最終error行を完全一致で判定 |
| 22 | input_errors: 有効N1/2 × text/json × missing/hello\xff。既存単行InputError診断と一致 |
| 23 | help tracer、help-first/invalid-firstの実CLI/main一致とread禁止 |
| 指定2件 | test_min_count_percent_denominator / test_min_count_sort_wordをFullで回帰 |

4 edge truths: REQ-10 boundaryは0/1/2と回数1/2/3、precisionは整数比較/既定intと既存04-01精度回帰。REQ-11 boundaryは入力不要helpと0エラー/1全保持/2で1除外・2/3保持、precisionは包含整数下限・既定1説明と02→整数2の実出力を照合。新桁数契約/巨大値の追加試験なし。

四源PRD/CONTEXT/RESEARCH/差分仕様の監査は04-01の表に対応。D-01〜03/09〜10/15は既存04-01とFull、D-04〜08は本専用試験、D-11は新依存なしと全表対応、D-12はsort/percent実装不変更、D-13は既定int維持、D-14は承認済み再計画の04-02だけを実行。RULE-101〜105、AD-101/102、親AD-1〜7を変更せず検証した。

## Files Created/Modified

- wordfreq/__main__.py: 既存--min-count登録へのhelp文面のみ。
- tests/test_cli.py: help tracer、parametrize成功/失敗/入力境界、既存文法/terminator、mutation感度のstdlib contract。
- このSUMMARY。STATE/ROADMAPはSUMMARY commit後にplan progressのみ更新する。
- REQUIREMENTS.md、PRD、要件、仕様、設計、04-01成果、既存dirty/untrackedには手を加えない。

## Decisions Made

計画どおり。requirements-completedはPLANのrequirements配列を複写した実装成果メタデータであり、人の受入・phase完了ではない。REQUIREMENTS.mdの完了トラッキングは親に委ねる。

## Deviations from Plan

None - plan executed exactly as written. Task 2の既実現GREENとmutation検証はPLANの明示分岐。Rules 1〜4の範囲追加・設計変更・新installなし。

## Issues Encountered

- 試験追加時の先頭余分空白をsyntax checkで検出し実行前に修正。REDとして数えていない。
- classifier結果をinline Pythonで整形するコマンドは安全機構に拒否され未実行。通常コマンドで全件実行し、report改変やhook迂回なし。
- verification-before-completion skillは工程allow-listに拒否された。正式executor/execute-planの検証手順で実施。
- SUMMARY前の `hermes argonauts line check` はexit0、C6/gsd_commits enforce errorsなし。SUMMARY未作成と全phase verification missingはその時点の警告。SUMMARY後にも最終checkを実行して親へ返す。公開禁止に従いunpublished pendingを保持。

## Security / scope review

T-04-08: 完全形/ASCII/重複/優先順/旧文法試験。T-04-09: helpと全引数失敗のread禁止、stream/exit分離。T-04-10: D-13の既定int保護を維持。T-04-SC: 新install/依存なし、pyproject.toml不変更。high/critical未緩和の新脅威なし。新network/auth/file-access/schema surface・製品stubなし。元counts・filter・formatter・sources・tokenizer・sort/percent実装/説明に基点差分なし（min-count help追加以外）。

## Human verification / prohibition

禁止「機能試験の成功を利用者成果の実証または人の受入済みと表示してはならない。」はdescriptor未配線、status unresolved / disposition unverified / flagged:trueを保持する。helpの理解しやすさ、人の受入、利用者成果実証は未実施。自動試験の成功で承認済みへ昇格させない。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

04-02の実装/自動検証証拠を親へ返す。phase verification・人の受入は未実施であり、phase.complete、次工程/次フェーズ、マイルストーン完了、Kanban lifecycle変更、push/PR/mergeを行わない。

## Self-Check: PASSED

- 対象2ファイル存在、3taskコミットはすべてHEAD ancestor。
- 公式evaluation-scopeはresolved / plan-subjects、同一branch上の3コミット。
- ledger基点・終端・rev-list件数3・diff9483文字を実測。
- 全acceptance対応と最終CLI413件+3subtests / Full460件+7subtests、py_compile、diff-check成功。
- 全mutation復元、sources/aggregator/tokenizer/formatter/pyprojectの基点差分なし。
- SUMMARYは本Write直後に存在確認・root/branch guard・単独commitを行い、その後のみplan progressを更新する。
