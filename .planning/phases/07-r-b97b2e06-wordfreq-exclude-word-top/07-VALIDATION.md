---
phase: "07"
slug: "r-b97b2e06-wordfreq-exclude-word-top"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-07"
---

# Phase 07 — Validation Strategy

> validate-phase Step5–6による自動coverage監査。I1の人回答「Fix all gaps」を適用し、REQ-14 / 07-02-01の直接CLI oracle不足2件を解消した。`validated` / `nyquist_compliant` は自動検証の充足を表す。人のhelp明瞭性・受入・利用者成果、未確認assumption/prohibition、phase完了の宣言ではない。07-EXECUTION-CHECKPOINT.mdは回答前の停止記録として変更しない。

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
| Fresh Nyquist focused | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-nyquist-focused" --junitxml="$TMPDIR/07-nyquist-focused.xml" -q tests/test_cli.py::test_exclude_equals_hyphen_preserves_word tests/test_cli.py::test_exclude_abbreviation_removes_matching_word tests/test_cli.py::test_exclude_nyquist_gap_mutations` — 9 passed / 7.85s |
| Fresh CLI gate | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-nyquist-cli" --junitxml="$TMPDIR/07-nyquist-cli.xml" -q tests/test_cli.py` — 3374 passed、6 subtests passed / 261.51s、exit0 |
| Fresh full gate | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-nyquist-full" --junitxml="$TMPDIR/07-nyquist-full.xml" -q .` — 3437 passed、10 subtests passed / 244.09s、exit0 |

計画時baseline（CLI1502/full1551）は除外実装の合格証拠ではない。上のfresh gatesは2026-12-07 JSTに実行し、-k/skipなしで全件を検査した。JUnitにfailure/error/skippedなし。既存test function/classのASTは監査前HEADと同一。製品・承認済み仕様設計・pyprojectは監査で変更していない。

## Sampling Rate

- taskごと：新規targeted（direct node ID + `-k 'not wave_terminal'`）→短い既存focused回帰。07-01-01/07-03-01/02はP、07-02-01/02はH、07-01-02はaggregator。minimum collectedを実行件数にも適用する。
- task新規予算20秒、合計30秒。SUMMARYの実測で全6 taskが充足。重い直積・故障コピーはwave_terminalとしてtaskだけ除外、wave終端CLI/fullでは全実行。全直積を単一試験内へ隠さない。
- wave終端ごと：CLI/fullの両方を必須実行。非0、0 collected、selector欠落、minimum未達、意図しないdeselection/skipを失敗とする。長時間gateを短時間feedbackと呼ばない。
- 今回の追加focusedは故障3件込み7.85秒。CLI261.51秒/full244.09秒はwave終端の長時間gateとして分離する。
- verify-work前はfull greenが必要。親の独立phase検証・人の受入・phase.completeは本監査の範囲外。

## Per-Task Verification Map

全6 taskの既存selectorは実在し、今回のfullでも全実行してgreen。task単位の短時間実行は各SUMMARY、fresh全件実行は上のJUnitに基づく。コマンド全文は下表と各PLANのverifyを参照する。

| Task ID | Wave | Requirement | Threat Ref | Secure Behavior / Test Type | Automated Command | File Exists / 実行件数 | Status |
|---|---|---|---|---|---|---|---|
| 07-01-01 | 1 | REQ-14/16 | T-07-01, T-07-02, T-07-SC | API2件+両形式tracer、元不変、単一除外後接合 / unit・smoke | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-01-tracer" -q tests/test_exclusion.py::test_normalize_exclusions_contract tests/test_exclusion.py::test_exclude_counts_contract tests/test_cli.py::test_exclude_tracer -k 'not wave_terminal'` | tests/test_exclusion.py・tests/test_cli.py / 1+1+2 | green |
| 07-01-02 | 1 | REQ-14 | T-07-01 | Unicode/NFD/非分割・重複不一致・top/空 / unit・smoke | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-01-boundaries" -q tests/test_exclusion.py::test_exclusion_core_boundaries tests/test_cli.py::test_exclude_outputs -k 'not wave_terminal'` | 同上 / 12+28 | green |
| 07-02-01 | 2 | REQ-14 | T-07-03, T-07-04, T-07-SC | 除外局所負数・等号/省略/欠落・既存文法・no-read/入力失敗 / smoke・integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-02-parser" -q tests/test_cli.py::test_exclude_parser_tracer tests/test_cli.py::test_exclude_parser tests/test_cli.py::test_exclude_errors tests/test_cli.py::test_exclude_legacy_parser_boundaries -k 'not wave_terminal'` | tests/test_cli.py / 2+72+10+4、追加gap2行は下記 | green |
| 07-02-02 | 2 | REQ-15 | T-07-05 | help全意味・説明欄例1・3幅・env継承・入力不要 / smoke・integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-02-help" -q tests/test_cli.py::test_exclude_help -k 'not wave_terminal'` | tests/test_cli.py / 3（20/40/80） | green（人の明瞭性は未確認） |
| 07-03-01 | 3 | REQ-14/16 | T-07-06, T-07-SC | 除外後/両下限前分母66.67/37.50・top後sort・pipeline identity / smoke・integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-03-integration" -q tests/test_cli.py::test_exclude_integration_tracer tests/test_cli.py::test_exclude_integration tests/test_cli.py::test_exclude_pipeline -k 'not wave_terminal'` | tests/test_cli.py / 2+4+4 | green |
| 07-03-02 | 3 | REQ-14/16 | T-07-07, T-07-08, T-07-09 | 全理由の分母0・無除外全直積・入力bytes/隣接/隔離repo不変 / smoke | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-03-regression" -q tests/test_cli.py::test_exclude_percent tests/test_cli.py::test_exclude_compatibility tests/test_cli.py::test_exclude_read_only -k 'not wave_terminal'` | tests/test_cli.py / task代表12+6+4、fresh全件36+1296+12（large別12） | green |

### Nyquist gap closures — REQ-14 / 07-02-01

共通runnerは `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-nyquist-gaps" -q`。下記nodeを続けると各gapを独立再実行できる。両形式ともexit0・固定stdout・空stderrを直接assertし、期待値に製品関数を使わない。

| Gap | 規範Scenario / Observable behavior | Type | Node / file | Fresh実行 | Status |
|---|---|---|---|---|---|
| 1 | spec:87–89、`word pear` + `--exclude=-word` はwordを残す。text `1\tpear\n1\tword\n`、JSON `[{"word": "pear", "count": 1}, {"word": "word", "count": 1}]\n` | smoke | `tests/test_cli.py::test_exclude_equals_hyphen_preserves_word` | text/json 2件 | FILLED / green |
| 2 | spec:131–133、`apple pear` + `--ex apple` / `--e apple` はappleを除く。text `1\tpear\n`、JSON `[{"word": "pear", "count": 1}]\n` | smoke | `tests/test_cli.py::test_exclude_abbreviation_removes_matching_word` | 2省略形×text/json 4件 | FILLED / green |

`tests/test_cli.py::test_exclude_nyquist_gap_mutations`は3件。scratchコピーだけで(1)除外値の先頭ハイフン除去、(2)--exの除外無視、(3)--eの除外無視を個別投入する。focused/CLI/fullの各実行で各故障がassertion RED **2件**、JUnit errorなし、exit1を示し、復元後同じselectorがそれぞれ **2/4/4件green**・exit0となった。fault.xml/result.xml/logは各basetemp内だけに保存。実装前REDではなく既実現GREENの感度検証である。debug修正0回、ESCALATED0、SKIP0。

## SUMMARY Evidence Reconciliation

| Evidence | task focused / wave gates | 監査との整合 |
|---|---|---|
| 07-01-SUMMARY.md | RED4件→GREEN4件、境界40件、旧focused7件、aggregator9件。CLI1536/full1599、隔離故障4件 | 当時の段階的coverage。REQ-14/16は部分coverage、完了要求更新なし |
| 07-02-SUMMARY.md | parser88+追加172件、H111件、help3件。CLI1994/full2057、隔離故障3件 | 負数形入力`5 pear`中心の72件は今回もgreenだが、S87/S131の直接oracleは不足していた。今回追加6件で補完。旧「全Scenarioを覆う」は直接coverageとして不足があった |
| 07-03-SUMMARY.md | integration10件、回帰代表22件、互換全1296件。CLI3365/full3428、追加隔離故障5件 | 当時のsuite greenは事実でもS87/S131直接coverageの十分条件ではない。「27 Scenarioすべて」は今回の補完を含めて成立する。承認済み接合は既実現、製品変更なし |
| 07-EXECUTION-CHECKPOINT.md | 親fresh full3428、10 subtests。gap2件でStep4停止、VALIDATION未更新 | 回答前の記録。今回I1承認に従いStep5再開、9件追加してfresh CLI3374/full3437 |

fresh fullで旧全selector・旧12故障と新3故障を含め再実行した。既存境界の追加実行数はparser72、priority192、help3、outputs28、core12、compatibility1296等をJUnitから照合。先行SUMMARYを書き換えず、coverage過大記載への補正をこの監査記録で明示する。

## Wave 0 Requirements

- [x] G2回答D-17〜19により既存sort/percentとの接合条件は成立、承認済み仕様は訂正しない。
- [x] tokenizer/aggregatorのAPI試験・実装前RED/GREEN（07-01-SUMMARY）。
- [x] CLI tracer・規範27 Scenario・引数行列・help3幅。S87/S131は今回の固定stdout試験で補完。
- [x] A1研究852 checksと恒久製品試験を区別。局所hook方式を実装・parser再利用/診断優先順/全境界RED/GREEN・故障感度確認済み（07-02-SUMMARY）。
- [x] pipeline identity・既存回数・分母のassertionを保持し検査済み（全SUMMARYとfresh full）。
- [x] framework install・新規依存・pyproject編集は不要、実施なし。

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| 除外helpの明瞭性・値の受理と一致の区別・エラー通知の理解 | REQ-14/15 | 意味要素の自動検査は読み手の判断ではない | 人が`python3 -m wordfreq --help`を読み、`--exclude=-word`は受理されてもwordに一致しないこと、空白区切り`-word`の修正方法、casefoldとNFC/NFDの違いを理解できるか確認。未確認のためhuman_needed/flagged-unverifiedを保持 |
| 先行Phase01/02/04/06の人受入・利用者成果・prohibitions | 継承 | 技術greenでは人の判断にならない | 既存未確認状態を保持。06-UATの本文と機械状態の不整合を承認扱いにしない。本phaseで解除しない |

07-01/02/03の分類不能assumption3件・descriptor-less prohibition3件はunresolved/unverifiedのまま。既存low security2件の判断も変更しない。別OS/Python・性能・stdout失敗保証は未検証。これらを自動coverage不足2件のFILLEDと混同しない。sort/percent併用と分母はD-17〜19で承認済みの自動対象でありmanual-onlyへ移していない。

## Validation Sign-Off

- [x] 全6 taskにautomated verifyとfails_whenが存在し、対応する実在試験がgreen。
- [x] Sampling continuity：3 task連続の自動検証空白なし。
- [x] Wave 0のMISSING参照なし。追加gap2件は6件の直接CLI試験と3件の故障試験で解消。
- [x] 実装前REDと、既実現GREENの隔離故障RED→復元GREENを区別して記録。
- [x] watch-modeなし、skip/未実行をgreen扱いしない。
- [x] task feedback30秒以内（各SUMMARY）、今回focused7.85秒。全suiteの長時間gateは別計測。
- [x] nyquist_compliant: true（自動coverageに限定、人の判断は上のmanual-onlyで未確認と明記）。

**Approval:** I1「Fix all gaps」承認に基づく自動coverage監査完了（2026-12-07 JST）。人の最終受入は未確認。親のSTATE/ROADMAP、要求完了、独立phase検証、board lifecycleは変更しない。

## Validation Audit 2026-12-06

| Metric | Count |
|---|---|
| Gaps found | 2 |
| Resolved | 2 |
| Escalated | 0 |
