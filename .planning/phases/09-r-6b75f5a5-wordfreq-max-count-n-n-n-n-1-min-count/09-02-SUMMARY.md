---
phase: 09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count
plan: "02"
status: complete
subsystem: cli
tags: [python, argparse, help, tdd, junit]
requires:
  - phase: 09-01
    provides: 包含上限helper・引数検証とmin→max→lengthの共通経路
provides:
  - 入力不要の上限helpと3幅の意味・非分割・未読検証
  - S21〜32とD-19の固定実CLI oracle、上下限逆転のread確認、分母・共通経路検証
  - 両Pythonの全回帰と未加工JUnit証拠
affects: [09-03]
tech-stack:
  added: []
  patterns: [fixed-cli-oracles, nonbreaking-help-tokens, scratch-junit, test-only-existing-behavior]
key-files:
  created:
    - .planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-02-SUMMARY.md
  modified:
    - wordfreq/__main__.py
    - tests/test_cli.py
key-decisions:
  - 併用63件は09-01で既実現の初回GREENとして記録し、製品を故意に壊してREDを作らない。
  - REQ完了は禁止につきrequirements-coveredへIDを記録し、人の明瞭性・受入と技術成功を分離する。
requirements-completed: []
requirements-covered: [REQ-19, REQ-20, REQ-21]
actuals:
  tokens: 3269
  tasks: 2
  commits: 3
plan_head_before: 454df237477b1e0b4579ce58e097b395fbfd025c
plan_head_after: 550be96a353606dbf34fc1a1d62eaf1badacb370
coverage:
  - id: D1
    description: 入力不要helpの包含・超過除外・整数条件・上限なし・default none、3幅非分割とread0
    requirement: REQ-20
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_max_count_help_contract (S32, 3 widths, both Python versions)", status: pass}
      - {kind: integration, ref: "312-09-02-01-tracer.xml / 314-09-02-01-tracer.xml", status: pass}
    human_judgment: false
  - id: D2
    description: 上下限・除外長さ・top後sort・分母6/7・空16組・入力失敗とD-19
    requirement: REQ-19
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_max_count_composition / empty / input_errors", status: pass}
      - {kind: integration, ref: "tests/test_cli.py#test_max_count_pipeline", status: pass}
    human_judgment: false
  - id: D3
    description: 既存機能を含む両版全回帰
    requirement: REQ-21
    verification:
      - {kind: integration, ref: "312-post-full.xml / 314-post-full.xml: each 3594 passed, 10 subtests passed", status: pass}
    human_judgment: false
  - id: D4
    description: helpの人の理解・明瞭性、受入、実利用成果
    verification: []
    human_judgment: true
    rationale: 自動意味検査は人の受入・利用者成果を実証しない。先行human_neededとFLAGGEDは未解除。
duration: 682s
completed: 2026-12-08
---

# Phase 09 Plan 02: 上限helpと全条件併用 Summary

**包含上限・省略時上限なしをhelpへ明示し、S21〜32と単独D-19 JSON例、分母6/7・空・入力失敗を両Pythonの実CLI試験で固定した。**

## Performance

- 開始観測: 2026-12-07T21:55:19Z。task検証・actuals計測完了: 2026-12-07T22:06:41Z（JST 2026-12-08）。実時間682秒。close-outはこの後に実施。
- Tasks 2/2。製品・試験変更2ファイル、別途本SUMMARYと公式STATE/ROADMAP更新。
- `actuals.tokens=3269`はtask区間実diff 13073文字/4の切上げ。会話token数ではない。
- `actuals.commits=3`は永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-09-02` のbase..afterを実測。SUMMARYと後続進捗metadata commitは測定区間外。原本 `E/actuals.json`。

## Accomplishments

- `--max-count N`の説明を既存ExclusionHelpFormatterへ追加。count <= N、一致保持・N超過除外、integer >= 1、no upper limit、default: noneを説明する。既存help本文・percent escape・parser actionは保持。
- 3幅20/40/80で、filenameなしsubprocessとdirect mainのstdout/終了0/stderr空を照合し、read Mock未呼出しとraw token非分割を確認。usageや別optionの文言を意味説明の代用品にしない。
- composition 23件、empty 16件、input_errors 16件、pipeline 8件を追加。逆転上下限は割合有無・両形式でread1、missing/不正UTF-8は逆転条件でも正常空へ隠さずexit1。入力bytes不変も照合。
- pipelineはmax明示/None×両形式×割合有無。一度の計数、除外後total=7、min→max→length→top→sort、各Counter別identityと入力不変、同一pairs参照・別total・選ばないformatter未呼出しを検査。

## Task Commits

1. **Task 1: 上限help契約** — RED `63eeded2566ec32be247822a6fe3a85943719d40` → GREEN `ecbed3ebf072bb8788342569b0de5d6f678145ba`
2. **Task 2: 併用固定回帰** — `550be96a353606dbf34fc1a1d62eaf1badacb370`

| Task | Commit | 実結果 |
|---|---|---|
| 09-02-01 RED | `63eeded2566ec32be247822a6fe3a85943719d40` | 上限help全意味・3幅・入力未読の先行試験 |
| 09-02-01 GREEN | `ecbed3ebf072bb8788342569b0de5d6f678145ba` | help本文だけを最小追加 |
| 09-02-02 test-only | `550be96a353606dbf34fc1a1d62eaf1badacb370` | 既実現併用63件の固定回帰。source追加不要 |

## TDD Gate Compliance

- Task1の予定assertion RED: 3 failed / 0.47s / exit1。対象は実行され、helpは終了0・stderr空・read0を通過した上で、max説明欄が空のため `count <= N` assertionに失敗。import/collection/fixture障害ではない。
- 未加工JUnit `E/312-09-02-help-red.xml`、実command・exitCode・reportPath・時刻・semanticAssessment付き `E/312-09-02-help-red-record.json`を保存。分類器 `E/312-09-02-help-red-classifier.log` は `RED_EVIDENCE_OK`。この確認後にRED test commit→最小GREENを実行。
- Task1両版verifyは各8 passed。commit後のautomated-only/end-of-phase tracer feedbackも各8 passedを再確認してからTask2へ進んだ。人必須gateの自動承認なし。
- Task2は初回から両版63 passed（1.89s/2.40s）。09-01の共通配線で既に実現していたことをsourceと固定oracleで確認し、計画の指示どおりtest-only commitとした。これをREDと呼ばない。検出力の7故障監査は09-03担当であり未実施。
- RED→GREENのcommit ancestryを実確認。REFACTORは不要、空commitなし。

## Verification Results / Evidence

継承EVIDENCE root:
`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN`

本計画の`E`は上記直下の **`wave2`**。09-01のXML/log・pre-feature snapshotを上書きしていない。各basenameの`.json`は完全command/cwd/env/exitCode/実経過秒、`.log`は未加工console、`.xml`はrunner生成JUnit。`E/run.py`が実行器、`E/verify.py`と`E/verified-runs.json`が機械照合記録。

| Evidence basename | 成功件数 | pytest秒 | runner実秒 | exit |
|---|---:|---:|---:|---:|
| 312-09-02-01 | 8 | 0.52 | 0.767 | 0 |
| 314-09-02-01 | 8 | 0.51 | 0.713 | 0 |
| 312-09-02-01-tracer | 8 | 0.50 | 0.735 | 0 |
| 314-09-02-01-tracer | 8 | 0.50 | 0.708 | 0 |
| 312-09-02-02 (初回GREEN) | 63 | 1.89 | 2.158 | 0 |
| 314-09-02-02 (初回GREEN) | 63 | 2.40 | 2.609 | 0 |
| 312-09-02-02-final | 63 | 1.84 | 2.071 | 0 |
| 314-09-02-02-final | 63 | 2.36 | 2.572 | 0 |
| 312-quick | 159 / 7 subtests | 4.29 | 4.615 | 0 |
| 314-quick | 159 / 7 subtests | 5.79 | 6.096 | 0 |
| 312-post-full | 3594 / 10 subtests | 144.62 | 145.163 | 0 |
| 314-post-full | 3594 / 10 subtests | 188.48 | 188.994 | 0 |

全6計画verify commandを両版で実行。quickの3381 deselectedは限定feedbackだけで、fullには選別・skip・timeout打切りなし。XMLのfailure/error/skippedゼロ、全上限node、D-19が各runに正確に1件、S21〜32のparam IDを機械確認した。

完全実行環境・commandの再現形（`EVIDENCE`は本計画専用wave2）:

```bash
EVIDENCE=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN/wave2
P314=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3
selector1=(tests/test_cli.py::test_max_count_help_contract tests/test_cli.py::test_exclude_help tests/test_cli.py::test_min_length_help_contract tests/test_cli.py::MinCountHelpTests)
selector2=(tests/test_cli.py::test_max_count_composition tests/test_cli.py::test_max_count_empty tests/test_cli.py::test_max_count_input_errors tests/test_cli.py::test_max_count_pipeline)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-02-01-temp" --junitxml="$EVIDENCE/312-09-02-01.xml" "${selector1[@]}"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-02-01-temp" --junitxml="$EVIDENCE/314-09-02-01.xml" "${selector1[@]}"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-02-02-temp" --junitxml="$EVIDENCE/312-09-02-02.xml" "${selector2[@]}"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-02-02-temp" --junitxml="$EVIDENCE/314-09-02-02.xml" "${selector2[@]}"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-post-full-temp" --junitxml="$EVIDENCE/312-post-full.xml"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-post-full-temp" --junitxml="$EVIDENCE/314-post-full.xml"
```

`PYTEST_ADDOPTS`への証拠引数継承なし。両版py_compileも全wordfreq/tests Pythonファイルに実行しexit0（`E/312-compile.json`, `E/314-compile.json`、bytecodeはscratch）。git diff --check成功。既存全test function/classとCLIのmain/型変換/parser classesはAST不変。build_parserはmax-count help keyword追加以外AST同一。evaluation-scopeはresolved・本branchの3 commits・unreachable空。

**Nyquist 8b待時間30秒超WARNINGを保持**。旧baselineの143/174秒や前waveの実測を今回の成功へ転用していない。

### Canonical coverage

| Scenario | 実行node/param | 固定検査 |
|---|---|---|
| S21 | composition[closed-interval] | min2/max2→bb2 |
| S22 | composition[inverted/inverted-percent], input_errors | 両形式・割合有無で正常空/read1。入力失敗はexit1 |
| S23 | composition[all-conditions] | ccc2,dddd1、bb/aを戻さない |
| S24 | composition[filter-before-top] | b2,z2 |
| S25 | composition[top-before-word] | b2,z3、aなし |
| S26 | composition[no-refill/default-ten] | banana1のみ、12語tieからaa〜jjの既定10 |
| S27 | composition[total-six] | banana2=33.33、分母6 |
| S28 | composition[total-seven], pipeline | 全併用banana2=28.57、除外後分母7 |
| S29 | composition[both-formats] | text/JSON厳密構造・型・語・回数・改行 |
| S30 | empty | 4理由×割合2×形式2=16、正常空 |
| S31 | input_errors | missing/不正UTF-8×逆転有無×割合有無×形式2=16 |
| S32 | help_contract | 幅20/40/80、意味全要素・入力不要/read0 |
| D-19 | composition[D-19-json] | 入力x x y、--max-count 1 --format json、stdout厳密に `[{"word": "y", "count": 1}]\n`、stderr空、exit0 |

## Decisions Made / Deviations from Plan

製品scope拡張、architecture変更、package installなし。Task2は計画に明記された既実現GREEN/test-only経路。RED証拠の保存先は依頼指定scratchを一般referenceより優先し、同scratchをcwdに相対recordで分類した。

進捗更新はSUMMARY commit後、公式queryでROADMAP→STATEの順とする。`state.advance-plan`はinstalled実装で`state.json`をpublishするため、依頼の既存dirty state.json不変更を優先し、同じ公式`state.update Plan '3 of 3'`と`state.update-progress`・metric/sessionを使う。STATE/ROADMAP以外をstageしない。requirements mark-completeは実行しない。

## Issues Encountered

- 初回hook確認で`query hooks`と`execute:wave-pre`はCLI拒否。正規`loop render-hooks execute:pre` / `execute:wave:pre`を実行し、両activeHooks空を確認して継続。gateを無視していない。
- inline `node -e`の読取り計算が実行ポリシーに拒否された。設定変更で回避せずshell date差の実計算を使用。
- verification-before-completion skill追加loadは実行role制限で拒否。公式executorと実JUnit/AST/ancestryの自己検証を適用。スキル・環境は変更しない。

## Known Stubs / Threat Mitigations

goalを阻むstub、TODO/FIXME、skip、未実行verifyなし。T-09-04は分母6/7と固定順序/identity、T-09-05は逆転read1と失敗exit1・入力bytes、T-09-06は自動意味検査と人判断未完了の分離、T-09-SCはinstallなしで対処。新network/auth/schema/file-access境界なし。ASVS全体認証の主張ではない。

## Unresolved / Human Judgments

REQ-19〜21のFLAGGED（unclassified/unresolved、verification/resolution/reason null、probe unclassified — review manually）と人のhelp明瞭性・エラー理解・実利用成果は未検証のまま。先行human_needed、prohibitions、low security OPEN2を解除しない。REQUIREMENTSのチェック更新なし、承認済み要求/仕様/設計/PLANは無変更。既存dirty REQUIREMENTS/config/state.jsonと多数untrackedは所有せずcommitへ混ぜない。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

09-02のみ実行。09-03、phase独立verification、requirements完了、人の受入は未実施。09-03実行禁止を維持し親へ返す。push/PR/merge、Kanban/board lifecycle、次phase完了操作なし。

## Self-Check: PASSED

2変更ファイルの存在、全3 task commitの現branch ancestryとRED→GREEN ancestry、task区間3 commits・base/after、既存AST保持・help限定diff、両Python全verify XML、S21〜32と単独D-19、空16組とpipeline8組、全3594件/10subtests、compile・git diff --checkを実確認。本SUMMARYの存在を直後のatomic commit guardで確認し、SUMMARY commit後だけ進捗更新へ進む。
