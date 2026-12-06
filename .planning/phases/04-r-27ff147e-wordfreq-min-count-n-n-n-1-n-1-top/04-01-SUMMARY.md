---
phase: 04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top
plan: "01"
subsystem: cli
tags: [python, argparse, Counter, min-count, tdd]
requires:
  - phase: "02"
    provides: existing sort and percent CLI composition
provides:
  - Inclusive minimum-count filtering before top selection with nonmutating Counter
  - Text/JSON compatibility, pipeline identity/order, and required percent/sort regressions
affects: [04-02]
actuals:
  tokens: 3087
  tasks: 2
  commits: 3
plan_head_before: eac25a105b03bc1a9591da0d74c5e68caed128f5
plan_head_after: 184c8e90776606349d817b7115099c6db0641efa
tech-stack:
  added: []
  patterns: [functional-core-imperative-shell, nonmutating-Counter-selection, real-subprocess-tracer]
key-files:
  created: []
  modified: [wordfreq/__main__.py, wordfreq/aggregator.py, tests/test_cli.py, tests/test_aggregator.py]
key-decisions:
  - "既存sort/percent実装・formatter・元countsの分母計算は不変更。"
  - "Task 2はTask 1ですでに実現済みの回帰として初回GREENを記録し、意図的mutationの実REDと復元GREENを別証拠にする。"
patterns-established:
  - "count_words -> filter_min_count -> top_words; total_count remains based on original counts"
requirements-completed: [REQ-10]
coverage:
  - id: D1
    description: "実ファイルから両形式stdoutまでN以上の語を選別するCLI"
    requirement: REQ-10
    verification:
      - kind: e2e
        ref: tests/test_cli.py#MinCountTracerTests.test_min_count_tracer
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_outputs
        status: pass
    human_judgment: false
  - id: D2
    description: "非破壊Counter・境界一致・整数精度とfilter先行配線"
    requirement: REQ-10
    verification:
      - kind: unit
        ref: tests/test_aggregator.py#MinCountContractTests.test_filter_min_count_contract
        status: pass
      - kind: integration
        ref: tests/test_cli.py#MinCountPipelineTests.test_min_count_pipeline
        status: pass
    human_judgment: false
  - id: D3
    description: "既定1互換と指定percent分母/sort word組合せ"
    requirement: REQ-10
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_compatibility
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_percent_denominator
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_count_sort_word
        status: pass
    human_judgment: false
duration: 10min 5s
completed: "2026-12-06"
status: complete
---

# Phase 04 Plan 01: 最小出現回数の実配線と互換性 Summary

**casefold合算後の回数N以上を新Counterへ選別し、元countsの割合分母と既存sortを保持してtext/JSONへ出力する。**

## Performance

- Started: 2026-12-06T10:58:00Z
- Completed: 2026-12-06T11:08:05Z
- Duration: 605秒（SUMMARY作成前の計測）
- Tasks: 2/2
- Product/test files modified: 4
- Actuals: ledger基点からHEADまで3コミット、4ファイルの実現diff 12348文字 / 4 = 3087 tokens。SUMMARYと後続トラッキングのコミットはこの計測区間外。

## Accomplishments

- D1: 実CLIで下限と同数を保持し、既定1・top10・両形式・空結果・casefold・Unicode同数順・不足時の補充なしを確認。
- D2: 非破壊の別Counter、10**100と隣接値の整数保持、count/filter/topの順序とtopへの選別Counter同一性を確認。
- D3: 省略と明示1を既存の固定oracleへ照合。指定入力のpercentはa=50.00%、b=33.33%、cなし。sort wordはa,b順。両既存機能そのものは変更していない。

## Task Commits

1. Task 04-01-01 RED: `63675bc` — failing real CLI tracer and Counter contract.
2. Task 04-01-01 GREEN: `5c69efa` — ASCII parsing / exact-only new option / lower-bound validation / pure filter / composition.
3. Task 04-01-02: `184c8e9` — compatibility and invariant regressions; all deliberate mutations restored before commit.

REFACTOR: 独立した製品リファクタリングは不要。Task 2は試験のみの拡張で、不要な製品変更や空のfeatコミットは作成しなかった。

## Test Evidence

### RED / semantic assessment

- `PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 python3 -m unittest -v tests.test_cli.MinCountTracerTests.test_min_count_tracer`: exit 1、`Ran 1 test`、`FAILED (failures=1)`。期待 `(0, '3\\tapple\\n2\\tbanana\\n', '')` に対し実際は終了2、stdout空、`unrecognized arguments: --min-count 2`。CLI subprocessは実行済み、失敗はstdout/終了値の振る舞いassertionであり、テストランナーのparser/import/syntax/fixture失敗ではない。
- Counter contract: exit 1、`Ran 1 test`、`FAILED (failures=1)`。関数がcallableであるという明示契約assertionがFalse。import成功後の契約失敗で、ImportErrorではない。
- 両方の変更前レポートを公式 `check tdd-red-evidence` へ渡し、両方 `RED_EVIDENCE_OK / target_test_failed`。
- 無加工レポート/command/exitCode/expected/actual/semanticAssessmentは、canonicalの自己ignore済み `.gsd/tdd-evidence/04-01/task1-tracer.json` と `task1-contract.json`。通常の一時スクリプトはTMPDIRのみ。

### Task 2: existing behavior, mutation RED -> restored GREEN

- 試験追加後、製品変更前に `31 passed, 317 deselected, 4 subtests passed in 2.06s`。既実現の回帰であり、これを新機能のREDとは扱わない。
- inclusive比較を一時的に `>` としたmutation: Counter assertionで `Counter({'apple': 3}) != Counter({'apple': 3, 'banana': 2})`、exit1。直後に `>=` へ復元。
- topへ元countsを渡すmutation: spyの同一性assertionでcherryを含む元Counterと選別Counterの差を検出、exit1。直後に選別Counterへ復元。
- topをfilterより先に呼ぶmutation: 順序assertionが `['count', 'top'] != ['count', 'filter', 'top']` を検出、exit1。直後に正順へ復元。
- 3件とも公式classifier `RED_EVIDENCE_OK`。証拠: `task2-boundary-mutation.json`, `task2-pipeline-mutation.json`, `task2-order-mutation.json`。意図的欠陥による識別力検証であって実装不足を装ったREDではない。
- 復元後の `git diff --exit-code -- wordfreq/__main__.py wordfreq/aggregator.py` はexit0、Task 2コミットの変更は試験2本のみ。

### GREEN / exact planned verification

Task 1:
- stdlib unittest: `Ran 2 tests in 0.118s / OK`。
- CLI: `312 passed in 19.38s`。
- Full: `359 passed in 17.89s`。
- commit後tracer gate再実行: CLI `312 passed in 20.58s`、Full `359 passed in 22.69s`。

Task 2:
- stdlib unittest: `Ran 3 tests in 0.111s / OK`。
- CLI: `341 passed in 20.20s`。
- Full: `388 passed, 4 subtests passed in 23.18s`。

最終コミット後の計画/wave検証（いずれもexit0）:
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py`
  - **341 passed in 23.10s**
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .`
  - **388 passed, 4 subtests passed in 24.31s**
- 新規ケースのskip/xfailなし。初期既存357件と専用新試験31件を混同しない。
- 追加read禁止probe: N0、--min/--min-c、top0+abc、両下限0はすべて読取なし/終了2。完全形equals/02、重複0→2、既存省略--t/--f/--so/--pも実実行で成功。

## Files Created/Modified

- `wordfreq/aggregator.py`: filter_min_countの非破壊mapping選別。
- `wordfreq/__main__.py`: ASCII整数type、局所exact-only parser、既定1/下限検査、filterからtopへの接続。
- `tests/test_cli.py`: 実tracer・両形式/固定旧oracle・指定2組合せ・元関数を呼ぶ順序/同一性spy。
- `tests/test_aggregator.py`: 別Counter・元内容不変・境界・空/N1/全除外/大整数。
- このSUMMARY。承認済みPRD/要件/仕様/設計、依存宣言、formatter、入力、tokenizerは不変更。

## Decisions Made

計画どおり。Task 2の初回GREENは既実現として記録し、指定mutation試験で感度を検証。REQ-10のfrontmatterはPLANから複写した計画成果であり、共有要求の全phase完了を意味しない。REQUIREMENTS.mdの完了トラッキングは親に委ね、一切変更しない。

## Deviations from Plan

None - plan executed exactly as written. Task 2の新規機能実装は不要というPLANの許容を使用。Rules 1〜4によるスコープ外修正・設計変更・installなし。

## Issues Encountered

- inline Pythonを含むledger保存コマンドが実行前に安全機構で拒否された。専用Writeでledgerを保存し、guard付き通常commitで継続。hook迂回なし。
- 一時順序mutation編集のインデント誤りはsyntax checkで検出され、試験実行前に修正。RED証拠には採用していない。
- diff-checkが末尾空行を検出したため削除して再確認。最終diff-checkはexit0。
- 任意のverification-before-completion/hermes-agentスキル読取は工程allow-listに拒否された。工程の公式検証手順を使用。
- `hermes argonauts line check` はexit0、C6/gsd_commits enforceはerrorsなし。全phase verification reportはまだmissing、unpublished pendingは保持。この計画だけの実行なので全phase完了を主張しない。

## Security / scope review

T-04-06/07: 境界・非破壊・順序spy・全件分母試験で検証。T-04-SC: 新依存/installなし、pyproject.toml不変更。新network/auth/file-access/schema surfaceなし。既存sort/percent宣言・実装・formatter接続は差分レビューで維持。製品stub/TODO/FIXMEは検索0件。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

04-02へ渡す基盤は準備済み。04-02は未実行、help説明・引数詳細の専用試験は同計画の担当。Phase全体の完了/人の受入/成果実証は未宣言。次計画へ進まない。

## Self-Check: PASSED

- 4変更ファイルの存在を実ファイルチェックで確認。
- 3コミットすべてHEADのancestor。公式evaluation-scopeはstatus resolved / plan-subjectsで3件。
- ledger基点・HEAD・rev-list実件数3を計測。
- 指定2組合せを含む最終CLI341件/Full388件+4subtests成功。
- 全mutation復元、formatter/sources/tokenizer/pyprojectの基点差分なし、git diff --check成功。
- SUMMARYを書いた直後、存在確認・guard・SUMMARY単独commitを行い、その後のみ進捗更新する。
