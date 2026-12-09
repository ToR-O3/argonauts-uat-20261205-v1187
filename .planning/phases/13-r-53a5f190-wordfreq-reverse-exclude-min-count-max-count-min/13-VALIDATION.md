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

計画担当が確定タスクIDとコマンドへ同期する。下記新node群は未作成の予定であり、現時点の実在nodeではない。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| tracer（計画時確定） | 01 | 1 | REQ-25,REQ-27 | T-13-01（計画時確定） | top/sort後だけの新list反転、入力・分母不変 | CLI e2e + spy | 上記prefixで新reverse output nodeを明示選択 | ❌ W0/実装で追加 | pending |
| parser（計画時確定） | 計画時確定 | 計画時確定 | REQ-25,REQ-27 | T-13-02（計画時確定） | 完全名限定・help/エラー優先・未読 | parser + e2e | 上記prefixで新reverse parser nodeを明示選択 | ❌ 実装で追加 | pending |
| help（計画時確定） | 計画時確定 | 計画時確定 | REQ-26,REQ-27 | — | 既存説明を保持、入力なしhelp | integration | 新reverse help nodeと既存help-columns幅20/40/80 | 旧node既存、新node追加 | pending |
| compatibility/fault（計画時確定） | 計画時確定 | 計画時確定 | REQ-25,REQ-27 | T-13-03（計画時確定） | 変更直前pin・隔離故障・原本不変 | differential + fault | 新reverse compatibility/fault node、full suite | ❌ 新fixture/node追加 | pending |

## Wave 0 Requirements

- [ ] 製品変更前の6sourceを固定pinし、取得成功を検証。既存旧fixtureを置換しない。
- [ ] 新reverseの出力/parser/help/省略互換/故障試験を実装タスク内で先に書きREDを確認。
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
