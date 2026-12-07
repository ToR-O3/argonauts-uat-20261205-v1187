---
phase: "09"
slug: "r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-08"
---

# Phase 09 — Validation Strategy

> 計画段階の検証契約。新機能の試験成功や人の受入を宣言しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python 3.12.15 / pytest 9.0.3、Python 3.14.9 / pytest 9.2.0（09-RESEARCH.mdの実測） |
| Config file | pyproject.toml（既存dev依存pytest、専用設定なし） |
| Quick run command | 下記Q312/Q314＋各作業で追加した上限用試験。選択件数0は不合格 |
| Full suite command | 下記F312/F314 |
| Estimated runtime | 既存quick約3〜4秒、既存全suite約143〜174秒。追加後に再計測 |

実行場所はrepo root。TMPDIRはHermes scratchであることを確認する。全てbytecode/cacheを抑止し、一時物をscratchへ置く。

```bash
# Q312
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# Q314
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# F312
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-full"
# F314
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-full"
```

失敗条件: 非0終了、選択0件、期待した対象の未実行、assert不一致。全suiteを30秒以内のfeedbackと偽らない。

## Sampling Rate

- 各作業コミット前: Q312/Q314と変更した上限用の短い対象群、非0や選択0を拒否。
- 各plan wave後: F312/F314、前後互換比較、該当する隔離故障検査。
- 最終gate: 両版全回帰、差分仕様全33シナリオの対応と指定7種類の誤実装検出・復元を照合。
- Max feedback latency: quick対象は30秒未満に分割。全suiteは別の長時間gate。

## Per-Task Verification Map

plannerがPLANの実task IDとverify選択を確定し、この表を対応するIDへ更新する。新試験の実行は実装工程まで未実行である。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| tracer予定 | 未確定 | 1 | REQ-19, REQ-20, REQ-21 | T-09-01予定 | 入力前検証・非破壊選別・分母保持 | unit/CLI | Q312/Q314＋新上限対象 | 既存ファイルあり、新case W0 | pending |
| expansion予定 | 未確定 | tracer後 | REQ-19, REQ-20, REQ-21 | T-09-02予定 | 文法/桁数/複合優先順・既存互換 | subprocess/spy | 上限対象を30秒未満に分割＋F312/F314 | 新case W0 | pending |
| fault proof予定 | 未確定 | 機能後 | REQ-21 | T-09-03予定 | 誤実装を必ず検出し隔離を復元 | isolated mutation | 上限用隔離故障検査＋F312/F314 | 新case W0 | pending |

## Wave 0 Requirements

- [ ] tests/test_aggregator.pyに上限境界・None独立コピー・入力不変・空のRED試験を追加。
- [ ] tests/test_cli.pyに両形式と全33シナリオの対応を追加しREDを確認。
- [ ] 入力未読spy・有限桁数から生成する正負境界・比較baselineを用意。
- [ ] 指定7種類の誤実装を隔離repoで検出し、本体/作業木を汚さず復元する。
- 既存pytest基盤を再利用する。新パッケージ・専用設定・空stubだけの試験は不要。

## Manual-Only Verifications

全ての追加機能契約は自動検証可能。先行工程の人確認待ち、エラー/helpの理解、実利用成果の受入は別であり、本phaseの技術合格で解除しない。

## Validation Sign-Off

- [ ] 実taskと上記表の対応・全automated verifyとfails_whenを確認
- [ ] 連続3taskの無検証なし
- [ ] Wave0で全未実装試験参照を解消
- [ ] watchなし、0件成功なし、quickは30秒未満
- [ ] 両版で全suite、全シナリオ、故障検査の実証
- [ ] validate-phase監査後だけnyquist_compliantを更新

**Approval:** pending
