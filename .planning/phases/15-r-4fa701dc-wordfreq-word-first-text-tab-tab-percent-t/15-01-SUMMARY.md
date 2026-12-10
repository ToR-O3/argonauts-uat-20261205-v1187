---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
plan: "01"
subsystem: cli
status: complete
tags: [python, argparse, word-first, tdd, regression-gate]
requires:
  - phase: "13"
    provides: reverse and existing parser/pipeline boundaries
provides:
  - Opt-in word-first text columns with full-name-only flag and six-meaning help
  - Fixed CLI/read-boundary tests and real RED/GREEN evidence
  - Authorized reverse expectation maintenance and wave1 comparison proving zero new failures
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
    - tests/test_reverse.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EXECUTION-EVIDENCE.md
key-decisions:
  - Current Phase15 I1 explicitly permits 3.12 execution while 3.14 pytest remains unavailable; no install or replan.
  - I1 third answer explicitly selects Retry and permits only reverse usage/help expectations and M5 injection maintenance for the 27 failures.
  - Keep the inherited traceability failure unfixed; proceed when it is the sole failure under the current I1 second/third answers.
  - Preserve the original halt history; no production changes or weakening of reverse proof in this continuation.
requirements-completed: []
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
    description: Wave1 regression comparison with zero new failures under explicit known-failure authorization
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/retry-comparison.json
        status: pass
    human_judgment: false
actuals:
  tokens: 8378
  tasks: 2
  commits: 6
plan_head_before: 02188553ce144680f9b21f7ff8e44209f74b2bb8
plan_head_after: b68f9d31e6afc56c23dc2fab21dd9f2a344a1926
duration: 3758.104964s
completed: "2026-12-10"
---

# Phase 15 Plan 01: 単語先頭CLI・help・parser境界 Summary

**I1第3回答の限定Retryを実施し、新27失敗を解消。指定原形full・JUnit fullとも7961 passed / 既知1 failed / 10 subtests passed、新回帰0で15-01を2/2完了。full greenではなくPython3.14は未検証。**

## Current Completion — explicit authorized Retry

- 再開04:50:42Z、自己検査2026-12-10T05:27:27.104964Z。今回継続2205.104964秒、元実装開始から3758.104964秒（停止/引継ぎ待ちを含む）。actualsは自己検査時点、SUMMARY metadata commit前。
- `.argonauts-line/framework-answers.json`全3件を読込。第3回答は**Retry**で、notesが `tests/test_reverse.py` のusage/help期待とM5注入だけを `--word-first` 追加に合わせて修正することを明示許可。第2/第3回答により既知1件だけなら再質問せず続行する。過去の禁止scopeとの衝突はこの限定許可で解決、承認済みPLAN/仕様は変更しない。
- **Tasks 2/2**。15-01-01のRED/GREENと15-01-02局所試験commitを全てHEAD祖先と確認し、実装をやり直していない。今回のtest-only commitは `b68f9d31e6afc56c23dc2fab21dd9f2a344a1926`（test(15-01): align authorized reverse expectations with word-first help）。
- 製品差分0。変更はreverse期待の15追加/3削除のみ。usageは追加2token各1個を検証して限定除外、残り全文一致。helpはword-first blockだけを除いて六意味/usage/値なし/%%禁止を検査、旧reverse/max-length意味・残余辞書全文一致・必須キー保持。M5はreverse guardだけを除去しword-first guardと既存targetを保持。tracer/read spies/他のmutation/証拠関数/既知失敗は無変更。
- 局所再試験: **30 passed / exit0 / pytest4.24s / wall11.666528654997819s**（新27と旧正常grammar3）。
- 指定原形をそのまま完走: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` → **7961 passed / 1 failed / 10 subtests passed / exit1 / pytest662.25s / wall666.408697966006s**。
- 補助JUnit full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-retry-wave1-312" --junitxml=.planning/tmp/phase15-evidence/retry-junit312.xml` → **同件数/exit1 / pytest767.27s / wall769.6151580669975s**。
- 唯一の失敗は旧spec不在の `tests/test_reverse.py::test_reverse_scenario_traceability`。修復/skip/xfail/除外なし。原形/JUnitの失敗集合一致、旧7906node全保持、post7962node、新56全成功、重複0、new failures/errors/skips=0。collectionも7962件/exit0（pytest1.22s）。
- M5の同targetのbaseline/fault/restoredを実XML解析しexit0/1/0、各1test/failure0/1/0、error/skip0、`assert_reverse_no_read`内の意図したAssertionErrorを確認。AST外部監査で許可分岐とM5 pair以外の変更0、`git diff --check`成功。
- 最初の原形full試行はforeground600秒timeout（tool exit124）で中断し証拠不採用。tracked backgroundで再実行し完走結果を取得。補助AST監査の分岐選択ミス1件は監査側のみ訂正し再実行PASS、製品/試験を追加変更していない。
- actuals.tokensは5 code/test filesの実現diff＋execution evidence本文33509文字/4切上げ=8378。raw/SUMMARY自身を除外。ledger baseからHEADまで**実測6commits**（3既存task/TDD＋2既存docs＋今回test）。`retry-actuals.json`に固定。
- requirements-completedは空のまま。15-01の実行完了はREQ-28〜32の完了や人受入ではない。Python3.14はpytest不在を再probeし**この環境で確かめられない（未検証）**、install/再計画なし。legacy最終監査/旧fault25対30、既存FLAGGED/human_needed/security/Nyquist/source-scope/UI保留を解除しない。
- 今回変更ファイルは `tests/test_reverse.py`、`15-EXECUTION-EVIDENCE.md`、本SUMMARYの3件。raw/scriptsは `.planning/tmp/phase15-*` とscratchのみ、commitしない。親所有STATE/REQUIREMENTS/config/state.json/未追跡入力は無変更。15-02/03/phase.complete/requirements.mark-complete/kanban遷移/push/PR/mergeなし。
- 新raw: `.planning/tmp/phase15-evidence/retry27-local.*`, `retry-exact312-complete.*`, `retry-junit312.*`, `retry-collect312.*`, `retry-comparison.json`, `retry-actuals.json`。M5子証拠はscratch `phase15-retry-wave1-312/test_reverse_faults_M5_0/{runs.json,baseline.xml,fault.xml,restored.xml}`。詳細command/start/exit/elapsedはexecution evidence末尾に記録。

## Historical Halt Record — preserved, superseded by authorized Retry above

以下は第3回答前の停止時点の記録。未回答/未完了という文言と旧actualsは当時の状態であり、現在状態はfrontmatterと上段Current Completionを正とする。

## Performance

- Started: 2026-12-10T04:24:49+00:00
- Evidence self-check completed: 2026-12-10T04:43:43.553004+00:00
- Done criteria complete: **1/2 tasks**。Task2は実装/局所検証済みだがwave full新回帰0基準が未達。
- Task/TDD commits: ledgerによる実測3。下記HEAD範囲はSUMMARY metadata commit前。
- actuals.tokensは実現した4 code/test filesのdiffとexecution evidence本文、合計26923文字/4切上げ。SUMMARY自身とraw一時証拠は除外。ハーネス消費tokenではない。
- requirements-completed配列は空。plan停止中のため要求完了を機械にも宣言しない。REQUIREMENTS.mdはPending/FLAGGEDのまま無変更。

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

## Historical Self-Check: PASSED

成果物実在、3task/TDD commitsのHEAD祖先、旧node全保持、新56node全成功、full失敗集合一致、範囲制約、空stderr、git diff --checkを実検証。これは**記録の自己検査成功**であり、失敗した全回帰や未完了planを成功へ変換しない。

## Self-Check: PASSED

今回の全成果物実在、4task/TDD/test commitsの到達性、root/exact attached branch/保護判定false、個別stage/通常hooks/削除0を確認。外部解析により新回帰0/旧node欠落0/新56成功/原形とJUnit失敗集合一致/M5の0-1-0/許可範囲を確認し、git diff --check成功。**既知1件のfull失敗と3.14未検証を隠さず、人の明示指示の範囲だけで15-01の2/2完了を宣言する。**
