# Phase 08 — 変更前baseline

## 採取条件と鮮度

- 今回専用の証拠root E: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`
- cwd: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-90a78ef7/work`
- branch: `argonauts/line/r-90a78ef7`、BASE_HEAD: `ad1fa5d2f636b64d3768c6ebceca6509ee49c4f5`。2026-12-07T18:14:58Zから今回新規採取。研究結果の転記ではない。
- `git ls-files`で `tests/test_cli.py`、`wordfreq/__main__.py`、`pyproject.toml`の追跡を確認。
- `E/initial.json`: 開始HEAD/branch、dirty全一覧、未追跡全一覧、時刻。既存REQUIREMENTS/STATE/config/state.jsonと未追跡は保持し、stageしない。
- `E/manifest.json`: 追跡347ファイルのSHA-256。`E/originals/`に開始時の全bytesを保存。

| 正本 | 開始SHA-256 |
|---|---|
| tests/test_cli.py | b98f48e51e8ceebd1538aef410be08c12a3d2ede1bb3c8b76306719a8f1ff9d7 |
| wordfreq/__main__.py | 4bfb1cb9f839c830d86202378ca06f829aa5408ff7618c0fcb38640a0a8d601b |
| pyproject.toml | 4d50135c1a75196db52ac67e8bd3f0aa3859491249db118f2fa5bccdbff82457 |

## 実行環境

| 版 | 実行ファイル | Python / pytest |
|---|---|---|
| 312 | `/usr/bin/python3` | 3.12.15 / 9.0.3 |
| 314 | `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3` | 3.14.9 / 9.2.0 |

存在/import元と実行版は `E/312-environment.json`、`E/314-environment.json`。版別前後の関連envは各runのJSONに記録し固定した。

- 共通: `PYTHONDONTWRITEBYTECODE=1`、`TERM=dumb`。
- `PYTEST_ADDOPTS`、`PYTEST_DISABLE_PLUGIN_AUTOLOAD`、`COLUMNS`、`NO_COLOR`は未設定。
- 312のみ `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages`。314はPYTHONPATH未設定。
- `TMPDIR=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch`。全env/秘密値は採取していない。

## コマンド・生証拠契約

P312 = `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3`。
P314 = `PYTHONDONTWRITEBYTECODE=1`と上表314実行ファイル（PYTHONPATH未設定）。
各label Lについて `P -m pytest -q -p no:cacheprovider --basetemp="$E/L-temp" --junitxml="$E/L.xml"`。
Targetは次の3 selectorを追加、Fullはselectorなし。`E/run.py`で同一cwd・版別envのsubprocess returncodeを保存し、非zeroを握りつぶさない。

```text
tests/test_cli.py::test_exclude_legacy_parser_boundaries
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]
```

各runの `E/L.json` = 完全argv/cwd/関連env/exit/実時間/JUnit集合、`E/L.log` = 生stdout+stderr、`E/L.exit` = 実returncode、`E/L.xml` = 外側JUnit、`E/L-temp/` = 隔離コピー/内側XML/log。8単位は版・前後・対象/全体で分離し直列実行する。

## 変更前の実測

| label L | 実結果 | exit | runner秒 |
|---|---|---:|---:|
| 312-pre-full | 6 failed, 3431 passed, 10 subtests passed | 1 | 129.175 |
| 314-pre-full | 3437 passed, 10 subtests passed | 0 | 171.542 |
| 312-pre-target | 6 failed | 1 | 3.597 |
| 314-pre-target | 6 passed | 0 | 3.725 |

JUnitの実testcase要素はFull各3437、Target各6。suiteのtests属性に含まれるsubtestsを通常case件数と混同しない。全runでerror=0、skip=0。

312のFull/Target失敗集合は同一。キーのclassnameは全て `tests.test_cli`、nameを全列挙する。

```text
test_exclude_legacy_parser_boundaries[exclusion0]
test_exclude_legacy_parser_boundaries[exclusion1]
test_exclude_legacy_parser_boundaries[exclusion2]
test_exclude_legacy_parser_boundaries[exclusion3]
test_exclude_parser_mutations[wave_terminal-global-negative]
test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
```

314のFull/Target失敗集合はともに空集合。

### 判定・予定REDと未知障害

312は計画されたknown-sixちょうどの終了1。境界は旧 `-1_0` の値欠落診断、runtimeは旧tracerが故障を見逃し、globalは復元時に旧境界が失敗する。製品故障や環境障害へ分類しない。314の変更前GREENはruntime指定Unicode3名の検出完了を意味しない。

予期しない失敗、収集/起動障害、JUnit error、skipは今回なし。許可外修正・新規install不要。Fullは両版30秒超でNyquist feedback latency WARNINGを保持する。
