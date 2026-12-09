---
phase: 13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min
plan: "03"
subsystem: testing
status: halted
tags: [python, reverse, pinned-baseline, mutation, traceability]
requires:
  - phase: 13-01
    provides: immutable reverse baseline and fixed CLI oracles
  - phase: 13-02
    provides: composition, output and nonmutating pipeline oracles
provides:
  - Committed pinned reverse-omission compatibility matrix
  - Uncommitted seven-fault and thirty-Scenario tests with passing full-suite evidence
  - Explicit checkpoint after external evidence-audit correction limit
affects: [13-03-continuation, parent-verification]
tech-stack:
  added: []
  patterns: [pinned-six-source-comparison, exact-node-isolated-faults]
key-files:
  created: [.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-03-SUMMARY.md]
  modified: [tests/test_reverse.py]
key-decisions:
  - "I1 overrides the Python3.14 stop condition: no installation and record unverified."
  - "Stop after three unsuccessful corrections of the external audit, without claiming Task2 complete."
requirements-completed: []
requirements-referenced: [REQ-25, REQ-26, REQ-27]
actuals:
  tokens: 1672.25
  tasks: 1
  commits: 1
plan_head_before: 5a79e55e63e5fa1cc2c37f2da100b0f3e9e963bc
plan_head_after: eab3701a564b88f4a39c95cda555bae7702c3921
diff_chars: 6689
pending_diff_chars: 11477
metrics:
  started: "2026-12-09T16:33:15.120639+00:00"
  completed: "2026-12-09T17:28:27.791002+00:00"
  duration_seconds: 3312.670363
  tasks_completed: 1
  tasks_total: 2
  source_files_modified: 1
  old_nodes: 6707
  collected_nodes: 7906
  added_nodes: 1199
duration: 3312.670363s
completed: "2026-12-09"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase13-03-evidence
coverage:
  - id: D1
    description: "固定変更直前との省略互換1152組・2入力、固定出力・文法・help"
    verification:
      - {kind: e2e, ref: "tests/test_reverse.py#test_reverse_compatibility; task1-all.xml; tracer-recheck-all.xml", status: pass}
    human_judgment: false
  - id: D2
    description: "7隔離故障・全Scenarioと旧証拠の最終監査"
    verification:
      - {kind: integration, ref: "task2-verify.xml; wave3-full.xml", status: pass}
      - {kind: other, ref: "audit.py --wave: legacy fault count mismatch, unresolved", status: fail}
    human_judgment: true
    rationale: "自動修正上限に達したため継続判断が必要。Task2は未commit・未完了。"
---

# Phase 13 Plan 03: 固定省略互換と隔離故障 — Halted Summary

**省略互換1191件をcommitし、追加後の全7906件・10 subtestsを2回完走した。ただし外部証拠監査scriptの修正上限で停止し、Task2とplanの完了は主張しない。**

## Task Commits / Current Boundary

| Task | 状態 | Commit / file |
|---|---|---|
| 13-03-01 固定変更直前CLIとの省略互換 | 完了 | eab3701a564b88f4a39c95cda555bae7702c3921 / tests/test_reverse.py、95行追加 |
| 13-03-02 隔離7故障・全Scenario・証拠監査 | 実装/試験済み、外部監査未完了 | 未commit、tests/test_reverse.pyの175行追加を保存 |

最初のtask commit前に永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-13-03` を作成した。actualsはledgerのbeforeから上記afterまでの実commit diff6689文字/4=1672.25、commits=1の実測。Task2の未commit差分11477文字は別fieldであり完了task/commitに数えない。SUMMARY文書commitは測定境界外。開始時dirty/untrackedをstageせず、通常hooks、指定root/attached branch、保護判定falseで個別pathのみcommit。削除なし。

## Accomplishments / First GREEN

- TDD_APPLICABLE=false/global false。既実現の省略互換の初回GREENを新production REDと呼ばない。固定S01/S03/S04は両形式8件で初回GREEN、同8件を再実行してから直積へ展開した。
- `REVERSE_BASELINE_COMMIT=e6f647f3a1c830c064dbf3ab39de910323cdba5f` の6sourceを既存reverse fixtureから取得。取得失敗fallbackなし、実装後HEAD/旧max-length fixtureへの代替なし。
- format2 × percent2 × sort3 × exclude2 × min-count2 × max-count2 × min-length2 × max-length2 × top3 = 1152一意tuple。各空入力と指定Unicode/頻度入力の2入力で2304比較。同interpreter/argv/環境/絶対入力path、旧新別cwd、stream/codeと入力bytesを照合。
- 固定S01のzebra3/alpha2/beta2、S03のalpha1/beta2/zebra3、S04のUnicode昇順を旧新比較と同時に照合。全値optionの0/abc/欠落・unknown・不正choices・完全名・既存短縮/等号・終端・入力失敗、help3幅を追加。
- helpは新reverseブロックの全意味を先に検査し、そのブロックだけを除外。max-length説明を含め残余辞書完全一致。エラーusageは新 `[--reverse]` token以外の全token一致、最終診断・単一通知・stdout空/code一致。
- 原本製品6source・旧tests・承認文書・初期dirtyのbytes、および既存reverse関数source segment不変は `audit.py --partial` が確認。旧6707node欠落0、新1199nodeを収集。

## Verification Results

全run cwdは指定checkout。Python3.12.15 / pytest9.0.3、指定PYTHONPATH、PYTHONDONTWRITEBYTECODE=1、PYTEST_ADDOPTSなし。各labelのJSONにargv/cwd/version/start/elapsed/exit、stdout/stderr別raw files、pytest JUnitはXML、basetemp/copiesはTMPDIR配下。証拠optionを子へ環境継承しない。

| Label / 区分 | 結果 | wall秒 / pytest秒 |
|---|---|---|
| fixed-first / fixed-recheck | 各8 passed | 1.076971 / 1.185717 |
| task1-quick（局所） | 39 passed / 1152 deselected | 3.444530 / 3.11 |
| task1-all（直積含む完全gate） | 1191 passed | 248.630178 / 248.00 |
| task1-old-compat | 1976 passed | 500.960022 / 500.00 |
| task1-old-guards | 26 passed | 3.417421 / 2.89 |
| tracer-recheck-quick（commit後） | 39 passed | 11.109674 / 9.87 |
| tracer-recheck-all（commit後） | 1191 passed | 316.145526 / 314.90 |
| task2-quick（局所追跡） | 1 passed | 1.832450 / 1.52 |
| task2-first（無効な初回harness） | 2 failed / 6 passed | 11.088755 / 10.78 |
| task2-verify（harness訂正後） | 8 passed | 13.276678 / 13.00 |
| task2-old-help / old-guards | 3 / 26 passed | 1.265207 / 2.289083 |
| wave3-full（無選別JUnit） | **7906 passed / 10 subtests passed** | **803.598687 / 801.37** |
| exact-full（指定原形） | **7906 passed / 10 subtests passed** | **1101.357898 / 1092.20** |
| py314 | pytest import失敗、exit1 | 0.084959、suite未実行 |

指定原形 `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` を追加pytest引数なしで実行。full7906 testcaseはcollection集合と一致（auditのunittest classname変換訂正後に通過）。局所候補は30秒未満。全直積・旧完全互換・fullの長時間は局所quickと分離し、full超過はG2了承済み。高速化/性能保証/nyquist適合への読み替えなし。

### Python3.14 / I1

実観測3.14.9、`ModuleNotFoundError: No module named 'pytest'`。I1の既存明示回答に従い、3.14全試験は **この環境で確かめられない（未検証）**。install/新PLANなし。py314.jsonの補助versions欄にある3.12/pytest7.4.3はPYTHONPATHなしのシステム3.12であり、3.14のpytest存在証拠ではない。未実行verifyは既存WINDOWS.md open entry2の対象、解除・重複発行なし。

## Seven Isolated Faults — 未commit Task2の実証

`task2-verify-temp/test_reverse_faults_M{1..7}_0/{baseline,fault,restored}.{log,xml}` とruns.jsonに同exact node/同command、子exit0/1/0、error/skip0を保存。fullにも同7件の外側GREENと各内側証拠がある。隔離copyだけを置換し一意anchor/ASTを検査、各stage入力bytes同一、finallyで実製品/試験と復元copyのbytes不変を照合。

| 故障 | exact target（tests/test_reverse.py:: prefix） | 意図した不一致 |
|---|---|---|
| M1 top前反転 | test_reverse_tracer[S18-default-text/json]（2実node） | alpha1/beta2を誤選択、beta2/zebra3に不一致 |
| M2 sort前反転 | test_reverse_tracer[S05-word-text/json]（2実node） | word整列が最終反転を打消す |
| M3反復二重反転 | test_reverse_parser[S07-repeat-2] | z2/a1へ戻りa1/z2と不一致 |
| M4表示合計分母 | test_reverse_composition[S19-total8-word-percent-text/json]（2実node） | 各50.00となり25.00と不一致 |
| M5短縮受理 | test_reverse_parser[S10---rev] | 入力失敗1となり未認識2と不一致 |
| M6早期拒否 | test_reverse_parser[S11-rev-help] | help0でなく2 |
| M7全体省略禁止 | test_reverse_existing_arguments[S23---so-json-percent] | 有効省略形を拒否2、正常固定JSONに不一致 |

表のtext/jsonは省略表記。実exact param名・JUnit classname/name・件数は各runs.jsonに列挙し、曖昧な-kを使用していない。初回harnessのM5/M6は入力未読なのにファイル作成を必須としたassertで停止した。未読parserでは入力がないことを許容する局所訂正後、全7件を再実行して成功。初回失敗は検出REDとして数えない。

## 全30 Scenario → 実node / JUnit

`scenario-traceability.json` に正本逐語見出し、全qualified node、JUnit classname/nameを保存済み。wave3-full.xmlに各全node非skip GREENで存在する検査は、外部auditの最後の旧故障件数assertより前に通過した。S番号は研究台帳IDで正本の改変ではない。

| ID | 実test群（tests/test_reverse.py:: prefix、S番号param） | 必須全node数 |
|---|---|---:|
| S01 | test_reverse_compatibility | 4 |
| S02 | test_reverse_output | 12 |
| S03/S04 | test_reverse_compatibility（各別） | 各2 |
| S05 | test_reverse_tracer + test_reverse_output | 14 |
| S06 | test_reverse_output | 12 |
| S07/S08 | test_reverse_parser（各別） | 各2 |
| S09/S10 | test_reverse_parser（各別） | 各4 |
| S11/S12/S13/S14 | test_reverse_parser（各別） | 各2 |
| S15 | test_reverse_composition | 2 |
| S16/S17 | test_reverse_output（各別） | 各12 |
| S18 | test_reverse_tracer + test_reverse_output | 16 |
| S19 | test_reverse_composition | 2 |
| S20 | test_reverse_empty_single | 72 |
| S21 | test_reverse_empty_single | 12 |
| S22 | test_reverse_compatibility[wave_terminal-S22-*] | 1152 |
| S23 | test_reverse_existing_arguments | 6 |
| S24 | test_reverse_existing_arguments | 3 |
| S25/S26 | test_reverse_existing_arguments（各別） | 各1 |
| S27 | test_reverse_input_errors | 16 |
| S28 | test_reverse_help_contract | 6 |
| S29 | test_reverse_compatibility[S29-*] + tests/test_cli.py::test_max_length_compatibility[help-columns-*] | 6 |
| S30 | test_reverse_faults[M1..M7]、加えて追跡test自体もfull実行 | 7故障+追跡1 |

## STOP / Deferred Issue / Checkpoint

外部scratch `audit.py --wave` の最初の実行はJUnit classnameのunittest classをnodeへ戻す処理が不完全で集合assert不一致。修正後はpytestによる長いtmp名の切詰めでScenario証拠globが不一致。次の修正後は旧exclude故障の復元reportがresult.xmlではなくmutation.xmlで取得失敗。3回目の補正後は全旧故障を処理した末尾で `assert len(legacy)==25` が実在30と不一致。この時点で指定の「3回修正失敗で停止」を適用し、これ以上のscratch/試験修正、Task2 commit、plan完了表示をしない。

最新の監査stderr（実tool出力）:

```text
File ".../phase13-03-evidence/audit.py", line 101, in <module>
    assert len(legacy)==25, len(legacy)
AssertionError: 30
```

ここで30は実際に処理した旧fault.xmlの件数であり、期待25の根拠が不十分。正しい全旧故障の母集団・各復元対応を親/継続担当が確認する必要がある。旧本文/target/anchor/証拠assertは変更していない。runtime-exclusion全角負数3名とglobal-negativeの全角top診断不一致4件の内容assertは件数assertより前に通過したが、最終監査成功とは称さない。audit.json最終成功ファイルは未生成、`audit-partial.json`だけが成功済み。full後の追加修正・再試験は行わず、実行中だった指定原形fullは健康runとして完走を待った。

**Official verification-failure options（原文順）:** Retry | Skip (mark incomplete) | Stop (investigate)

推奨は親による証拠母集団の確認後、明示的な継続指示でRetry。独断で選択せず停止する。STATE/ROADMAPを3/3・completeへ更新しない。SUMMARYのhaltedはこの未完了境界を機械的に伝えるためであり、要求されたcompleteを偽装しない。

## Flags / Prohibitions / Scope

REQ-25/26/27はcategory=unclassified、status=unresolved、verification/resolution/reason=null、probe=`unclassified — review manually`、flagged=trueを保持。requirements.mark-completeなし。禁止2件はdescriptorなし、unverified/unresolved/flaggedのまま:

1. 「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」
2. 「今回の逆順追加を全Python・OS対応または性能保証として説明してはならない。」

先行human_needed、help明瞭性の人確認、low OPEN2（T-06-04/07）、No accepted risksを保持。製品・承認済みPLAN/仕様/設計/要求、新依存を変更しない。push/PR/merge/phase.complete/次phase/gates/Kanban terminalなし。kanban_heartbeat tool/CLIはこの子環境に未公開で、親task t_c2150337へ定期的に依頼した。呼出成功を捏造しない。

## Deviations / Issues

- I1による3.14 gateの明示上書きを適用、PLAN自体は無変更。
- Task2の新harnessを1回局所訂正し全7故障再実行成功。外部auditは上記補正上限で未完了。architecture変更なし。
- verification-before-completion skill loadはexecute-phase allow-listに拒否され、既読公式role/workflowと実試験で継続した。
- background notification/heartbeatのruntime非対応。process_manage waitで完走を取得し、wait窓のtimeoutを試験失敗と混同しない。
- 完了を妨げる製品stub/TODOはないが、最終監査失敗のためstatus:completeにはしない。

## I1 continuation — Task2 skipped as incomplete

`.argonauts-line/framework-answers.json` のI1回答（source_answer: `Skip (mark incomplete)`、notes: 最終監査を未完了・未検証としてフェーズ検証へ進む）を、この同一停止事由に適用した。旧故障件数の期待25/実在30は修正しない。13-03-02は **skipped / incomplete / unverified** として保持する。Task2を完了・監査成功へ変更せず、175行の未コミット試験差分もそのまま保存する。新PLAN・依存導入・Python3.14試験は追加しない。

実装再試行は行わず、execute-phaseのaggregate_resultsからverify_phase_goalの先頭へ進む。先頭のverify:postにあるNyquist検証では、13-03-02の最終監査がPARTIALであることを引き継ぐ。下記FAILEDおよびstatus:haltedは前回の実行結果を保存するもので、今回も合格への書換えは行わない。

## Self-Check: FAILED — plan completion not established

Task1 commitは現HEADのancestor、official evaluation-scope resolved/当該commit/unreachable=[]。tests実ファイル存在、git diff --check成功、Task2の175行は作業ツリーに保存。Task1/局所verify/full/原形の実証は上記のとおり。ただし最終証拠監査の全成功とTask2 commitが未成立なのでplan self-checkはFAILED。この実SUMMARYを直後に単独commitし、既存dirtyなSTATE/state.json/REQUIREMENTS/configと未commit Task2を巻き込まない。
