---
phase: "13"
slug: "r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min"
status: validated
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-09"
---

# Phase 13 — Validation Strategy

> 実行後Nyquist監査: validated (PARTIAL)。以下の計画時契約は履歴として保持し、実測とI1例外は末尾へ記録する。全適合・人の受入・監査完了を宣言しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python 3.12.15 / pytest 9.0.3（RESEARCHで実測） |
| Config file | pyproject.tomlに専用pytest設定なし、既存testsを使用 |
| Quick run command | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-validation-quick" tests/test_cli.py::test_max_length_help_order tests/test_cli.py::test_sort_help_error_precedence tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_length_pipeline` |
| Full suite command | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-validation-full"` |
| Measured runtime | 既存quick 1.50秒、既存full 480.09秒。新nodeは作成後実測 |

## G2解決 — 局所確認と全回帰の別評価

`.argonauts-line/framework-answers.json` のG2 choice=1とnotesに従う。30秒基準はこの依頼の試験範囲の局所確認だけに適用する。Python3.12/3.14両方のfull regressionは各wave末で必須とし、追加前3.12 fullの480.09秒およびfullの30秒超WARNINGは明示了承済みとして別評価する。これは未実行試験・局所未達・3.14環境不足・人受入への包括承認ではない。高速化調査・新PLAN・試験/oracle削減は追加しない。

新局所selectorは未作成・未計測。draft/nyquist_compliant:falseはこの未検証状態のため保持し、了承済みfull超過を未解決の制約衝突として再提示しない。各SUMMARYでは局所実時間/達否と版別full実時間/結果/G2了承を分けて記録する。3.14 pytest未導入は研究時の観測を保持し、以下の前提確認失敗は停止して親へ準備不足を返す。無断installや3.12成功による代替はしない。

## Sampling Rate

- 各task commit: 当該新nodeと既存quickを実行。新nodeは収集0件を失敗とする。quickが30秒を超えたら対象を削らずquickとwave群を分ける。
- 各wave終了: Python3.12/3.14両方で新node全体を含むfull suite。fullは別評価の必須長時間gateで、30秒超WARNINGはG2了承済み。実時間を30秒以下と偽らない。
- phase gate: full green、全30 Scenarioの具体node対応、変更直前pinとの省略互換、固定oracleの故障検出と復元green。
- 全runnable verifyに直後のfails_whenを置き、非0終了・0件選択・assert不一致を失敗信号として定義する。

## Per-Task Verification Map

3 PLAN / 3 waves / 6 tasks。下表のcommandは計画時の契約を保持する。実行後の状態は末尾の「Execution Validation」に記録した。I1の同じNyquist問いへの回答 `Skip — mark manual-only` を適用し、13-03-02最終証拠監査だけを手動確認へ移した。試験のGREENと監査完了を区別する。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 13-01-01 | 01 | 1 | REQ-25,REQ-26,REQ-27 | T-13-01,T-13-02 | 最終反転・入力不要help・旧help限定保守・固定pin | CLI e2e + help | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-01-01" tests/test_reverse.py::test_reverse_tracer tests/test_reverse.py::test_reverse_help_contract tests/test_cli.py::test_max_length_compatibility -k 'test_reverse_tracer or test_reverse_help_contract or help-columns'` | tests/test_cli.py既存、新file/nodeをこのtaskで作成 | COVERED (Python3.12技術部分、詳細は下表) |
| 13-01-02 | 01 | 1 | REQ-25,REQ-27 | T-13-01 | 完全名・終了優先順・値位置・旧省略形・未読 | parser + e2e | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-01-02" tests/test_reverse.py::test_reverse_parser tests/test_reverse.py::test_reverse_existing_arguments tests/test_cli.py::test_max_length_help_order tests/test_cli.py::test_sort_help_error_precedence tests/test_cli.py::test_exclude_legacy_parser_boundaries` | 新nodeはこのtaskで作成、旧guard既存 | COVERED (Python3.12技術部分、詳細は下表) |
| 13-02-01 | 02 | 2 | REQ-25,REQ-27 | T-13-03 | 全AND・分母8/25.00・原本不変 | CLI e2e | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-02-01" tests/test_reverse.py::test_reverse_tracer tests/test_reverse.py::test_reverse_composition` | 先行tracer再利用、新nodeはこのtaskで作成 | COVERED (Python3.12技術部分、詳細は下表) |
| 13-02-02 | 02 | 2 | REQ-25,REQ-27 | T-13-03,T-13-04 | 空/入力失敗分離・上流不変・無指定identity | CLI e2e + spy | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-02-02" tests/test_reverse.py::test_reverse_output tests/test_reverse.py::test_reverse_empty_single tests/test_reverse.py::test_reverse_input_errors tests/test_reverse.py::test_reverse_pipeline tests/test_cli.py::test_max_length_pipeline` | 新nodeはこのtaskで作成、旧pipeline既存 | COVERED (Python3.12技術部分、詳細は下表) |
| 13-03-01 | 03 | 3 | REQ-25,REQ-26,REQ-27 | T-13-05 | 固定6source独立比較・全直積・help残余完全一致 | differential | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-01-quick" tests/test_reverse.py::test_reverse_compatibility -k 'not wave_terminal'` / 全直積commandは下記 | pin fixtureは01-01で作成、比較nodeはこのtaskで作成 | COVERED (Python3.12技術部分、詳細は下表) |
| 13-03-02 | 03 | 3 | REQ-25,REQ-26,REQ-27 | T-13-06 | 7故障・同node復元・全Scenario・実原本不変 | isolated fault + trace | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-02" tests/test_reverse.py::test_reverse_faults tests/test_reverse.py::test_reverse_scenario_traceability` | 新harness/node実在（未コミット） | PARTIAL — final audit manual-only / unverified |

### Long-running task/wave gates（quickと区別）

- 13-03-01完了前の全互換: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-01-all" tests/test_reverse.py::test_reverse_compatibility`
- Wave1 full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave1-full"`
- Wave2 full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave2-full"`
- Wave3/phase full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave3-full" --junitxml="$TMPDIR/phase13-wave3-full.xml"`
- Wave1 full（3.14）: `PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys; assert sys.version_info[:2] == (3, 14); import pytest' && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave1-full-py314" --junitxml="$TMPDIR/phase13-wave1-full-py314.xml"`
- Wave2 full（3.14）: `PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys; assert sys.version_info[:2] == (3, 14); import pytest' && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave2-full-py314" --junitxml="$TMPDIR/phase13-wave2-full-py314.xml"`
- Wave3/phase full（3.14）: `PYTHONDONTWRITEBYTECODE=1 python3 -c 'import sys; assert sys.version_info[:2] == (3, 14); import pytest' && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave3-full-py314" --junitxml="$TMPDIR/phase13-wave3-full-py314.xml"`

版確認/pytest importを含む非0終了・0件選択・failure/error/skip/xfail・旧node消失・必要Scenario node/実JUnit欠落は失敗。3.14環境不足は停止・親へ返却し、両版合格まではwave合格にしない。全gate未実行。各PLANの必須長時間commandもautomated内にあり直後fails_whenで失敗方向を定義。shell構文は計画時bash -n exit0、新test本体は未作成。全3 PLANのfrontmatter/structure validは独立checker合格や実装成功ではない。全30見出し→固定期待値/node対応とsource auditは13-SOURCE-AUDIT.mdを参照。
T-13-SCは全PLAN共通でinstallなし。high以上の未緩和所見はblocking。既存low OPEN2は未解除。

## Wave 0 Requirements

- [ ] 製品変更前の6sourceを固定pinし、取得成功を検証。既存旧fixtureを置換しない。
- [ ] 新reverse試験を各タスク内で先に書く。13-01-01の新製品動作は有効なAssertionError RED→GREENを確認し、先行tracerで既実現の境界/互換試験は初回GREENと13-03の隔離故障REDを区別して記録する。
- [ ] 30 ScenarioとD-01〜D-11を確定試験nodeとtaskへ対応付ける。
- 既存3.12試験環境は実在し新frameworkは不要。3.14ではpytest未導入の観測を保持。両版full必須を縮小せず、各waveの前提確認失敗は停止して親へ準備不足を返す。無断installや両版対応保証を追加しない。

## Manual-Only Verifications

13-03-02の最終証拠監査（旧故障期待25/実在30の母集団・復元対応確認）はI1の同じNyquist問いへの回答 `Skip — mark manual-only` に従いmanual-only / unverified。試験8件のGREENで完了へ変換しない。Python3.14は既回答に従い、この環境で確かめられない（未検証）。既存human_needed・先行承認・低risk OPEN2等はこの試験の合格で解消しない。

## Validation Sign-Off

- [ ] 全taskのautomated verifyと実在/作成依存を照合
- [ ] 3連続未検証taskなし
- [ ] Wave0依存充足、収集0件/skipを合格にしない
- [ ] watch flagsなし
- [ ] この依頼の局所quick実測30秒以内。両版fullは別必須gateで超過WARNINGはG2了承済み
- [ ] 実装後にnyquist_compliantを再評価

**Approval:** validated (PARTIAL) — I1指定のmanual-onlyを記録。nyquist_compliant:falseを保持。

## Execution Validation

3 SUMMARYと13-EXECUTION-CHECKPOINT.mdの実証を照合。実ファイル tests/test_reverse.py の全対象関数は存在する。前回監査のJUnit再読はfailure/error/skipped 0。今回の指定原形fullは7906 passed / 10 subtests passed (1062.13s)、終了0。別途の公式regression gateは既定600秒で終了124となりHALT。下表は既存task別JUnitであり、今回のfullのtask別再集計結果とは混同しない。

| Task | 既存実JUnit | 結果・境界 |
|---|---|---|
| 13-01-01 | task1-verify.xml 15件 | COVERED (Python3.12技術部分) |
| 13-01-02 | task2-first.xml 100件 | COVERED (Python3.12技術部分) |
| 13-02-01 | task1-verify.xml 10件 | COVERED (Python3.12技術部分) |
| 13-02-02 | task2-first.xml 204件 | COVERED (Python3.12技術部分) |
| 13-03-01 | task1-all.xml 1191件 | COVERED (Python3.12技術部分) |
| 13-03-02 | task2-verify.xml 8件 | 試験GREEN、最終監査PARTIAL/manual-only、未コミット175行保持 |

既存wave fullは6507/6707/7906件、前回指定原形fullは7906 passed / 10 subtests passed (818.29s)。局所quickと長時間fullはG2回答に従い別評価。Python3.14未検証と最終監査manual-onlyがあるためnyquist_compliant:trueへ変更しない。新PLAN・試験追加・依存導入は行わない。

## Validation Audit 2026-12-09

| Metric | Count |
|---|---|
| Gaps found | 1 |
| Resolved | 0 |
| Escalated | 1 |
