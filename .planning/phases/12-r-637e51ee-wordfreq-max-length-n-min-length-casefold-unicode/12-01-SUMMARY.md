---
phase: 12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode
plan: "01"
subsystem: cli
status: complete
tags: [python, argparse, counter, unicode, test-first, maximum-length]
requires:
  - phase: 09
    provides: maximum-count pipeline and legacy parser mutation contracts
provides:
  - Nonmutating inclusive maximum-length filter, always wired before top selection
  - Full-name maximum-length parsing, action-local negative integer classification and input-before-validation protection
affects: [12-02, 12-03, maximum-word-length]
tech-stack:
  added: []
  patterns: [functional-core-imperative-shell, action-local-parser-state, isolated-mutation-evidence]
key-files:
  created: [.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-01-SUMMARY.md, .planning/WINDOWS.md]
  modified: [wordfreq/aggregator.py, wordfreq/__main__.py, tests/test_aggregator.py, tests/test_cli.py]
key-decisions:
  - "No new architectural decisions; preserve approved D-01–06 and D-09–11."
requirements-completed: []
requirements-referenced: [REQ-22, REQ-24, FR-301, FR-303, RULE-301, RULE-302, RULE-303, AD-301, AD-302, AD-303, AD-304, S01, S02, S03, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S17, S30]
actuals:
  tokens: 7661.5
  tasks: 2
  commits: 2
plan_head_before: 3621ba3b30dcbb22aada4dc4d0fcfea1a3f13df4
plan_head_after: a04996a34b5a83979b014ab4b995d1f0c366b0c8
diff_chars: 30646
duration: 991.6548s
completed: "2026-12-08"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-wave1-T49PQ85w
coverage:
  - id: D1
    description: "casefold後の包含最大長・独立Counter・常時top前配線と既存identity/故障検出維持"
    verification:
      - kind: unit
        ref: "tests/test_aggregator.py#test_max_length_contract; 312/314-12-01-01.xml"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_max_length_tracer; 312/314-tracer-recheck.xml"
        status: pass
      - kind: integration
        ref: "312/314-task1-old-{max_count_mutations,exclude_integration_mutations,exclude_parser_mutations}.xml; audit.json"
        status: pass
    human_judgment: false
  - id: D2
    description: "最大長専用負整数分類、全反復変換・最終下限・桁数制限維持・入力未読"
    verification:
      - kind: integration
        ref: "tests/test_cli.py#test_max_length_parser,test_max_length_validation,test_max_length_digit_limit; 312/314-12-01-02.xml"
        status: pass
      - kind: integration
        ref: "312/314-task2-old-parser.xml; 312/314-post-full.xml"
        status: pass
    human_judgment: false
---

# Phase 12 Plan 01: 最大長の共通配線と局所整数境界 Summary

**casefold後のUnicodeコードポイント包含上限を独立Counterとしてtop前に常時接続し、最大長だけの負整数分類によりPython 3.12/3.14で `-1_0` を整数-10として検査する。**

## Performance

- Started: 2026-12-08T09:42:41+00:00（EVIDENCE/start.log）
- Completed / measured execution boundary: 2026-12-08T09:59:12.654800+00:00
- Duration: 991.6548秒。必読資料確認は証拠開始前、文書close-outは測定境界後。
- Tasks: 2/2。製品・試験変更4ファイル、275 additions / 20 deletions。
- Actual tokens: `git diff 3621ba3b30dcbb22aada4dc4d0fcfea1a3f13df4 a04996a34b5a83979b014ab4b995d1f0c366b0c8 -- wordfreq tests` の30646文字/4 = 7661.5。会話token推定ではない。
- Commits: `.git/gsd-plan-head-before-12-01` の永続ledgerから上記plan_head_afterまで `git rev-list --count` = 2。後続metadata commitはこの測定境界外。

## Accomplishments

- `filter_max_length(counts, maximum)` は包含 `len(word) <= maximum`、None/空でも新Counter、元回数・入力不変。字句抽出・正規化・分母・sort・formatter APIは変更なし。
- `--max-length N` / `--max-length=N` をtype=int/default=None/metavar=Nで登録。完全名限定集合だけを拡張し、既存省略形を維持。top→min-count→min-length→max-count→max-lengthの検査後だけ入力を読む。
- 最大長action identity＋等号なしの場合だけ次tokenの十進負整数を局所分類。親分類を先に呼び、実action・曖昧候補・unknown/help/終端を値化しない。pendingはparse単位reset/finally復元。整数変換・桁数制限はstdlib所有。
- 計画担当S01〜03、S06〜17、S30を具体oracleへ対応。旧node4265件を各版全保持、新規99件。自動試験の成功を人の受入や成果実証とは扱わない。

## Task Commits

1. **12-01-01: 包含最大長と既存配線/変異移行** — `b26dd9ea296c8757e45eb98a70e07860f42d64fd` (`feat`)
2. **12-01-02: 最大長限定負整数分類・反復/下限/優先順** — `a04996a34b5a83979b014ab4b995d1f0c366b0c8` (`feat`)

通常hooksでcommit。SEQUENTIAL=true、毎commit前にsupplied root pin・非detachedの指定ブランチ・保護判定falseを確認。push/PR/mergeなし。

## Test-first Evidence / TDD Gate Compliance

本planはtype:execute、tdd_mode=false。task-level test-firstとtask単位の完了commitを適用し、plan-levelのRED専用commitは作成していない。

- Task1: 製品変更前にAPI callable assertionと実CLIの正確なstreams/exit assertionを追加。`312-task1-red.xml` / `314-task1-red.xml` は各13 failures、error/skipなし。未実装APIと未知のmax-lengthに対し、期待する正常出力が得られないAssertionError。構文・収集失敗をREDとしていない。同nodeは実装後各13 GREEN（移行3spyを含む指定command全体は27 GREEN）。
- Task1の追加回帰: `312-extra-identity-red.xml` は既存 `MinCountPipelineTests::test_min_count_pipeline` のCounter identity AssertionError。新しい常時コピーにより必要となった4番目のspy移行を実施。既存出力・実回数oracleは不変更。
- Task2: `312-task2-red.xml` は86 passed / 4 failed。S12空白区切り反復とS13空白区切り単独2件は、既存parserの値欠落と仕様の成功/下限診断の不一致で意図したAssertionError。reuseの失敗はSystemExitなので有効REDの根拠には使わない。`314-task2-red.xml` は90 passedの初回GREEN（3.14既実現）。製品を故意に壊してREDを捏造していない。
- 初回のtest-local ambiguous診断oracleは3.14の処理順差で失敗したため、実装前に親が返す2つのaction候補が保持される直接oracleへ訂正。`task2-first` を残し、訂正後の `task2-red` と区別した。
- 局所hook実装後は同selectorsが両版90 GREEN。0/-1×有効/不存在file、-1_0両形式、反復の全変換と最後だけ下限、解析優先、未読Mock、finite digit limit不変、巨大変換可能整数、既存top/min-length/exclude境界を検証。

## Verification Results

全commandはcheckout root、`PYTHONDONTWRITEBYTECODE=1`、pytest `-q -p no:cacheprovider`、basetemp/JUnit/log/metadataはEVIDENCE配下。子pytestも同版 `sys.executable`、証拠配下のTMPDIRを使用。PYTEST_ADDOPTSへの証拠引数追加なし。正確なargv・cwd・start・elapsed・exitCodeは各 `*.json`、未加工出力は各 `*.log`、JUnitは各 `*.xml`。

指定runner:

- 3.12: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`
- 3.14: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q`

| Gate / evidence label | Python3.12 | Python3.14 |
|---|---|---|
| 12-01-01 API/tracer/3spy | 27 passed / 0.85s | 27 passed / 0.89s |
| tracer-recheck（commit後、展開前） | 27 passed | 27 passed |
| task1-old-max_count_mutations | 7 passed / wall14.933389s | 7 passed / wall12.226472s |
| task1-old-exclude_integration_mutations | 3 passed / wall5.997149s | 3 passed / wall4.960338s |
| task1-old-exclude_parser_mutations | 3 passed / wall11.028020s | 3 passed / wall12.759305s |
| 上記全tracer verify再実行 | 7+3+3 passed | 7+3+3 passed |
| task1-postcommit-Q1 | 36 passed / 4 subtests | 36 passed / 4 subtests |
| 12-01-02 parser/validation/digit/旧境界 | 90 passed / 3.93s | 90 passed / 4.70s |
| task2-old-parser | 3 passed / wall11.106033s | 3 passed / wall13.318526s |
| task2-postcommit-Q1 | 36 passed / 4 subtests / 1.40s | 36 passed / 4 subtests / 1.47s |
| task2-postcommit対象再実行 | 90 passed / 4.04s | 90 passed / 4.90s |
| post-full（無選別wave終端全回帰） | **4364 passed / 10 subtests / 287.28s** | **4364 passed / 10 subtests / 363.93s** |

全GREEN報告にfailure/error/skipなし。各新設quick/旧変異selectorは30秒未満、param削減・skipなし。fullはPhase12固有の人承認済み待時間例外で30秒を超える。高速化・Nyquist準拠達成とはしない。VALIDATION draft/nyquist_compliant:falseを変更していない。

### Old mutation independent audit

`audit.json` と `audit.log` は旧7+3+3変異の全fault.xmlについて、failure有り・error/skip0・AssertionError・復元result.xmlとの同node集合・復元failure/error/skip0を照合。outer全GREENにより子終了1/復元終了0も既存assertで検証済み。M2は新4段anchorと置換先の最大長段を保持、M4/word-firstは新top入力で一意anchorを維持。旧parser anchor/3 targetsは不変更。

runtime-exclusionの故障JUnitは両版とも次の3名を含む:

- `test_exclude_parser[-\uff15-space---exclude]`
- `test_exclude_parser[-\uff15-space---e]`
- `test_exclude_parser[-\uff15-space---ex]`

global-negativeは各版既存4境界nodeが全角topの期待下限診断不一致でAssertionError。各版 `task2-old-parser-temp/**/fault.xml` に名前と失敗本文を保存。未発見anchorや子起動障害を故障検出として数えない。

### Collection / bytes / scope

- `312/314-pre-collect.log`: 各4265 node。
- `312/314-post-collect.log`: 各4364 node。版ごとの差集合でmissing=[]、added=99。版間の既存param名表示差を同一集合に混ぜない。
- 4対象の変更前bytesは `before/wordfreq/` と `before/tests/` に保存。
- `before/{state.json,config.json,REQUIREMENTS.md}` とcheckout保護対象のbytes一致を確認。初期untracked資料は保存・非stage。
- 実装commitの変更先は指定4ファイルのみ。tokenizer/sources/formatters/pyproject、承認要求・spec・設計・PLANは不変更。追加依存・install・永続field・ネットワークなし。
- `git diff --check` exit0、製品/試験のHEADとの差分0。公式 `check evaluation-scope --plan 12-01 --commits-only --raw` はresolved、当該2commitが現在ブランチから到達可能。

## Files Created/Modified

- `wordfreq/aggregator.py`: filter_max_lengthを追加。
- `wordfreq/__main__.py`: 登録、完全名限定、局所pending、下限、常時最大長配線。
- `tests/test_aggregator.py`: 純粋最大長契約。
- `tests/test_cli.py`: 新tracer/parser/validation/digitと旧spy/mutationの移行。
- `.planning/WINDOWS.md`: Rule1逸脱1件を公式SDKで記録しfixed。open_count=0、waived_count=0（継承security OPEN2とは別台帳）。
- 本SUMMARY、後続close-outのROADMAP/STATE。scratch証拠・runner/audit scriptsはEVIDENCEのみ、commitしない。

## Decisions Made

新規なし。最大長のhelp説明完成とAND/percent等の拡張試験は12-02、固定追加前比較と新8故障は12-03の責務。未実行planへ拡張しない。

## Deviations from Plan

**1. [Rule 1 - Bug] 4番目の既存identity spyも最大長段へ移行**

- Found during: Task12-01-01。
- Issue: 計画の3群以外にMinCountPipelineTestsがtop入力の直前Counter identityを検査しており、常時新Counterにより実AssertionError。
- Fix: 同じ最大長Noneコピーをspyし、top直前identity・内部/末尾の呼出し順を更新。実回数・出力期待値は維持。
- Files: tests/test_cli.py。
- Evidence: 312-extra-identity-red.xml、task1-Q1（追加selectorを含む両版37 passed / 4 subtests）、両版全回帰。
- Commit: b26dd9e。追加修正1回、建築変更なし。

Total: task-caused auto-fix1件。無関係な既存欠陥修正・削除・skip・oracle弱化なし。

## Issues Encountered

- 最初のbackground呼出しはEVIDENCE環境が渡らず `/run.py` 不在で起動しなかった。試験結果とは数えず、明示的なEVIDENCE絶対値で再起動して全指定試験を実行した。
- runtimeはterminal heartbeat/notifyをサポートしないと返したため、process_manageで実行継続と完了を確認。wait窓終了を試験失敗へ置換していない。
- 検証skill追加読込は実行パートのallow-listで拒否された。既読のrole・execute-plan・checkpoints・tddと実tool証拠で検証を継続した。
- 桁数上限は両版有限のまま。設定解除・install・認証操作なし。task2初回のtest-local診断訂正は上記TDD欄に記録。

## Flags / Acceptance Boundary

REQ-22/23/24は各 `category=unclassified,status=unresolved,verification=null,resolution=null,reason=null,probe="unclassified — review manually",flagged=true` のまま。resolved0/unresolved3、auto-resolve/backstop化なし。requirements-completedは意図的に空（本planの禁止を優先）、requirements.mark-completeは呼ばない。

prohibition「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」はunresolved、下流unverified/flaggedのまま。Phase06/07/08/09のhuman_needed・unknown・禁止flag、T-06-04/T-06-07 low OPEN2、No accepted risksを保持。技術試験合格は人の受入・利用者成果・全Python/OS保証ではない。

## User Setup Required

なし。

## Next Phase Readiness

12-01担当の2taskのみ技術確認済み。12-02/12-03、独立phase検証・review・受入・Kanban完了は未実行で親担当。phase.complete、次phase進行、push/PR/mergeなし。

## Self-Check: PASSED

指定4filesと証拠が存在、当該2commitはHEADの祖先、両版full4364/10subtests・failure/error/skip0、旧node欠落0、旧変異同node復元、保護3filesのbytes維持、変更scope・diff-checkを実確認。目標を妨げるstub/TODO・計画外trust boundary追加なし。SUMMARYは書込み直後に公式SDKでcommitし、その後ROADMAP→STATEの順でclose-outする。
