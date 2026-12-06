---
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
plan: "03"
subsystem: testing
tags: [python, exclusion, percent, compatibility, mutation-testing]
requires:
  - phase: 07-02
    provides: 除外API・共通pipeline・局所parser・help
provides:
  - 除外後かつ両下限/top前の分母とtop後表示順の固定oracle
  - 分母0・無除外互換の全直積・cold-copy入力不変の実CLI回帰
  - 初回GREENの接合を検出する5故障と復元GREEN
affects: []
actuals:
  tokens: 4095
  tasks: 2
  commits: 2
plan_head_before: e750448b252909cdf64b26c99eb49580c637b40e
plan_head_after: 1afff678fd2a9da2af20481b570f53b6f161b4b5
tech-stack:
  added: []
  patterns: [fixed-oracle, cold-copy-isolation, fault-copy-red-restored-green]
key-files:
  created: []
  modified: [tests/test_cli.py]
key-decisions:
  - D-17〜19の接合は既実現だったため製品を変更せず、固定oracleと隔離故障で回帰を固定した。
  - 技術GREENと人の明瞭性・受入・成果・未確認prohibitionsを分離し、requirements完了更新を行わない。
requirements-completed: []
requirements-covered: [REQ-14, REQ-16]
coverage:
  - id: D1
    description: 両形式66.67/37.50・頻度top後のword表示と単一pipelineのidentity
    requirement: REQ-16
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_integration_tracer", status: pass}
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_integration", status: pass}
      - {kind: integration, ref: "tests/test_cli.py#test_exclude_pipeline", status: pass}
    human_judgment: false
  - id: D2
    description: 全除外・空・記号のみの正常空結果と無除外全直積互換
    requirement: REQ-14
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_percent", status: pass}
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_compatibility", status: pass}
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_compatibility_large", status: pass}
    human_judgment: false
  - id: D3
    description: 入力bytes・隣接内容・cold製品repo状態の不変
    requirement: REQ-14
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_exclude_read_only", status: pass}
    human_judgment: false
  - id: D4
    description: 除外前分母・下限後分母・word先行top・空先行演算・既定除外の故障検出と復元
    verification:
      - {kind: integration, ref: "tests/test_cli.py#test_exclude_integration_mutations", status: pass}
      - {kind: integration, ref: "tests/test_cli.py#test_exclude_regression_mutations", status: pass}
    human_judgment: false
  - id: D5
    description: helpの明瞭性・受理と一致の区別・エラー修正の理解・人の受入と利用者成果
    verification: []
    human_judgment: true
    rationale: 自動試験は人の理解と実利用成果を実証しない。Phase01/02/04/06と全未確認prohibitionsの判断を保持する。
duration: 13min 30s
completed: 2026-12-06
status: complete
---

# Phase 07 Plan 03: 除外と既存表示機能の接合・互換回帰 Summary

**既実現の除外後分母・上位後整列を両形式の固定値で確認し、無除外1296組合せ、分母0、入力不変、隔離5故障の回帰を追加した。製品コードの変更なし。**

## Performance

- Started: 2026-12-06T17:05:41Z
- Verification completed: 2026-12-06T17:19:11Z（実行環境UTC）
- Duration: 810秒（13分30秒）、2/2 tasks、試験1ファイル。
- 永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-07-03`から上記base/afterの`git rev-list --count`を実測して2 commits。SUMMARYと後続tracking commitは計測区間外。
- 実現diff16378文字のchars/4切上げ=4095。会話token数ではない。estimate34000と同じdiff尺度。

## Accomplishments

- `a a a b b c`のa除外/top1/percentはtext `2\tb\t66.67%\n`、JSONのpercent文字列`66.67`。両下限併用では残存分母8、zebra:3/37.50。ccとdも分母に残す。
- `a a a z z z z b b c`のa除外/top2/wordはb:2,z:4。word順で全候補からtopを選ぶ誤りを検出する。
- pipeline spyはnormalize/count/exclude各1回、新Counterをtotalとmin-countへ同一identityで受渡し、min-count→min-length→top→sort→formatter、元Counter不変と同じpairsを確認。percentなしはtotal未呼出し・formatter keywordなし。既存無除外spyの分母12・出力は無変更。
- 全除外/空/空白記号のtext0バイト・JSON[]改行、stderr空/exit0、無除外/absent/重複absentの全直積、既定10とtop20、入力/隣接/cold repo不変を固定した。

## Task Commits

| Task | Commit | Outcome |
|---|---|---|
| 07-03-01 | `e0216d6845e678c07ae81fe9248d09ca9547df7a` | 両形式tracer・固定接合oracle・pipeline spy・隔離3故障 |
| 07-03-02 | `1afff678fd2a9da2af20481b570f53b6f161b4b5` | 分母0・全互換直積・read-only・隔離2故障 |

通常hook、個別stage、供給root pinと許可branch `argonauts/line/r-b97b2e06`、SEQUENTIAL=true。削除なし。

## TDD Gate Compliance

- 初回tracerは **2 passed / 0.53s**。07-01の配線で既実現だった。製品の実装前REDや新規機能実装を捏造しない。
- 拡張前にscratchコピーだけで除外前分母へ故障投入し、tracerの予定assertionが両形式で失敗、元コード復元で両形式GREEN。外側試験 **1 passed / 2.87s**。
- task1拡張も初回GREEN。指定3故障は **3 passed / 6.02s**。task2代表も初回GREENであり、指定2故障を別に **2 passed / 5.79s**。
- 全終端で5故障を個別再実行した。JUnitを解析して故障側exit1・assertion failureあり・errorなし、復元側exit0を恒久試験が要求する。semantic assessment: 狙ったstdout/exitのassertionが壊れ、収集/import/fixture故障ではない。unmodified fault.xml/result.xmlとfault.log/restored.logは各pytest scratch内のみ。
- 製品を変更しない回帰専用のためtest commit2件。feat/fix/REFACTOR commitなし。TDD_MODE=falseかつplanの既実現GREEN特例を適用し、通常の実装前RED→製品GREEN履歴としては報告しない。

## Verification Results

全pytestは`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider`、basetempは`$TMPDIR`配下。CLI/full終端は-kなし・skip/deselectなしでwave_terminalを全実行。JUnit保存の追加option以外はplan指定コマンドに従う。

| Gate / scope | Actual result |
|---|---|
| task1指定3 selector、`-k 'not wave_terminal'` / `07-03-integration` | 10 passed / 0.54s（型narrowing追加後再実行0.97s） |
| task1既存focused4 selector / `07-revision-pipeline` | 7 passed / 0.50s |
| task1 commit後tracer feedback | 10 passed / 0.86s + 既存7 passed / 0.44s |
| task2指定3 selector、`-k 'not wave_terminal'` / `07-03-regression` | 22 passed、1322 deselected / 1.99s |
| task2既存focused4 selector / `07-revision-pipeline` | 7 passed / 0.57s |
| 必須終端 `-q tests/test_cli.py` / `r-bf01ce20-cli` | **3365 passed、6 subtests passed / 266.65s** |
| 必須終端 `-q .` / `r-bf01ce20-baseline` | **3428 passed、10 subtests passed / 239.77s** |
| `PYTHONPYCACHEPREFIX="$TMPDIR/07-03-pycache" python3 -m py_compile wordfreq/*.py tests/*.py` | exit0 |
| scratch自己検査script + `git diff --check` | exit0 |

task1新規0.54秒+既存0.50秒、task2新規1.99秒+既存0.57秒。新規20秒/合計30秒以内。長時間の全直積と故障コピーはwave側へ分離し、省略していない。

### Collection guards / coverage ledger

| Selector | task代表実行 | 両終端それぞれの全実行 |
|---|---:|---:|
| test_exclude_integration_tracer | 2 | 2 |
| test_exclude_integration | 4 | 4 |
| test_exclude_pipeline | 4 | 4 |
| test_exclude_percent | 12 | 36 |
| test_exclude_compatibility | 6 | 1296 |
| test_exclude_compatibility_large | waveのみ | 12 |
| test_exclude_read_only | 4 | 12 |
| test_exclude_integration_mutations | waveのみ | 3 |
| test_exclude_regression_mutations | waveのみ | 2 |

指定minimum2/1/1/1/1/1は代表・全実行とも充足。互換1296件は除外3条件×top4条件×min-count3条件（省略/1/2）×min-length3条件（省略/1/3）×sort3条件×percent2条件×形式2条件。固定候補表と標準json直列化だけをoracleに使い、製品selector/formatterを期待値へ流用しない。ループで全直積を単一試験に隠さずparameterとして収集する。

### Fault-copy evidence

| 故障 | 各終端のassertion RED件数 | 復元GREEN件数 |
|---|---:|---:|
| 除外前分母 | 2 | 2 |
| 両下限後分母 | 2 | 4 |
| 全候補word順のtop | 4 | 4 |
| 空結果への先行割合演算 | 6 | 12 |
| absent/指定なしを既定除外へ変更 | 6 | 6 |

旧07-01の4故障、07-02の3故障も両終端で再実行。自己検査で各終端12個のfault.xml実体、assertion RED/errorなし、復元GREENを照合した。本物製品treeに故障を入れていない。

## Normative Scenario Coverage

27 Scenarioすべてが今回のCLI/full終端に含まれる。先行計画の成功を今回結果と混同せず、既存恒久試験も今回再実行した。

| spec Scenario行 | 恒久selector / case |
|---|---|
| 15,19,23,27,31,35,45,55,59 | test_exclude_outputsのS15/S19/S23/S27/S31/S35/S45/S55/S59、tracer |
| 69,73 | test_exclude_errors（入力取得/復号、top0/-1、除外有無） |
| 83,121,135 | test_exclude_help（全意味・2語例・幅20/40/80・完全形推奨） |
| 87,95,99,107,111,131 | test_exclude_parser（全12値・等号/空白・完全形/e/ex） |
| 91,103 | test_exclude_diagnostic_order（値欠落/filename消費を区別） |
| 139 | test_exclude_legacy_parser_boundaries（t/f併用） |
| 149 | test_exclude_integration（top集合b,z、表示のみ整列） |
| 160 | test_exclude_integration_tracer（両形式66.67） |
| 165,170 | test_exclude_percent（全除外/空/記号、percent有無・全sort・両形式） |

## Files Created/Modified

- `tests/test_cli.py`のみ291行追加。既存全test function/classのASTはbaseと同一。
- 本SUMMARYと後続STATE/ROADMAPは実行metadata。scratch script/XML/logはcommitしない。
- 製品全体、filter/sort/percent/parser/min本体、formatters/sources/pyproject、承認済みPRD/spec/designとopenspecは無変更。REQUIREMENTS/config/state.jsonの既存dirtyと未追跡成果物はstageしない。

## Decisions Made

D-17〜19の既決接合を適用。公開契約の追加・再設計・旧文書訂正なし。`requirements-completed: []`は依頼の完了更新禁止を優先し、plan IDsを`requirements-covered`へ保存。人の受入を自動成功へ置換しない。

## Deviations from Plan

None - plan executed exactly as written. 既実現GREEN特例に従い製品変更なし。故障証拠は指定scratchだけを使い、通常の.gs d証拠ディレクトリは作成しない。

## Issues Encountered

- 複雑なshell guard/commit一括commandが実行ポリシーで拒否された。設定変更・hook迂回はせず、単純なroot/branch guard付きcommandに分離して成功。
- 新規pipelineのSystemExit codeに型診断が出たため、既存方式同様の整数assertionを追加し再実行GREEN。
- 自己検査のfault.xml globがpytestの切り詰めたディレクトリ名を拾えず失敗。全直下fault.xmlを実体pathで重複排除する自己検査だけを訂正し、両終端の全12故障を照合成功。製品/恒久試験の失敗ではない。

## Known Stubs / Security

新規TODO/FIXME/placeholder/skipなし、全verify実行済み。T-07-06は固定oracle/identity/故障、T-07-07は全理由分母0、T-07-08はcold-copy bytes/隣接/git状態で検査。T-07-09の全読込み/大量入力限界は保持し新たな性能保証をしない。T-07-SCはinstallなし・依存宣言無変更。通信・認証・永続保存の新規surfaceなし。ローカル観測は外部送信不存在の包括的動的証明やASVS認証ではない。

## Human Judgments / Exact Unresolved States

| Source | 原文 / identifier | State |
|---|---|---|
| 07-01 assumption | REQ-14 | category=unclassified, status=unresolved, verification=null, flagged=true |
| 07-02 assumption | REQ-15 | category=unclassified, status=unresolved, verification=null, flagged=true |
| 07-03 assumption | REQ-16 | category=unclassified, status=unresolved, verification=null, flagged=true |
| 07-01 prohibition | 除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。 | status=unresolved / flagged-unverified |
| 07-02 prohibition | helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。 | status=unresolved / flagged-unverified |
| 07-03 prohibition | 自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。 | status=unresolved / flagged-unverified |

descriptor-less禁止3件・分類不能edge3件を未検証のまま親へ渡す。A1は既存resolved/flagged=falseのまま。Phase01/02/04/06のhuman_neededと未確認prohibitions、Phase06の人確認3項目とprohibitions2件、既存low security2件の判断は保持する。06-UAT.mdは機械上pass3件と記す一方、本文40行は人判断未実施と明記する。この不整合を承認済み扱いへ修正しない。helpの明瞭性・受理と一致・修正方法の理解、実利用価値・成果、別OS/Python、性能、stdout失敗保証は未検証。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

07-03の2 taskと必須終端は完了。親の独立検証・phase.complete・人の受入は未実施。board taskを閉じず、push/PR/merge・次phase/milestone・branch作成/切替なし。

## Self-Check: PASSED

- 両task commitは現branchから到達可能。installed evaluation-scopeはresolved/plan-subjects、2 commits、unreachableなし。
- ledger base/after/countとdiff tokensを実測。既存全test function/classはAST同一、製品/承認文書はbyte-identical。
- JUnitで各selectorの最低件数、1296全直積、全sort/percent/read-only、指定5+旧7故障と復元、skip/error/failureなしを両終端で照合。
- py_compile、git diff --check exit0。SUMMARYの存在とcommitは直後のatomic close-outで検査する。
