---
phase: "06"
slug: "r-4cbf5335-wordfreq-min-length-n-n-n-1"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-06"
---

# Phase 06 — Validation Strategy

計画段階の検証契約。基線の成功と未実装の新機能の合格を区別する。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0、既存 unittest / pytest |
| Config file | pyproject.toml（既存dev依存、追加設定不要） |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-full" -q .` |
| Estimated runtime | 基線の全体18.39秒。新規試験追加後は再計測 |

## Sampling Rate

- 毎タスクコミット後：対象CLIまたはaggregator試験と既存min-countの焦点回帰。
- 毎wave後：全試験。実装後の検証に渡す前に全試験green。
- 目標feedback latency：30秒。新規追加後に再計測し、超過時は焦点実行と全体実行を分離する。
- 各 `<automated>` の直後に `<fails_when>` を置く。非ゼロ終了、0件収集、期待したstdout/stderr/終了の不一致を失敗とする。

## Per-Task Verification Map

計画の正式タスクID確定時に対応を具体化する。以下の全項目をPLANへ割り当てる。

| Task | Requirement | Threat Ref | Secure Behavior | Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|
| 最初の仕様整合・tracer | REQ-12 | 計画で採番 | 完全名限定、既存min-count不変、両選別→top | subprocess + unit | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-cli" -q tests/test_cli.py` | ファイル既存、新機能ケースW0 | pending |
| 純粋選別・Unicode | REQ-12 | 計画で採番 | 新Counter、元counts不変、casefold後長 | unit | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-unit" -q tests/test_aggregator.py` | ファイル既存、新機能ケースW0 | pending |
| 引数・no-read・互換 | REQ-12 | 計画で採番 | 不正値・省略形はread前に終了2、既存省略形維持 | subprocess + mocks | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-cli" -q tests/test_cli.py` | ファイル既存、新機能ケースW0 | pending |
| help・導入済み機能併用 | REQ-12, REQ-13 | 計画で採番 | help未読、全件分母、top後sort、空結果・入力失敗分離 | integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-full" -q .` | ファイル既存、新機能ケースW0 | pending |

## Wave 0 Requirements

- [ ] 既存 tests/test_aggregator.py に長さ部品の境界、一致、既定1、非破壊、Unicode・空結果試験を追加。
- [ ] 既存 tests/test_cli.py にtracer、Unicode、引数全表記・欠落・重複、完全名限定、help、未読ガード、既存機能直積回帰を追加。
- [ ] 既存pipeline identity試験を両選別段階へ拡張する。元counts・回数選別の保証を弱めない。
- [ ] 各機能のREDを確認してから最小実装しGREENを確認する。試験未実装・未実行を合格としない。

依存・framework・fixtureファイルの新設不要。scratchは `$TMPDIR`、又は `.planning/tmp/`。実装前に許可されたOpenSpec delta箇所のみ方針Eへ最小訂正する。

## Manual-Only Verifications

全機能契約に自動検証を用意する。通知・helpの読みやすさの人の受入と、利用者成果の実証は未実施であり、自動試験や計画合格から推定しない。

## Validation Sign-Off

- [ ] 全タスクにautomated verifyかWave0依存がある。
- [ ] 3タスク連続で自動検証が抜けない。
- [ ] MISSING参照をWave0で解消する。
- [ ] watch-modeなし。
- [ ] feedback latencyを実装後に測定。
- [ ] nyquist_compliantは実装・監査後のみtrueにする。

**Approval:** pending（計画用draft、受入ではない）
