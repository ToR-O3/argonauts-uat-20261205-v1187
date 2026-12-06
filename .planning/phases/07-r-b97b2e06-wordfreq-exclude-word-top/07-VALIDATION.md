---
phase: "07"
slug: "r-b97b2e06-wordfreq-exclude-word-top"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-07"
---

# Phase 07 — Validation Strategy

> 実行時の検証契約。計画時baselineは除外実装の合格を意味しない。前回接合checkpointはG2回答で解決済み（CONTEXT D-17〜19）。既存sort/percentとの併用を今回検証し、承認済み仕様は編集しない。新たな未決があれば人のcheckpointで停止する。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0、既存 unittest.TestCase |
| Config file | pyproject.toml（既存開発依存のみ、追加導入なし） |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_tokenizer.py tests/test_aggregator.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-pytest-full" -q .` |
| Estimated runtime | 研究実測 quick 0.05秒、full 67.32秒 |

## Sampling Rate

- task commit ごと：変更層の quick と exclude 対象CLI試験。新規試験のREDを実装前に記録する。
- plan wave ごと：full suite、既存下限選別・sort・percentの指定なし回帰を維持。
- verify-work前：full suite green。ただし本カードでは実装・verify-workへ進まない。
- 通常feedback目標30秒以内、full gateは研究実測67.32秒であり30秒以内とは主張しない。

## Per-Task Verification Map

plannerが最終task ID・wave・固有threat IDを確定した後に対応を更新する。以下は研究に基づく計画前のbehavior mapで、実行済みの印ではない。

| Planned behavior | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|
| 値全体casefold・非破壊Counter | REQ-14 | plannerで確定 | 元データ不変、regex/shell評価なし | unit | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_tokenizer.py tests/test_aggregator.py` | ファイル既存・除外ケースW0追加 | pending |
| 除外tracer・上位補充・空結果・両形式 | REQ-14 | plannerで確定 | 共通経路とstderr/exitを固定 | subprocess | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_cli.py -k exclude_outputs` | ファイル既存・ケースW0追加 | pending |
| 引数境界・既存構文・エラー先行 | REQ-14 | plannerで確定 | 入力未取得、正常stdoutなし | parser/subprocess | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_cli.py -k 'exclude_parser or exclude_errors'` | ファイル既存・ケースW0追加 | pending |
| help全文と幅20/40/80 | REQ-15 | plannerで確定 | 入力不要、env継承、トークン非分割 | subprocess | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_cli.py -k exclude_help` | ファイル既存・ケースW0追加 | pending |
| 除外後分母・sort接合（D-17〜19承認済み） | REQ-14/16 | plannerで確定 | 分母は除外後・既存選別前、既存本体不変 | subprocess | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_cli.py -k exclude_integration` | ファイル既存・ケースW0追加 | pending |

全automated commandは non-zero exit、0 collected、全対象deselected、想定ケース未収集を失敗とする。新規ケースのない現在はfilterコマンドを合格証拠にしない。

## Wave 0 Requirements

- [x] G2回答をD-17〜19へ記録し旧接合checkpointを解決。承認済み仕様は訂正しない。
- [ ] tokenizer/aggregatorのplanned API試験とRED。
- [ ] CLI tracer、27 Scenarioの対象／条件付きdisposition、引数行列、help幅試験。
- [ ] 除外だけに局所化するparser spike。全体負数matcher変更による既存構文回帰を禁止。
- [ ] pipeline identity試験を必要な差分のみ更新し、既存回数・分母assertionを弱めない。
- [ ] framework install、新規依存、pyproject編集は不要。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 既存sort/percentとの併用受入と親AD-5接合範囲 | REQ-14/16 | G2回答で承認済み | D-17〜19を適用。親AD-5反映は製品設計更新パートへ引継ぎ、承認済み文書は編集しない |
| 先行Phase06人受入・利用者成果・prohibitions | 継承 | 技術greenでは人の判断にならない | 既存06-UATの未確認状態を保持。本phaseで解除しない |

## Validation Sign-Off

- [ ] 最終task IDsとthreat refsを計画に同期
- [ ] 全taskにautomated verifyとfails_when、または明示checkpoint
- [ ] 3 task連続の自動検証空白なし（人checkpointは明示）
- [ ] Wave0が全新規ケースを先にREDにする
- [ ] watch-modeなし
- [ ] quick feedback目標30秒以内
- [ ] nyquist_compliant: true（実検証後のみ）

**Approval:** pending
