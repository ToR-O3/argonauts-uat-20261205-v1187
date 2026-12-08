---
phase: "12"
slug: "r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode"
status: validated
nyquist_compliant: false
wave_0_complete: true
created: "2026-12-08"
---

# Phase 12 — Validation Strategy

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python3.12.15 / pytest9.0.3、Python3.14.9 / pytest9.2.0（RESEARCHの実測） |
| Config file | pyproject.toml、既存pytest/unittest。新依存なし |
| Quick run command | 下記Q1（両版各別実行）、追加taskの新設selectorも各別測定 |
| Full suite command | 下記F（両版各wave終端・phase gate） |
| Measured runtime | 今回behavior 196件: 7.973/9.991秒、8mutation: 22.693/18.651秒（3.12/3.14、wall）。Wave3 full: 527.238/678.542秒、各6413 passed / 10 subtests |

```sh
P312=/usr/bin/python3
P314=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3
# Q1 / Python3.12
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-quick-312" tests/test_aggregator.py tests/test_cli.py::test_max_count_pipeline tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_min_length_help_error_order tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_count_help_contract
# Q1 / Python3.14
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-quick-314" tests/test_aggregator.py tests/test_cli.py::test_max_count_pipeline tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_min_length_help_error_order tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_count_help_contract
# F / Python3.12
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-full-312"
# F / Python3.14
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-full-314"
```

## Sampling Rate

- After every task commit: Q1とtaskの新設最大長selector、両版。各commandの実時間を記録し30秒未満に分割。故障件数・期待値を削らない。
- After every plan wave: F両版、全既存試験を省略しない。
- Before verify-work: F両版greenが必須。両版・全3waveの実JUnitと終了0 metadataを今回照合済み。別工程へは進まない。
- Max quick feedback latency: 30秒目標。今回のbehavior/mutation各commandは両版とも30秒未満、全回帰は超過。
- **Dimension 8b待時間警告／Phase12明示承認済み例外:** full追加前はPython3.12で250.16秒、Python3.14で341.53秒。下記のPhase12固有の人の判断により、30秒待時間目標の例外を承認済み。quickとwave終端gateを混同せず、各wave両版fullをそのまま必須とする。先行Phase9の例外回答を流用せず、nyquist_compliantを未実行のままtrueにしない。

### Phase12固有の待時間例外の承認と範囲

根拠: `.argonauts-line/framework-answers.json` のG2第2エントリ、choice="1"。選択回答の原文:

> 各waveで両Pythonの全回帰を維持し、Phase12について30秒の検証待時間目標の例外を明示承認する（新設試験の時間は未測定）。

依頼者の追記原文:

> 30秒の目標の例外を承認します。両方の Python での全回帰は依頼の確かめに要るので、各 wave でそのまま残してください。新しい計画は足さずに、計画の確認に進めてください。

判断根拠は、依頼の確認に両Pythonの全回帰が必要であること。Phase12だけの30秒検証待時間目標の例外であり、警告の隠蔽や30秒以内達成、機能受入、実装・試験成功の承認ではない。D-01〜D-11、全task/command、各wave両版fullを変更せず、新planを追加しない。G2第1エントリの収束処理無効という回答とは独立の承認であり、今回CONVERGENCE_ENABLED=falseとして扱うが設定ファイルは変更しない。

上記の「未測定」は計画時の承認原文であり、実行後は全3 SUMMARYと下記監査証拠に実測を記録済み。重い1944互換tupleは両版fullで全件実行され、全回帰の30秒超過は解消していない。技術coverageには不足がないが、待時間WARNINGを保持するためnyquist_compliant:falseを維持する。status:validatedはこのcoverage監査の完了だけを表し、30秒準拠・機能受入・人のflag解除を意味しない。

## Per-Task Verification Map

既存PLAN/SUMMARY・実装・test oracle・実JUnitを照合した実行後map。全6taskにautomated commandとfails_whenあり。全selectorは存在し、両版非skip GREEN。COVEREDは技術動作だけの分類で、REQのPending/FLAGGEDは変更しない。追加test生成のgapは0件のため、公式Step3からStep6へ進み、Step4人選択とStep5 auditor生成は適用しない。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command / selector（両指定runner各別） | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 12-01-01 | 12-01 | 1 | REQ-22, REQ-24 | T-12-03, T-12-SC | 独立Counter・入力不変、旧identity/anchor同時移行 | unit/CLI/mutation | tests/test_aggregator.py::test_max_length_contract; tests/test_cli.py::test_max_length_tracer; test_max_count_pipeline; test_exclude_pipeline; test_min_length_full_pipeline。旧test_max_count_mutations/test_exclude_integration_mutations/test_exclude_parser_mutationsは各selector別command | yes | green / COVERED |
| 12-01-02 | 12-01 | 1 | REQ-22, REQ-24 | T-12-01, T-12-02 | 最大長だけ局所分類、桁数制限不変、解析/下限前read禁止 | direct main/CLI | tests/test_cli.py::test_max_length_parser; test_max_length_validation; test_max_length_digit_limit; test_exclude_legacy_parser_boundaries | yes | green / COVERED |
| 12-02-01 | 12-02 | 2 | REQ-23, REQ-24 | T-12-04 | help順/6意味/read0、既存説明保持 | CLI/direct main | tests/test_cli.py::test_max_length_help_contract; test_max_length_help_order; test_exclude_help; test_max_count_help_contract; test_min_length_help_contract | yes | green / COVERED |
| 12-02-02 | 12-02 | 2 | REQ-22, REQ-24 | T-12-05, T-12-06 | 逆転read1/入力失敗exit1、全AND/分母6/33.33/Counter非破壊 | integration | tests/test_cli.py::test_max_length_composition; test_max_length_empty; test_max_length_input_errors; test_max_length_pipeline | yes | green / COVERED |
| 12-03-01 | 12-03 | 3 | REQ-22, REQ-24 | T-12-07 | 固定01868c4398b998b50a87d174fffe99bd16ca996eの別fixture、旧hash不変 | differential CLI | tests/test_cli.py::test_max_length_compatibility -k 'not wave_terminal'; wave_terminal-S05-*全1944 tuplesはF内 | yes | green / COVERED |
| 12-03-02 | 12-03 | 3 | REQ-22, REQ-23, REQ-24 | T-12-08, T-12-09 | 8故障AssertionError/同node復元、実bytes不変 | isolated mutation | tests/test_cli.py::test_max_length_mutations -k 'M1 or M2 or M3 or M4'; 同-k 'M5 or M6 or M7 or M8'、各command両版 | yes | green / COVERED |

selector省略表記は全てtests/test_cli.py::を補う。正確な実行commandは各12-NN-PLAN.mdのautomated要素。S01〜S31の全31行とD-01〜D-11の実action対応は12-SOURCE-AUDIT.md。全plan requirementsにREQ/FR/RULE/ADと担当S番号を明記する。

### Threat → task verification map（ASVS L1 / block high）

| Threat Ref | Task verification evidence（技術試験。独立security verdictではない） | Gate |
|---|---|---|
| T-12-01 | 12-01-02 S14 runtime limit+1/read0/設定不変 | high blocking |
| T-12-02 | 12-01-02 S06〜13/旧parser mutation/全角top | medium primary boundary |
| T-12-03 | 12-01-01 unit/3identity/旧anchor故障復元 | medium primary boundary |
| T-12-04 | 12-02-01 S26〜29両版/read0/幅3種 | medium primary boundary |
| T-12-05 | 12-02-02 S19/S25逆転read/exit1 | medium primary boundary |
| T-12-06 | 12-02-02 S18〜24/分母6/共通pipeline | medium primary boundary |
| T-12-07 | 12-03-01 S04/S05固定旧新/旧hash不変 | medium primary boundary |
| T-12-08 | 12-03-02子exit1/JUnit AssertionError/error skip0/同node復元0 | high blocking |
| T-12-09 | 12-03-02 TMPDIR隔離/実6sourceとtest bytes finally不変 | high blocking |
| T-12-SC | 全plan installなし/pyproject不変更。必要ならlegitimacyとblocking-human checkpointが先 | high blocking |

番号T-12-01〜09はphase内一意、T-12-SCだけ全plan予約共有。先行T-06-04/T-06-07 low OPEN2は受容/閉鎖せず保持。実装後に未対策high以上があれば停止する。

## Wave 0 Requirements

- [x] tests/test_aggregator.py にfilter_max_lengthの包含境界/Noneコピー/空/不変試験を先に追加。
- [x] tests/test_cli.py にtracer、parser/help順、AND/top/sort/percent、空/入力失敗、固定baseline、8故障の具体oracleを先に追加。
- [x] RESEARCHのS01〜S31をPLANのtaskとtest nodeへ全対応。
- [x] 既存identity3群と旧mutation注入pointの移行をtracer段階で行い、削除/skip/弱化しない。追加のMinCount identity移行は12-01-SUMMARYのRule1逸脱に記録済み。
- framework install/conftest新設は不要。temporary artifactはTMPDIRまたは.planning/tmpのみ。

## Manual-Only Verifications

要求の機能動作は自動試験で照合する。先行help明瞭性・human_needed・未分類仮定・禁止flag・未確認事項は人受入待ちのまま維持し、自動成功で解除しない。

## Validation Sign-Off

- [x] 全taskにautomated/fails_when、W0参照がある。
- [x] 3連続未検証taskなし。
- [x] W0で未存在selectorを作り、非ゼロ収集と非skipを照合。
- [x] watch-modeなし。
- [x] 新設quickを実測、30秒未満。重い全直積/fullとは区別する。
- [x] full待時間のDimension 8b warningを残し、Phase12固有の明示例外承認と判断根拠を記録（上記G2第2エントリ）。
- [ ] 全回帰を含む30秒待時間目標への準拠（未達、明示例外承認済みWARNING）。nyquist_compliant:falseを保持。

**Approval:** 技術coverage監査はvalidated、COVERED 3/3要求・6/6task、PARTIAL/MISSING 0。30秒待時間目標への準拠は主張せず、Phase12固有の明示例外とWARNINGを保持。機能受入・英語help/通知の明瞭性・先行human_needed・REQ-22/23/24未分類FLAGGED・未検証禁止条件・low OPEN2は未確認/未解除。人の選択を自動適用しない。

## Execution Evidence — verify:post coverage audit

監査証拠: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-validation-v7iNd3ht`（以下E）。`audit.py` と `result.json`、両版のbehavior/mutations XML/logを保存。全3PLAN/全3SUMMARY、実装2files、テストの最大長oracle/固定fixture/8故障helper、pyproject、正本31Scenarioを読取照合した。

今回の実行は `/usr/bin/python3 "$TMPDIR/phase12-validation-v7iNd3ht/audit.py"`。その内部で以下の2commandをP312/P314それぞれ実行。P312/P314は上記絶対runner、P312には指定PYTHONPATHを設定、全commandにPYTHONDONTWRITEBYTECODE=1とTMPDIR=Eを設定した。完全展開argv/cwd/終了値/実時間はE/result.json。

```sh
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$E/312-behavior" --junitxml="$E/312-behavior.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_length and not mutations and not wave_terminal'
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$E/312-mutations" --junitxml="$E/312-mutations.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_length_mutations'
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$E/314-behavior" --junitxml="$E/314-behavior.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_length and not mutations and not wave_terminal'
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$E/314-mutations" --junitxml="$E/314-mutations.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_length_mutations'
```

| Evidence | Python3.12 | Python3.14 |
|---|---|---|
| 今回behavior | 196 passed、wall7.973秒 | 196 passed、wall9.991秒 |
| 今回8fault harness | 8 passed、wall22.693秒 | 8 passed、wall18.651秒 |
| Wave1 full（既存実JUnit/metadata再照合） | 4364 passed / 10 subtests、wall288.546秒 | 4364 passed / 10 subtests、wall364.903秒 |
| Wave2 full（同上） | 4429 passed / 10 subtests、wall270.781秒 | 4429 passed / 10 subtests、wall341.830秒 |
| Wave3 full（同上） | 6413 passed / 10 subtests、wall527.238秒 | 6413 passed / 10 subtests、wall678.542秒 |

既存full証拠rootは同scratchの `phase12-wave1-T49PQ85w`、`phase12-wave2-7QuGh6dG`、`phase12-wave3-XuAToYHs`。各 `312/314-post-full.xml` と `.json` を今回直接解析し、failure/error/skipped0・終了0・wave間の旧node包含を確認。full再実行と偽称しない。Wave3 suite属性6423は6413 testcase+10 subtestsであり、収集node数と混同しない。

Wave3 `scenario-traceability.json` を正本見出し順31件・両版fullの実qualified nodeと照合（31/31、S05全1944 tuple）。同 `audit-full.json` の実source/保護3filesのdigestは現checkoutと一致。8fault/版のbaseline/fault/restored XMLとruns.jsonを直接照合し、同command/同node・終了0/1/0・意図したAssertionError・error/skip0を確認した。今回の8fault再実行でも同harnessが成立。旧baseline hashは不変更。新依存・製品/試験変更なし。

REQ-22/FR-301は包含/casefold/整数/併用/空/失敗/省略互換、REQ-23/FR-302はhelp6意味・3幅・両順序/read0、REQ-24/FR-303は両版具体oracle/全31Scenario/固定旧新比較/8故障によりCOVERED。手動受入・禁止条件・未分類仮定は別扱いで残す。gap0のためauditor生成なし（出力を捏造しない）。公式Step3の一般的なtrue設定よりPhase12の明示制約を優先し、nyquist_compliant:falseと待時間WARNINGを維持する。

## Validation Audit 2026-12-08

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
