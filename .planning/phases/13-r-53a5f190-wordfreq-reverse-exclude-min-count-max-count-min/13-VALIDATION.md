---
phase: "13"
slug: "r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-09"
---

# Phase 13 — Validation Strategy

> 計画時の検証契約。新しい逆順機能の実装・検証完了を宣言しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python 3.12.15 / pytest 9.0.3（RESEARCHで実測） |
| Config file | pyproject.tomlに専用pytest設定なし、既存testsを使用 |
| Quick run command | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-validation-quick" tests/test_cli.py::test_max_length_help_order tests/test_cli.py::test_sort_help_error_precedence tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_length_pipeline` |
| Full suite command | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-validation-full"` |
| Measured runtime | 既存quick 1.50秒、既存full 480.09秒。新nodeは作成後実測 |

## Sampling Rate

- 各task commit: 当該新nodeと既存quickを実行。新nodeは収集0件を失敗とする。quickが30秒を超えたら対象を削らずquickとwave群を分ける。
- 各wave終了: 新node全体とfull suite。fullは長時間gateとして扱い30秒以下と偽らない。
- phase gate: full green、全30 Scenarioの具体node対応、変更直前pinとの省略互換、固定oracleの故障検出と復元green。
- 全runnable verifyに直後のfails_whenを置き、非0終了・0件選択・assert不一致を失敗信号として定義する。

## Per-Task Verification Map

3 PLAN / 3 waves / 6 tasksへ同期済み。新nodeは未作成で全行pending。実装担当が作成してからRED/GREEN・実収集数・時間を測定する。各PLANのautomated直後にfails_whenを明示し、0件選択・skip/xfail・必要param欠落も失敗とする。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 13-01-01 | 01 | 1 | REQ-25,REQ-26,REQ-27 | T-13-01,T-13-02 | 最終反転・入力不要help・旧help限定保守・固定pin | CLI e2e + help | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-01-01" tests/test_reverse.py::test_reverse_tracer tests/test_reverse.py::test_reverse_help_contract tests/test_cli.py::test_max_length_compatibility -k 'test_reverse_tracer or test_reverse_help_contract or help-columns'` | tests/test_cli.py既存、新file/nodeをこのtaskで作成 | pending |
| 13-01-02 | 01 | 1 | REQ-25,REQ-27 | T-13-01 | 完全名・終了優先順・値位置・旧省略形・未読 | parser + e2e | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-01-02" tests/test_reverse.py::test_reverse_parser tests/test_reverse.py::test_reverse_existing_arguments tests/test_cli.py::test_max_length_help_order tests/test_cli.py::test_sort_help_error_precedence tests/test_cli.py::test_exclude_legacy_parser_boundaries` | 新nodeはこのtaskで作成、旧guard既存 | pending |
| 13-02-01 | 02 | 2 | REQ-25,REQ-27 | T-13-03 | 全AND・分母8/25.00・原本不変 | CLI e2e | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-02-01" tests/test_reverse.py::test_reverse_tracer tests/test_reverse.py::test_reverse_composition` | 先行tracer再利用、新nodeはこのtaskで作成 | pending |
| 13-02-02 | 02 | 2 | REQ-25,REQ-27 | T-13-03,T-13-04 | 空/入力失敗分離・上流不変・無指定identity | CLI e2e + spy | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-02-02" tests/test_reverse.py::test_reverse_output tests/test_reverse.py::test_reverse_empty_single tests/test_reverse.py::test_reverse_input_errors tests/test_reverse.py::test_reverse_pipeline tests/test_cli.py::test_max_length_pipeline` | 新nodeはこのtaskで作成、旧pipeline既存 | pending |
| 13-03-01 | 03 | 3 | REQ-25,REQ-26,REQ-27 | T-13-05 | 固定6source独立比較・全直積・help残余完全一致 | differential | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-01-quick" tests/test_reverse.py::test_reverse_compatibility -k 'not wave_terminal'` / 全直積commandは下記 | pin fixtureは01-01で作成、比較nodeはこのtaskで作成 | pending |
| 13-03-02 | 03 | 3 | REQ-25,REQ-26,REQ-27 | T-13-06 | 7故障・同node復元・全Scenario・実原本不変 | isolated fault + trace | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-02" tests/test_reverse.py::test_reverse_faults tests/test_reverse.py::test_reverse_scenario_traceability` | 新harness/nodeはこのtaskで作成 | pending |

### Long-running task/wave gates（quickと区別）

- 13-03-01完了前の全互換: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-03-01-all" tests/test_reverse.py::test_reverse_compatibility`
- Wave1 full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave1-full"`
- Wave2 full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave2-full"`
- Wave3/phase full: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-wave3-full" --junitxml="$TMPDIR/phase13-wave3-full.xml"`

非0終了・0件選択・failure/error/skip/xfail・旧node消失・必要Scenario node/実JUnit欠落は失敗。全gate未実行。shell構文は計画時bash -n exit0、新test本体は未作成。全3 PLANのfrontmatter/structure validは独立checker合格や実装成功ではない。全30見出し→固定期待値/node対応とsource auditは13-SOURCE-AUDIT.mdを参照。
T-13-SCは全PLAN共通でinstallなし。high以上の未緩和所見はblocking。既存low OPEN2は未解除。

## Wave 0 Requirements

- [ ] 製品変更前の6sourceを固定pinし、取得成功を検証。既存旧fixtureを置換しない。
- [ ] 新reverse試験を各タスク内で先に書く。13-01-01の新製品動作は有効なAssertionError RED→GREENを確認し、先行tracerで既実現の境界/互換試験は初回GREENと13-03の隔離故障REDを区別して記録する。
- [ ] 30 ScenarioとD-01〜D-11を確定試験nodeとtaskへ対応付ける。
- 既存3.12試験環境は実在し新frameworkは不要。3.14ではpytest未導入を確認済み。両版保証を勝手に追加せず、追加するなら環境準備と実測が必要。

## Manual-Only Verifications

新機能の全振舞いは自動検証対象。既存human_needed・先行承認・低risk OPEN2等はこの試験の合格で解消しない。

## Validation Sign-Off

- [ ] 全taskのautomated verifyと実在/作成依存を照合
- [ ] 3連続未検証taskなし
- [ ] Wave0依存充足、収集0件/skipを合格にしない
- [ ] watch flagsなし
- [ ] quick実測30秒以内、fullは別長時間gate
- [ ] 実装後にnyquist_compliantを再評価

**Approval:** pending — 計画時draft
