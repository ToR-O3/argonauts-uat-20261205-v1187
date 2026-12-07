---
phase: 09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count
plan: "03"
status: complete
subsystem: testing
tags: [python, compatibility, mutation-testing, junit]
requires:
  - phase: 09-02
    provides: 上限help・併用・分母・空・入力失敗の実CLI oracle
provides:
  - 固定tracked追加前製品との省略互換648直積・空/Unicode入力・既存失敗比較
  - 指定7故障の隔離AssertionErrorと同一selector復元GREEN
  - 全33 Scenario対応と両Python全4265件の実証
affects: []
tech-stack:
  added: []
  patterns: [pinned-six-source-baseline, isolated-fault-restore, explicit-junit]
key-files:
  created:
    - .planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-03-SUMMARY.md
  modified:
    - tests/test_cli.py
key-decisions:
  - 固定oracle paramはGit不要、差分比較paramだけ固定6source fixtureを遅延取得する。
  - テスト専用計画の初回互換GREENと隔離故障REDを区別し、実製品を壊さない。
requirements-completed: []
requirements-covered: [REQ-19, REQ-21]
actuals:
  tokens: 2516
  tasks: 2
  commits: 2
plan_head_before: ba9f5e50c40488ce7c80591df3f2801920233d2f
plan_head_after: 168cb0cb208391d2e85a75831e292c5ed0144b3f
coverage:
  - id: D1
    description: 上限省略の固定oracle・追加前後互換直積・既存引数失敗
    requirement: REQ-19
    verification:
      - {kind: e2e, ref: "tests/test_cli.py#test_max_count_compatibility (664 per Python)", status: pass}
    human_judgment: false
  - id: D2
    description: 全7種の実AssertionError検出・復元・実製品不変
    requirement: REQ-21
    verification:
      - {kind: integration, ref: "tests/test_cli.py#test_max_count_mutations (7 per Python)", status: pass}
    human_judgment: false
  - id: D3
    description: 全33正本Scenario追跡・両Python全回帰・既存node/AST保持
    requirement: REQ-21
    verification:
      - {kind: other, ref: "wave3/verify.py / verified-runs.json", status: pass}
      - {kind: integration, ref: "312-post-full.xml / 314-post-full.xml (4265 passed / 10 subtests each)", status: pass}
    human_judgment: false
  - id: D4
    description: helpと通知の理解・依頼者の受入・利用者成果
    verification: []
    human_judgment: true
    rationale: 技術試験成功は人の受入・実利用成果を実証しない。FLAGGED・先行human_neededを維持する。
duration: 1057s
completed: 2026-12-08
---

# Phase 09 Plan 03: 省略互換・7故障検出 Summary

**追加前の固定tracked製品と省略時の全互換直積を照合し、7故障を隔離コピーで検出・復元、両Pythonの全4265件と全33 Scenario対応を確認した。**

## Performance / Actuals

- 開始観測2026-12-07T22:14:50Z、検証・actuals計測完了2026-12-07T22:32:27.448688Z（JST 2026-12-08）。実測1057秒。close-outはこの後。
- Tasks 2/2、task変更1ファイル、別途本SUMMARYと公式STATE/ROADMAP進捗。
- tokensはtask区間の実diff10061文字/4切上げ2516。会話token数ではない。
- commitsは永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-09-03` のbase..afterをgit rev-listで実測2。本SUMMARYと後続進捗commitは測定区間外。原本 `E/actuals.json`。

## Accomplishments

- `max_count_legacy_repo`は固定commit `d1dca5c0a6d6c62fd1157b0b00c3993666a080e1` のtrackedな6sourceだけをgit showで取得する。欠落・git失敗はpytest.fail、HEAD/ignored製品への代替なし。入力は同一絶対path、argv・Pythonは旧新同一。
- text/JSON × percent無/有 × sort省略/count/word × top省略/1/2 × min-count省略/1/2 × min-length省略/1/2 × exclude省略/THEの全648組。各組で空とUnicode/casefold・tiesの非空入力を比較するため1296入力条件。stdout bytes・stderr bytes・終了を完全比較し、入力bytes不変を照合。追加12既存引数失敗はusage追加だけを分離し、最終error行・空stdout・終了2・単一通知・Tracebackなしを比較する。
- Git不要の固定oracle4件：b a aの完全text/JSON、Straße/STRASSEとΣ/σ/ςの合算、top+word+percent。固定oracleは差分比較に共通する誤りの隠蔽を避ける。初回GREENであり機能実装前REDとは呼ばない。
- 上限専用helperはコピーだけを変異。anchor一意性、ast.parse、同じsys.executable、子exit1・指定target failure・AssertionError終端・error/skipなしを検査。同じcommand/selectorで元source復元後exit0・全node集合一致・failure/error/skipなし。実製品6sourceとtest source bytesをfinallyで比較する。
- 既存全test function/classのAST不変、製品wordfreqのtask区間diffなし、前wave3594 node全包含、追加671 node、両版4265 node。Phase08の-10/runtime-exclusion targetと既存mutation契約は変更なし。

## Task Commits

1. **Task 1: 省略互換** — `970ab722401236e820a6abc40152b2c8d444199b`
2. **Task 2: 7故障と復元** — `168cb0cb208391d2e85a75831e292c5ed0144b3f`

## TDD Gate Compliance

| Task | Commit | 結果 |
|---|---|---|
| 09-03-01 | `970ab722401236e820a6abc40152b2c8d444199b` | 固定追加前6source・664互換param |
| 09-03-02 | `168cb0cb208391d2e85a75831e292c5ed0144b3f` | 7隔離故障と復元 |

TDD_APPLICABLE=falseのtest-only計画。製品を意図的に壊したtask RED commitなし。故障のREDはscratchコピー内部だけの本物AssertionError。tracer commit後に両版quick互換4件を再実行してからTask2へ進んだ。人必須checkpointの代行承認なし。

## Verification Results / Evidence

継承root:
`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN`

本計画の **Eは上記直下wave3**。前wave・pre-feature snapshotを上書きしていない。各basename `.json`は完全command/cwd/env/exitCode/runner秒、`.log`は未加工console、`.xml`は実JUnit。`E/run.py`が実行器、`E/verify.py`と`E/verified-runs.json`が全33・node集合・fault/restore・既存AST・保護dirty hashの機械照合原本。

| basename | 結果 | pytest秒 | runner秒 | exit |
|---|---|---:|---:|---:|
| 312-09-03-compat | 4 passed, 660 deselected | 0.42 | 0.667 | 0 |
| 314-09-03-compat | 4 passed, 660 deselected | 0.38 | 0.595 | 0 |
| 312-09-03-compat-cartesian | 664 passed | 68.24 | 68.516 | 0 |
| 314-09-03-compat-cartesian | 664 passed | 100.04 | 100.274 | 0 |
| 312-09-03-compat-tracer | 4 passed, 660 deselected | 0.43 | 0.702 | 0 |
| 314-09-03-compat-tracer | 4 passed, 660 deselected | 0.38 | 0.599 | 0 |
| 312-09-03-fault（初回harness不備） | 7 failed | 7.38 | 7.683 | 1 |
| 314-09-03-fault（初回harness不備） | 7 failed | 6.55 | 6.752 | 1 |
| 312-09-03-fault-corrected（修正1） | 5 failed, 2 passed | 9.13 | 9.416 | 1 |
| 312-09-03-fault-final | 7 passed | 12.18 | 12.441 | 0 |
| 314-09-03-fault-final | 7 passed | 10.50 | 10.770 | 0 |
| 312-quick | 159 passed, 7 subtests, 4052 deselected | 4.26 | 4.633 | 0 |
| 314-quick | 159 passed, 7 subtests, 4052 deselected | 6.06 | 6.346 | 0 |
| 312-post-full | 4265 passed, 10 subtests | 218.68 | 219.303 | 0 |
| 314-post-full | 4265 passed, 10 subtests | 297.73 | 298.272 | 0 |

計画の全6 automated commandを実行し、faultは失敗原本を保持してfinalで再実行成功。補助cartesian・tracer・quickも上表のとおり。fullには-k・skip・削減・打切りなし。PYTEST_ADDOPTSへの証拠引数継承なし。

完全commandは各run JSONに保存。再現形（共通prefixとselectorを明示）:

```bash
EVIDENCE=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN/wave3
P314=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3
# Python3.12共通prefix
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-03-compat-temp" --junitxml="$EVIDENCE/312-09-03-compat.xml" tests/test_cli.py::test_max_count_compatibility -k 'not wave_terminal'
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-03-compat-temp" --junitxml="$EVIDENCE/314-09-03-compat.xml" tests/test_cli.py::test_max_count_compatibility -k 'not wave_terminal'
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-09-03-fault-final-temp" --junitxml="$EVIDENCE/312-09-03-fault-final.xml" tests/test_cli.py::test_max_count_mutations
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-09-03-fault-final-temp" --junitxml="$EVIDENCE/314-09-03-fault-final.xml" tests/test_cli.py::test_max_count_mutations
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/312-post-full-temp" --junitxml="$EVIDENCE/312-post-full.xml"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$EVIDENCE/314-post-full-temp" --junitxml="$EVIDENCE/314-post-full.xml"
```

全wordfreq/tests Pythonファイルを両指定Pythonの-m py_compileで終了0確認、bytecodeはE/312-bytecodeと314-bytecode。verify.pyもexit0。git diff --check成功、evaluation-scope resolved/2 commits/unreachable空。**Nyquist 8bの30秒超WARNINGは保持**。直積68/100秒とfull219/298秒をquickとは呼ばず、旧baselineや前wave時間を今回実測へ転用していない。

## Seven-fault audit（両版とも同数）

各E/`{312,314}-09-03-fault-final-temp/test_max_count_mutations_MN_0/` のfault.xml/log、restored.xml/log、runs.jsonを原本とする。full実行にも独立した同7組の証拠あり。

| ID | 隔離故障 | 指定target | fault exit / AssertionError件数 | 復元exit / 成功件数 |
|---|---|---|---|---|
| M1 | count <= maximumを厳密未満へ | tracer両形式 | 1 / 2 | 0 / 2 |
| M2 | 上限選別をtop後へ | composition[S24-filter-before-top] | 1 / 2 | 0 / 2 |
| M3 | 分母を上限後Counterへ | composition[S27-total-six/S28-total-seven] | 1 / 4 | 0 / 4 |
| M4 | word順候補からtopを選ぶ | composition[S25-top-before-word] | 1 / 2 | 0 / 2 |
| M5 | 省略既定を有限1へ | compatibility[S03-text/S03-json] | 1 / 2 | 0 / 2 |
| M6 | 桁数原因を通常の型不正へ | digit_limit正負・重複・優先順 | 1 / 16 | 0 / 16 |
| M7 | no upper limit説明だけ除去、default none保持 | help_contract幅20/40/80 | 1 / 3 | 0 / 3 |

全faultは指定target assertion終端、collection/import/fixture errorゼロ。復元は同一command・同一実node集合、failure/error/skipゼロ。実worktree製品の変異なし。

## Canonical Scenario → 実JUnit対応（全33）

以下のnode略記は `tests/test_cli.py::test_max_count_` を前置する。各版の全qualified param名はverified-runs.jsonのscenario_nodesに全件列挙し、正本specのScenario見出し順・名称33件と照合した。tracerは同一test内でS01/S02を順次assertする。

| ID | 正本Scenario名 | 実node / param |
|---|---|---|
| S01 | 上限一致と上限超過 | tracer[text/json] |
| S02 | 綴り別でなく合算後に判定する | tracer[text/json] |
| S03 | 省略時に頻出語を落とさない | compatibility[S03-text/S03-json] |
| S04 | 既存オプションの省略時互換性 | compatibility[wave_terminal-S04-*] |
| S05 | 一意でも短縮形を拒否する | usage_errors[S05-*] |
| S06 | 製品固有の上限値で拒否しない | syntax[S06-huge-*] |
| S07 | 非整数と値欠落 | usage_errors[S07-S09-*/S07-missing] |
| S08 | ASCII数字と先頭ゼロ | syntax[S08-leading-zero/S08-equals] |
| S09 | 非対応の整数表記 | usage_errors[S07-S09-*] |
| S10 | 重複時は最後の上限 | syntax[S10-last-five-*] |
| S11 | 範囲検査は最後の値のみ | syntax[S11-*] |
| S12 | 最後の上限が不正 | usage_errors[S12-last-zero] |
| S13 | 途中の解析失敗は救済しない | usage_errors[S13-*], digit_limit[S13-duplicate-*] |
| S14 | ゼロと負数は入力失敗より先に通知 | usage_errors[S14-*] |
| S15 | 実行環境の整数変換桁数上限を超える | digit_limit[*S15-positive] |
| S16 | 負数でも桁数超過を先に通知する | digit_limit[*S16-negative] |
| S17 | 既存の範囲エラーを優先する | priority[S17-*] |
| S18 | 最小回数と最小長を最大回数より先に検査する | priority[S18-*] |
| S19 | 最大回数の解析失敗は既存の範囲エラーより先 | priority[S19-*], digit_limit[S19-*] |
| S20 | 既存引数の解析失敗も最大回数の範囲エラーより先 | priority[S20-min-parse] |
| S21 | 回数の上下限を含む閉区間 | composition[S21-closed-interval-*] |
| S22 | 上限が下限より小さい | composition[S22-inverted/S22-inverted-percent-*] |
| S23 | 指定語と短い語も候補に戻さない | composition[S23-all-conditions-*] |
| S24 | 高頻度語が上位枠を消費しない | composition[S24-filter-before-top-*] |
| S25 | 表示順で選択集合を変えない | composition[S25-top-before-word-*] |
| S26 | 件数不足を上限超過語で補わない | composition[S26-no-refill/S26-default-ten-*] |
| S27 | 上限で外れた語も分母に含める | composition[S27-total-six-*] |
| S28 | 指定語だけは分母から除く | composition[S28-total-seven-*], pipeline |
| S29 | 上限指定での両形式 | composition[S29-both-formats-*] |
| S30 | 空になる各理由と割合 | empty 16件 |
| S31 | 有効な上限でも入力エラーを隠さない | input_errors 16件 |
| S32 | 入力なしのヘルプ | help_contract[S32-columns-20/40/80] |
| S33 | 誤実装を検出できる試験 | mutations[M1〜M7] |

別途D-19のx x y/max1/JSONはcomposition[D-19-json]として両版全回帰各1件を維持。仕様33件へ水増ししていない。

## Decisions Made / Deviations from Plan

製品・承認文書・PLANの変更なし。test-only task各1 commit。要求完了禁止を優先しrequirements-completedは空、coveredへID保持。SUMMARY commit後だけROADMAP→STATEを公式queryで更新する。既存dirty state.jsonをpublishするadvance-planは避け、state.update/update-progress/record-metric/record-sessionで同等の3/3進捗と独立検証待ちを記録する。phase.complete/verification/次phase/Kanbanは親所有。

## Issues Encountered

- 新helperの初回はJUnit failureのtype属性を要求して両版7件失敗。pytest実XMLはtype属性なしだった。修正1はmessageのAssertionError prefixを要求したが、一部messageはassert式だけのため312が5失敗/2成功。実XMLのtraceback終端がAssertionErrorであることを要求する正確な判定へ2回目の局所修正後、両版7成功。子自体は初回から対象assertion REDであり、外側harness失敗を検出成功と誤称しない。失敗原本は全保持。
- 補助verifyはpytestのcurrent symlinkを二重列挙して1回失敗。実directory `_0`だけを対象として修正、全33/全故障照合成功。試験を再実行して隠していない。
- pre/wave-pre hooks queryの初回--phaseはCLIが拒否。正規loop render-hooks execute:pre / execute:wave:preを引数なしで再実行しactiveHooks=[]を確認。
- role-builder skill loadはexecute-phase role制限で拒否。スキル/設定を変更せず公式gsd-executorの契約で実行した。

## Known Stubs / Threat Mitigations

goalを妨げるstub/TODO/FIXME/skip/未実行verifyなし。T-09-07は固定6source・同一argv/入力・固定oracle、T-09-08は7種実AssertionErrorと同selector復元・原本保存、T-09-09はscratchコピーのみの変異と実製品/test bytes照合、T-09-SCはinstallなしで対処。新network/auth/schema境界なし。ASVS全体認証の主張なし。

## Unresolved / Human Judgments

REQ-19/20/21のFLAGGEDはunclassified/unresolved、verification/resolution/reason=null、probe unclassified — review manuallyのまま。未確認prohibition「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」はunverified/flagged:trueを維持。help・通知の人の理解、依頼者受入、利用者成果は未検証。先行Phase01/02/04/06/07/08 human_neededとPhase06 low security OPEN2を閉じない。

既存dirty REQUIREMENTS/config/state.jsonはwave2で保存したhashと今回完全一致。既存untracked資料は変更・stage・commitしない。REQUIREMENTS mark-completeなし、承認要求/仕様/設計/PLAN無変更、VALIDATIONのdraft/falseも維持する。

## User Setup Required / Next Phase Readiness

外部設定なし。09-03のみ実行。Phase09は計画実行3/3の進捗を記録し、独立verification・phase.complete・人の受入・次phase・Kanban lifecycleは親へ返す。push/PR/mergeなし。

## Self-Check: PASSED

tests/test_cli.pyの実在、両task commitの現branch ancestry、永続ledgerの実測base/after/2 commits、両版全4265件・旧3594 node全包含・追加671・failure/error/skipゼロ、既存AST不変、全33正本対応、7故障/復元、製品/保護dirty bytes不変、両版compile、git diff --check、evaluation-scope resolvedを実確認。本SUMMARYの存在は直後のguard/commit callでも確認する。
