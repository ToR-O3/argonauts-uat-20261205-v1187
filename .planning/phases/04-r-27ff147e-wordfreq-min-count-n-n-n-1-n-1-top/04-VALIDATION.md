---
phase: "04"
slug: "r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-06"
---

# Phase 04 — Validation Strategy

本書は最新CONTEXT D-14/D-15とPRD末尾から最初から作り直したPLAN2本・4tasksの検証契約。既存RESEARCHは再利用するが古い計画再利用・組合せ試験追加禁止・旧probe分類は採用しない。新機能の試験成功を表すものではない。statusはdraft、全taskはpending/unexecuted、nyquist_compliantとwave_0_completeはfalse。今回のexact command実基線はCLI311 passed in 21.75s / Full357 passed in 22.51sであり、新機能検証結果ではない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | 既存 pytest（調査実測9.2.0） |
| Config file | pyproject.toml の既存dev宣言。新基盤なし |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .` |
| Estimated runtime | 今回exact commandを再実行: CLI 311 passed in 21.75s / Full 357 passed in 22.51s（いずれもexit0）。既存基線のみ、新機能成功・性能保証ではない |

## Sampling Rate

- 各 task で新試験を実装前に RED 確認し、実装後 GREEN を確認する。
- 各 task commit で Quick と変更した集計単体試験を実行する。
- 各 plan wave 終了と最終検証前に Full を実行する。
- 非0終了、収集0件、例外・エラー、期待値不一致を失敗とする。
- Max feedback latency の目標は60秒。実行時間は実装後に測定する。

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 04-01-01 | 04-01 | 1 | REQ-10 | T-04-06, T-04-SC | 実選別tracer・非破壊Counter・厳密parser | unit/実subprocess E2E | Quick + Full（下記verifyペア） | tests/test_cli.py, tests/test_aggregator.pyは既存、新試験未作成 | pending / unexecuted |
| 04-01-02 | 04-01 | 1 | REQ-10 | T-04-06, T-04-07, T-04-SC | 選別前の全件分母・既存word順・互換・順序 | unit/E2E/composition spy | Quick + Full（下記verifyペア） | 既存ファイルあり、新試験未作成 | pending / unexecuted |
| 04-02-01 | 04-02 | 2 | REQ-11 | T-04-09, T-04-SC | 入力なしhelp tracer・包含整数下限説明 | 実subprocess E2E/read禁止Mock | Quick + Full（下記verifyペア） | tests/test_cli.pyは既存、新試験未作成 | pending / unexecuted |
| 04-02-02 | 04-02 | 2 | REQ-10, REQ-11 | T-04-08, T-04-09, T-04-10, T-04-SC | exact-only/全値解析・検査優先順・InputError | parser/E2E/read禁止Mock | Quick + Full（下記verifyペア） | 既存ファイルあり、新試験未作成 | pending / unexecuted |

全taskのコマンド契約（checkout root、各automated直後のfails_whenが拘束）:
<verify>
<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py</automated>
<fails_when>非0終了、no tests ran/収集0件、FAILED/ERROR、専用assertionの不一致、またはread禁止ケースでMockが呼ばれる。</fails_when>
<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .</automated>
<fails_when>非0終了、収集0件、FAILED/ERROR、新機能または既存回帰の失敗、mutation復元後も残るassertion不一致。</fails_when>
</verify>

全23シナリオと最新PRD指定の追加2件は04-01-PLAN.mdの表で一元管理する。番号は表の順であり新しい仕様IDではない:
| Task ID | Spec scenarios | 主な追加試験symbol |
|---|---|---|
| 04-01-01 | 1 | test_min_count_tracer / test_filter_min_count_contract |
| 04-01-02 | 2〜9、指定追加2件 | test_min_count_outputs / test_min_count_compatibility / test_min_count_pipeline / test_min_count_percent_denominator / test_min_count_sort_word |
| 04-02-01 | 23 | test_min_count_help_tracer |
| 04-02-02 | 10〜22 | test_min_count_syntax / test_min_count_usage_errors / test_min_count_input_errors |

REQ-10は1〜22と追加2件、REQ-11は23と説明/実境界の照合。D-01〜D-15とRULE-101〜105の四源監査は04-01-PLAN.md、fallbackは04-02-PLAN.md。shared CLI/test_cliのため04-02 depends_on:[04-01]、wave1→2。旧最大T-04-05の後を使い通常threat06〜10に重複なし、T-04-SCは予約共通ID。ASVS1/high blocking。

追加2件の必須実出力: a a a b b c / --min-count 2 --percentはa50.00/b33.33/cなし。b b b a a c / --min-count 2 --sort wordはa,b順。既存sort/percentは現checkoutのコードと実subprocessで終了0を確認済み。新min-countは終了2/unrecognized arguments。機能消失時にskip/xfail/mock/延期で隠さず依存衝突として停止する。既存sort/percent実装は変更しない。

## Wave 0 Requirements

既存 infrastructure で実行可能。framework install・conftest新設なし。新しいmin-count unit/CLI/mock/helpの試験は各TDD taskの最初に作成する。収集できない仮のノードIDを成功コマンドとしない。

## Manual-Only Verifications

通常契約はすべて自動試験可能。D-13は回答済み: ASCII fullmatch後は既定int、変換不能は引数2可。新桁数仕様/無制限保証/独自巨大整数parser/guard解除/その追加試験はなし。今回の提供edge reportはapplicable4/resolved0/unresolved4/unclassified0で、REQ-10/11各boundary/precisionをlocked決定からexplicit truths4へ解決した。旧reportのunclassifiedや旧A1を混入・再質問しない。REQ-11も包含整数下限・既定1・02→2の実境界とhelpを照合する。4=authored4、棄却/未分類0。透明性prohibition1件はrecall→precision→canon referral後に公式projectProhibitionsでdescriptorなし射影し、dispositionはunverified/flagged:true。期末へ可視化し、人の受入/成果実証と自動試験を混同しない。新しい人の回答が公式gateで必要になればyoloでも停止し問い/選択肢原文を返す。

## Validation Sign-Off

- [ ] 全taskに automated verifyとfails_whenがある
- [ ] 3 task連続の自動試験欠落なし
- [ ] Wave 0参照に未作成基盤なし
- [ ] watch-modeなし
- [ ] 実装後の全体試験が成功
- [ ] `nyquist_compliant: true` への変更は実測監査後のみ

**Approval:** pending（計画段階）
