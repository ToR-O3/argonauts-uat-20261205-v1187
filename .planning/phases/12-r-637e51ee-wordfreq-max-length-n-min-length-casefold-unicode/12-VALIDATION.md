---
phase: "12"
slug: "r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode"
status: draft
nyquist_compliant: false
wave_0_complete: false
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
| Estimated runtime | 既存Q1 1.38/1.48秒、旧mutation群Q2 27.87/27.14秒、全回帰250.16/341.53秒 |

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
- Before verify-work: F両版greenが必須。ただし本工程では実装・verify-workへ進まない。
- Max quick feedback latency: 30秒目標。新設selectorは未実測。
- **未解決の待時間警告:** fullは250.16/341.53秒で30秒超。quickとfullを混同しない。Nyquist checkerがwave終端も30秒以内を必須と判断した場合、固定された全回帰との衝突をREVISION_CONFLICTとして人へ返す。先行Phase9の例外回答を本phaseへ流用しない。nyquist_compliantを未実行のままtrueにしない。

## Per-Task Verification Map

plannerはPLANのtask ID・selector確定後この表を具体化する。全taskにautomatedと直後のfails_when、全31 Scenarioを対応させる。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| tracer（planner確定待ち） | 01 | 1 | REQ-22, REQ-24 | planner採番 | 独立Counter・入力不変、read後選別 | unit/CLI | Q1 + 新設max_length_contract/tracer selector | W0新設 | pending |
| parser（planner確定待ち） | planner確定 | planner確定 | REQ-22, REQ-24 | planner採番 | 局所分類・全解析優先・read前診断・桁数制限保持 | direct main/CLI | 新設parser/validation selectorを両runnerで実行 | W0新設 | pending |
| help/composition（planner確定待ち） | planner確定 | planner確定 | REQ-22, REQ-23, REQ-24 | planner採番 | help順、分母/選択/入力失敗維持 | integration | 新設help/composition/empty/input_errors selector | W0新設 | pending |
| 互換/故障（planner確定待ち） | planner確定 | planner確定 | REQ-24 | planner採番 | 固定baseline、8故障のAssertionErrorと同node復元、実製品不変 | regression | 旧Q2をselector別分割 + 新設compatibility/mutations、F両版 | 既存基盤、追加必要 | pending |

## Wave 0 Requirements

- [ ] tests/test_aggregator.py にfilter_max_lengthの包含境界/Noneコピー/空/不変試験を先に追加。
- [ ] tests/test_cli.py にtracer、parser/help順、AND/top/sort/percent、空/入力失敗、固定baseline、8故障の具体oracleを先に追加。
- [ ] RESEARCHのS01〜S31をPLANのtaskとtest nodeへ全対応。
- [ ] 既存identity3群と旧mutation注入pointの移行をtracer段階で行い、削除/skip/弱化しない。
- framework install/conftest新設は不要。temporary artifactはTMPDIRまたは.planning/tmpのみ。

## Manual-Only Verifications

要求の機能動作は自動試験で照合する。先行help明瞭性・human_needed・未分類仮定・禁止flag・未確認事項は人受入待ちのまま維持し、自動成功で解除しない。

## Validation Sign-Off

- [ ] 全taskにautomated/fails_when、W0参照がある。
- [ ] 3連続未検証taskなし。
- [ ] W0で未存在selectorを作り、非ゼロ収集と非skipを照合。
- [ ] watch-modeなし。
- [ ] 新設quickを実測、30秒未満。
- [ ] full待時間warningを人の承認なしに隠さない。
- [ ] nyquist_compliant: true は検証完了後のみ。

**Approval:** pending（本工程は計画作成のみ）
