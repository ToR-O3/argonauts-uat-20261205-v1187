---
phase: "04"
slug: "r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-06"
---

# Phase 04 — Validation Strategy

本書は実装時の検証契約であり、新機能の試験成功を表すものではない。RESEARCH.md の Validation Architecture を入力とする。計画確定時に task 番号との対応を照合する。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | 既存 pytest（調査実測9.2.0） |
| Config file | pyproject.toml の既存dev宣言。新基盤なし |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` |
| Estimated runtime | 調査観測CLI約14秒・全体約20秒。保証値ではない |

## Sampling Rate

- 各 task で新試験を実装前に RED 確認し、実装後 GREEN を確認する。
- 各 task commit で Quick と変更した集計単体試験を実行する。
- 各 plan wave 終了と最終検証前に Full を実行する。
- 非0終了、収集0件、例外・エラー、期待値不一致を失敗とする。
- Max feedback latency の目標は60秒。実行時間は実装後に測定する。

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| tracer（計画で番号確定） | 01 | 1 | REQ-10 | 計画のregisterを参照 | 正常経路・元Counter不変・境界一致 | unit/E2E/spy | Quick + `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-27ff147e-unit" -q tests/test_aggregator.py` | 既存ファイルあり、新試験は未作成 | pending |
| 引数契約（計画で番号確定） | 計画で確定 | 計画で確定 | REQ-10 | 計画のregisterを参照 | ASCII・重複・エラー優先順・読取なし | parser/E2E/mock | Quick | 既存ファイルあり、新試験は未作成 | pending |
| help/互換（計画で番号確定） | 計画で確定 | 計画で確定 | REQ-10, REQ-11 | 計画のregisterを参照 | 入力なしhelp・stdout/stderr/exit維持 | E2E/mock | Quick + Full | 既存ファイルあり、新試験は未作成 | pending |

差分仕様の全シナリオの具体的チェックリストは `04-RESEARCH.md` の対応表。全シナリオを PLAN の task と結び付ける。省略/明示1、casefold、同数順、top前の選別、候補不足、両形式、全除外/空、exact-only、先頭ゼロ、不正字面、重複、下限、解析/意味/読込の順、入力復号失敗、helpを含む。

## Wave 0 Requirements

既存 infrastructure で実行可能。framework install・conftest新設なし。新しいmin-count unit/CLI/mock/helpの試験は各TDD taskの最初に作成する。収集できない仮のノードIDを成功コマンドとしない。

## Manual-Only Verifications

通常の契約はすべて自動試験可能。調査 A1（極端桁数の受入意図）は未承認であり、本書で受入範囲を勝手に固定しない。計画担当が既存の確定仕様から解消できない場合、人への問いとして返す。

## Validation Sign-Off

- [ ] 全taskに automated verifyとfails_whenがある
- [ ] 3 task連続の自動試験欠落なし
- [ ] Wave 0参照に未作成基盤なし
- [ ] watch-modeなし
- [ ] 実装後の全体試験が成功
- [ ] `nyquist_compliant: true` への変更は実測監査後のみ

**Approval:** pending（計画段階）
