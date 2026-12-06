---
phase: "04"
slug: "r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-06"
---

# Phase 04 — Validation Strategy

本書は実装時の検証契約であり、新機能の試験成功を表すものではない。RESEARCH.md の Validation Architecture と確定PLAN2本・4tasksを対応付ける。statusはdraft、全taskはpending/unexecuted、nyquist_compliantとwave_0_completeはfalseを維持する。計画時の既存基線はCLI311 passed / Full357 passedであり、新機能の検証結果ではない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | 既存 pytest（調査実測9.2.0） |
| Config file | pyproject.toml の既存dev宣言。新基盤なし |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .` |
| Estimated runtime | 更新RESEARCHはCLI 37.08s / Full 27.29s。今回上記exact commandを再実行: CLI 311 passed in 20.29s / Full 357 passed in 14.27s（いずれもexit0）。既存基線のみ、新機能成功・性能保証ではない |

## Sampling Rate

- 各 task で新試験を実装前に RED 確認し、実装後 GREEN を確認する。
- 各 task commit で Quick と変更した集計単体試験を実行する。
- 各 plan wave 終了と最終検証前に Full を実行する。
- 非0終了、収集0件、例外・エラー、期待値不一致を失敗とする。
- Max feedback latency の目標は60秒。実行時間は実装後に測定する。

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 04-01-01 | 04-01 | 1 | REQ-10 | T-04-01, T-04-02, T-04-SC | 正常経路・元Counter不変・境界一致 | unit/実subprocess E2E | Quick + Full（下記verifyペア） | tests/test_cli.py, tests/test_aggregator.pyは既存、新試験未作成 | pending / unexecuted |
| 04-01-02 | 04-01 | 1 | REQ-10 | T-04-01, T-04-SC | top前の選別・非破壊・空・固定互換 | unit/E2E/composition spy | Quick + Full（下記verifyペア） | 既存ファイルあり、新試験未作成 | pending / unexecuted |
| 04-02-01 | 04-02 | 2 | REQ-10 | T-04-03, T-04-05, T-04-SC | exact-only・ASCII全出現解析・最後値・読取なし | parser/実subprocess E2E/mock | Quick + Full（下記verifyペア） | tests/test_cli.pyは既存、新試験未作成 | pending / unexecuted |
| 04-02-02 | 04-02 | 2 | REQ-10, REQ-11 | T-04-04, T-04-05, T-04-SC | エラー優先順・InputError・入力なしhelp | E2E/mock | Quick + Full（下記verifyペア） | 既存ファイルあり、新試験未作成 | pending / unexecuted |

全taskのコマンド契約（checkout root、各automated直後のfails_whenが拘束）:
<verify>
<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py</automated>
<fails_when>非0終了、no tests ran/収集0件、FAILED/ERROR、専用assertionの不一致、またはread禁止ケースでMockが呼ばれる。</fails_when>
<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .</automated>
<fails_when>非0終了、収集0件、FAILED/ERROR、新機能または既存回帰の失敗、mutation復元後も残るassertion不一致。</fails_when>
</verify>

全23シナリオの原文見出しと具体的期待値は04-01-PLAN.mdの全シナリオ表で一元管理する。task mapは次のとおり（この番号は表の順であり新しい仕様IDではない）:
| Task ID | Spec scenarios | 主な追加試験symbol |
|---|---|---|
| 04-01-01 | 1 | test_min_count_threshold_e2e / test_filter_min_count_threshold_nonmutating |
| 04-01-02 | 2〜9 | test_min_count_output_boundaries / test_min_count_default_compatibility / test_min_count_composition_order / test_filter_min_count_empty_and_large |
| 04-02-01 | 10〜15 | test_min_count_exact_option_e2e / test_min_count_valid_syntax / test_min_count_invalid_syntax_before_read |
| 04-02-02 | 16〜23 | test_min_count_error_precedence / test_min_count_input_errors / test_min_count_help_contract |

REQ-10は1〜22、REQ-11は23。D-01〜D-14とRULE-101〜105の四源監査は04-01-PLAN.md、fallbackと仮定は04-02-PLAN.mdを参照。shared CLI/test_cliのため04-02 depends_on:[04-01]、waveは1→2で同wave並行競合なし。T-04-SCは各plan予約の共通ID、通常threatは01〜05で重複なし。

## Wave 0 Requirements

既存 infrastructure で実行可能。framework install・conftest新設なし。新しいmin-count unit/CLI/mock/helpの試験は各TDD taskの最初に作成する。収集できない仮のノードIDを成功コマンドとしない。

## Manual-Only Verifications

通常の契約はすべて自動試験可能。旧A1はD-13/G2回答で解消済み。ASCII fullmatch後は既定intを使い変換不能は引数エラー・終了2可、新桁数仕様・無制限保証・独自巨大整数parser・guard解除・この点の追加試験はなし。precisionは04-02のexplicit string truthへ更新し、通常の整数精度・同数順の既存予定検証は維持する。旧A1の再質問・human_needed gateはない。公式REQ-11 unclassified edge（U1）はunresolved/flaggedのまま期末verification checkpointへ渡す。証拠/回答なしならhuman_needed(reason=insufficient_spec)を残す。P1の透明性prohibitionは公式projectProhibitionsのdescriptor-less射影でありunverified/flagged:true、人の受入や利用者成果と自動試験成功を同一視しない。計画担当は人の回答・公式選択肢を創作していない。

## Validation Sign-Off

- [ ] 全taskに automated verifyとfails_whenがある
- [ ] 3 task連続の自動試験欠落なし
- [ ] Wave 0参照に未作成基盤なし
- [ ] watch-modeなし
- [ ] 実装後の全体試験が成功
- [ ] `nyquist_compliant: true` への変更は実測監査後のみ

**Approval:** pending（計画段階）
