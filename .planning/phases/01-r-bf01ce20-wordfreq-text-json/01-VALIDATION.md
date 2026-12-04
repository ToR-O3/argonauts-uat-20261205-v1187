---
phase: "01"
slug: "r-bf01ce20-wordfreq-text-json"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-05"
---

# Phase 01 — Validation Strategy

実装時の検証契約。計画工程では新機能未実装のため実装合格を主張しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0 / Python 3.14.9（研究時実測） |
| Config file | pyproject.toml（dev依存）、専用設定新設不要 |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-unit" -q tests/test_aggregator.py tests/test_formatters.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` |
| Observed baseline | 43 passed in 0.84s。将来の追加試験時間は追加後再測定 |

## Sampling Rate

- 各タスクでまず追加試験の RED を確認し、実装後 GREEN を確認する。
- 各タスク commit 前に quick と変更した CLI 試験群を実行する。
- 各 wave 完了時と最終検証前に full suite を実行する。
- feedback latency 目安30秒。追加後実測し、30秒以上なら分割する。これは製品性能保証ではない。
- 全 runnable automated verify に直後の fails_when を付け、非0終了と0件収集を失敗とする。

## Per-Task Verification Map

最終の plan/task ID と threat ID は計画担当が作成後に本表へ対応付ける。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| tracer | pending | 1 | REQ-01, REQ-02, REQ-04 | pending | 入力は一度計数、純粋関数、serializerを維持 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req01" -q tests/test_aggregator.py tests/test_formatters.py tests/test_cli.py` | 既存ファイル・追加ケースはWave 0 | pending |
| boundaries | pending | pending | REQ-01, REQ-02, REQ-04 | pending | 空・丸め境界・既存互換を維持 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req02" -q tests/test_formatters.py tests/test_cli.py` | 既存ファイル・追加ケースはWave 0 | pending |
| help/errors | pending | pending | REQ-03, REQ-04 | pending | 不正引数は入力取得前終了、入力失敗はstderr分離 | integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/req03" -q tests/test_cli.py` | 既存ファイル・追加ケースはWave 0 | pending |

## Wave 0 Requirements

- [ ] tests/test_aggregator.py に総数・空・Counter不変の試験を追加する。
- [ ] tests/test_formatters.py に割合あり/なし・2桁固定・half-up・空・型・順序・入力不変の試験を追加する。
- [ ] tests/test_cli.py に両形式の厳密出力・全件分母・top・正規化・Unicode・構文・help順・失敗境界を追加する。
- frameworkやconftestの追加installは不要。既存fixtureを再利用する。テストの一時ファイルはscratchに置く。

## Manual-Only Verifications

なし。全機能動作は自動試験で検証できる。計画承認を製品実装の検証に置き換えない。

## Validation Sign-Off

- [ ] 全タスクに automated verify または明示的 Wave 0 依存がある。
- [ ] 連続3タスクの検証欠落がない。
- [ ] Wave 0 が全不足参照をカバーする。
- [ ] watch-mode を使わない。
- [ ] 追加後 feedback latency を実測する。
- [ ] 実装後の validate-phase による検証まで nyquist_compliant は false を維持する。

**Approval:** pending（実装前）
