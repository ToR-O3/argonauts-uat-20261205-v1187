---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
plan: "02"
subsystem: testing
status: complete
tags: [python, pytest, word-first, percentages, unicode, regression-evidence]
requires:
  - phase: "15-01"
    provides: word-first CLI/formatter wiring and authorized wave1 regression baseline
provides:
  - Fixed formatter, percentage, Unicode, selection/order and pipeline identity tests
  - Empty/input-error and raw JSON/legacy-text compatibility tests
  - Wave2 collection/JUnit comparison proving zero new regressions with the known failure retained
affects: [word-first-verification]
actuals:
  tokens: 6997
  tasks: 2
  commits: 2
plan_head_before: 5356722ab610b9cbd169d56f673187e866ee7463
plan_head_after: edab817b12a2094c5f0b9d841bc56dbf9a184d4a
tech-stack:
  added: []
  patterns: [literal stdout oracles, real-read wraps, pipeline identity snapshots, external JUnit multiset comparison]
key-files:
  created:
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-02-SUMMARY.md
  modified:
    - tests/test_word_first.py
    - .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EXECUTION-EVIDENCE.md
key-decisions:
  - Both tasks were initial GREEN against the existing implementation; no fabricated RED or production modification.
  - Current I1 permits Python3.12-only execution; Python3.14 remains unverified without installing pytest or replanning.
  - Keep the inherited missing-spec traceability failure; proceed only because it is the sole failure as explicitly authorized.
requirements-completed: []
requirements-covered: [REQ-28, REQ-29, REQ-30, REQ-31, REQ-32]
coverage:
  - id: D1
    description: Formatter columns, percentages, Unicode boundaries and immutable CLI pipeline
    verification:
      - kind: unit
        ref: tests/test_word_first.py#test_word_first_formatter
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_columns_percent
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_pipeline
        status: pass
    human_judgment: false
  - id: D2
    description: Empty/error behavior, raw JSON bytes and unchanged legacy text
    verification:
      - kind: unit
        ref: tests/test_word_first.py#test_word_first_formatter_empty
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_empty
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_input_errors
        status: pass
      - kind: integration
        ref: tests/test_word_first.py#test_word_first_json_legacy
        status: pass
      - kind: other
        ref: .planning/tmp/phase15-evidence/p02-raw-bytes.json
        status: pass
    human_judgment: false
  - id: D3
    description: Wave2 node retention and zero-new-regression comparison, not an all-green claim
    verification:
      - kind: other
        ref: .planning/tmp/phase15-evidence/wave2-comparison.json
        status: pass
    human_judgment: false
  - id: H1
    description: Inherited acceptance flags and unavailable Python3.14 verification remain unresolved
    verification: []
    human_judgment: true
    rationale: Existing human_needed, unclassified assumptions, prohibitions and security/Nyquist holds are not cleared by this plan; Python3.14 pytest is unavailable.
duration: 1831.072771s
completed: "2026-12-10"
---

# Phase 15 Plan 02: 割合・空・入力失敗・文字列互換 Summary

**追加270nodeを既存実装に対する初回GREENとして固定。原形fullとJUnit fullは各8231 passed / 既知1 failed / 10 subtests passed（exit1）、旧node欠落0・新回帰0。製品変更なし。**

## Performance

- Started: 2026-12-10T05:29:57+00:00
- Evidence/self-check measured: 2026-12-10T06:00:28.072771+00:00
- Duration: 1831.072771秒（SUMMARY作成/metadata commit前の実測）
- Tasks: **2/2**、順次実行。
- Task変更2 files、SUMMARYを含む成果物3 files。
- actualsはgit-dirの `gsd-plan-head-before-15-02` から実測。task commits **2**、実現diff27986文字/4切上げ **6997 tokens**。SUMMARY自身/metadata commit/raw/helpersは除外し、ハーネス消費tokenではない。原本 `p02-actuals.json`。

## Accomplishments

- **Task15-02-01（79新node）:** formatter9、columns22、pipeline48。word_first省略/False/True × total省略/None/正整数、意図的非頻度順・Unicode/語内TAB/改行、pair identity/nonmutation、共通half-up helper wrapと3.13%固定値。count/length閾値2の1/2/3とcasefold後長さを確認。
- W08〜W11/P01〜P04/O01/O03を固定入力/全argvの実CLIで検証。`bb\t2\t33.33%\n`、top後word sortのbeta→zebraとreverse時だけ逆順、除外後・全選別/top前分母を保持。pipelineのCounter独立性、各段identity/snapshot、最終pairs/total identity、text指定時だけTrue、未指定text/全JSONの旧kwargs、非選択formatter未呼出しを実証。
- **Task15-02-02（191新node）:** formatter_empty9、empty168、input_errors4、json_legacy10。空7理由×形式2×percent2×sort3×flag2はtext0bytes/JSON`[]\n`・read1・正常終了。missing/不正UTF8は有効逆転条件でもread1/空stdout/診断stderr/exit1。空pairs total0/None/省略はhelper未呼出し。
- JSONはflag±/割合±、literal ASCII escape、キー/配列順・型・空白・改行を全文固定。旧text列順と単一apple1/100.00も固定。別のbyte-mode CLI8実行でnewline正規化をせずJSON raw bytes一致を追加確認。
- E1〜E6の明示truthを実データで検証。新270node全成功、元pre7906とwave1の7962nodeを全保持。既知失敗と未検証版を隠さない。

## Task Commits

1. **15-02-01** — `476d047a0a58319dbb6850213b21df251a27b67a` — `test(15-02): verify percentage boundaries and immutable pipeline wiring`
2. **15-02-02** — `edab817b12a2094c5f0b9d841bc56dbf9a184d4a` — `test(15-02): cover empty and input-error paths with raw output compatibility`

両commitはHEAD祖先。毎commitで `cd` pinned root、git toplevel完全一致、exact attached branch `argonauts/line/r-4fa701dc`、実branch引数の `query git.base-branch --is-protected` = false、SEQUENTIAL=trueを検査。所有fileだけ個別stage・通常hooks・削除0。SUMMARYは独立metadata commit。

## TDD / Real Verification

両taskとも先に追加試験作成→非0collection→同selector実行。既存15-01実装が満たすため **初回GREEN**。REDなし、production GREEN commitなし、refactorなし。構文/fixture失敗をRED扱いしたり、REDを作るため製品を壊したりしていない。

| Run | Actual | Exit | Pytest seconds |
|---|---|---:|---:|
| p02-task1.collect | 79 collected | 0 | 0.15 |
| p02-task1.initial（PLAN69行の指定verify） | 109 passed | 0 | 3.76 |
| p02-task2.collect | 191 collected | 0 | 0.15 |
| p02-task2.initial（PLAN85行の指定verify） | 195 passed | 0 | 6.85 |
| p02-exact312 | 8231 passed / 1 known failed / 10 subtests passed | 1 | 753.39 |
| wave2-312 JUnit | 同件数 | 1 | 731.11 |
| p02-post312.collect | 8232 collected | 0 | 1.25 |
| p02-final-local（全word-first + 既存formatter） | 352 passed | 0 | 9.51 |

必須原形を改変せず別runで実行:

`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`

JUnit版:

`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-wave2-312" --junitxml="$TMPDIR/phase15-wave2-312.xml"`

全runはpinned root、Python3.12.15/pytest9.0.3、親PYTHONDONTWRITEBYTECODE=1、scratch TMPDIR、PYTEST_ADDOPTS unset。原形開始05:34:10.689959Z、JUnit開始05:46:46.145289Z、wall755.4162757820013秒/733.1192726829904秒。backgroundで順次完走、process_manage waitで取得。外側shell exit0は最後のcollectionの結果だけで、fullは各exit1。

## External Evidence and Scope

- `.planning/tmp/phase15-02-audit.py` が実JUnit/collectionを外部解析、exit0。元pre7906→wave1 7962→wave2 8232、新270、旧欠落0/重複0。全collectionとJUnit classname/name multiset完全一致（unittest class含む）、10 subtestsは別扱い。
- 前後failure集合と原形/JUnit failure集合は `tests/test_reverse.py::test_reverse_scenario_traceability` だけで一致。new failures0/errors0/skips0。これは旧spec不在の範囲外失敗で、修復/skip/xfail/除外なし。**新回帰0とfull green未達を併記する。**
- git scope比較: `wordfreq/`、既存reverse/CLI/formatter試験、pyproject.tomlはbaseから差分0。既存word-first内容もbyte-identical prefixで追記のみ。_format_percent/format_json/aggregator/source/tokenizer変更なし。git diff --check成功。
- Durable record: `15-EXECUTION-EVIDENCE.md` 上段のwave2 sections。先行pre/full/停止/Retry証拠は削除せず保持。
- Raw: `.planning/tmp/phase15-evidence/` の `p02-task1.collect`, `p02-task1.initial`, `p02-task2.collect`, `p02-task2.initial`, `p02-exact312`, `wave2-312`, `p02-post312.collect`, `p02-final-local` 各 `.stdout/.stderr/.meta.json`。JUnit `wave2-312.xml`、外部結果 `wave2-comparison.json`、byte-mode `p02-raw-bytes.json`、actuals `p02-actuals.json`。
- 一時helpers: `.planning/tmp/phase15-02-{commit,audit,raw,final}.py` と既存 `phase15-run.py`。scratch/XML原本とraw/helperはcommitしない。

## Deviations from Plan

- **今回のI1明示指示:** Python3.14 pytest不在のため、3.14同selector/fullは **この環境で確かめられない（未検証）**。導入・再計画・PLAN書換えなし。Python3.12結果を3.14成功に転用しない。
- **今回のI1明示指示:** 既知traceability1失敗だけなら記録して進行。再質問せず、新回帰なしを実集合比較で確認。第三回答のreverse期待27件更新は15-01で完了済みであり、今回追加変更なし。
- 既実現の場合test-only/初回GREENはPLANの許容どおり。製品修復0、無関係scope拡張0。
- 追加verification skill読込はpart制限で拒否されたため迂回せず、ロード済み正規executor/workflowの実検証を実施。notify/heartbeatはruntime非対応で、waitによる完走取得を使用。

## Issues / Preserved Acceptance Boundary

- 全suiteは既知1失敗でexit1。3.14未検証。これは要求完了や人の承認ではないので `requirements-completed: []` を保持。
- REQ28〜32 FLAGGED、未分類E7〜E9のunresolved/null/flagged、prohibitions2件unverified/flagged、先行human_needed/未受入、security low OPEN2(T-06-04/07)、Phase13 medium OPEN1/WR-01、Nyquist PARTIAL/nyquist_compliant:false/wave_0_complete:false、source-scope/UI hook保留を解除しない。
- legacy final auditはmanual-only/incomplete/unverified、旧fault25対30の母集団不整合は未解決。15-03所有の互換直積/新六故障/全34 Scenario最終対応/旧子JUnit最終監査は未実施。
- STATE/ROADMAP/REQUIREMENTS/config/state.jsonは親所有で編集/commitしない。初期dirtyと利用者の未追跡入力は保持。shared WINDOWS等への記録も親へ引継ぐ。
- 新human checkpointなし。15-03・次phase・requirements.mark-complete・phase.complete・kanban遷移・worktree・push/PR/merge・clean/reset/stashを行っていない。

## Known Stubs / Threat Surface

追加TODO/FIXME/placeholder/skip/xfailなし。製品変更なし、新規network/auth/schema/製品I/O surfaceなし。T-15-03はpipeline identity/分母検査、T-15-04は逆転条件の実read/入力失敗検査で検証。T-15-SCの導入禁止を維持。

## User Setup Required

なし。外部service・依存導入なし。

## Self-Check: PASSED

2task commitsの到達性・削除0、所有2変更file実在、git ledger actuals、全acceptanceを含む最終352 local pass、全8232node/JUnit対照と旧欠落0、新270成功/新回帰0、scope/diff/stub scanを実確認。`check evaluation-scope --plan 15-02 --commits-only --raw` はresolvedで上記2commitsを返した。これは**記録と承認範囲内の2task完了**であり、既知full失敗・3.14未検証・継承人判断を成功へ変換しない。15-02だけで停止する。
