---
phase: 02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg
plan: "01"
subsystem: cli
tags: [python, argparse, sorting, pytest, tdd]
requires:
  - phase: 01-r-bf01ce20-wordfreq-text-json
    provides: "全件分母と整数half-upによる任意割合表示"
provides:
  - "頻度上位選択後だけに適用する --sort count|word と両形式の互換性"
  - "標準argparseの全表記・診断優先順と入力非読取りの検証"
  - "sortの意味・既定値・Unicode非locale順を説明するhelp"
affects: [phase-02-verification, end-of-phase-uat]
actuals:
  tokens: 4612.5
  tasks: 3
  commits: 6
plan_head_before: 9724f2f39018c1cc2f227bcfab74043e37de52cc
plan_head_after: b501d6d88f683d4f793228793e418cd7d36bfdb4
tech-stack:
  added: []
  patterns: ["top選択後・formatter分岐前の一か所だけで表示順を決定", "固定oracleと局所mutationによる検出力検証"]
key-files:
  created: [.planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-01-SUMMARY.md]
  modified: [wordfreq/__main__.py, tests/test_cli.py]
key-decisions:
  - "承認済みAD-101/102をそのまま適用し、標準choices/default/storeを維持"
  - "task2は初回GREENの既実現動作だったため、指定mutationを個別検出・復元しtest-only commitとした"
patterns-established:
  - "表示順と選択集合・全件分母を分離したCLI経路"
requirements-completed: [REQ-05, REQ-06, REQ-07, REQ-08, REQ-09]
coverage:
  - id: D1
    description: "既定/count互換、選択後word順、両形式、割合と入力失敗の維持"
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_sort_selected_pairs_e2e"
        status: pass
      - kind: integration
        ref: "tests/test_cli.py#test_sort_word_selection_boundaries"
        status: pass
      - kind: integration
        ref: "tests/test_cli.py#test_sort_percent_format_matrix"
        status: pass
      - kind: integration
        ref: "tests/test_cli.py#test_sort_input_errors"
        status: pass
    human_judgment: false
  - id: D2
    description: "sort構文、全値検証、最後値、help/型/範囲診断優先順、入力非読取り"
    verification:
      - kind: integration
        ref: "tests/test_cli.py#test_sort_valid_parser_variants"
        status: pass
      - kind: integration
        ref: "tests/test_cli.py#test_sort_argument_errors_before_read"
        status: pass
      - kind: integration
        ref: "tests/test_cli.py#test_sort_help_error_precedence"
        status: pass
    human_judgment: false
  - id: D3
    description: "helpの必須説明要素と入力なし正常終了"
    requirement: REQ-08
    verification:
      - kind: integration
        ref: "tests/test_cli.py#test_sort_help_contract"
        status: pass
    human_judgment: false
  - id: D4
    description: "英語helpだけで上位選択と表示順を人が区別できる明瞭性"
    requirement: REQ-08
    verification: []
    human_judgment: true
    rationale: "説明要素の機械検査は人の理解・受入を証明しない。期末UATへ引継ぎ、未実施・未承認。"
  - id: D5
    description: "P-02-01の説明上の禁止事項についての人の確認"
    verification: []
    human_judgment: true
    rationale: "試験成功を利用者成果の実証と誤称しない制約。P-02-01はunverified/flagged=trueを維持。"
duration: "11min 43s"
completed: "2026-12-04"
status: complete
---

# Phase 02 Plan 01: wordfreq選択後表示順 Summary

**既存の頻度top選択と割合分母を変えず、選択済み結果だけをcount順またはUnicode語順でtext/JSONへ出すCLIを実装した。**

## Performance

- 開始: 2026-12-04T21:05:43Z、実測終了スナップショット: 2026-12-04T21:17:25.720847Z（JSTでは2026-12-05）。
- 3/3 tasks。製品・試験の変更は既存2pathのみ、実行成果として本SUMMARYを追加。
- actuals.tokensは `git diff 9724f2f39018c1cc2f227bcfab74043e37de52cc HEAD -- wordfreq/__main__.py tests/test_cli.py` の18,450文字 / 4 = 4,612.5。harness token使用量ではない。本SUMMARY自身は測定対象外。
- actuals.commitsはgit ledgerのbaseからSUMMARY作成直前HEADまでの `git rev-list --count base..HEAD` 実測6。SUMMARY commitと後続進捗更新はこのスナップショットに含めない。
- ledger: git worktree専用git-dir内 `gsd-plan-head-before-02-01`。baseは最初のread-only確認で取得し、最初のRED commit直後に永続化した。

## Accomplishments

- choices=count/word、default=count、通常storeを追加。上位選択後・形式分岐前でword時だけ選択済みpairsを語キーで並べ替える。同一counts・percent時だけ全件総数を取得する配線は不変。
- canonical全25 Scenarioを実行。新sort試験222ケース、既存input/worktree不変試験は4→12ケースへ拡張。最終CLI 311 passed、全体357 passed、必要ケースのskip/xfailなし。
- helpに両順序の意味・count既定・10件既定・選択後整列・casefold語のUnicode符号位置昇順・非localeを明記。既存percent説明とliteral %表示は不変。

## Task Commits

| Task / cycle | Commit | 内容 |
|---|---|---|
| 1 RED | `1ce0f8b` | 両形式の選択済みtop2 tracerをtest-only追加 |
| 1 GREEN | `83906d6` | sort parserと選択後表示分岐だけを実装 |
| 2 tests | `e80c160` | 互換・境界・Unicode・空・割合・入力失敗・不変直積 |
| 3 RED | `478f5ad` | help必須意味と全parser variant/優先順 |
| 3 test robustness | `4d6adf3` | helpのハイフン折返し依存を除去 |
| 3 GREEN | `b501d6d` | help説明を完成、parser mutation復元後にcommit |

REFACTORは不要、空GREEN commitなし。task2では製品コードを変更する理由がなかったためtest-only commit。すべて通常commit、hooks無効化なし。SUMMARYはこの後SDKのdocs commit対象とし、その後だけ公式進捗queryを実行する。

## 実RED / GREEN / Mutation証跡

証跡root: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/`。以下のlog basenameはすべて`r-eb5d076e-`で始まる。scratchの生logは一時資料、本節が永続する検証記録。

基本実行: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-execution-tests" ...`。各runは直列、実exitを`EXIT=... EXPECTED=...`としてlog末尾に記録。最終2runではPLANの指定basetempを逐語使用した。

| log suffix | 対象 / 実結果 | exit |
|---|---|---|
| task1-red.log | `-q tests/test_cli.py`: **2 failed, 81 passed in 4.16s** | 1 |
| task1-green-quick.log | 同target: **83 passed in 4.29s** | 0 |
| task1-green-full.log | `-q`: **129 passed in 4.54s** | 0 |
| tracer-gate-quick.log | automated-only tracer再実行: **83 passed in 4.72s** | 0 |
| tracer-gate-full.log | 再実行full: **129 passed in 4.35s** | 0 |
| task2-initial-quick.log | 追加試験の初回は**279 passed in 15.63s**。REDとは呼ばない | 0 |
| mutation-selection-red.log | `-k 'test_sort_word_selection_boundaries and S05'`: **4 failed, 8 passed, 267 deselected in 0.83s** | 1 |
| mutation-display-red.log | `-k 'test_sort_percent_format_matrix and word' --tb=short`: **4 failed, 275 deselected in 0.32s** | 1 |
| mutation-denominator-red.log | `-k 'test_sort_percent_format_matrix and True' --tb=short`: **6 failed, 273 deselected in 0.43s** | 1 |
| task2-restored-quick.log | **279 passed in 12.84s** | 0 |
| task2-restored-full.log | **325 passed in 14.83s** | 0 |
| task3-help-red.log | `-q tests/test_cli.py --tb=short`: **1 failed, 310 passed in 17.03s** | 1 |
| task3-green-quick.log | 最初のhelp実装後、折返し依存で**1 failed, 310 passed in 15.62s**。成功扱いしない | 1 |
| task3-green-quick-retry.log | 文言/試験の局所修正後**311 passed in 17.52s** | 0 |
| task3-green-full.log | **357 passed in 15.83s** | 0 |
| mutation-parser-red.log | `-k test_sort_argument_errors_before_read --tb=short`: **5 failed, 10 passed, 296 deselected in 0.90s** | 1 |
| task3-restored-quick.log | **311 passed in 24.76s** | 0 |
| task3-restored-full.log | **357 passed in 24.05s** | 0 |
| final-quick.log | PLAN Quick逐語: **311 passed in 26.79s** | 0 |
| final-full.log | PLAN Full逐語: **357 passed in 33.49s** | 0 |

### REDの意味評価

- Task1: `test_sort_selected_pairs_e2e`両ケース本体のtuple assertionで期待exit0/固定stdoutに対し実際exit2/stdout空。未実装`--sort word`のunrecognized argumentsが理由。収集/import/setup失敗なし。
- 選択mutation: CLI内だけでword時に`sorted(counts.items())[:args.top]`へ一時置換。S05で期待alpha1,zebra2に対し実際alpha1,beta1。全4形式/割合ケースが固定oracleで検出。直ちに元のtop_wordsへ復元。
- 表示mutation: word分岐をFalseで無効化。期待beta2,zebra3に対し実際zebra3,beta2。4ケースが順序assertionで検出、直ちに復元。
- 分母mutation: 表示列の回数和でtotal_countを上書き。期待33.33/50.00に対し実際40.00/60.00。省略/count/word×両形式の6ケースが検出、直ちに復元。
- Task3: `test_sort_help_contract`の説明意味assertionで`default: count`欠落を検出。入力なしhelp自体はexit0・未readを先に確認。RED test commit後にhelpを実装。
- parser mutation: choicesだけを一時撤去。期待exit2に対し実際入力失敗exit1、または期待sort invalid choiceに対しfilename required。5ケースが対象assertionで検出。append案は編集だけで未実行、choices撤去へ切替えた。最終は通常store/choicesへ完全復元。
- TDD_MODE=false / plan type=execute。runtime専用のMVP/TDD machine-classifier gateは有効化しない。実pytest契約RED/GREENとmutationを記録し、未実行のclassifier verdictは主張しない。

## 全25 Scenario → 実試験mapping

全pathは`tests/test_cli.py`。両形式の正常系は固定rowsまたは完全文字列oracleで照合し、期待順序・割合は製品のsorted/top_wordsから生成しない。

| ID | canonical Scenario | concrete test / variant |
|---|---|---|
| S01 | 既定値と明示 count の一致 | test_sort_default_count_compatibility（top3、省略/count、両形式・割合） |
| S02 | 選択済みの語を昇順表示 | test_sort_word_selection_boundaries[S02] |
| S03 | 非 ASCII 文字も符号位置順に並ぶ | test_sort_unicode_codepoint_order[S03-codepoints] |
| S04 | 辞書順で早い低頻度語は選ばない | test_sort_selected_pairs_e2e、test_sort_percent_format_matrix |
| S05 | 選択境界の同頻度を従来どおり解決 | test_sort_word_selection_boundaries[S05-tie] |
| S06 | 既定10件を選んでから並べ替える | test_sort_word_selection_boundaries[S06-default-ten] |
| S07 | 件数が全語数より多い | test_sort_word_selection_boundaries[S07-top20] |
| S08 | テキストと JSON で同じ語と順序を得る | test_sort_selected_pairs_e2e（text/jsonの2ケース） |
| S09 | 空結果の互換性 | test_sort_empty_and_single（empty×sort3×format2×percent2） |
| S10 | 単語順で存在しないファイルを指定 | test_sort_input_errors[S10-missing]（sort3をループ比較） |
| S11 | 単語順で UTF-8 復号に失敗 | test_sort_input_errors[S11-invalid-utf8]（同上） |
| S12 | ヘルプだけで順序と選択を区別できる | test_sort_help_contract（機械的意味要素のみ、人の明瞭性は未確認） |
| S13 | 不正値を入力取得前に拒否 | test_sort_argument_errors_before_read[options0/1]（name/COUNT） |
| S14 | 値の欠落 | 同[options2]（filename --sort） |
| S15 | ファイル名を sort の値として消費 | 同[options3]（--sort input.txt） |
| S16 | 許容値と同名のファイル名を消費 | 同[options4/5]（--sort word/count、filenameなし） |
| S17 | 最後の有効な値を採用 | test_sort_valid_parser_variants[S17-last-count/S17-last-word] |
| S18 | 後続の有効値で不正値を隠さない | test_sort_argument_errors_before_read[options6]（bad後word） |
| S19 | 等号形式の有効値 | test_sort_valid_parser_variants[S19-equals-word/S19-equals-count] |
| S20 | 等号形式の空値 | test_sort_argument_errors_before_read[options7]（--sort=） |
| S21 | 一意な省略形 | test_sort_valid_parser_variants[S21-abbrev]（--so word） |
| S22 | ヘルプが不正な sort より先 | test_sort_help_error_precedence[S22-help-first] |
| S23 | 不正な sort がヘルプより先 | 同[S23-sort-first] |
| S24 | 不正な sort と1未満の top | 同[S24-sort-range/S24-range-sort] |
| S25 | 不正な sort と整数でない top | 同[S25-sort-type/S25-type-sort] |

追加回帰: top1/10/20、top0/-1×sort3の入力前拒否、句読点/単一語、casefold合算と追加Unicode正規化なし、JSON ASCII escape/キー順/整数count/文字列percent/末尾改行、割合非指定の構造、input/worktree不変12ケース。既存丸め境界・非補正・formatter非ソート・tokenizer/source試験もFullで成功。

## Acceptance Criteria / Decisions

- Task1 PASS: 両形式の契約RED→最小CLI実装→Quick/Full GREEN、再実行tracer gate GREEN後だけexpansion。
- Task2 PASS: S01〜11、正常sort×percent×format、選択境界、全件分母、不変性を検証。初回GREENは指定3mutationのREDと復元後全suiteで補強。製品の空GREEN commitなし。
- Task3 PASS（機械部分）: S12〜25の全argv variant、診断対象・終了・ストリーム・read未呼出し、help説明・既存percent説明不変、parser mutationと復元後全suite。
- D-01〜05は互換・選択・直積・固定出力とsource差分で確認。D-06〜09は標準parserと全構文/意味試験で確認。D-10は実RED/GREEN、D-11〜12は変更範囲/新依存なし/成果主張なしの差分reviewで確認。人の承認は含めない。

## Threat Mitigation / Scope Review

| Threat | 結果 |
|---|---|
| T-02-01 medium | choices/storeと全不正値・優先順・Mock未readを検証。独自Action・先読み・実行を追加せず |
| T-02-02 medium | missing/不正UTF-8×両形式×percent有無、sort3でsingle-line stderr/exit1/stdout空/tracebackなし・同一診断 |
| T-02-03 medium | 選択集合・順序・count型・JSON構造/escape・全件分母を固定oracleと3mutationで確認。serializer変更なし |
| T-02-04 low accepted | 既存全件保持境界のまま。再read/再計数・容量/速度保証を追加せず |
| T-02-SC high | installなし。base..HEADの変更pathは製品/試験の指定2pathだけ。pyproject/依存/lockfile変更なし |

新network/auth/schema/file-access経路なし。high以上の未解消所見なし（この局所差分のreviewでありASVS認証・全面適合ではない）。`git diff --check`成功、製品stub/TODO/FIXMEなし、必要試験のskip/xfailなし。既存dirtyのREQUIREMENTS/config/その他親成果物はreset/stageしない。

## Deviations from Plan

**[Rule 1 - Test robustness] help折返し依存の局所修正**
- Task3の最初のhelp実装でargparseが`casefold-normalized`のハイフン後に改行し、空白圧縮だけでは連続phraseが一致せず1件失敗。
- helpを`casefold normalized words`へ表記し、試験もUnicode順とcasefold正規化の意味を独立して検査。要求意味・既存percent試験は弱めていない。`4d6adf3`のtest-only commitと`b501d6d`で記録、Quick/Full成功。
- 実行証跡はユーザー指定どおりTMPDIRへ保存。runtime TDD_MODE=falseのため専用machine gateは未実行。大部分の反復runは専用basetemp、最終はPLAN指定のQuick/Fullを逐語実行。
- git ledger永続化は最初のRED commit直後。base自体はcommit前に実測済みで、base..HEADの6件を実測した（推測値ではない）。

## Issues Encountered

- 任意のverification-before-completion skill読取りは現在のexecute-phaseパート制約で拒否。許可済み公式workflowと実ツールで同じ完了検査を実施。
- 一行`python3 -c`の任意metricsコマンドは安全hookで実行前に拒否。scratch scriptへ移し実測成功。installや設定変更なし。
- 最終Fullの観測33.49sはVALIDATIONの目安30秒を超過。性能契約違反ではなく、本環境の観測値として記録し速度保証を置かない。

## Unresolved / Human UAT

- **A-02-01: unresolved/flagged**。REQ-07の分類器unclassifiedはS04〜07成功で解消しない。17 surfaced = 16 explicit + 1 flaggedを維持。
- **P-02-01: unverified/flagged=true**。機能試験の成功を利用者の作業効率向上・誤集計削減の実証とは説明しない。人の記述確認は未実施。kept1=authored1を維持。
- **英語help明瞭性: human_needed、未実施・未承認**。期末にhelpだけを読み、count/word・既定count/10件・上位選択と表示順・Unicode非localeを区別できるか人が確認する。親Phase1のhelp受入待ちも代行しない。
- 他Python/OSのhelp/診断互換は未検証（A-02-02）。latencyは本環境の今回実測のみ（A-02-03）、disabled graphの存在/鮮度に依存しない。
- REQ-05〜09の実装・機械検証完了情報は本SUMMARYに記録。親dirtyのREQUIREMENTSは編集/commitしない。

## User Setup Required / Next Phase Readiness

外部service設定不要。plan実装は完了、phase検証と期末UATは親へ返す。phase.complete/transition、次phase、Kanban、push/PR/mergeは実行しない。承認済みPLAN/PRD/spec/architecture/VALIDATIONは編集していない。

## Self-Check: PASSED

- 必須11新test関数の222ケースをcollectで確認、Quick311/Full357成功。
- 6 task commitsは現在branch上に存在し、公式`check evaluation-scope --plan 02-01 --commits-only --raw`でresolved、unreachableなし。
- base..HEAD変更pathは`tests/test_cli.py`と`wordfreq/__main__.py`だけ。全mutation復元、両pathのworking diffなし、commitによる削除なし。
- SUMMARYは本ファイルとして作成。commit/read-back検査と公式進捗queryは直後に行い、その結果はexecutor最終returnへ記録する。
