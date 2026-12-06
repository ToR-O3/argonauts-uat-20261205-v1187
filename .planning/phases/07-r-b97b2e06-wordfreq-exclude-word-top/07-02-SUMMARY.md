---
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
plan: "02"
subsystem: cli
tags: [python, argparse, exclusion, help, tdd]
requires:
  - phase: 07-01
    provides: 値全体正規化・非破壊除外と既存CLI共通経路
provides:
  - 除外actionだけに限定したASCII負数形分類と既存診断順の保存
  - 3幅でトークンを分割しない入力不要の除外help
  - 実CLI・no-read・raw値・再利用・隔離故障と復元の恒久試験
affects: [07-03]
actuals:
  tokens: 5129
  tasks: 2
  commits: 4
plan_head_before: 44bed83bd73b89cafd166d3b138e7e34a5c1bd4e
plan_head_after: f6429229797c0394447ba58982f721abf4bf87b6
tech-stack:
  added: []
  patterns: [action-local-classification, scoped-parser-state, nonbreaking-help-tokens]
key-files:
  created: []
  modified: [wordfreq/__main__.py, tests/test_cli.py]
key-decisions:
  - A1研究の既存走査内分類hookを恒久化し、action同一性・finally復元・既存action消費時診断を維持した。
  - REQ-14/15は部分coverageと人の明瞭性判断を区別し、REQUIREMENTSの完了更新と既存dirty内容のstageを行わない。
requirements-completed: []
requirements-covered: [REQ-14, REQ-15]
coverage:
  - id: D1
    description: 除外だけのASCII負数形・等号・一意省略・値欠落と入力前検証
    requirement: REQ-14
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_parser_tracer
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_parser
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_exclude_errors
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_exclude_diagnostic_order
        status: pass
    human_judgment: false
  - id: D2
    description: 既存min完全名・負数raw値・診断優先順・parser再利用の保存
    requirement: REQ-14
    verification:
      - kind: integration
        ref: tests/test_cli.py#test_exclude_legacy_parser_boundaries
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_exclude_legacy_raw_numbers
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_exclude_raw_and_reuse
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_priority_pairs
        status: pass
    human_judgment: false
  - id: D3
    description: 入力不要helpの全意味要素・説明欄の例数・幅20/40/80の非分割
    requirement: REQ-15
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_help
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_exclude_parser_mutations
        status: pass
    human_judgment: false
  - id: D4
    description: helpの明瞭性と値の受理・実際の一致・エラー説明の理解
    requirement: REQ-15
    verification: []
    human_judgment: true
    rationale: 意味要素の自動検査は人の理解・明瞭性・禁止事項の受入判断を実証しない。未確認を保持する。
duration: 11min 33s
completed: 2026-12-06
status: complete
---

# Phase 07 Plan 02: 除外限定parserと狭幅help Summary

**既存argparse走査内で除外値だけをASCII文法に限定し、旧負数文法・診断順を保ったまま、全意味要素と非分割例を入力不要helpへ追加した。**

## Performance

- Started: 2026-12-06T16:47:13Z
- Verification completed: 2026-12-06T16:58:46Z（実行環境UTC）
- Duration: 693秒（11分33秒）、2/2 tasks、製品・試験2ファイル。
- 実現diffは`git diff plan_head_before plan_head_after`の20515文字。chars/4を切上げた5129であり、会話token数ではない。
- 永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-07-02` のbaseから`git rev-list --count base..HEAD`を実測して4 commits。SUMMARYと後続状態同期commitは計測区間外。

## Accomplishments

- `_parse_known_args`入口でpendingを初期化しfinallyで元へ戻す。`_parse_optional`は既存super解決を先行し、等号明示値なしの一意な除外action直後だけ、未知option/位置引数候補をASCII fullmatchでA/O分類する。raw値・実在option・曖昧候補を保持し、値欠落は既存action消費時に診断する。
- `--exclude`/`--e`/`--ex` × 全12列挙値 × 空白/等号の72件を実CLIで固定。独立argv走査・書換え・再parse・全体negative matcher変更・parse後一括検証なし。
- `ExclusionHelpFormatter`は既存help構造を維持し、説明のtextwrapで`break_long_words=False, break_on_hyphens=False`を明示。既存min/sort/percentのhelp本文と`%%`を保存。
- helpは繰返し、casefold値全体完全一致、非分割/非trim、NFC/NFD非同一視、結合文字の既存語境界、等号受理と一致の区別、ASCII負数形、-word/-5、一意省略と完全形推奨を説明する。2語例は説明欄に1個。

## Task Commits

| Task | Commit | Outcome |
|---|---|---|
| 07-02-01 RED | `1961521977906abe2a6bb8f5878845e3b31c4206` | 負数形2件の実CLI tracer先行 |
| 07-02-01 GREEN | `bb293902252345d65a6b956df0e697c1bf814081` | A1局所hook・境界/旧文法/入力前/故障試験 |
| 07-02-02 RED | `1813f64fcc1b7cdbf9b0f2d6121cf76c3621e553` | 3幅help意味・例数・非分割・no-read先行 |
| 07-02-02 GREEN | `f6429229797c0394447ba58982f721abf4bf87b6` | help formatter・説明・hyphen故障/復元 |

REFACTORは不要で追加commitなし。供給root pin、branch `argonauts/line/r-b97b2e06`、SEQUENTIAL=trueを検査。通常hook、個別stage、削除なし。

## TDD Gate Compliance

- task1 RED: `test_exclude_parser_tracer`は **1 failed, 1 passed / 0.32s**。reject-scientificの予定assertionで期待`(2, '')`に対し実測`(0, '1\t5\n1\tpear\n')`。収集/import/fixture失敗ではない。ASCII -5は既存GREENでありREDを捏造しない。
- task1 最小GREEN: tracer **2 passed / 0.20s**。その後に全列挙・旧文法等へ拡張。初回GREEN境界は製品を壊さずscratchコピーでruntime任せ/全体matcher ASCII化の故障と復元を証明した。
- task2 RED: `test_exclude_help`は **3 failed / 0.46s**。全幅とも説明欄の2語例が期待1個に対して0個となる予定assertion。各help本体は終了0、空stderr、no-readを通過した後の失敗。
- 未変更JUnit本文と実行command/exitCode/targetTest/targetFile/expected/actual/semanticAssessmentを`$TMPDIR/07-02-red-parser.json`と`07-02-red-help.json`に保存。installed `check tdd-red-evidence`が両対象を **RED_EVIDENCE_OK** と判定し、対象の予定assertion失敗も意味確認した。対応xml/logは同じscratch配下のみ。
- task2 GREEN: **3 passed / 0.33s**。hyphen分割有効化の隔離故障も **1 passed / 1.85s**（内部fault REDと復元GREENを要求）。

## Verification Results

全pytestは`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider`、basetempは`$TMPDIR`内。下表のCLI/fullはフィルタなしでwave_terminalを含む全件を実行した。0件・skip・selector欠落なし。

| Gate / scope | Actual result |
|---|---|
| task1 指定4 selector + `-k 'not wave_terminal'` / `07-02-parser` | **88 passed / 4.74s** |
| diagnostic_order / ambiguous_fixture / min_exact_names / raw_and_reuse / legacy_raw_numbers / `07-02-parser-extra` | **172 passed / 2.01s** |
| 既存H回帰 / `07-revision-parser` | **111 passed / 5.19s** |
| task1隔離runtime/global故障・復元 / `07-02-parser-faults` | **2 passed / 2.99s** |
| task1 commit後tracer feedback再実行 | **88 passed / 4.69s + 111 passed / 5.30s** |
| task2 `test_exclude_help -k 'not wave_terminal'` / `07-02-help` | **3 passed / 0.33s** |
| task2既存H回帰 / `07-revision-parser` | **111 passed / 5.75s** |
| task2隔離hyphen故障・復元 / `07-02-help-fault` | **1 passed / 1.85s** |
| 必須終端 `-q tests/test_cli.py` / `r-bf01ce20-cli` | **1994 passed, 6 subtests passed / 126.07s** |
| 必須終端 `-q .` / `r-bf01ce20-baseline` | **2057 passed, 10 subtests passed / 124.21s** |
| `PYTHONPYCACHEPREFIX="$TMPDIR/07-02-pycache" python3 -m py_compile wordfreq/*.py tests/*.py` | **exit0** |

task1新規feedbackは4.74+2.01秒、既存Hは5.19秒。task2は0.33+5.75秒。各新規20秒/合計30秒予算内。重い順序直積と故障はwave_terminalへ分離し、全終端で必ず実行。研究852 checksを製品GREENの代わりにはしていない。

### Collection / coverage ledger

| Permanent selector | Collected and executed | Coverage |
|---|---:|---|
| test_exclude_parser_tracer | 2 | -5受理、-1e3拒否の実CLI |
| test_exclude_parser | 72 | 12値 × 空白/等号 × 完全形/e/ex、拒否時no-read |
| test_exclude_errors | 10 | top0/-1とmissing/invalid-UTF8/directory、除外有無 |
| test_exclude_legacy_parser_boundaries | 4 | t/f、旧負数下限診断、--以後の先頭ハイフンfilename |
| test_exclude_diagnostic_order | 16 | 欠落/filename消費/help/型/下限の順序 |
| test_exclude_ambiguous_fixture | 2 | 試験内だけの--extraとe/ex曖昧診断 |
| test_exclude_min_exact_names | 26 | 両minの全短縮prefixを空白/等号で拒否 |
| test_exclude_raw_and_reuse | 14 | 非分割/空/Unicode値raw保持、append、例外後再利用 |
| test_exclude_legacy_raw_numbers | 114 | 19表記 × 3旧数値option × 2構文、除外有無のraw/解析/診断一致 |
| test_exclude_priority_pairs | 192 | 8×8順序直積 × 3除外構文、実CLI + main no-read |
| test_exclude_help | 3 | COLUMNS20/40/80、説明欄意味・例数・生トークン・env継承 |
| test_exclude_parser_mutations | 3 | runtime/global/hyphenの故障RED→復元GREEN |

指定minimum 2/1/1/1/3に対し実数2/72/10/4/3。JUnitを解析して完全一致を確認した。規範specの69–75、83–113、121–141行に対応するparser/help/errorのScenarioを覆う。07-01の機能oracleと旧試験はAST同一で保存。

### Fault-copy evidence

両wave gateで3故障を各々実行。scratchの`test_exclude_parser_mutations_0/1/2`にはfault.xml・fault.log・復元result.xml・restored.logがある。runtime任せはassertion失敗1件、全体matcher制限は4件、hyphen分割は2件を実測。いずれもerrorなし・exit1、元コード復元後は同じselectorでexit0。旧07-01の4故障もCLI/fullの全件で再実行した。製品treeへの故障投入はない。

## Files Created/Modified

- `wordfreq/__main__.py`: 局所parser hook2個、formatter、除外help。既存`main`・ascii_integer・min完全名hook・既存min/sort/percent定義はAST同一。
- `tests/test_cli.py`: 上記恒久試験のみ追加。元の全test function/classはAST同一。
- 本SUMMARY、後続のSTATE/ROADMAPは実行記録。REQUIREMENTS/config/state.jsonの既存dirty内容と未追跡成果物をstageしない。

## Decisions Made / Partial Requirements

A1の採用方式をそのまま実装した。D-01〜19、承認済み公開文法・文書、既存両下限/sort/percent本体は変更しない。`requirements.ready-ids`はREQ-14をblocked、REQ-15をreadyと返したが、人の明瞭性と共有残作業を完了扱いにしないためmark-completeを実行していない。`requirements-completed: []`は依頼の未完了/人受入禁止を優先し、plan IDsは`requirements-covered`へ保存。

## Deviations from Plan

None - plan executed exactly as written. RED/GREEN証拠の保存先は依頼指定のscratchのみ。通常の`.gsd/tdd-evidence`は作らず、scratchをcwdとしてinstalled classifierへ未変更recordを渡した。

## Issues Encountered

- inline `python3 -c`自己検査が実行ポリシーで拒否されたため、設定は変えずscratchの明示scriptで同じ読取り検査を実行した。
- 自己検査のfault.xml globはpytestの`current` symlinkも数えたため、実体pathで重複排除して再検査成功。製品・恒久試験の失敗ではない。
- verification-before-completion skill読込と新規skill保存はexecute-phaseの許可範囲外として拒否。追加skill/設定は変えず既読executor/planの検証契約を適用した。

## Known Stubs / Security

TODO/FIXME/placeholder、新規skip、未実行verifyなし。T-07-03は入力前no-read/終了/空stdout、T-07-04は局所ASCII分類と旧負数回帰、T-07-05はenv継承/幅別help、T-07-SCはinstallなし/依存無変更で対応。新規通信・認証・永続化・入力書換え・秘密の取扱いは追加なし。ASVS認証や未測定OS/Python互換性は主張しない。

## Human Judgments / Unresolved States

REQ-15のunclassified/flagged assumption、helpが受理値と一致語を混同させずcasefoldをNFC/NFD同一視・自然言語同義語判定と説明しないというprohibitionは、技術要素を検査したが**人の確認はunresolved/unverifiedのまま**。人の明瞭性・エラー理解・利用者成果の受入は主張しない。Phase06 human_needed、UAT3項目pending、prohibitions2件と既存low security2件の判断も維持する。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

07-02のみ実行。07-03、親の独立検証・phase.completeは未実施。board taskを閉じず、push/PR/merge・次phase/milestone・他カード操作なし。

## Self-Check: PASSED

- 4 task commitsは現branchから到達可能。installed evaluation-scopeはresolved / plan-subjects / 4 commits / unreachableなし。
- 実現diffはCLIとtestsの2ファイルだけ。ledger base/after/countを実測。
- AST検査でascii_integer/main/min完全名hook、既存min/sort/percent引数定義（helpと%%含む）、既存全test function/class不変。
- JUnitで全selector最低数、help全3幅、wave_terminal直積192件・新故障3件・旧故障4件の両終端実行、skip/error/failureなしを検査。
- 指定3故障のassertion REDと復元GREENの保存済みXMLを両終端で照合。py_compile exit0、git diff --check exit0。
- 本ファイルの存在とcommitは直後のatomic close-outで検査する。
