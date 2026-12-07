---
phase: 09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count
plan: "01"
status: complete
subsystem: cli
tags: [python, argparse, counter, tdd, junit]
requires:
  - phase: 08
    provides: Python 3.12/3.14互換の既存CLI試験
provides:
  - 非破壊の包含上限helperと常時接続のCLI経路
  - 上限専用の桁数原因通知とS05〜20の構文・重複・優先順検査
  - 両版の全回帰と実RED/GREENのscratch証拠
affects: [09-02, 09-03]
tech-stack:
  added: []
  patterns: [functional-core-imperative-shell, per-occurrence-parse-before-range, scratch-junit]
key-files:
  created:
    - .planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-01-SUMMARY.md
  modified:
    - wordfreq/aggregator.py
    - wordfreq/__main__.py
    - tests/test_aggregator.py
    - tests/test_cli.py
key-decisions:
  - 承認済み契約のままNoneでも独立Counterを返し、既存3spyにmax段階のidentityを追加した。
  - requirements完了禁止を優先し、coverage IDsはrequirements-coveredに保持する。
requirements-completed: []
requirements-covered: [REQ-19, REQ-21]
actuals:
  tokens: 5673
  tasks: 2
  commits: 4
plan_head_before: 2215ccfbd20c64e8815714f878dc91353c7d5aa8
plan_head_after: 050fd0512e70bfb1aaa10cbcc8b554282d44b950
coverage:
  - id: D1
    description: 包含上限・合算後判定・省略時コピーと実CLI両形式
    requirement: REQ-19
    verification:
      - {kind: unit, ref: "tests/test_aggregator.py#test_max_count_contract", status: pass}
      - {kind: e2e, ref: "tests/test_cli.py#test_max_count_tracer", status: pass}
      - {kind: integration, ref: "312-09-01-01.xml / 314-09-01-01.xml", status: pass}
    human_judgment: false
  - id: D2
    description: 全解析先行・最後値だけ範囲・正負桁数原因・入力未読
    requirement: REQ-21
    verification:
      - {kind: integration, ref: "312-09-01-02.xml / 314-09-01-02.xml (88 passed each)", status: pass}
      - {kind: integration, ref: "312-post-full.xml / 314-post-full.xml (3528 passed, 10 subtests each)", status: pass}
    human_judgment: false
  - id: D3
    description: 依頼者の理解・受入と利用者成果
    verification: []
    human_judgment: true
    rationale: 自動試験の技術成功は人の受入・実利用成果を証明しない。先行flagも未解除。
duration: 746s
completed: 2026-12-08
---

# Phase 09 Plan 01: 包含上限と引数境界 Summary

**`--max-count`をmin-countとmin-lengthの間へ接続し、非破壊Counter・全解析先行・正負桁数原因を両Pythonの実試験で固定した。**

## Performance

- 開始: 2026-12-07T21:35:50Z。検証・actuals測定完了: 2026-12-07T21:48:15.872371Z（JST 2026-12-08）。実測745.872386秒、表示746秒。
- Tasks: 2/2。製品・試験変更4ファイル、別途本SUMMARY。
- `actuals.tokens=5673` はtask commit区間の実diff 22689文字 / 4切上げ。会話token数ではない。
- `actuals.commits=4` は永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-09-01` のbase..afterを `git rev-list`で測定。本SUMMARYと後続STATE/ROADMAP metadata commitは測定区間外。原本: `E/actuals.json`。

## Accomplishments

- `filter_max_count(counts, maximum)`はcount <= maximumを残し、None・空も新Counter。巨大な変換可能整数、実回数・入力不変、合算済みキー非再正規化を単体で確認。
- 完全名/等号だけを追加。既存の省略形と除外専用next値hook、既存ASCII変換器・top/min-length変換器、formatter/sources/tokenizerは維持。
- min-count→max-count→min-length→top→sort→共通formatter。上限省略も迂回せず、3既存spyがidentity・内容・一度の呼出し・分母identity・順序を継続検査。
- 上限専用`max_count_integer`が正負の実桁数制限を保持し、`argument --max-count: integer conversion digit limit exceeded`を通知。範囲順top→min-count→min-length→max-count、全引数失敗の入力未読とsubprocess/direct main通知一致を確認。

## Task Commits

1. **Task 1: 包含上限tracer・pure helper** — RED `49ca2bd2f4a956bb3892fa3f066817ea9ad49a02` → GREEN `670166fd86565d616eac9cb2e4600f0d5b8fa38c`
2. **Task 2: 桁数原因・構文と優先順** — RED `766596cfe532a51257d9e5f4624f3259537b52b2` → GREEN `050fd0512e70bfb1aaa10cbcc8b554282d44b950`

## TDD Gate Compliance

| Task | RED commit | GREEN commit |
|---|---|---|
| 09-01-01 包含上限tracer・pure helper | `49ca2bd2f4a956bb3892fa3f066817ea9ad49a02` | `670166fd86565d616eac9cb2e4600f0d5b8fa38c` |
| 09-01-02 桁数原因・構文/優先順 | `766596cfe532a51257d9e5f4624f3259537b52b2` | `050fd0512e70bfb1aaa10cbcc8b554282d44b950` |

- Task1: tracer両paramが期待終了0/厳密stdoutに対し未対応引数の終了2でAssertionError（2 failed / 0.44s / exit1）。unitは関数不在をcallable assertionで検出（1 failed / 0.10s / exit1）。import/collection/fixture障害ではない。実行後に分類器`RED_EVIDENCE_OK`を確認してから最小実装。`E/312-09-01-01-confirm-red.xml`と`-red-record.json`、`E/312-09-01-01-unit-red.xml`および`E/312-09-01-01-unit-red-corrected.json`が根拠。
- Task2: 実環境の有限上限4300から4301桁を生成。正負ともintのValueErrorをfixtureが前提確認。generic `invalid ascii_integer value`の原因欠落に対し16件すべてAssertionError（1.48s / exit1）、分類器`RED_EVIDENCE_OK`。`E/312-09-01-02-red.xml`、`E/312-09-01-02-red-red-record.json`、`E/312-09-01-02-red-classifier.log`。
- Task2の構文/usage/priority 72件はTask1時点ですでに実現し、専用変換の実装前に初回GREEN（2.50s / exit0）と記録。これを桁数原因の実REDと混同しない。`E/312-09-01-02-initial-green.*`。
- REFACTORの独立commitなし。各GREENが対応REDの子孫であることをgit ancestryで実確認。
- Tracerはautomated-only/end-of-phaseに従いTask1 commit後に両版verifyを再実行し、各10 passedを確認してからTask2へ進んだ。人必須checkpointの代行承認なし。

## Verification Results

EVIDENCE root（後続計画も同値を復元）:
`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN`

以下の`E`はこの絶対path。各runの `.json`に完全command/cwd/関連env/exitCode/経過秒、`.log`に未加工console、`.xml`にrunner生成JUnit。`pre-feature/wordfreq/`は編集前HEADのtracked `git archive` snapshotでありignored mirrorではない。全証拠・補助scriptはscratchだけ、commit対象外。

| run / evidence basename | 結果 | pytest秒 | runner実秒 | exit |
|---|---|---:|---:|---:|
| 312-09-01-01 | 10 passed | 0.53 | 0.788 | 0 |
| 314-09-01-01 | 10 passed | 0.45 | 0.665 | 0 |
| 312-09-01-01-tracer | 10 passed | 0.48 | 0.791 | 0 |
| 314-09-01-01-tracer | 10 passed | 0.47 | 0.733 | 0 |
| 312-09-01-02 | 88 passed | 2.92 | 3.190 | 0 |
| 314-09-01-02 | 88 passed | 3.87 | 4.093 | 0 |
| 312-post-full | 3528 passed, 10 subtests passed | 148.01 | 148.530 | 0 |
| 314-post-full | 3528 passed, 10 subtests passed | 187.73 | 188.197 | 0 |

計画の全6 verify commandを実行した。再現用の完全な環境・selector定義:

```bash
EVIDENCE=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN
P314=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3
# Task1 (selector1) / Task2 (selector2) は下記のとおり。
selector1=(tests/test_aggregator.py::test_max_count_contract tests/test_cli.py::test_max_count_tracer tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::MinCountPipelineTests tests/test_cli.py::test_min_length_full_pipeline)
selector2=(tests/test_cli.py::test_max_count_syntax tests/test_cli.py::test_max_count_usage_errors tests/test_cli.py::test_max_count_digit_limit tests/test_cli.py::test_max_count_priority)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-01-01-temp" --junitxml="$EVIDENCE/312-09-01-01.xml" "${selector1[@]}"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-01-01-temp" --junitxml="$EVIDENCE/314-09-01-01.xml" "${selector1[@]}"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-01-02-temp" --junitxml="$EVIDENCE/312-09-01-02.xml" "${selector2[@]}"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-01-02-temp" --junitxml="$EVIDENCE/314-09-01-02.xml" "${selector2[@]}"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-post-full-temp" --junitxml="$EVIDENCE/312-post-full.xml"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-post-full-temp" --junitxml="$EVIDENCE/314-post-full.xml"
```

PYTEST_ADDOPTSへ証拠引数を継承していない。各task feedbackは30秒未満。全suiteは別の長時間gateであり、**Nyquist 8bの30秒超WARNINGを保持**する。143/174秒の旧baselineを今回実測へ転用していない。

`E/verify.py`を実行し、両版XMLのfailure/error/skipゼロ、全上限node実行、S05〜S20 param ID、正負/途中重複、3528 testcase、AST、製品scope、commit ancestryを確認。実測原本は`E/verified-runs.json`と`E/actuals.json`。`git diff --check`成功。evaluation-scopeはresolved・本branchの4 commits・unreachable空。

## Decisions Made

固定契約・4製品試験ファイルのscopeをそのまま採用。要求のmark-completeは禁止につき実行せず、REQ-19/21は部分技術coverageのみ。REQ-20/help説明、組合せ・互換・7故障監査は後続計画の担当であり本計画の完了と区別する。

## Deviations from Plan

製品・試験のscope拡張、architecture変更、package installなし。計画どおり2 tasksを実行した。RED分類器へのscratch相対recordは依頼された方式を優先した（一般referenceのrepo内evidence保存とは異なる）。STATE/ROADMAPはSEQUENTIAL=trueの明示依頼に従い、SUMMARY commit後に公式queryで更新する。

## Issues Encountered

- 最初のtracer分類recordはparam非修飾test名のため`INVALID_RED/no_target_test_failure`。GREENへ進まず、新しい未加工runとJUnitの正確なqualified param名で分類し直し`RED_EVIDENCE_OK`を確認した。初回証拠も保持。
- 補助unit recordのexpected/actualがrunnerの汎用CLI説明になっていたため、XMLとcommandを変えず正確なcallable assertionの説明を別`unit-red-corrected.json`へ保存し再分類成功。原本も保持。
- `python -c`の環境確認は実行ポリシーで拒否。installや設定変更で回避せず、通常のpytest実行で前提を確認した。大きな一括patchは一意性エラーで無変更となり、固有contextに分割して適用。
- verification-before-completion skillの追加loadはexecute-phase role制限で拒否。公式executorの実検証で補い、スキルを改変しなかった。

## Known Stubs / Threat Mitigations

本計画のgoalを阻むstub・TODO/FIXME・skip・未実行verifyなし。help詳細未追加は09-02-01の既定担当であり、本計画で受入済みと主張しない。T-09-01は有限実上限と原因付き通知、T-09-02は未読/解析優先順、T-09-03は独立Counterと3spy、T-09-SCはinstallなしで対処。新network/auth/file-access/schema境界なし。ASVS全体合格の主張ではない。

## Unresolved / Human Judgments

REQ-19の `unclassified/unresolved/verification=null/resolution=null/reason=null` と `probe=unclassified — review manually` のFLAGGEDを保持。REQ-20/21と先行human_needed、prohibitions未検証、low security OPEN2も解除しない。今回の自動GREENは人の理解・受入・利用者成果の実証ではない。REQUIREMENTSと承認済み要求/仕様/設計/PLANは無変更。開始時dirty/untrackedは所有せず、metadataに混ぜない（公式更新対象STATE/ROADMAPを除く）。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

09-01だけ実行した。09-02/03・phase verification・literal最終再実行は親へ引継ぎ。push/PR/merge、Kanban lifecycle/board task完了操作は行っていない。

## Self-Check: PASSED

4変更ファイルの実在、全4 task commitの本branch ancestry、RED→GREEN ancestry、削除なし、evaluation-scope resolved、測定base/after/4 commits、両Pythonの全verify XML、S05〜20と正負実桁数fixture、git diff --checkを実確認済み。本SUMMARYの実在も直後のcommit guardと同じcallで確認する。SUMMARY commit後だけSTATE/ROADMAPの公式query更新へ進む。
