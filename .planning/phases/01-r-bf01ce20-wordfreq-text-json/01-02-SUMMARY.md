---
phase: 01-r-bf01ce20-wordfreq-text-json
plan: "02"
subsystem: cli
tags: [python, argparse, percentages, pytest, tdd, compatibility]
requires:
  - phase: 01-01
    provides: "Exact optional percentages and legacy-compatible formatters"
provides:
  - Complete percentage help with unchanged argparse and input boundaries
  - Raw compatibility matrices for empty, Unicode, normalization, ordering and failures
  - Mutation-proven regression coverage and preserved isolated input/worktree checks
affects: [wordfreq, phase-verification]
actuals:
  tokens: 3095.5
  tasks: 2
  commits: 3
plan_head_before: 38c87b9f108ca14b7b62805ccd6a4c966b18d30b
plan_head_after: 91a789afefdfee85ab86c7105453afe17cc1461f
tech-stack:
  added: []
  patterns: [argparse-store-true, raw-output-matrix, mutation-coverage]
key-files:
  created: []
  modified:
    - wordfreq/__main__.py
    - tests/test_cli.py
    - tests/test_formatters.py
key-decisions: []
patterns-established:
  - "Keep standard argparse ordering; literal percent signs in help use %% in source."
requirements-completed: [REQ-01, REQ-02, REQ-03, REQ-04]
coverage:
  - id: D1
    description: "Help explains every percentage contract; duplicate/abbreviated flags, errors and help terminate before input."
    requirement: REQ-03
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_help_contract"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_parser_variants"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_help_error_order"
        status: pass
      - kind: unit
        ref: "tests/test_cli.py#test_percent_invalid_before_read"
        status: pass
    human_judgment: false
  - id: D2
    description: "Both formats preserve raw legacy/empty/Unicode/tie/top output and distinguish input errors from argument errors."
    requirement: REQ-04
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_compatibility_matrix"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_input_errors"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_existing_argument_diagnostics"
        status: pass
    human_judgment: false
  - id: D3
    description: "One-argument/None calls and empty total_count=0 avoid percentage calculation; pairs and isolated input/worktree remain unchanged."
    requirement: REQ-04
    verification:
      - kind: unit
        ref: "tests/test_formatters.py#test_percent_empty_and_legacy"
        status: pass
      - kind: unit
        ref: "tests/test_formatters.py#test_percent_unicode_and_pairs"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_cli_leaves_input_and_git_worktree_unchanged"
        status: pass
    human_judgment: false
  - id: D4
    description: "a a b still produces a66.67/b33.33 in the exact text and JSON subprocess outputs."
    requirement: REQ-01
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_two_thirds_e2e[text]"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_two_thirds_e2e[json]"
        status: pass
    human_judgment: false
duration: 5min 8s
completed: 2026-12-04
status: complete
---

# Phase 01 Plan 02: help・構文と互換性／失敗境界 Summary

**標準 argparse の順序を保って割合の全契約を help に追加し、両形式×指定有無の空・Unicode・旧 raw 出力と終了境界を回帰試験で固定した。**

## Performance

- **Duration:** 308秒（5分8秒）、最終実装・計測まで。文書 close-out は含まない。
- **Started:** 2026-12-04T19:19:55Z
- **Completed:** 2026-12-04T19:25:03Z（JST 2026-12-05）
- **Tasks:** 2/2
- **Files modified:** 製品・試験3、215 insertions / 3 deletions。新しい製品・試験ファイルなし。
- **Actuals:** git-dir の `gsd-plan-head-before-01-02` を起点として上記3ファイルの実 `git diff` は12382文字、chars/4=3095.5。`git rev-list --count plan_head_before..plan_head_after` は3。SUMMARYと後続 tracking commits は測定範囲外。

## Accomplishments

- 値なし・既定無効・top前全件分母・2桁half-up・textの%列・JSONの%なしpercent文字列をhelpに明記。ソースの `%%` は表示時に各 `%` 1個になる。独自argv先読みを追加しなかった。
- text/jsonそれぞれで重複・`--perc`・`--p`、等号値拒否、helpの左右優先と入力非読取りを証明。通常・空bytes・`!!!`・同頻度casefold/top2・Straße/日本語を指定あり／なしの固定raw行列で検証した。
- missing/invalid UTF-8のsingle-line診断と終了1、top0/xmlの同一error行と入力前終了2を維持。formatterの一引数/None/空0・helper非呼出し・pairs非破壊を追加検証し、既存の隔離入力/worktree不変試験を両形式×指定有無の4ケースへ拡張した。
- 01-01のa a b両tracerケースを削らず収集・最終full suiteで再実行。text `2\ta\t66.67%\n1\tb\t33.33%\n`、JSON `[{"word": "a", "count": 2, "percent": "66.67"}, {"word": "b", "count": 1, "percent": "33.33"}]\n` を完全一致で検証した。

## Task Commits

| Task | Commit | Description |
| --- | --- | --- |
| 01-02-01 RED | `a68f76163d4957e48f77b08e17de25764283b0c7` | help・引数構文の失敗試験 |
| 01-02-01 GREEN | `59d67c2e69d5c1de6e988db22bc1d732ebabee2d` | help に割合契約を記載 |
| 01-02-02 | `91a789afefdfee85ab86c7105453afe17cc1461f` | 空・Unicode・既存出力・失敗行列 |

1. **Task 1: helpと引数構文のtracer (01-02-01)**
   - `a68f76163d4957e48f77b08e17de25764283b0c7` — test-only RED、追加4 symbols。
   - `59d67c2e69d5c1de6e988db22bc1d732ebabee2d` — GREEN、help説明だけを追加。
2. **Task 2: 空・Unicode・互換性・失敗行列 (01-02-02)**
   - `91a789afefdfee85ab86c7105453afe17cc1461f` — test-only、追加5 symbolsと隔離試験のパラメータ化。初回からGREENだったため計画指定4 mutationsで検出力を証明して全復元。製品修正・空GREEN commit・refactorは不要だった。

**Plan metadata:** 本SUMMARYを直後の公式query commitで単独コミットし、その後にROADMAP→STATEの順で公式追跡コマンドを実行する。自己参照hashは埋め込まない。

## TDD Evidence and Verification

全pytestはbytecode/cacheを抑制し、basetempを `$TMPDIR` に指定。REDの未加工JUnit XML、console output、実exit code、対象・semantic assessmentを `.planning/tmp/01-02-{label}.xml/.json` に保存した。下記6記録すべて公式 `check tdd-red-evidence ... --raw` が `RED_EVIDENCE_OK`。対象は実行され契約assertionで失敗し、import/収集/setup不良ではなかった。

| 段階 / label | 実行・変更 | 実結果 |
|---|---|---|
| baseline | full suite | 79 passed in 1.42s |
| tracer RED / help | tests/test_cli.py、製品未変更 | 1 failed, 51 passed in 1.90s。helpにno value説明がない |
| tracer初回GREEN | tests/test_cli.py / quick | 52 passed in 1.92s / 28 passed in 0.02s |
| syntax RED / parser | store_true→store の一時mutation、構文/help順/read監視群 | 11 failed, 3 passed in 0.60s。値必須化・等号値受理・read到達を検出 |
| tracer復元GREEN | task verify | 52 passed in 1.86s |
| tracer feedback gate | GREEN commit後にtask verify再実行 | 52 passed in 1.84s。end-of-phase + automated-onlyにつき拡張へ進行 |
| task2初回 | full suite | 127 passed in 3.42s |
| ignored-flag RED | args.percent=False、互換行列 | 6 failed, 14 passed in 0.83s。割合付きraw出力欠落を拒否 |
| empty RED | textの空0でhelperを呼ぶmutation | 1 failed, 1 passed in 0.06s。監視のAssertionErrorで禁止計算を検出 |
| legacy RED | JSON None経路へpercent追加mutation | 1 failed, 1 passed in 0.04s。旧rawにキー増加を拒否 |
| order RED | JSON内部でpairsをsortするmutation | 1 failed, 1 passed in 0.04s。日本語先頭の入力順序を変える誤りを拒否 |
| 最終quick | tests/test_aggregator.py tests/test_formatters.py | 32 passed in 0.04s |
| task2最終verify | full suite | 127 passed in 3.52s |
| collection | tests/test_cli.py tests/test_formatters.py --collect-only -q | 107 tests collected in 0.05s。新9 symbolsと既存a a b[text/json]を確認 |
| commit後最終verify | full suite | **127 passed in 3.42s** |

フィードバックは実測ですべて30秒未満。将来版のlatency保証ではない。task2は既存契約の検証追加であり、新実装が必要だったと偽っていない。

## Files Created/Modified

- `wordfreq/__main__.py` — --percentに全説明のhelpを追加、標準store_true/parse順を保持。
- `tests/test_cli.py` — 新7関数、raw行列、read監視、失敗診断比較、隔離試験4ケース。
- `tests/test_formatters.py` — 新2関数、空/Noneのhelper非呼出し、Unicode/pairs順序・不変性。
- 本 `01-02-SUMMARY.md` — 完了証跡。STATE/ROADMAP/requirements状態はSUMMARY commit後に公式追跡で更新。

## Decisions Made

None — approved requirements/spec/designを変更せず、依存追加・新API・新helper/fixtureなし。

## Deviations from Plan

製品スコープの逸脱なし。証跡は実行指示を優先して `.planning/tmp` に保存し、汎用TDD参照の `.gsd/tdd-evidence` は作らなかった。classifierは6記録を受理。task2の一時製品mutationは計画指定の検出力検証だけで、最終差分には残っていない。

## Issues Encountered

- 最初の `phase.tdd-applicable 01` はplan pathが必要で失敗。正しい01-02-PLAN.mdパスで再実行しapplicable=true/config_tdd_mode=falseを確認した。
- ローカルHERMES.md/.hermes/HERMES.mdとproject skills両候補は実読取りで不存在。agent-skills queryは空。追加指示を推測しなかった。
- 開始時dirtyのREQUIREMENTS/configと無関係なuntracked成果物を保持。REQUIREMENTSの承認済み本文は書換えず、完了状態だけを公式ready-ids/mark-completeで扱う。既存dirty本文の混入を避け、tracking commitの対象はSTATE/ROADMAPのみとする。

## Known Stubs

なし。変更ファイルをTODO/FIXME/placeholderとskip/xfailで検索し該当0。全verifyを実行し、未実装stub・skipped test・unrun verifyなし。

## Threat Review / Flagged Assumptions

- T-01-10: argparse構文/help左右順・入力非読取りを実subprocessと監視で検証。
- T-01-11: 入力失敗のstdout空・single-line stderr・tracebackなし・終了1を指定有無で比較。
- T-01-12: ASCII serializer・pairs非破壊・隔離input/worktree不変を両形式/指定有無で確認。
- T-01-SC: installなし、追加runtime依存0。新network/auth/schema/file-access surfaceなし、追加threat flagなし。
- 公式edge-probeのREQ-01/02/03/04は引き続き **4 applicable / 0 resolved / 4 unresolved / 4 unclassified**。`unclassified — review manually`をテスト成功だけで解消扱いにしない。親review/verifierへ引継ぐ。

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

2タスクの実装・自動検証は完了。最終review/security/phase verificationは親担当へ引継ぐ。phase.complete、milestone完了、次phase計画、branch変更、push/PR/mergeは実行しない。VALIDATION.mdのdraft/nyquist false/wave0 falseを変更していない。共有REQ-IDは両SUMMARY存在の公式ready gate通過時のみ完了状態へ更新する。

## Self-Check: PASSED

- 対象3ファイルの実在、全3task commitsのHEAD祖先到達、各commitにファイル削除0を実コマンドで確認。
- `check evaluation-scope --plan 01-02 --commits-only --raw`: resolved、3 commits、unreachable=[]。
- `git diff --exit-code -- wordfreq tests`成功、mutation復元済み・製品/試験の未コミット差分0。
- `git diff --check`成功。127件全合格、変更2suiteの107件収集、新9 symbolsとa a bのtext/json両ケースを確認。
