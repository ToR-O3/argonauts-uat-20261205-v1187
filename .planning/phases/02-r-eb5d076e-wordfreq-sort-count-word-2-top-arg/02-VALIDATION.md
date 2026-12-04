---
phase: "02"
slug: "r-eb5d076e-wordfreq-sort-count-word-2-top-arg"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-05"
---

# Phase 02 — Validation Strategy

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0（調査実測） |
| Config file | pyproject.toml |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` |
| Runtime evidence | 調査時127 passed in 5.11s。追加後の時間は未測定 |

## Sampling Rate

- 毎task commit後はQuick command。
- 毎wave完了後はFull suite command。
- verify-work前はfull green必須。ただし今回の工程は計画で止まり、実装・verify-workへ進まない。
- 目安の最大feedback latency: 30秒。保証値ではなく、追加後実測する。
- 全runnable verifyへ直後にfails_whenを付ける。非ゼロ終了または試験0件収集を失敗とする。

## Per-Task Verification Map

Plannerが確定task IDとwaveをこの表へ追記する。以下は要求別の拘束であり実装済みの主張ではない。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| planner確定待ち | pending | pending | REQ-05 | — | 既定/countで既存の語・回数・書式不変 | CLI integration | Quick command | tests/test_cli.py既存、sortケース追加予定 | pending |
| planner確定待ち | pending | pending | REQ-06 | — | wordは選択済みペアのみ整列、入力失敗時stdout空 | CLI integration | Quick command | 同上 | pending |
| planner確定待ち | pending | pending | REQ-07 | — | 頻度top選択後に表示順、割合全件分母不変 | CLI integration | Quick command | 同上 | pending |
| planner確定待ち | pending | pending | REQ-08 | — | helpは入力を読まず終了0 | parser/CLI | Quick command | 同上 | pending |
| planner確定待ち | pending | pending | REQ-09 | — | 不正引数を入力取得前に終了2 | parser/CLI | Quick command | 同上 | pending |

## Wave 0 Requirements

- [ ] tests/test_cli.py にsort受入ケースをtest-first追加し、新機能欠落でREDを観測してから実装する。
- 既存helper/monkeypatch/tmp_pathを使う。新fixture基盤・依存・configは不要。
- 全Scenarioとpercent×sort×formatを対応付ける。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 英語helpの明瞭性 | REQ-08・親の既存受入待ち | 機械assertで理解しやすさを承認できない | 将来の実装後、helpだけを読みcount/word、既定count、top後整列、Unicode非localeの区別ができるか人が確認。今回は承認しない |

## Validation Sign-Off

- [ ] 全taskにautomated verify
- [ ] 連続3task無検証なし
- [ ] Wave 0で必要試験を先に追加
- [ ] watch-modeなし
- [ ] feedback latency実測
- [ ] nyquist_compliant: true は実行監査後のみ

**Approval:** pending
