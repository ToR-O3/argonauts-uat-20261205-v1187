---
phase: "15"
slug: "r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-10"
---

# Phase 15 — Validation Strategy

計画時の検証設計。新機能の試験実装・実行・承認はまだ行っていない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.0.3（既存3.12環境）、Python3.14.9はpytest未導入 |
| Config | pyproject.toml（新依存なし） |
| Quick run (15-03-02) | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-03-02-quick" tests/test_word_first.py::test_word_first_tracer tests/test_word_first.py::test_word_first_columns_percent tests/test_word_first.py::test_word_first_json_legacy 'tests/test_cli.py::test_max_length_compatibility[help-columns-20]' 'tests/test_cli.py::test_max_length_compatibility[help-columns-40]' 'tests/test_cli.py::test_max_length_compatibility[help-columns-80]' tests/test_cli.py::test_percent_help_contract`（直後のfails_whenは15-03-PLAN.md。全feature file/compatibility直積を選択しない） |
| Full suite | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` |
| Python3.14 full | `python3 -m pytest -q`（pytest前提不足は未検証として止め、成功扱いしない） |
| Estimated runtime | 新試験は未計測。既存局所baselineだけ30 passed/0.72s。全suiteは長時間のためtask限定検証と区別 |

## Sampling Rate

- task commitごと新機能の該当selector、waveごと全suiteを実行。すべて終了コードと実行件数を記録する。
- 新試験のquickは30秒を目標とし、実測前に達成済みとしない。15-03-02は固定oracle 3 family+help4だけを先行局所gateとし、実行時collectionでcompatibility node 0件を確認、両版の局所件数/終了/所要時間をterminalと別記録する。全新機能file・互換全直積・六故障・外部監査・両版fullは削減なしの必須terminal gate。
- 全suiteはgreenが原則。ただし既存範囲外reverse traceability失敗が残れば未達として報告し、今回の成功/人承認へ読み替えない。
- 指定原形の実行とJUnit採取版の実行は区別する。証拠は `.planning`、一時データは `$TMPDIR` または `.planning/tmp/`。

## Per-Task Verification Map

3 plans / 3 waves / 6 tasks。新nodeはすべてpending_creationであり、RED test作成→collection成功/非0件→同selector RED→必要な実装→同selector GREENを要求する。既実現初回GREENは捏造REDにしない。各planの全requirements frontmatterはREQ-28〜32を保持。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated selector (tests/test_word_first.py:: prefix) | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 15-01-01 | 01 | 1 | REQ-28〜32 | T-15-02 | text限定keyword/実read・help未読 | CLI tracer + help4 | test_word_first_tracer / test_word_first_help_contract + 既存help4 exact nodes | pending_creation（help4既存） | pending |
| 15-01-02 | 01 | 1 | REQ-28/31/32 | T-15-01 | 解析優先順/値付き/短縮形/help未読 | CLI + main spy | test_word_first_parser / test_word_first_existing_arguments | pending_creation | pending |
| 15-02-01 | 02 | 2 | REQ-28/29/30/32 | T-15-03 | pairs/分母/half-up/kwargs不変 | unit + CLI + pipeline | test_word_first_formatter / test_word_first_columns_percent / test_word_first_pipeline | pending_creation | pending |
| 15-02-02 | 02 | 2 | REQ-28/29/30/32 | T-15-04 | 入力失敗を空成功へ変えない | unit + CLI + read spy | test_word_first_formatter_empty / test_word_first_empty / test_word_first_input_errors / test_word_first_json_legacy | pending_creation | pending |
| 15-03-01 | 03 | 3 | REQ-28〜32 | T-15-05 | immutable pinとの省略互換 | real CLI differential | test_word_first_compatibility (quick/all) | pending_creation | pending |
| 15-03-02 | 03 | 3 | REQ-28〜32 | T-15-06/07 | 新六故障・旧機構不変・外部JUnit証拠 | local fixed oracle / terminal isolated faults + external audit | quick: test_word_first_tracer / test_word_first_columns_percent / test_word_first_json_legacy + 既存help4 exact nodes; terminal: 15-audit.py --faults --scope --junit + 新機能全体（互換全直積含む）/既存help4 | pending_creation（一部既存） | pending |

詳細は15-COVERAGE.md。各task <automated> の直後にobservable fails_whenを持つ。task quickの3.14同selector実行、pre-changeと各wave末の両interpreter JUnit full、前後の指定原形fullを別runで必須化。旧/新node・failure/error/skip集合と子JUnit境界は試験コード外で照合し、既知reverse失敗を新regressionに混ぜず、残ればfull green未達。full実行を計画時に行っていない。

## Wave 0 Requirements

- [ ] tests/test_word_first.pyを固定oracle、入力read監視、正常/異常stdout/stderr/exitで追加する。
- [ ] 未来の新nodeはcollection確認後にGREEN証拠とする。RED→実装→同node GREENの証拠を記録する。
- [ ] Python3.14のpytest前提が未成立なら最初の製品/試験編集前に停止して返す。依存変更や別版成功で代替しない。Phase13 I1を今回の停止gateの認可に転用しない。
- [ ] baseline 4c37025fb6705054810a343193bde5141b9992e5を実装前6source bytesと照合し、mutable HEADをoracleにしない。
- [ ] 15-EDGE-PROBE.jsonの9行をtruth6+unresolved/null/flagged3としてno-drop保持し、15-PROHIBITIONS.jsonのdescriptor-less2件をunverified/flaggedとして引継ぐ。
- [ ] 34 ScenarioをRESEARCHのW01〜W23/O01〜O04/P01〜P04/C01〜C03から具体試験・外部記録へ対応付ける。

## Manual-Only Verifications

本機能の挙動は自動検証設計。先行のhuman_needed、unclassified/unresolved/flagged、security OPEN、Nyquist PARTIAL、source-scope/UI保留は本計画で解除しない。既知範囲外失敗と3.14環境不足は最終検証時に明示して人の判断へ渡す。

## Validation Sign-Off

- [ ] 全taskにautomated verifyまたはWave0依存
- [ ] 3task連続で自動検証なしにしない
- [ ] 全新nodeを作成・collection確認
- [ ] watchなし、各commandにfails_when
- [ ] quick feedback実測、全回帰前後の失敗集合/JUnit境界照合
- [ ] nyquist_compliantの更新は実証後のみ

**Approval:** pending
