---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
plan: "01"
subsystem: cli
status: halted
tags: [python, argparse, word-first, tdd, regression-gate]
requires:
  - phase: "13"
    provides: reverse and existing parser/pipeline boundaries
provides:
  - Opt-in word-first text columns with full-name-only flag and six-meaning help
  - Fixed CLI/read-boundary tests and real RED/GREEN evidence
  - Real wave1 full failure comparison identifying 27 new failures
affects: [15-02, 15-03]
tech-stack:
  added: []
  patterns: [text-only keyword wiring, fixed stdout oracles, input-read spies]
key-files:
  created:
    - tests/test_word_first.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-01-SUMMARY.md
  modified:
    - wordfreq/__main__.py
    - wordfreq/formatters.py
    - tests/test_cli.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EXECUTION-EVIDENCE.md
key-decisions:
  - Current Phase15 I1 explicitly permits 3.12 execution while 3.14 pytest remains unavailable; no install or replan.
  - Current I1 permits the one inherited traceability failure only, not the newly observed 27 failures.
  - Halt rather than alter forbidden reverse compatibility/mutation tests or suppress public help.
requirements-completed: [REQ-28, REQ-29, REQ-30, REQ-31, REQ-32]
coverage:
  - id: D1
    description: Opt-in word-first CLI and six-meaning help with real read boundaries
    verification:
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_tracer
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_help_contract
        status: pass
    human_judgment: false
  - id: D2
    description: Parser/help order and existing argument boundary contracts
    verification:
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_parser
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_existing_arguments
        status: pass
    human_judgment: false
  - id: D3
    description: Wave1 full regression gate
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/wave1-312.xml
        status: fail
    human_judgment: true
    rationale: New failures intersect explicitly forbidden old reverse test/mutation scope; blocking-human decision pending.
actuals:
  tokens: 6731
  tasks: 1
  commits: 3
plan_head_before: 02188553ce144680f9b21f7ff8e44209f74b2bb8
plan_head_after: 198fa2dd88a114d05ac68af1ff2c8b3de6799309
duration: 1134.553004s
completed: "2026-12-10"
---

# Phase 15 Plan 01: 単語先頭CLI・help・parser境界 Summary

**単語先頭textとparser境界の追加56試験は成功。全回帰で既知1件とは別に27件の新失敗を確認し、15-01を未完了のまま停止した。**

## Performance

- Started: 2026-12-10T04:24:49+00:00
- Evidence self-check completed: 2026-12-10T04:43:43.553004+00:00
- Done criteria complete: **1/2 tasks**。Task2は実装/局所検証済みだがwave full新回帰0基準が未達。
- Task/TDD commits: ledgerによる実測3。下記HEAD範囲はSUMMARY metadata commit前。
- actuals.tokensは実現した4 code/test filesのdiffとexecution evidence本文、合計26923文字/4切上げ。SUMMARY自身とraw一時証拠は除外。ハーネス消費tokenではない。
- requirements-completed配列は必須templateに従うPLANのID転記であり、要求の受入完了を意味しない。REQUIREMENTS.mdはPending/FLAGGEDのまま無変更。

## Accomplishments

- `--word-first`をstore_true/defaultFalse/完全名限定で追加。text指定時だけ`word_first=True`を渡し、format_textがpairから直接列交換。JSON/helper/計数/選別/top/sort/reverse/分母は変更しない。
- helpの六意味を追加し、許可された旧help4nodeだけを限定更新。既存reverse/max-length説明、残余辞書完全一致・必須キー・旧percent2記号・全helpの%%禁止を保持。
- 新56nodeは全件成功。stdout/stderr/int exit/read1またはread0/入力bytes不変を対応させ、値付き・prefix・helpの両順と旧省略形/数値検査順を固定。
- 変更前7906→変更後7962の旧node欠落0・重複0、JUnit旧欠落0、new errors/skips0を外部解析。ただし**new failures27**、full green未達。

## Task Commits

1. Task15-01-01 RED: `6b4d48b79b2b3ed17fbc2cc98070c0e8f217868a` — test(15-01): add failing word-first CLI and help tracer
2. Task15-01-01 GREEN: `50715be2bb5c1e9a337d3e2a105c5273d44683ad` — feat(15-01): add opt-in word-first text columns and help
3. Task15-01-02 local test-only: `198fa2dd88a114d05ac68af1ff2c8b3de6799309` — test(15-01): lock word-first parser and legacy argument boundaries

REFACTORは不要のためなし。全commitでroot pin/exact attached branch/保護判定false/0a sentinel/個別stage/通常hooks/削除なしを確認。branchは`argonauts/line/r-4fa701dc`。

## TDD Evidence

- Task1 collection7/exit0 → **7 failed in0.36s/exit1** → 同7nodeと旧help4を含む **11 passed in0.96s/exit0**。feedback gate再実行 **11 passed in1.16s/exit0**。
- REDの7失敗はAssertionError。help targetは新block欠落を検出し、collection/import/setup失敗ではない。実JUnitを機械検証し **RED_EVIDENCE_OK / target_test_failed**、semantic assessmentも保存。
- RED原本: `.gsd/tdd-evidence/15-01/red.xml`, `red-record.json`, `red-task1.stdout/.stderr/.meta.json`。self-ignoring/git check-ignore済み。
- Task2は49node collection/exit0後、task1で既実現の初回GREEN。指定verifyは旧境界込み **67 passed in3.30s/exit0**。RED捏造・追加製品修正なし。

## Full Regression — Failed, Not Known-Failure-Only

全runは指定root、Python3.12.15、PYTHONPATH指定、PYTHONDONTWRITEBYTECODE=1、scratch TMPDIR、PYTEST_ADDOPTS unset。

| Run | Actual result | Exit | Pytest elapsed |
|---|---|---:|---:|
| Reused verified pre312 | 7905 passed / 1 known failed / 10 subtests passed | 1 | 670.83s |
| wave1-312 JUnit | 7934 passed / 28 failed / 10 subtests passed | 1 | 713.84s |
| exact-post312 | 7934 passed / 28 failed / 10 subtests passed | 1 | 712.91s |

指定原形を実行: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`。JUnit版とは別run。両runの失敗集合一致/空stderrを実解析。Python3.14 fullは**この環境で確かめられない（未検証）**、pytest導入なし。

新27件の内訳:

- `tests/test_reverse.py::test_reverse_compatibility[legacy-grammar-0..22]`（23件）: 旧usage比較が新`[--word-first]`を許容しない（:160）。
- 同`[S29-columns-20/40/80]`（3件）: 旧help残余辞書一致が新blockを許容しない（:151）。
- `tests/test_reverse.py::test_reverse_faults[M5]`（1件）: 完全名集合に新名追加したため旧固定注入substringが消え、注入前count assertion（:613/:681）が失敗。意図したmutation検出REDではない。

既知の`test_reverse_scenario_traceability`（旧spec不在）は1件として別保持・未修復。新27件を既知扱いするI1回答はない。

## Files / Evidence

- code/test変更4件はfrontmatter記載。既存tests変更は許可4help node以外0をAST比較で検証。
- `15-EXECUTION-EVIDENCE.md`に先行pre証拠を保存し今回の結果・commands・hash・未解決gateを追記。
- raw: `.planning/tmp/phase15-evidence/`の`task1.collect`, `task1.green`, `task1.feedback`, `task2.collect`, `task2.initial`, `post312.collect`, `wave1-312`, `exact-post312`各`.stdout/.stderr/.meta.json`。
- JUnit: `.planning/tmp/phase15-evidence/wave1-312.xml`。
- 集合差: `.planning/tmp/phase15-evidence/wave1-comparison.json`。
- 実測ledger/自己検査: `.planning/tmp/phase15-evidence/15-01-actuals.json`。
- 補助scriptは`.planning/tmp/phase15-{run,red-record,scope-check,compare,final-check,commit}.py`、全て一時物としてcommitしない。

## Deviations from Plan

- **人の明示指示:** 今回I1第1回答で3.14 pytest導入/再計画なし、未検証を維持して3.12で進行。
- **人の明示指示:** 今回I1第2回答notesにより変更前既知1件は未完了として記録し実装を続行。既存pre証拠はpinとの再一致後に再利用。
- **Blocking scope conflict:** wave1 fullで新27件。D-11/D-12は旧reverse比較・tracer・注入・証拠検査を変更禁止。修復attempt0で停止し、承認済み仕様/PLAN/requirements/framework answersには手を加えていない。
- JUnitは許可された`.planning/tmp`へ直接保存し実commandを記録。指定原形fullも別途完走した。
- kanban heartbeat toolは検索一致なし、追加role読込もpart制限で拒否。迂回せず進捗メッセージのみ。kanban完了/review操作なし。

## Blocking-Human Checkpoint

**Task:** 15-01-02。**Expected:** wave1前後失敗集合に新回帰0。**Actual:** 新27、両full exit1。**Repair attempted:** none（明示変更禁止の旧reverse tests/mutationが対象）。

公式source `execute-plan.md` verification_failure_gate:

> Verification failed for Task [X]: [name]. Expected: [criteria]. Actual: [result]. Repair attempted: [summary of what was tried].

選択肢（公式順序、推奨なし）:
1. Retry
2. Skip (mark incomplete)
3. Stop (investigate)

この新gateは未回答。既知1件だけに対する前回質問の再提示ではない。

## Issues / Deferred / Next Readiness

- 新回帰27件の判断待ち。15-01未完了、15-02/03を起動していない。
- Python3.14 full未検証、legacy子XML最終監査/旧fault25対30母集団はincompleteのまま。
- REQ28〜32 FLAGGED、人受入、先行human_needed、unresolved/prohibitions/security/Nyquist/source-scope/UI保留を解除しない。
- STATE/ROADMAP/REQUIREMENTS/config/state.jsonは親所有の初期dirtyを保護し無変更。WINDOWS等shared trackingへの記録は親へ引継ぐ。
- push/PR/merge、phase verification/next phase/milestone、kanban_complete/request_reviewなし。外部service setupなし。

## Known Stubs

なし。新規TODO/FIXME/placeholderなし、追加network/auth/永続/ファイル取得境界なし。

## Self-Check: PASSED

成果物実在、3task/TDD commitsのHEAD祖先、旧node全保持、新56node全成功、full失敗集合一致、範囲制約、空stderr、git diff --checkを実検証。これは**記録の自己検査成功**であり、失敗した全回帰や未完了planを成功へ変換しない。
