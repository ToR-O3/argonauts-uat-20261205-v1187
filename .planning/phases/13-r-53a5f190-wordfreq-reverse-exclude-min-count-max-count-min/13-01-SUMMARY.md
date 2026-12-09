---
phase: 13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min
plan: "01"
subsystem: cli
status: complete
tags: [python, argparse, reverse, test-first, compatibility]
requires:
  - phase: 12
    provides: maximum-length pipeline and existing parser/help guards
provides:
  - Full-name value-free reverse after top and sort, shared by both serializers
  - Reverse help and parser precedence fixed oracles with no-read evidence
affects: [13-02, 13-03]
tech-stack:
  added: []
  patterns: [functional-core-imperative-shell, fixed-cli-oracles, pinned-baseline]
key-files:
  created: [tests/test_reverse.py, .planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-01-SUMMARY.md]
  modified: [wordfreq/__main__.py, tests/test_cli.py, .planning/WINDOWS.md]
key-decisions:
  - "framework-answers.json I1 explicitly supersedes the old Python3.14 stop gate: no install; record unverified and require Python3.12 full."
  - "No new architectural decisions; approved D-01/D-02/D-04–09 retained."
requirements-completed: []
requirements-referenced: [REQ-25, REQ-26, REQ-27]
actuals:
  tokens: 3820.25
  tasks: 2
  commits: 3
plan_head_before: 5e13532faa18837909fecb6b3c057a1dbdb0e918
plan_head_after: 9bb08a75002d95f30cd418e97dc5cbe8a962555f
diff_chars: 15281
duration: 1307.141509s
completed: "2026-12-09"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase13-01-evidence
coverage:
  - id: D1
    description: "top/sort後の非破壊最終反転を両形式へ接続"
    verification:
      - kind: e2e
        ref: "tests/test_reverse.py#test_reverse_tracer; task1-verify.xml; tracer-recheck.xml; wave1-full.xml"
        status: pass
    human_judgment: false
  - id: D2
    description: "入力なしhelp・旧help3幅限定保守・解析優先順・既存省略形"
    verification:
      - kind: integration
        ref: "tests/test_reverse.py#test_reverse_help_contract,test_reverse_parser,test_reverse_existing_arguments; task2-first.xml; wave1-full.xml"
        status: pass
    human_judgment: false
  - id: H1
    description: "helpの明瞭性、人の受入と利用者成果の区別"
    verification: []
    human_judgment: true
    rationale: "期末の人確認は未実施。技術成功から先行human_needed・FLAGGED・prohibitionsを解除しない。"
---

# Phase 13 Plan 01: 最終反転と解析・help互換 Summary

**完全名・値なし・既定Falseの `--reverse` をsort後・形式分岐前の一か所へ追加し、両形式の固定出力と解析終了順をPython3.12で検証した。**

## Performance

- Started: 2026-12-09T15:36:14.894993+00:00（start.json）
- Completed / measured boundary: 2026-12-09T15:58:02.036502+00:00
- Duration: 1307.141509秒（初期資料読込前後の会話時間や後続metadata更新は含めない）。
- Tasks: 2/2、実装・試験3ファイル。
- Actualsは実装・試験の `git diff plan_head_before plan_head_after -- wordfreq tests` の15281文字/4。会話token数ではない。
- commits=3は永続ledger `.git/worktrees/work1/gsd-plan-head-before-13-01` から上記afterまで `git rev-list --count` で実測。SUMMARY・close-out文書commitは測定境界外。

## Accomplishments

- `store_true/default=False`、完全名限定集合の局所追加、`list(reversed(pairs))` のみ。top・sort・全選別・total_count位置とformatter APIは不変更。無指定時の既存list identityを保存。
- top2 × sort省略/count/word × text/jsonの6固定oracle。textのbeta2/zebra3とwordのzebra3/beta2を区別し、stderr空・整数終了0・末尾改行・入力bytes不変を照合。
- help単独/reverse+help × 幅20/40/80の6条件は新option自身の全説明要素・metavarなし・token非分割・read Mock未呼出しを検証。旧help3幅はreverseブロックだけを検証後に除外し、max-length検査・残余全説明完全一致・既存key包含を保持。
- S07〜14の引数列、型/choices/全値option欠落とhelp/unknown混在、全数値下限の優先順、S23〜26の既存省略形・上下限完全名・値位置・等号値・終端を固定。解析/help終了は実CLI streams/codeとdirect main/SystemExit/read0を照合。
- 新規94 node（tracer6/help6/parser71/existing11）。旧6413 node欠落0、full6507 passed / 10 subtests。

## Task Commits

| Task | Commit | 内容 |
|---|---|---|
| 13-01-01 RED | fecdbca802dddaa9eb41c83ce476a312a124fa45 | 先行失敗テスト、固定pinとCLI/help oracle |
| 13-01-01 GREEN | d255bf34357da3dc586b51cc893bd87e94595eb9 | 最終反転・局所完全名・新help・旧help限定保守 |
| 13-01-02 | 9bb08a75002d95f30cd418e97dc5cbe8a962555f | 解析優先順・旧引数・未読の初回GREEN試験 |

各commit前に指定root pin・attached指定branchを確認。保護判定falseを確認、通常hooksでcommit。削除・push/PR/mergeなし。既存dirty/untrackedは非stage。

## Test-first Evidence / TDD Gate Compliance

- Task1 RED: `task1-red.{json,stdout,stderr,xml}`、12 failed / 0 errors / 0 skipped、wall0.900083秒。tracer6は未知reverseにより正常固定stdout/codeと不一致、help6は新説明ブロック欠落の実AssertionError。収集・構文・fixture故障ではない。監査scriptで全12 failure本文のAssertionErrorを確認。
- 製品変更前に先行test commit、局所実装後GREEN、commit後の完全tracer verify15件再実行を経てTask2へ進んだ。
- Task2は71 parser + 11 existing条件とも初回GREEN。既実現をREDと呼ばず、故意の製品破壊・不要な製品訂正なし。
- type:execute / global TDD_MODE=false。task-level RED/GREEN証拠と先行test commitを適用し、plan-level machine classifierは使っていない。REFACTOR実装変更なし。

## Verification Results / Tests Evidence

全実行cwdは指定checkout root、Python3.12.15 / pytest9.0.3、`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages`。runnerは `PYTHONDONTWRITEBYTECODE=1`、`PYTEST_ADDOPTS` 未設定をassert。各runの実argv/cwd/版/start/elapsed/exit/environmentは同名json、未加工stdout/stderrは別ファイル、pytest実行のJUnitはxml。collection node全件はpre/post-collect.stdout。scratchだけに一時ファイルを置きcommitしない。

| 区分 / label | 結果 | pytest時間 | wall秒 |
|---|---|---|---|
| task1-quick（局所候補、tracer） | 6 passed | 0.28s | 0.530880 |
| task1-verify（指定tracer/help/旧help） | 15 passed / 1973 deselected | 1.28s | 1.577907 |
| tracer-recheck（commit後完全再実行） | 15 passed / 1973 deselected | 1.37s | 1.736894 |
| task2-quick（局所候補、既存引数） | 11 passed | 0.42s | 0.660027 |
| task2-first（指定parser/既存引数/旧guard） | 100 passed | 4.53s | 4.806273 |
| task2-tracer（task command後再実行） | 6 passed | 0.25s | 0.488668 |
| wave1-full（無選別・専用basetemp/JUnit） | **6507 passed / 10 subtests passed** | **494.94s** | **496.049796** |
| exact-full（下記指定原形） | **6507 passed / 10 subtests passed** | **523.87s** | **529.362277** |
| py314（版/pytest前提観測） | import pytest失敗、exit1 | 未実行 | 0.034979 |

exact-fullは `/usr/bin/python3 -m pytest -q` を指定PYTHONPATHで実行（追加pytest引数なし）。同一対象のJUnitはwave1-full.xmlで取得。試験削減・skip/xfailなし。監査 `audit.json`: old6413/new6507/missing[]、full failure/error/skipped0、新node94全実行、RED12 AssertionError。局所候補は両方30秒未満、必須fullの30秒超はG2了承済みの別評価であり性能保証・高速化達成ではない。

### Python3.14と明示回答I1

`.argonauts-line/framework-answers.json` I1の回答は「この環境の Python 3.14（Hermes の環境）には pytest が無く、ここでは入れません。Python 3.14 での全試験は『この環境で確かめられない（未検証）』として記録してください。各 wave は、Python 3.12 での全試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q）が通る事で進めてください。pytest を入れる事と、計画を足す事はしないでください。」という明示上書き。

実観測Python3.14.9で `ModuleNotFoundError: No module named 'pytest'`。3.14全試験は **この環境で確かめられない（未検証）**。成功・非対応の断定はしない。install/新計画なし。旧PLANの停止条件をこの同一問の回答だけで上書きし、3.12 full成功をwave1の進行条件とした。未実行verifyは公式windows appendでWINDOWS.mdのopen entry2に記録。

## Files Created/Modified

- `wordfreq/__main__.py`: reverse登録/help・完全名集合・sort後の新list反転。
- `tests/test_reverse.py`: 固定pin、6source復元fixture、固定serializer oracle、tracer/help/parser/既存引数。
- `tests/test_cli.py`: `test_max_length_compatibility` help分岐だけ7行追加。旧fixture・target表・置換anchor・変異注入・証拠assertは不変更。
- 本SUMMARY、`.planning/WINDOWS.md`（3.14未検証）。後続ROADMAP/STATEは公式queryだけで更新する。既存dirty STATEは非commitのまま保護。
- 実装前6sourceはcommit `e6f647f3a1c830c064dbf3ab39de910323cdba5f` とgit diff exit0およびgit showのbytes完全一致を確認し `before/wordfreq` へ保存。実装後HEADへの代替なし。
- aggregator/formatter/source/tokenizer/initと既存dirty state.json/config/REQUIREMENTS/STATEのbytes保持をauditで確認（STATEは後続公式更新前の照合）。

## Decisions Made

新規設計判断なし。I1の明示された試験環境上書きを適用。次plan、phase.complete、requirements.mark-complete、独立受入、Kanban完了/レビュー要求は行わない。

## Deviations from Plan

- 明示承認の上書き: 旧3.14 gateは上記I1に置換。製品scopeの逸脱・architecture変更・自動修正0件。
- 手順上の記録遅れ: 永続commit ledgerを最初のtest commit直後に作成した。開始時に実測・snapshot保存済みの開始HEADを記入し、git rev-list/ancestorで3commitを再確認した。before-first-commit作成条件は満たさなかったが、基準HEADや件数は推測していない。

## Issues Encountered

- 長いguard付きcommit commandがruntime parserに拒否された。設定変更やbypassはせず短い同scopeコマンドへ分割して実行。
- diff-checkが追加ファイル末尾空行を検出し、commit前に除去。製品訂正なし。
- verification-before-completionのskill読込みはexecute-phase allow-listで拒否。既読の公式role/workflowと実JUnit・collection・ancestor監査で検証を継続。
- IDEのpytest import unresolvedはHermes3.14環境の不足。指定3.12実試験成功と分離する。

## Flags / Acceptance Boundary

REQ-25/26/27は各category=unclassified、status=unresolved、verification/resolution/reason=null、probe=`unclassified — review manually`、flagged=trueを保持。requirements-completedは意図的に空、完了mark禁止を優先する。

prohibitionsは両方unresolved/unverified/flaggedのまま:
1. 「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」
2. 「今回の逆順追加を全Python・OS対応または性能保証として説明してはならない。」

先行human_needed、期末help明瞭性確認、利用者成果、禁止flags、low OPEN2（T-06-04/07）、No accepted risksを保持。技術合格で解除しない。

## User Setup Required

なし。3.14 pytest導入は今回禁止。

## Next Phase Readiness

13-01の2taskのみ実装・自動確認済み。13-02/03と独立phase検証・人受入は未実行、親へ引継ぐ。phase完了とは称さず、次planへ進まない。Kanbanを閉じない。

## Self-Check: PASSED

作成/変更3実ファイル存在、3task commitすべてHEAD祖先、公式evaluation-scopeもresolved/当該3commit/unreachable[]。全6507 nodeのJUnit、旧6413集合全保持、failure/error/skip0、新94件、RED12 AssertionError、pin bytes一致、範囲・diff-check・禁止対象不変更を実確認。目標を阻むstub/TODOと新trust boundaryなし。SUMMARYはwrite直後にcommitし、その後だけ公式ROADMAP→STATEを更新する。3.14未検証とledger手順遅れは上記のとおり残す。
