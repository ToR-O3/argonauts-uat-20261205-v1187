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
| Quick run | `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider tests/test_word_first.py --basetemp="$TMPDIR/15-word-first-quick"` |
| Full suite | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` |
| Python3.14 full | `python3 -m pytest -q`（pytest前提不足は未検証として止め、成功扱いしない） |
| Estimated runtime | 新試験は未計測。既存局所baselineだけ30 passed/0.72s。全suiteは長時間のためtask限定検証と区別 |

## Sampling Rate

- task commitごと新機能の該当selector、waveごと全suiteを実行。すべて終了コードと実行件数を記録する。
- 新試験のquickは30秒を目標とし、実測前に達成済みとしない。
- 全suiteはgreenが原則。ただし既存範囲外reverse traceability失敗が残れば未達として報告し、今回の成功/人承認へ読み替えない。
- 指定原形の実行とJUnit採取版の実行は区別する。証拠は `.planning`、一時データは `$TMPDIR` または `.planning/tmp/`。

## Per-Task Verification Map

初期案。plannerが実task ID/selectorへ確定し、この表を更新する。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated selector | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 15-01-01 | 01 | 1 | REQ-28, REQ-31 | T-15-01 | 入力前parser制約とtext専用flag | CLI tracer | tests/test_word_first.py -k tracer | W0必要 | pending |
| 15-02-01 | 02 | 2 | REQ-28, REQ-29, REQ-30 | T-15-02 | 非破壊pairs・分母・JSON不変 | unit/CLI | tests/test_word_first.py -k 'formatter or pipeline or json' | W0必要 | pending |
| 15-02-02 | 02 | 2 | REQ-31, REQ-32 | T-15-03 | help優先順・既存省略形維持 | CLI/spy | tests/test_word_first.py -k 'parser or help' | W0必要 | pending |
| 15-03-01 | 03 | 3 | REQ-32 | T-15-04 | 既存証拠検査不弱化 | regression/evidence | 新機能全体・既存help4件・全suite前後比較 | 一部既存 | pending |

## Wave 0 Requirements

- [ ] tests/test_word_first.pyを固定oracle、入力read監視、正常/異常stdout/stderr/exitで追加する。
- [ ] 未来の新nodeはcollection確認後にGREEN証拠とする。RED→実装→同node GREENの証拠を記録する。
- [ ] Python3.14のpytest前提が未成立なら停止して返す。依存変更や別版成功で代替しない。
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
