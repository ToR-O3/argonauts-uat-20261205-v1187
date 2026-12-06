---
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
plan: "01"
subsystem: cli
tags: [python, cli, exclusion, tdd, unicode]
requires:
  - phase: 06-r-4cbf5335-wordfreq-min-length-n-n-n-1
    provides: 両下限・top・sort・percentの既存共通pipeline
provides:
  - 値全体casefoldのnormalize_exclusionsと非破壊exclude_counts
  - 計数後・分母取得と両下限選別前の共通CLI除外
  - Unicode・非分割・空結果・上位補充の固定oracleと隔離故障検出
affects: [07-02, 07-03]
actuals:
  tokens: 5420
  tasks: 2
  commits: 3
plan_head_before: f7bcb501d4061e21e8181685bd8c035b61d298f1
plan_head_after: cef9edbd637a85bbbd1ca1d863c86af77a223ec8
tech-stack:
  added: []
  patterns: [whole-value-casefold, nonmutating-Counter, shared-CLI-pipeline]
key-files:
  created: [tests/test_exclusion.py]
  modified: [wordfreq/tokenizer.py, wordfreq/aggregator.py, wordfreq/__main__.py, tests/test_cli.py]
key-decisions:
  - D-17〜19に従い、除外後Counterを既存総数取得と回数選別へ共通接続する。本体と承認済み文書は保持する。
  - 初回GREENの境界は製品を壊さずscratchコピーの4故障と復元GREENで試験感度を確認する。
patterns-established:
  - 除外指定なしも空frozensetと新Counterを通る同一路を維持する。
requirements-completed: []
requirements-covered: [REQ-14, REQ-16]
coverage:
  - id: D1
    description: 値全体のcasefold集合と元計数不変の新Counter
    requirement: REQ-14
    verification:
      - kind: unit
        ref: tests/test_exclusion.py#test_normalize_exclusions_contract
        status: pass
      - kind: unit
        ref: tests/test_exclusion.py#test_exclude_counts_contract
        status: pass
      - kind: unit
        ref: tests/test_exclusion.py#test_exclusion_core_boundaries
        status: pass
    human_judgment: false
  - id: D2
    description: 除外後候補からtopを補充し両形式へ同じ整数回数と順位を出力
    requirement: REQ-14
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_tracer
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_exclude_outputs
        status: pass
    human_judgment: false
  - id: D3
    description: 無除外時の新Counter接続・単一呼出しと既存分母12の維持
    requirement: REQ-16
    verification:
      - kind: integration
        ref: tests/test_cli.py#test_min_length_full_pipeline
        status: pass
      - kind: integration
        ref: tests/test_cli.py#MinCountPipelineTests.test_min_count_pipeline
        status: pass
    human_judgment: false
  - id: D4
    description: 初回GREEN境界のlower・値分割・破壊的計数・top先行故障検出と復元
    verification:
      - kind: integration
        ref: tests/test_cli.py#test_exclude_mutations
        status: pass
    human_judgment: false
duration: 9min 4s
completed: 2026-12-06
status: complete
---

# Phase 07 Plan 01: 除外の純粋APIと両形式CLI Summary

**繰返し指定値を値全体casefoldで除外し、残る候補でtopを補充するCLIを、既存の分母・選別・整形へ接続した。**

## Performance

- Started: 2026-12-06T16:32:04Z
- Completed: 2026-12-06T16:41:08Z
- Duration: 544秒（9分4秒）。実行環境のUTC時刻。計画のJST日付と矛盾しない。
- Tasks: 2/2。製品・試験変更は5ファイル。
- Estimate: 38000 tokens / low confidence。Actual: 実現diff 21679文字を4で割り切上げた5420（会話token数ではない）。
- commitsは永続ledgerから`git rev-list --count plan_head_before..plan_head_after`で実測した3件。後続のSUMMARY・状態同期commitはこの計測区間に含めない。

## Accomplishments

- `normalize_exclusions(Iterable[str]) -> frozenset[str]`をtokenizer、`exclude_counts(Counter[str], frozenset[str]) -> Counter[str]`をaggregatorへ追加。空集合でも新Counter、元計数と大整数回数は不変。
- CLIは一値append/default []/metavar WORDを追加し、既存検証後の正規化一回、計数一回、除外一回を共通経路へ配置。除外後Counterを総数取得（percent時のみ）と既存回数選別へ渡す。
- 固定oracleで繰返し・無通知の重複/不一致、Unicode、非分割/非trim、NFD/NFC非同一視、全語除外、指定なし、同頻度符号位置順、top補充を両形式で確認。
- 既存pipeline spyは新Counterのidentityを明示し、元不変、呼出し順と一回性、既存の分母12・stdout oracleを維持した。

## Task Commits

| Task | Commit | Outcome |
|---|---|---|
| 07-01-01 RED | `253c912a62ce155e18480a7e8bf4f4d27da6aeee` | 純粋契約2件と実CLI tracer2件を先行追加 |
| 07-01-01 GREEN | `45e7e1ede558001503132dae9d025edfbb6a91a8` | 除外API・CLI接続・既存spy更新 |
| 07-01-02 | `cef9edbd637a85bbbd1ca1d863c86af77a223ec8` | 初回GREEN境界と隔離故障/復元試験 |

REFACTORは不要で追加commitなし。各commit前に供給root pinと許可branch `argonauts/line/r-b97b2e06`、SEQUENTIAL=trueを確認。通常hook、個別ファイルstage、削除なし。

## TDD Gate Compliance

- 製品実装前の直接selector実行は **4 failed / 0.27s / exit1**。純粋APIは`callable(None)`のassertion失敗、subprocessは期待exit0と実測exit2（`unrecognized arguments: --exclude a`）のassertion失敗。収集・import・fixtureエラーではない。
- 同じ4件をJUnit付きで実再実行し **4 failed / 0.26s**。変更していないJUnit出力とcommand/exitCode/targetTest/targetFile/expected/actual/semanticAssessmentを`.planning/tmp/07-01-red-*.json`へ保存。installed `check tdd-red-evidence`が**4対象すべてRED_EVIDENCE_OK**と判定。対象が予定assertionを実行したことも意味確認した。
- GREENは新規 **4 passed / 0.34s**、既存focused **7 passed / 0.39s**。task1 commit後のtracer gate再実行も **4 passed / 0.28s + 7 passed / 0.46s**。自動のみ・end-of-phaseのため人checkpointを捏造せず拡張。
- task2の新境界は既に汎用実装が満たし、初回 **40 passed / 1.54s**（core12 + outputs28）。偽の実装前REDは主張しない。製品を変更せずscratchコピーだけでcasefold→lower、値分割、元Counter書換え、top先行の4故障を個別投入した。
- `test_exclude_mutations`は各故障でexit1・JUnit assertion failureあり・errorなしを要求し、元コードへ復元した同じ42件のexit0を要求する。**4 passed / 16.14s**。fault.xmlと復元mutation.xmlは各pytest tmp_path内だけへ保存。全故障/復元は後述のCLI/full終端でも再実行した。

## Verification Results

すべて`PYTHONDONTWRITEBYTECODE=1`、`python3 -m pytest -p no:cacheprovider`、basetempは`$TMPDIR`配下。新規selector minimum 1/1/2/1/1をそれぞれ1/1/2/12/28で満たす。0件・skip・selector欠落なし。

| Gate / exact selector or scope | Result |
|---|---|
| task1 `tests/test_exclusion.py::test_normalize_exclusions_contract tests/test_exclusion.py::test_exclude_counts_contract tests/test_cli.py::test_exclude_tracer -k 'not wave_terminal'` / `07-01-tracer` | 4 passed、最終tracer再検証0.28s |
| task1 `tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_percent_two_thirds_e2e tests/test_cli.py::test_sort_selected_pairs_e2e` / `07-revision-pipeline` | 7 passed、再検証0.46s |
| task2 `tests/test_exclusion.py::test_exclusion_core_boundaries tests/test_cli.py::test_exclude_outputs -k 'not wave_terminal'` / `07-01-boundaries` | 40 passed / 1.54s |
| task2 `tests/test_aggregator.py` / `phase06-refresh-unit` | 9 passed、4 subtests / 0.01s |
| `tests/test_cli.py::test_exclude_mutations` / `07-01-mutations` | 4 passed / 16.14s |
| 必須終端 `-q tests/test_cli.py` / `r-bf01ce20-cli` | **1536 passed、6 subtests / 84.67s** |
| 必須終端 `-q .` / `r-bf01ce20-baseline` | **1599 passed、10 subtests / 84.34s** |
| 最終新規core/tracer/outputs + 既存focused / `07-01-final-focused` | 51 passed / 1.77s |

task1 feedback 0.34+0.39秒、task2は1.54+0.01秒で20/30秒予算内。故障コピーはwave_terminalのparameter idを持ち、taskフィルタでは除外可能、必須終端はフィルタなし。長時間CLI/fullをtask予算に混ぜていない。

## Scenario Coverage / Partial Requirements

規範`openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md`の15–17、19–21、23–25、27–29、31–33、35–37、45–47、55–57、59–61行の9 Scenarioを、outputsのS15/S19/S23/S27/S31/S35/S45/S55/S59およびtracerで識別できる。

**REQ-14/REQ-16は部分coverageであり完了扱いにしない。** REQ-14の引数負数分類・help・エラーの恒久試験は07-02、REQ-16の除外あり分母66.67/37.50・sort併用・分母0・互換/入力不変拡張は07-03に残る。`requirements-completed: []`はこの依頼の共有ID完了禁止を優先し、planのIDsは`requirements-covered`で保存。REQUIREMENTSは先行dirty変更を維持し、stage/完了更新しない。

## Files Created/Modified

- `tests/test_exclusion.py`（新規）: 契約2件、list/generatorの境界12件。
- `wordfreq/tokenizer.py`: 新規正規化APIとIterable importのみ。既存抽出・casefold本体は不変。
- `wordfreq/aggregator.py`: 新規除外APIのみ。既存5関数のASTはbaseと同一。
- `wordfreq/__main__.py`: append引数と共通pipeline接続のみ。両下限検査・parser本体・sort/percent書式は維持。
- `tests/test_cli.py`: 両形式tracer2件、outputs28件、隔離故障4件、既存spyの必要最小更新。

## Decisions Made

D-17/18/19の既決接続を適用。新たな設計・人の判断は行っていない。sort/percent本体を再実装せず、承認済み文書も訂正しない。

## Deviations from Plan

None - plan executed exactly as written. scratch証拠の保存先はユーザー指定に従い`.planning/tmp`/`$TMPDIR`のみとし、canonicalの通常`.gsd/tdd-evidence`は作らなかった。

## Issues Encountered

- 最初の複数hunk patchが重複文字列で拒否された。ファイル変更なしを確認し、周辺contextを一意にして適用成功。
- 自己検証のinline `python3 -c`は実行ポリシーで拒否された。設定変更や迂回はせず、同じ読取り検証を許可scratch内の明示scriptとして実行し成功。
- `verification-before-completion` skillのloadは現在partの許可リスト外として拒否されたため、追加skillを使わず本planと既読executorの検証手順で検査した。製品のブロッカーではない。

## Known Stubs / Security

製品のTODO/FIXME/placeholderなし、新規skipなし。新しい通信・認証・永続保存・入力書換えなし。T-07-01は非破壊/値全体/故障試験、T-07-02は新Counterのidentityと既存分母spyで検証。T-07-SCはinstallなし・pyproject byte-identical。ASVS認証や未知のOS/Python保証は主張しない。

## Human Judgments / Unresolved States

REQ-14/16のunclassified/flagged assumptionと本planのprohibitionは**unresolved/unverifiedのまま**。Phase06のhuman_needed、人確認3項目、prohibitions2件、既存low security2件の判断は変更しない。自動GREENは人の受入・利用者成果・説明の明瞭性を実証しない。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

07-02が依存する除外経路は用意できた。本実行は07-01のみ。Phase07の完了/独立検証・次plan dispatchは親担当。Kanban操作・push/PR/merge・次phase・milestone操作なし。既存dirty/未追跡成果物は保持。

## Self-Check: PASSED

- `tests/test_exclusion.py`存在確認、3 task commitsはすべて現HEADから到達可能。
- installed `check evaluation-scope --plan 07-01 --commits-only --raw`: resolved / plan-subjects、3 commits、unreachableなし。
- ledger baseと測定区間を照合。変更対象は予定の製品/試験5ファイルだけ。
- AST照合でcount_words/total_words/filter_min_count/filter_by_length/top_words/default_tokenizer/iter_tokens/ascii_integer/WordfreqParser不変。
- formatters.py/sources.py/pyproject.tomlはbaseとbyte-identical。承認済み文書は変更対象に含まれない。
- git diff --check exit0。全task/必須終端と最終focusedの実結果を上記へ記録。SUMMARY自身の存在とcommitはclose-outで確認する。
