---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
plan: "03"
subsystem: testing
status: partial
execution_disposition: skipped-incomplete-by-explicit-I1-answer
tags: [python, pytest, immutable-baseline, mutation-audit, junit, legacy-incomplete]
requires:
  - phase: "15-01"
    provides: word-first implementation and explicit I1 authorized reverse expectation update
  - phase: "15-02"
    provides: fixed feature oracles and wave2 collection/JUnit baseline
provides:
  - Complete omitted-flag compatibility matrix against immutable six-source baseline
  - Six isolated faults with intended AssertionError and same-selector 0/1/0 restoration
  - All 34 source headings mapped to full collected parameter sets and real JUnit results
  - External scope and regression evidence retaining an unresolved legacy acceptance gate
affects: [word-first-verification, legacy-audit-decision]
actuals:
  tokens: 1372906
  tasks: 1
  commits: 2
tasks-executed: 2
plan_head_before: f709afc21cc416b2dc32990eac1061bb4544faa7
plan_head_after: b9882551d87db1e961807b7a3e664e242f28d6e3
tech-stack:
  added: []
  patterns: [fixed six-source restoration, raw-byte differential matrix, isolated source faults, fail-closed external evidence audit]
key-files:
  created:
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-audit.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-SCENARIO-EVIDENCE.json
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md
  modified:
    - tests/test_word_first.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EXECUTION-EVIDENCE.md
key-decisions:
  - Task1 is test-only initial GREEN; do not fabricate RED or modify production.
  - Treat exact b68f9d3 reverse delta as the explicit I1 human-authorized exception, not a violation or a rewrite of D11/D12.
  - Preserve full exit1, Python3.14 unverified, historical legacy incompleteness and human flags.
  - Halt at the unanswered legacy-audit decision gate; never choose acceptance or out-of-scope repair automatically.
requirements-completed: []
requirements-covered: [REQ-28, REQ-29, REQ-30, REQ-31, REQ-32]
coverage:
  - id: D1
    description: Immutable six-source omitted-flag compatibility, every required matrix tuple and both inputs
    verification:
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_compatibility
        status: pass
    human_judgment: false
  - id: D2
    description: Six new-feature faults detected by intended assertions and restored on the same selectors
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/p03-faults.json
        status: pass
    human_judgment: false
  - id: D3
    description: Current scope, full parameter/JUnit mapping and zero-new-regression evidence
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/p03-scope.json
        status: pass
      - kind: other
        ref: .planning/tmp/phase15-evidence/p03-junit.json
        status: pass
    human_judgment: false
  - id: H1
    description: Legacy final-audit acceptance and inherited human-needed holds
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/p03-audit-terminal-final.meta.json
        status: fail
    human_judgment: true
    rationale: Terminal audit honestly exits1; historical expected25 versus actual pre-reverse30 remains unresolved, with baseline evidence absent for22 legacy faults per stage. No human acceptance is inferred.
  - id: H2
    description: Python3.14 execution remains unavailable and unverified
    verification: []
    human_judgment: true
    rationale: Current I1 explicitly prohibits installing pytest/replanning and authorizes Python3.12-only execution, not a Python3.14 success claim.
duration: 3086.251307s
completed: "2026-12-10"
---

# Phase 15 Plan 03: 固定互換直積・六故障・外部証拠監査 Summary

**互換4612件、feature/help全4942件、六故障の0/1/0を実証。3.12原形fullとJUnit fullは各12843 passed / 既知1 failed / 10 subtests passed・exit1、新回帰0。legacy監査不足の未回答gateで停止し、planはhalted。**

## Performance / Actuals

- Started: 2026-12-10T06:03:38+00:00
- Self-check measured: 2026-12-10T06:55:04.251307+00:00
- Duration: **3086.251307秒**（SUMMARY/metadata commit前までの実測）。
- Tasks: **1/2完了、2/2実行**。Task2は監査実装・採証を保存したがlegacy acceptanceが未達。
- Task変更4 files、SUMMARYを含む成果物5 files。
- git-dirの`gsd-plan-head-before-15-03`から実測task commits **2**。実現diff **5491621文字 / 4切上げ = 1372906 tokens**。全param/実JUnitを保存した約5.3MBのJSONを含むchars/4であり、ハーネス消費tokenではない。SUMMARY自身・metadata commit・raw/helpersは除外。原本`p03-actuals.json`。

## Task Commits

1. **15-03-01 completed** — `319f1f8053e1fb1915c8642207359a1e9472f581` — `test(15-03): compare complete omitted-flag matrix against immutable six-source baseline`
2. **15-03-02 evidence preserved, acceptance halted** — `b9882551d87db1e961807b7a3e664e242f28d6e3` — `test(15-03): preserve six-fault and scenario evidence with explicit legacy audit hold`

両commitはこのHEADの祖先。各commit直前に固定rootへcd、git toplevel/root一致、attached exact branch `argonauts/line/r-4fa701dc`、実branch引数の`query git.base-branch --is-protected`がfalse、SEQUENTIAL=trueを検査。所有fileだけ個別stage、通常hooks、削除0。SUMMARYは直後の独立metadata commit。

## Accomplishments / Real Verification

### Task15-03-01 — complete, test-only initial GREEN

`WORDFIRST_BASELINE_COMMIT`はliteral **4c37025fb6705054810a343193bde5141b9992e5**。fixtureは`git show`で6sourceだけをTMPDIRへ復元し、取得失敗はpytest.fail・fallbackなし、復元bytesを比較する。

10軸の全直積 **2304 unique tuple × 空/Unicode頻度混在2入力 = 4608 node**、独立apple/beta-zebra/é-json/apple-percent4固定例で合計4612。tuple積・uniquenessをprogrammatic検査。旧新同interpreter/env/argv/入力絶対path・別cwd、flag省略のraw stdout/stderr/exit0、入力bytes不変を全件照合。JSONはflagありも同じ旧raw期待と照合。

collection4612/exit0、指定quick4 passed/4608 deselected/0.55s、指定all **4612 passed/336.55s/exit0**。既存実装に対する初回GREENであり、製品を壊してREDを作らず、製品修正なし。

### Task15-03-02 — current technical evidence succeeded; legacy gate incomplete

| Gate | Real result | Exit | Pytest seconds |
|---|---|---:|---:|
| quick collection: fixed3 family + help4 | 40 nodes、compatibility0 | 0 | 0.71 |
| exact quick command | 40 passed | 0 | 2.19 |
| exact terminal feature command, full matrix included | 4942 passed | 0 | 343.27 |
| exact requested full command | 12843 passed / 既知1 failed / 10 subtests passed | 1 | 1023.02 |
| wave3 JUnit full | 同件数 | 1 | 1042.31 |
| final collection | 12844 collected | 0 | 1.26 |
| audit fixture fail-first / implemented / final | 4 failed → 4 passed → 4 passed | 1 / 0 / 0 | 0.11 / 0.11 / 0.37 |
| exact audit terminal, final | faults/scope/current JUnit/34-map検査、legacy incomplete | 1 | wall18.29211769500398 |

必須原形を別runで実行:

`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`

JUnit版:

`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-wave3-312" --junitxml="$TMPDIR/phase15-wave3-312.xml"`

監査terminal:

`PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-audit.py --faults --scope --junit`

- 大きいrunはterminal→原形→JUnit→collectの順次background完走。wait窓timeoutを試験終了と混同しない。外側shellの最後collection exit0をfull成功にしない。
- 監査のmissing/malformed XML・empty collection・unauthorized source diffをcopy fixtureで先行失敗確認。これは製品feature REDではない。
- M1〜M6は隔離sourceの1anchor/AST成立を検査。5 exact selector（M3/M4だけ共通）を6故障へ個別にbaseline/fault/restored **0/1/0**。各1testcase、faultに意図したAssertionError、error/skip0、同command/env/input bytes、復元6source/新試験bytes、finally実checkout不変。旧mutation機構は変更しない。
- 全collection/JUnit multiset **7906→7962→8232→12844**。旧node欠落0・重複0、新failure/error/skip0。既知失敗集合は`tests/test_reverse.py::test_reverse_scenario_traceability`だけで前後/原形/JUnit一致。旧spec不在を修復/skip/xfail/除外せず保持。**full greenではない。**
- 4仕様の逐語34見出しをsource行番号・requirements/decisions・全callspec・argv/input/oracle/read・全exact node/JUnitへ対応。catalog255 + supplemental4687で全4942を保持。C01は外部scope/current JUnit成功とlegacy incompleteを分離、W22は6故障、C02は全3幅、C03は割合help。各param集合の等号照合を実施。

## Scope / Explicit Human-Authorized Deviation

固定baselineから旧product/tests/依存のbytesと旧関数source segmentを外部監査。今回の製品・旧試験変更0。旧CLIは15-01の許可help4件の2関数だけ、target3行は全byte-identical。葉4source・_format_percent/format_json・pyproject.tomlは不変、word-first既存内容はbyte-identical prefix。

**exact `b68f9d31e6afc56c23dc2fab21dd9f2a344a1926` reverse差分は、今回I1第3回答による明示的人認可の例外。** usage/help/M5期待27件の保守だけを認可snapshotと完全比較し、その他は不変。D11/D12承認原文を変更せず、無許可差分と誤判定もしない。今回reverse追加修正なし。

retry-junit scratchのM5 baseline/fault/restoredは同`test_reverse_parser[S10---rev]`・同command/cwdで0/1/0、faultはassert_reverse_no_readのAssertionError、現6source復元bytes一致を外部再確認。assertion strengthを保持。

## Legacy Audit / Unanswered Official Decision Gate

停止理由は既知1失敗や3.14だけではなく、**未承認のlegacy final audit不足**。

- pre/post各 **37 canonical fault XML = pre-reverse legacy30 + reverse7** を実列挙。合計74、raw128 entryとの差はpytestの`*current` symlink aliasで対応を保存。
- 各段15件は完全0/1/0、**22件はbaseline証拠なしのfault/restoredだけ**。記録がないcommandも欠落として表示する。
- 旧母集団期待25を30/37へ書換えて成功化していない。runtime-exclusionの全角負数space3失敗/同72node復元、global-negativeの--top診断4失敗/同4node復元、help-hyphens同family復元とpre/post集合一致は実証したが、部分証拠をlegacy全受容に変換しない。
- `15-03-PLAN.md` task2 verify/acceptance、`15-COVERAGE.md:64-70`に従いauditは**exit1/incomplete**のまま。legacy範囲外producer/期待母集団を修復・承認する権限はない。

公式source: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/gsd-core/workflows/execute-plan.md`, `verification_failure_gate`, line389。

> Verification failed for Task [X]: [name]. Expected: [criteria]. Actual: [result]. Repair attempted: [summary of what was tried].
>
> Retry | Skip (mark incomplete) | Stop (investigate)

代入値: Task15-03-02「新固定試験の六故障感度と外部JUnit/差分監査を照合する」。Expected: 新六故障・全34対応・旧node保持とlegacy証拠監査gate実証。Actual: 新技術検証成功、audit exit1、期待25対実legacy30(+reverse7)、pre/post各22 baseline不足。Repair attempted: none（legacy範囲外修復/受容を自動選択しない）。**選択肢未選択、親へ判断を返して停止。**

## Deviations / Issues Encountered

### Orchestrator Node Repair — ESCALATE

`workflow.node_repair=true`を実照会し、公式`node-repair.md`を適用。現技術証拠の再採取では過去のbaseline欠落を復元できず、旧期待25と実母集団30の扱いを変えることは承認・証拠契約の判断になる。既知1失敗へのI1回答とは別の事柄であり、自動PRUNEで受入基準を免除しない。**ESCALATE: 現証拠の再列挙とsymlink alias重複除去まで実施済み、範囲外producer修復は未実施 | legacy監査不足をどう扱うかの明示判断が必要。** 公式verification_failure_gateのRetry / Skip (mark incomplete) / Stop (investigate)を未選択で返す。

- I1第1回答どおりPython3.14はこの環境で確かめられない（未検証）。導入・再計画なし。第2回答どおり既知1失敗だけなら進行し、それ単独をphase不足扱いにしない。第3回答のexact reverse例外を保持。
- 旧pre原形ログ`exact-pre312`の実commandには末尾`.`がある。指定原形と字面まで同一の変更前証拠とは主張しない。今回post原形は指定どおり実行済み。
- 監査だけのalias二重計数を修正し、指定terminalを再実行。最初のraw/reportは`p03-first-terminal-audit/`に保存。legacy不足は隠さない。
- 一時callspec exporter初回はbytesのJSON化でexit3、型付きhex保存に訂正してcollection4942/exit0。最終補助stub scan初回は監査コード内の禁止語検査用`TODO/FIXME`文字列を誤検知し、実comment/stubだけを調べる補助検査へ訂正してexit0。いずれも製品REDではない。
- notify非対応のためprocess_manage waitで取得。最初の複合shellは実行前policy parserでblocked、設定変更せず単純read-only guardでroot/branch/protected=falseを確認。

## Files / Raw Evidence

Durable: `tests/test_word_first.py`、`15-audit.py`、`15-SCENARIO-EVIDENCE.json`、`15-EXECUTION-EVIDENCE.md`、本SUMMARY。

Rawは`.planning/tmp/phase15-evidence/`の`p03-compat.{collect,quick,all}`、`p03-quick{,.collect}`、`p03-terminal`、`exact-post312-final`、`wave3-312`、`p03-post312.collect`、`p03-feature.collect-retry`、`p03-audit-terminal-final`各`.stdout/.stderr/.meta.json`。`wave3-312.xml`、`p03-{faults,scope,junit,legacy,audit,actuals}.json`、M1〜M6の各baseline/fault/restored子XML/log/meta/source diff、元pre/retry/p02原本を保持。preliminary/first-terminal証拠も保存。詳細実argv/path/開始/秒/exitはEXECUTION-EVIDENCEに列挙。raw/helpers/scratchはcommitしない。

## Preserved Acceptance Boundary / No Next Phase

REQ28〜32 FLAGGED、E7〜E9 unresolved/null/flagged、descriptor-less prohibitions2件unverified/flagged、先行human_needed/人未受入、low OPEN2(T-06-04/07)、medium OPEN1/WR-01、Nyquist PARTIAL/nyquist_compliant:false/wave_0_complete:false、source-scope/UI保留を解除しない。利用者成果やlegacy承認を主張しない。

STATE/ROADMAP/REQUIREMENTS/config/state.jsonは親所有、初期dirty/未追跡入力は保持。承認PRD/spec/design/PLAN変更0。requirements.mark-complete、phase.complete、phase verification、次phase、kanban lifecycle、push/PR/merge/stash/clean/resetなし。共有WINDOWS等への追記も親へ引継ぐ。

## Known Stubs / Threat Surface

実装途中の監査stubは最終コードに残っていない。新製品surface/依存/network/auth/schemaなし。隔離source/JUnit/実checkoutの証拠trust boundaryを検査。missing3.14/legacyの不足はstubではなく明示停止条件。

## User Setup Required

依存導入・外部service設定なし。必要なのは上記legacy gateに対する人の選択。

## Self-Check: FAILED (acceptance gate); artifact integrity PASSED

4 task成果物実在・task2commitsの到達性・削除0・所有fileだけのdiff・製品/旧試験差分0・全12844node/JUnit・6故障・34map・audit実exit1・canonical legacy74とalias128・git diff --checkを再確認。`check evaluation-scope --plan 15-03 --commits-only --raw`はresolvedで上記2commitsを返した。補助最終検査exit0。

**全受入基準の成功ではない。** Task1 completed、Task2 legacy gate halted、plan halted。成果物と実結果をcommitして親の判断を待つ。承認・次工程は自動実行しない。

## I1 continuation disposition — 2026-12-10

上のhalted/FAILEDは回答前の実行結果として保存する。`.argonauts-line/framework-answers.json`の同じ15-03-02監査gateへの今回I1第4回答は **Skip (mark incomplete)**。旧25対実在30+reverse7、pre/post各22件baseline証拠不足はここでは直さず **未完了・未検証** と記録し、計画を足さずフェーズ検証へ進む明示指示を確認した。これによりfrontmatterはpartial（execution_disposition: skipped-incomplete-by-explicit-I1-answer）へ更新し、停止の再質問はしない。監査exit1とTask2の未完了は変わらず、計画3/3成功やlegacy受容を主張しない。新機能の実装工程は終了し、公式resume-at-gatesの検証のみ再開する。承認済み要求・仕様・設計の変更なし。

