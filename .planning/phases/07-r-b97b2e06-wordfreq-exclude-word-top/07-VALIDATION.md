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
| Existing CLI command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` |
| Existing aggregator command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-unit" -q tests/test_aggregator.py` |
| Quick unit command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-planner-unit" -q tests/test_tokenizer.py tests/test_aggregator.py` |
| Focused pipeline command (P) | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-revision-pipeline" -q tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_percent_two_thirds_e2e tests/test_cli.py::test_sort_selected_pairs_e2e` |
| Focused parser/help command (H) | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-revision-parser" -q tests/test_cli.py -k 'usage_errors or help_error_order or exact_option_names or existing_grammar or help_error_precedence or argument_diagnostics or help_contract'` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .` |
| Observed baseline only | 今回CLI 1502 passed / 6 subtests・69.05秒、aggregator 9 passed / 4 subtests・0.01秒、quick unit 15 passed / 4 subtests・0.01秒。更新RESEARCHのfullは1551 passed / 10 subtests・66.65秒。本plannerはfullを再実行していない。除外試験は未作成・未実行 |

## Sampling Rate

- taskごと：新規targeted（direct node ID + -k 'not wave_terminal'、pending_creation表のminimumは実行件数にも適用）→短い既存focused回帰。07-01-01/07-03-01/02はP、07-02-01/02はH、07-01-02は継承aggregator command。初回REDは実装前、既実現GREENは隔離故障REDと区別する。
- plan wave終端ごと：Existing CLI commandとFull suite commandを両方必須実行。-k/skipなしでwave_terminalを含む全件・全直積・既存全oracleと指定故障RED/復元GREENを保持。長時間gateはtask feedbackから分離し、未完了なら次wave/phase完了へ進まない。
- verify-work前：full suite green。ただし本カードでは実装・verify-workへ進まない。
- task feedbackは新規targeted（予算20秒）+短い回帰の合計30秒以内。今回Pは7 passed / 0.28s、Hは111 passed / 1391 deselected / 6.29s、aggregatorは9 passed / 4 subtests / 0.01sを実測。新規試験は未作成のため時間/成功は実行時測定。20秒超なら代表の両形式tracer・各selector minimum・help3幅を残して追加直積をparameter id wave_terminalへ分離し再測定する。全直積を単一テスト内ループへ隠さずwave終端で同じassertionを全実行する。CLI69.05秒/full66.65秒を短時間と主張しない。

## Per-Task Verification Map

下記は最終PLANのtask IDs・wave・固有threat refsに同期済みの実行契約。全てdraft/pendingであり実行合格ではない。コマンド全文・新規selectorのpending_creation対応・minimum collectedは各PLANのverifyと表を正とする。

| Task ID | Wave | Requirement | Threat Ref | Secure Behavior / Test | Automated Command | New selector producer | Status |
|---|---|---|---|---|---|---|---|
| 07-01-01 | 1 | REQ-14/16 | T-07-01, T-07-02, T-07-SC | API2件+両形式tracer2件、元不変、単一除外後接合 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-01-tracer" -q tests/test_exclusion.py::test_normalize_exclusions_contract tests/test_exclusion.py::test_exclude_counts_contract tests/test_cli.py::test_exclude_tracer -k 'not wave_terminal'` | 同task pending_creation、min 1/1/2 | pending |
| 07-01-02 | 1 | REQ-14 | T-07-01 | Unicode/NFD/非分割・重複不一致・top/空 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-01-boundaries" -q tests/test_exclusion.py::test_exclusion_core_boundaries tests/test_cli.py::test_exclude_outputs -k 'not wave_terminal'` | 同task pending_creation、min各1 | pending |
| 07-02-01 | 2 | REQ-14 | T-07-03, T-07-04, T-07-SC | 除外局所負数・等号/省略/欠落・既存文法・no-read/入力失敗 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-02-parser" -q tests/test_cli.py::test_exclude_parser_tracer tests/test_cli.py::test_exclude_parser tests/test_cli.py::test_exclude_errors tests/test_cli.py::test_exclude_legacy_parser_boundaries -k 'not wave_terminal'` | 同task pending_creation、min 2/1/1/1 | pending |
| 07-02-02 | 2 | REQ-15 | T-07-05 | help全意味・説明欄例1・3幅・env継承・入力不要 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-02-help" -q tests/test_cli.py::test_exclude_help -k 'not wave_terminal'` | 同task pending_creation、min3（20/40/80） | pending |
| 07-03-01 | 3 | REQ-14/16 | T-07-06, T-07-SC | 除外後/両下限前分母66.67/37.50・top後sort・pipeline identity | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-03-integration" -q tests/test_cli.py::test_exclude_integration_tracer tests/test_cli.py::test_exclude_integration tests/test_cli.py::test_exclude_pipeline -k 'not wave_terminal'` | 同task pending_creation、min2/1/1 | pending |
| 07-03-02 | 3 | REQ-14/16 | T-07-07, T-07-08, T-07-09 | 全理由の分母0・無除外全直積・入力bytes/隣接/隔離repo不変 | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-03-regression" -q tests/test_cli.py::test_exclude_percent tests/test_cli.py::test_exclude_compatibility tests/test_cli.py::test_exclude_read_only -k 'not wave_terminal'` | 同task pending_creation、min各1 | pending |

全automated commandはnon-zero exit、0 collected（pytest終了5）、selector欠落（終了4）、全deselected、表のminimum collected/実行件数未達を失敗とする。意図したwave_terminalのdeselected以外の欠落を許さない。直接node IDの各selector件数を照合して不足なら停止する。現時点で新規symbolはsearch結果0件、test_exclusion.pyは未作成。新規試験のない現在のfilter実行を合格証拠にしない。task focusedとwave CLI/fullのbasetempは別でTMPDIR配下を使う。

## Wave 0 Requirements

- [x] G2回答をD-17〜19へ記録し旧接合checkpointを解決。承認済み仕様は訂正しない。
- [ ] tokenizer/aggregatorのplanned API試験とRED。
- [ ] CLI tracer、27 Scenarioの対象／条件付きdisposition、引数行列、help幅試験。
- [x] A1研究解消：07-RESEARCH.md A1 Resolutionの852 checks / 0 failuresと既存111 passed / 7.72s。WordfreqParserの既存走査内_parse_optional分類・_parse_known_args状態復元を採用。全体matcher変更/後段一括検証は禁止。probe本体/jsonは.planning/tmpの一時証拠、実行時存在を前提にせず恒久RESEARCHの手順・oracleへ依拠する。
- [ ] 採用済みA1方式の恒久的な製品実装・parser再利用/診断優先順/全境界のRED/GREEN（研究成功とは別）。
- [ ] pipeline identity試験を必要な差分のみ更新し、既存回数・分母assertionを弱めない。
- [ ] framework install、新規依存、pyproject編集は不要。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 除外helpの明瞭性・値の受理と一致の区別・エラー通知の理解 | REQ-14/15 | 意味要素の自動検査は読み手の判断ではない | 07-03のhuman-checkとして人へ案内、未確認ならhuman_needed/flagged-unverifiedを保持 |
| 先行Phase06人受入・利用者成果・prohibitions | 継承 | 技術greenでは人の判断にならない | 既存06-UATの未確認状態を保持。本phaseで解除しない |

既存sort/percentの併用と分母はG2回答・D-17〜19で承認済みであり、上記のmanual-only判断ではない。07-03-01/02の自動実行対象。親AD-5の記述反映は製品設計更新パートに委任し、承認済み文書を編集しない。

## Validation Sign-Off

- [x] 最終task IDsとthreat refsを計画に同期（実行合格ではない）
- [x] 全6 taskにautomated verifyと直後fails_whenを記載（実行はpending）
- [ ] 3 task連続の自動検証空白なし（人checkpointは明示）
- [ ] 新挙動は実装前RED、既実現の初回GREENは隔離故障RED→復元GREENと分けて記録
- [ ] watch-modeなし
- [ ] quick feedback目標30秒以内
- [ ] nyquist_compliant: true（実検証後のみ）

**Approval:** pending
