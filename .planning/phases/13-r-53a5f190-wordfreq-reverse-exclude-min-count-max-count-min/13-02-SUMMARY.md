---
phase: 13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min
plan: "02"
subsystem: testing
status: complete
tags: [python, reverse, fixed-oracle, pipeline, compatibility]
requires:
  - phase: 13-01
    provides: final reverse CLI, run_reverse_cli, assert_reverse_rows, proven tracer
provides:
  - S15/S19 full-filter and denominator-eight E2E oracles
  - S02/S05/S06/S16-S21/S27 display, empty, input-failure and nonmutating pipeline tests
affects: [13-03]
tech-stack:
  added: []
  patterns: [fixed-cli-oracles, real-core-spies, identity-and-snapshot-invariants]
key-files:
  created: [.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-02-SUMMARY.md]
  modified: [tests/test_reverse.py]
key-decisions:
  - "I1 explicitly overrides the old Python3.14 stop condition: no installation, record unverified, require the Python3.12 full suite."
  - "Test-only existing behavior starts GREEN; no fabricated RED and no product changes."
requirements-completed: []
requirements-referenced: [REQ-25, REQ-27]
actuals:
  tokens: 3675.5
  tasks: 2
  commits: 2
plan_head_before: 6d5508ae694f6192fdf2898f72939190b7c73efd
plan_head_after: d14443fd2f7815c0fdf99ef6ac24f05cb22fb7a9
diff_chars: 14702
metrics:
  started: "2026-12-09T16:04:46.924017+00:00"
  completed: "2026-12-09T16:26:38.666432+00:00"
  duration_seconds: 1311.7424116134644
  tasks: 2
  source_files_modified: 1
  added_nodes: 200
  full_nodes: 6707
duration: 1311.7424116134644s
completed: "2026-12-09"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase13-02-evidence
coverage:
  - id: D1
    description: "全選別後ddd/cc、除外後分母8のcc/bb各25.00を両形式で固定"
    verification:
      - kind: e2e
        ref: "tests/test_reverse.py#test_reverse_composition; task1-quick.xml; task1-verify.xml; tracer-recheck.xml; wave2-full.xml"
        status: pass
    human_judgment: false
  - id: D2
    description: "表示順、同頻度/top/既定10件、Unicode、percent、正常空と入力失敗を区別"
    verification:
      - kind: e2e
        ref: "tests/test_reverse.py#test_reverse_output,test_reverse_empty_single,test_reverse_input_errors; task2-first.xml; wave2-full.xml"
        status: pass
    human_judgment: false
  - id: D3
    description: "全上流Counter/list不変、新list反転、無指定identity、呼出順と単一formatter"
    verification:
      - kind: integration
        ref: "tests/test_reverse.py#test_reverse_pipeline; task2-quick.xml; task2-first.xml; wave2-full.xml"
        status: pass
    human_judgment: false
  - id: H1
    description: "人の受入、helpの明瞭性、未分類・禁止flagsと先行human_needed"
    verification: []
    human_judgment: true
    rationale: "本planの自動試験は人の受入・利用者成果・全版/OS対応・性能保証を立証しない。既存flagsは未解除。"
---

# Phase 13 Plan 02: 固定出力と非破壊配線 Summary

**製品を変更せず、最終反転の全選別・割合・表示境界・空/入力失敗・非破壊契約を200件の追加nodeで固定し、Python3.12全6707件を2回完走した。**

## Performance

- Started: 2026-12-09T16:04:46.924017+00:00（証拠snapshot開始）。
- Completed / measured boundary: 2026-12-09T16:26:38.666432+00:00。
- Duration: 1311.7424116134644秒。初期資料読込と後続SUMMARY/tracking更新時間は測定外。
- Tasks: 2/2。試験変更1ファイル、製品変更0。
- actuals.tokensは `git diff plan_head_before plan_head_after -- tests/test_reverse.py` の14702文字/4。会話token数ではない。
- actuals.commits=2は最初のcommitより前に作成した永続ledger `/home/Yuki/workspace/argonauts-uat-v111-20261122/work/v1187/.git/worktrees/work1/gsd-plan-head-before-13-02` のbeforeから上記afterまで `git rev-list` で実測。SUMMARYと後続trackingの文書commitはこの測定区間外。

## Accomplishments

- `test_reverse_composition`: S15/S19×text/jsonの4件。S15は全上下限・exclude・top後のddd2/cc2だけ。S19は正本引数列でcc2/bb2各25.00、text/jsonの全stdoutを明示固定。分母8を表示合計へ補正しない。実CLI/core/formatterを通し、stderr空・整数終了0・入力bytes不変を照合。
- `test_reverse_output`: S02/S05/S06/S16/S17/S18×sort省略/count/word×両形式×percent有無の72件。countとwordの期待列を別々に固定。同頻度beta→alpha、top境界の非選択語、既定10件k→b、Unicode符号位置逆順を検証。JSONのASCII escape・キー順・整数count・percent文字列/無効時キー不在・末尾改行を含む全stdout照合。
- `test_reverse_empty_single`: 6つの空理由とS21の1件×両形式×percent×3sortの84件。空はtext0byte/json `[]\n`、正常終了0・stderr空。S21はz2の固定oracleを残した上でreverse省略出力とも比較。
- `test_reverse_input_errors`: S27の不存在/不正UTF-8×両形式×percent×長さ逆転/両上下限逆転の16件。実CLIのstdout空・単一非空stderr・tracebackなし・整数終了1を確認。direct mainでは実read_textをwrapし、読取1回・同一診断・入力bytes/不存在不変を確認。Mock出力をE2Eの代替にしていない。
- `test_reverse_pipeline`: reverse有無×両形式×percent×3sortの24件。実core/formatterのwrapで全段のidentity・固定内容・各1回の呼出順を検証。totalはpercent時だけ除外後/全選別前の12。top列とword整列列をsnapshot保存し、reverse時の別identityのlist・無指定時の同identity、全Counter/上流list不変、keyword-only総数・非選択formatter未呼出し・実読取1回を確認。

## Task Commits

| Task | Commit | 内容 |
|---|---|---|
| 13-02-01 | 6962e9e729916b1ed15e35232c13528708e0fed4 | 全選別と除外後分母8の両形式固定oracle |
| 13-02-02 | d14443fd2f7815c0fdf99ef6ac24f05cb22fb7a9 | 表示/空/失敗と非破壊pipeline直積 |

SEQUENTIAL=true/use_worktrees=false。指定root pin・attached指定branchで個別pathだけstageし通常hooksでcommitした。保護branch判定false。削除なし。push/PR/merge/stash/clean/force-stage/no-verifyなし。

## First-GREEN / TDD Gate Compliance

TDD_APPLICABLE=false、global TDD_MODE=false、test-onlyの既実現動作を確認するplan。最初に既存tracer6件を実行し成功。その後composition4件は初回GREEN、task1 verify10件成功・task1 commit後の同じ10件再実行成功を経て拡張した。task2のpipeline24件と完全verify204件も初回GREEN。架空RED、意図的な製品破壊、不要な製品修正はない。後続13-03の隔離故障REDとは区別する。

## Verification Results / Evidence

全pytest runの実argv/cwd/版/start/elapsed/exit/environmentは各labelのJSON、stdout/stderrは未加工の別ファイル、pytestのJUnitは同名xml。実行cwdは指定checkout root、Python3.12.15/指定PYTHONPATHでpytest9.0.3。PYTHONDONTWRITEBYTECODE=1、PYTEST_ADDOPTS未設定をassertし、証拠引数を子pytestへ継承していない。入力copy/basetemp/JUnit/logは専用TMPDIRだけ。選択nodeはJUnit、全collectionはpre/post-collect.stdout、実装前bytesはbefore/へ保存。

| 区分 / label | 結果 | pytest時間 | wall秒 |
|---|---|---|---|
| tracer-first | 6 passed | 0.32s | 0.608473 |
| task1-quick（局所候補composition） | 4 passed | 0.23s | 0.499910 |
| task1-verify（指定tracer/composition全条件） | 10 passed | 0.48s | 0.744467 |
| task1-old-help | 3 passed / 1973 deselected | 0.76s | 1.092190 |
| task1-old-guards | 26 passed | 1.94s | 2.285149 |
| tracer-recheck（task1 commit後同verify） | 10 passed | 0.44s | 0.704880 |
| task2-quick（局所候補pipeline全直積） | 24 passed | 0.19s | 0.420913 |
| task2-first（指定4新群＋旧pipeline） | 204 passed | 6.23s | 6.492132 |
| task2-old-help | 3 passed / 1973 deselected | 0.70s | 1.029813 |
| task2-old-guards | 26 passed | 1.62s | 1.952422 |
| wave2-full（無選別、専用basetemp/JUnit） | **6707 passed / 10 subtests passed** | **561.62s** | **562.908322** |
| exact-full（指定原形、追加pytest引数なし） | **6707 passed / 10 subtests passed** | **512.03s** | **514.655060** |
| py314（版/pytest前提観測） | pytest import失敗 / exit1 | suite未実行 | 0.032555 |

指定原形 `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` も実行した。同一無選別対象のJUnitはwave2-full.xml。証拠用runは計画の全selectorを保持し、専用scratch basetempとJUnit引数だけを付加した。

`audit.py`/`audit.json` は旧Phase13追加前6413、wave1/本plan前6507、本plan後6707を照合し、両旧集合の欠落0、新200件を確認。新5群の件数4/72/84/16/24と全必須直積をnode IDで検査し、full JUnitの6707 testcaseへ全collectionが存在することを照合した。全selected run/fullのfailure/error/skippedは0。skip/xfailなし。旧reverse helper/fixture/tracer/parser等の全既存関数ASTも不変。固定割合は製品と独立したDecimal計算でも照合した。

局所候補は両taskとも30秒未満。全task verify・旧quickを削減しない。必須fullの30秒超はG2了承済みの別評価であり、速度改善・製品性能保証ではない。nyquist_compliant:falseを変更しない。

### Python3.14 / I1の明示上書き

`.argonauts-line/framework-answers.json` I1は「この環境の Python 3.14（Hermes の環境）には pytest が無く、ここでは入れません。Python 3.14 での全試験は『この環境で確かめられない（未検証）』として記録してください。各 wave は、Python 3.12 での全試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q）が通る事で進めてください。pytest を入れる事と、計画を足す事はしないでください。」と旧PLAN停止条件を明示上書きしている。

実観測Python3.14.9、`ModuleNotFoundError: No module named 'pytest'`、exit1。3.14全試験は **この環境で確かめられない（未検証）**。install/新計画/高速化調査なし。3.14対応可否は断定せず、3.12全回帰成功だけをI1のwave進行条件として適用。py314.jsonのpytest7.4.3はPYTHONPATHを外したシステム3.12の補助版表示であり、3.14のpytest存在を示さない。未実行verifyは既存 `.planning/WINDOWS.md` open entry2（phase13全試験未検証）の対象で、重複発行・waive/closeをしない。

## Files Created/Modified

- `tests/test_reverse.py`：5つの新test関数と固定paramだけ追加。264行追加。既存関数・旧試験の変更なし。
- 本SUMMARY：実結果・測定境界・flags・証拠を記録。
- 後続のROADMAP/STATEはSUMMARY commit後に公式trackingだけ更新する。開始時dirtyのSTATE/state.json/config/REQUIREMENTSをまとめてstageしない。
- 製品6source、tests/test_cli.py、その他旧tests、承認済みCONTEXT/RESEARCH/PATTERNS/SOURCE-AUDIT/PLAN/要求は不変更をsnapshotで確認。OpenSpec/設計の編集なし。

## Decisions Made

新規設計判断なし。I1の同一環境問題への既存明示回答だけを適用した。requirements.mark-complete、phase.complete、13-03実行、次phase、Kanban terminal遷移は行わない。

## Deviations from Plan

- 明示承認の上書き：旧3.14停止gateを上記I1へ置換。承認済みPLAN自体は編集しない。
- 製品scope/architectureの逸脱、自動修正は0件。TDD対象外の初回GREENをそのまま記録。

## Issues Encountered

- 長いguard付きcommit commandがruntime parserに拒否されたため、同scopeの短いguard/commitへ分けた。設定変更・bypassなし。
- verification-before-completion skillのloadはexecute-phase allow-listにより拒否。公式role/workflowの実試験・JUnit・collection・ancestor self-checkで検証した。
- 証拠の通常ログでは3.14前提失敗を明示し、CLI入力失敗試験の成功と混同しない。

## Flags / Acceptance Boundary

REQ-25/26/27は各category=unclassified、status=unresolved、verification/resolution/reason=null、probe=`unclassified — review manually`、flagged=trueを保持。requirements-completedは意図的に空。REQの自動完了・承認はしない。

prohibitionsは両方unresolved/unverified/flaggedのまま：
1. 「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」
2. 「今回の逆順追加を全Python・OS対応または性能保証として説明してはならない。」

先行human_needed、help明瞭性の期末確認、利用者成果、低risk OPEN2（T-06-04/07）とNo accepted risksを保持。技術GREENで人の受入/禁止flagを解除しない。

## User Setup Required

なし。Python3.14へのpytest導入は今回禁止。

## Next Phase Readiness

13-02の2taskだけを完了。13-03の互換全直積・隔離7故障・全30 Scenario最終監査、独立phase検証・人受入は未実行で親へ引継ぐ。phase完了とは称さず、このexecutorは次planを実行しない。

## Self-Check: PASSED

試験実ファイル存在、両task commitのHEAD ancestor、公式evaluation-scope resolved/当該2commit/unreachable[]を確認。全6707 testcaseのJUnitと全collection一致、旧6413/6507の欠落0、新200全実行、全条件と無skipをaudit.pyで検証した。製品/旧test/既存dirtyのbytes不変をtracking前に確認。実装を阻むstub/TODOなし、空rowsは正常空の固定oracle。新trust boundary/network/auth/schema面なし。SUMMARY write確認後、実ファイル存在とancestorを再assertして直ちにcommitし、その後だけ公式trackingを更新する。
