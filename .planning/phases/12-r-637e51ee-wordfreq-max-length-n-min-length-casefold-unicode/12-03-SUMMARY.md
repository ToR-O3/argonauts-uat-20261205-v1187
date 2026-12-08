---
phase: 12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode
plan: "03"
subsystem: testing
status: complete
tags: [python, maximum-length, fixed-baseline, mutation, unicode, regression]
requires:
  - phase: 12-02
    provides: Maximum-length help, composition and input-boundary fixed oracles
provides:
  - Independent omitted-maximum-length comparison against six pinned prefeature sources
  - Eight isolated faults with baseline GREEN, intended assertion RED and same-node restored GREEN
  - All 31 Scenario traceability and both-runner retained-node/full-suite evidence
affects: [maximum-word-length, parent-verification]
tech-stack:
  added: []
  patterns: [pinned-git-object-oracle, isolated-multi-source-mutation, identical-node-restoration]
key-files:
  created: [.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-03-SUMMARY.md]
  modified: [tests/test_cli.py]
key-decisions:
  - "No new architecture or product changes; distinguish existing-behavior first GREEN from isolated mutation RED."
requirements-completed: []
requirements-referenced: [REQ-22, REQ-23, REQ-24, FR-301, FR-302, FR-303, RULE-301, RULE-302, RULE-303, AD-301, AD-302, AD-303, AD-304, S04, S05, S31]
actuals:
  tokens: 3549.0
  tasks: 2
  commits: 2
plan_head_before: 38183c7d6cea5d4e5f9d08d27e5c74c1838f788b
plan_head_after: 1b1e8c5af6bff37720168be69735dd84babfbc02
diff_chars: 14196
duration: 1657.757168s
completed: "2026-12-08"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-wave3-XuAToYHs
coverage:
  - id: D1
    description: "固定6source、省略両形式、1944組合せ/3888入力比較、既存文法・説明欄の互換性"
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_max_length_compatibility; 312/314-task1-all-compat.xml; task1-audit.json; audit-full.json"
        status: pass
    human_judgment: false
  - id: D2
    description: "8故障の意図したAssertionError、同node復元、旧node全保持・全31 Scenario"
    verification:
      - kind: integration
        ref: "tests/test_cli.py#test_max_length_mutations; 312/314-post-full.xml; scenario-traceability.json; audit-full.json"
        status: pass
    human_judgment: false
  - id: D3
    description: "英語help/通知の明瞭性、未分類仮定、禁止条件と先行人受入の継承"
    verification: []
    human_judgment: true
    rationale: "機械試験は人の承認・利用者成果・未分類/禁止flagの解消を証明しない。"
---

# Phase 12 Plan 03: 固定省略互換と8故障検出 Summary

**最大長省略の1944組合せを追加前固定製品と照合し、8故障のAssertionError／同node復元、両指定Python各6413 passed・10 subtestsと全31 Scenarioの実行対応を確認した。製品本体は無変更。**

## Performance

- Started: 2026-12-08T10:30:55.946227+00:00（必読資料・前提確認後、変更前収集開始）。
- Completed / measured execution boundary: 2026-12-08T10:58:33.703395+00:00。
- Duration: 1657.757168秒。文書close-outは測定境界後。
- Tasks: 2/2。試験変更1file、222 additions / 0 deletions。
- Actual tokens: ledger baseからplan_head_afterまでの `git diff ... -- wordfreq tests` は14196文字、chars/4 = 3549.0。会話token数ではない。
- Commits: `.git/gsd-plan-head-before-12-03` の永続ledgerから上記plan_head_afterまでの `git rev-list --count` = 2。後続SUMMARY・進捗metadata commitはこの測定境界外。

## Accomplishments

- `max_length_legacy_repo` は固定 `01868c4398b998b50a87d174fffe99bd16ca996e` の許可6sourceだけをscratchへ復元。取得失敗はpytest.failであり、HEADへの代替なし。旧最大回数fixtureのhash `d1dca5c0a6d6c62fd1157b0b00c3993666a080e1` と旧試験本文はbyte単位で維持。
- 固定S04両形式はGit不要の遅延fixture経路。`longword2,a1` の具体的stdout・改行・stderr空・exit0を照合。Unicode/casefold、最大回数+word+percent、既存省略形も固定値で確認。
- 最大長を渡さず、format×percent×sort×top×min-count×max-count×min-length×excludeの1944一意tupleを各空/Unicode頻度入力で比較（3888入力比較/版）。同sys.executable・同argv・同絶対入力path/bytesで旧新を照合し、入力不変を確認。
- 既存top/min-count/max-count/min-lengthの0/abc/欠落、未知引数、format/sort不正、除外欠落、全角top、既存-1_0版差、完全名限定、終端、等号省略形を追加前と比較。usage以外の最終診断・単一error・stdout空・終了動作を保持。helpは幅20/40/80で最大長の追加block以外の各既存option説明全体を空白正規化して一致確認し、説明欄全体の除外では通さない。
- 新helperはscratchの複数source置換、一意anchor、AST、baseline/fault/restored同command・同node、子終了0/1/0、全対象AssertionError、error/skip0、実6sourceと両testファイルのfinally bytes不変を検査。新helperに子timeoutは設けず、旧mutationは一切変更しない。

## Task Commits

1. **12-03-01: 固定追加前6sourceと省略CLI比較** — `6b1a9d77003ff52d16ef144e27c15ced836e7ab6` (`test`)
2. **12-03-02: 8故障・同node復元・全Scenario監査** — `1b1e8c5af6bff37720168be69735dd84babfbc02` (`test`)

通常hooks、tests/test_cli.pyのみ個別stage。SEQUENTIAL=true、supplied-root pin・指定ブランチ・非detached・保護判定falseを確認。削除なし、push/PR/mergeなし。

## Test-first Evidence / TDD Gate Compliance

本planはtype:execute、tdd_mode=false、test-only。task-level test-firstと完了時atomic task commitを適用し、plan-level RED専用commitや架空の製品GREEN commitは作らない。

- 最初にS04両形式の具体的assertを追加。`312/314-s04-first-green.xml` は各2 GREEN。12-01/02で既に実現した省略互換の初回GREENであり、未実装REDとは呼ばない。製品を故意に壊してREDを捏造していない。
- 互換拡張後は各32 quick GREEN、各1976全互換GREEN。task1 commit後に同tracerを両版再実行し32 GREEN、その後だけtask2へ展開。
- task2は先に8paramと証拠assertを追加。各隔離copyのbaselineが同selectorでGREENであることを確認してからfaultを適用。AST/起動/収集/fixture障害を検出成功に数えない。
- M6初回の `-k 'S15-S30-0-space and valid'` は関数名validationにも一致し、baselineが2件となって期待1件のharness assertで停止。これは**INVALIDな検出証拠**でありREDとして数えない。param完全ID `S15-S30-0-space-valid` に訂正し、両版fault-b-recheckの4件全体を再実行して成功。初回報告は上書きせず保存。
- 復元はfaultと同command/同node集合。以下のsemanticAssessmentを実JUnitの失敗本文で照合し、全8故障を両版の指定commandと無選別fullおよびcommit後再実行で確認。

### 8故障の実証

各版fullの `*-post-full-temp/test_max_length_mutations*/{baseline,fault,restored}.{xml,log}` と `runs.json`。pytestのcurrent symlinkはauditでresolveして重複除外。`audit-full.json` に実path・全対象node・exitCodesを保存。

| Mutation | 注入した誤り | 実target / selector | 版毎のfailure数 | 意図したAssertionError |
|---|---|---|---:|---|
| M1 | filter_max_lengthの包含比較だけ `<` へ | tests/test_aggregator.py::test_max_length_contract と tests/test_cli.py::test_max_length_tracer、S01 | 5 | bb境界一致を落とす辞書/両形式出力不一致 |
| M2 | copyのiter_tokensをraw長判定へ変更し、正規化後判定を移動 | tests/test_cli.py::test_max_length_tracer、S02 | 4 | ß由来ssが誤残留しs1だけの固定出力に不一致 |
| M3 | 最大長をtop後へ | tests/test_cli.py::test_max_length_composition、S20 | 2 | b2,z2の両方が残らない |
| M4 | 最大長Counter全候補をword順選択 | tests/test_cli.py::test_max_length_composition、S21 | 2 | aを誤選択しb2,z3に不一致 |
| M5 | 最大長選別後に分母取得 | tests/test_cli.py::test_max_length_composition、S22 | 2 | 分母6/33.33の固定値に不一致 |
| M6 | 最大長0を正常空としてexit0 | tests/test_cli.py::test_max_length_validation[S15-S30-0-space-valid] | 1 | 単独0のexit2・stdout空に不一致（逆転/値欠落代用なし） |
| M7 | 最大長defaultを有限1へ | tests/test_cli.py::test_max_length_compatibility、S04 | 2 | longword2,a1の固定省略出力に不一致 |
| M8 | 最大長自身のhelp説明だけ空に | tests/test_cli.py::test_max_length_help_contract、S26 | 3 | usageのflagは残るが自身の6意味が欠落 |

全caseでbaseline exit0 → fault exit1 → restored exit0、同node集合、error/skipped0。fault全failureの終端AssertionErrorを要求。M2のtokenizer/API拡張は使い捨てcopyだけで、tracked tokenizerは無変更。

## Verification Results

EVIDENCEはfrontmatterの絶対path。各 `*.json` に完全argv/cwd/env/start/elapsed/exitCode、`*.log` に未加工出力、`*.xml` にrunner生成JUnit。全pytestはcheckout root、`PYTHONDONTWRITEBYTECODE=1`、`-m pytest -q -p no:cacheprovider`、basetemp/JUnit/TMPDIRはEVIDENCE。子CLI/pytestは同版sys.executable。

- 3.12: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3`、Python3.12.15 / pytest9.0.3。
- 3.14: PLAN指定installed venvの `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`、Python3.14.9 / pytest9.2.0。

以下の時間はwall秒（fullの括弧内はpytest console秒）。

| Gate / evidence label | Python3.12 | Python3.14 |
|---|---|---|
| s04-first-green | 2 passed / 0.725984 | 2 passed / 0.585094 |
| 12-03-compat（指定quick） | 32 passed / 2.549832 | 32 passed / 3.095587 |
| task1-all-compat（task1受入を先に実行） | 1976 passed / 227.862505 | 1976 passed / 319.736877 |
| task1-postcommit-Q1（VALIDATION exact selectors） | 36 passed / 4 subtests / 1.527772 | 36 passed / 4 subtests / 1.642817 |
| task1-postcommit（tracer再確認） | 32 passed / 2.435975 | 32 passed / 2.934434 |
| 12-03-fault-a（M1〜M4） | 4 passed / 11.730662 | 4 passed / 9.624590 |
| 12-03-fault-b-recheck（M5〜M8） | 4 passed / 11.368383 | 4 passed / 9.136076 |
| post-full（無選別wave終端） | **6413 passed / 10 subtests / 527.238350（525.62）** | **6413 passed / 10 subtests / 678.542173（677.41）** |
| task2-postcommit-Q1（VALIDATION exact selectors） | 36 passed / 4 subtests / 1.536723 | 36 passed / 4 subtests / 1.663166 |
| task2-postcommit（全8故障） | 8 passed / 22.354728 | 8 passed / 18.413419 |

最終GREEN報告はfailure/error/skip0。fullのJUnit suite属性tests=6423は6413 testcase＋10 subtestsを数えた値であり、収集node集合は各6413。Q1もsuite属性40に対し36 testcase＋4 subtests。数え方を混同しない。

新quickは全command30秒未満、分割削減・skipなし。1944直積とfullは重い終端検証として全件維持し、Phase12固有の明示承認済み待時間例外を適用した。fullは並行実行で性能比較/SLOではない。nyquist_compliant:false / VALIDATION draftを保持し、30秒達成・高速化とは呼ばない。待機窓終了は子processの失敗にせず、healthy runを中止しなかった。

### 旧mutation・node・bytes・build

- `312/314-pre-collect.log` は各4429 node、postは各6413。各版の旧集合missing=[]、新1984（compat1976＋mutations8）、全新nodeが同版full JUnitに存在し、収集集合と実行集合は完全一致。
- 旧3群の7+3+3故障をfullの各fault.xmlから独立照合。failure/AssertionErrorあり、error/skip0、復元同node/全GREEN。旧anchor・target・意図・試験本文はこのplanで一切変更しない。
- runtime-exclusionの各版失敗名に `test_exclude_parser[-\uff15-space---exclude]`、`test_exclude_parser[-\uff15-space---e]`、`test_exclude_parser[-\uff15-space---ex]` の3件を確認。global-negativeは既存4条件全てが全角topの下限診断不一致でAssertionError。全失敗node名はaudit-full.jsonのlegacy_mutationsに保存。
- 各fullのmax-length-baseline0/legacy-product/wordfreqは許可6filesだけ。全bytesを固定objectのgit showと独立再照合。旧max-count hash不変もtask1-audit.jsonで確認。
- 実6source、初期dirty REQUIREMENTS.md/config.json/state.jsonは開始前bytesと一致。既存test_cli.py本文は新挿入部以降が開始前とbyte一致。初期untracked資料・planning/artifactsは編集・stageしない。
- package全6 `.py` を両版 `-m py_compile`、exit0/stdout stderr空。PYTHONPYCACHEPREFIXはEVIDENCE/build-pycache-312/314、commandと実時間はaudit-full.jsonに保存。
- git diff --check exit0、wordfreq/testsのHEADとの差分0。公式check evaluation-scope --plan 12-03 --commits-onlyはresolved、2task commitは現ブランチの祖先、unreachable=[]。

## 全31 Scenario → 実task / qualified node / JUnit

正本 `openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md` の見出し順。全行の証拠は今回の **312-post-full.xml / 314-post-full.xml**。表は実在qualified nodeの代表を明記し、各Scenarioの両版**全node名**はEVIDENCE/scenario-traceability.jsonに列挙（audit.pyが見出し31件・両版実JUnitとの対応をassert）。同名prefixの存在だけで合格とはせず、該当全nodeが非skip GREENである。

| ID / 正本Scenario名 | Task | 実qualified node（代表） | 各版対応node数 |
|---|---|---|---:|
| S01 境界一致と超過 | 12-01-01 | tests/test_cli.py::test_max_length_tracer[S01-boundary-json-equals] | 4 |
| S02 casefold後の長さを用いる | 12-01-01 | tests/test_cli.py::test_max_length_tracer[S02-casefold-json-equals] | 4 |
| S03 既存の字句境界を維持する | 12-01-01 | tests/test_cli.py::test_max_length_tracer[S03-no-nfc-json-equals] | 4 |
| S04 長い語も省略時には残る | 12-03-01 | tests/test_cli.py::test_max_length_compatibility[S04-json] | 2 |
| S05 既存の組合せを保持する | 12-03-01 | tests/test_cli.py::test_max_length_compatibility[wave_terminal-S05-json-False-None-1-1-1-1-None] | 1944 |
| S06 一意な短縮形も拒否する | 12-01-02 | tests/test_cli.py::test_max_length_parser[S06---max-equals] | 6 |
| S07 既存の省略形を保持する | 12-01-02 | tests/test_cli.py::test_max_length_parser[S07-existing-abbreviations] | 1 |
| S08 既存の完全名限定と引数終端 | 12-01-02 | tests/test_cli.py::test_max_length_parser[S08---max-c-equals] | 10 |
| S09 最小長と同じ整数表記 | 12-01-02 | tests/test_cli.py::test_max_length_parser[S09-0-equals] | 12 |
| S10 最後の値を採用する | 12-01-02 | tests/test_cli.py::test_max_length_parser[S10-zero-then-two-equals] | 2 |
| S11 途中の解析失敗は救済しない | 12-01-02 | tests/test_cli.py::test_max_length_parser[S11--equals] | 18 |
| S12 符号と下線を含む途中の値を両版で受理する | 12-01-02 | tests/test_cli.py::test_max_length_parser[S12-negative-underscore-then-two-equals] | 2 |
| S13 符号と下線を含む最後の値を両版で下限検査する | 12-01-02 | tests/test_cli.py::test_max_length_parser[S13-no-equals-leak] と test_max_length_validationのS13四条件（JSON全名参照） | 5 |
| S14 実行環境の整数変換上限 | 12-01-02 | tests/test_cli.py::test_max_length_digit_limit[alone-negative-S14-equals] | 8 |
| S15 ゼロと負数は正常な空結果ではない | 12-01-02 | tests/test_cli.py::test_max_length_validation[S15-S30--1-equals-missing] | 8 |
| S16 最後の値が下限違反 | 12-01-02 | tests/test_cli.py::test_max_length_validation[S16-last-zero-missing] | 2 |
| S17 既存の複合エラー順を維持する | 12-01-02 | tests/test_cli.py::test_max_length_validation[S17-parse-before-top-missing] | 12 |
| S18 全条件の共通部分 | 12-02-02 | tests/test_cli.py::test_max_length_composition[S18-all-conditions-json] | 2 |
| S19 有効な長さの逆転 | 12-02-02 | tests/test_cli.py::test_max_length_composition[S19-inverted-json] | 2 |
| S20 長い高頻度語が枠を消費しない | 12-02-02 | tests/test_cli.py::test_max_length_composition[S20-filter-before-top-json] | 2 |
| S21 表示順で選択対象を変えない | 12-02-02 | tests/test_cli.py::test_max_length_composition[S21-top-before-word-json] | 2 |
| S22 長さで除いた語も分母に含める | 12-02-02 | tests/test_cli.py::test_max_length_composition[S22-total-six-json] | 2 |
| S23 通常の両形式 | 12-02-02 | tests/test_cli.py::test_max_length_composition[S23-both-formats-json] | 2 |
| S24 空結果の各理由 | 12-02-02 | tests/test_cli.py::test_max_length_empty[S24-empty-False-json] | 20 |
| S25 入力失敗を空結果で隠さない | 12-02-02 | tests/test_cli.py::test_max_length_input_errors[S25-invalid-utf8-False-json] | 8 |
| S26 入力なしで説明を見る | 12-02-01 | tests/test_cli.py::test_max_length_help_contract[S26-columns-20] | 3 |
| S27 helpは下限違反より優先する | 12-02-01 | tests/test_cli.py::test_max_length_help_order[S27-all-ranges-first] | 4 |
| S28 helpと整数解析失敗は処理順による | 12-02-01 | tests/test_cli.py::test_max_length_help_order[S28-help-first] | 2 |
| S29 helpと値欠落は処理順による | 12-02-01 | tests/test_cli.py::test_max_length_help_order[S29-help-first] | 2 |
| S30 下限検査を両Python版で確認する | 12-01-02 | tests/test_cli.py::test_max_length_validation[S15-S30--1-equals-missing] | 8 |
| S31 振る舞いの誤りを検出する | 12-03-02 | tests/test_cli.py::test_max_length_mutations[M1]（M1〜M8の全8名はJSON） | 8 |

S13の単独-1_0/両形式/有効・不存在fileの4条件、S15/S30の0/-1・両形式・有効/不存在fileの8条件、S28/S29両順序の全nodeをJSONとfullに保持。S04 text/JSON両名、S05全1944名も同様。S番号は研究台帳IDであり、仕様に元から存在したIDとは称さない。

## D-01〜D-11 / FR / RULE / AD 実証

| Decision | 今回fullに含まれる実証 | 結合する要求/設計 |
|---|---|---|
| D-01 | test_max_length_contract、S01〜03、M1/M2 | FR-301 / RULE-301 / AD-301 |
| D-02 | test_max_length_contractのNone/空独立Counter、S04/S05、M7 | FR-301 / AD-301 / AD-304 |
| D-03 | S06〜08、旧parser境界、compat省略形/終端/不正引数 | FR-301 / AD-303 |
| D-04 | S09〜14、全反復値・finite桁数・巨大有効値 | FR-301 / AD-303 |
| D-05 | S15〜17/S27〜30、direct main read0、M6 | FR-301/302 / AD-303 |
| D-06 | test_max_length_pipeline、旧identity3群、S18〜21、既定10/no-refill、M3/M4 | RULE-302 / AD-302 / 親AD-1/2/7〜11 |
| D-07 | S22〜25、half-up、旧formatter tests、M5 | RULE-303 / AD-302 / 親AD-3/5/6/10 |
| D-08 | S26、help比較3幅、M8 | FR-302 / AD-303 |
| D-09 | 全31表/両版full、固定独立baseline、具体streams/exit | FR-303 / AD-304 |
| D-10 | 新8故障と旧13故障の同node復元、旧4429 node保持 | FR-303 / AD-304 |
| D-11 | 実6source/pyproject/承認文書不変更、入力bytes/保護bytes、人受入未解除 | AD-304 / 親AD-1〜11、特にAD-4 |

T-12-07は固定object/6source再照合、T-12-08はAST・同command/同node・AssertionError/終了検査、T-12-09はscratch隔離/finally不変、T-12-SCはinstall/新依存なしで対策を実証。このplanで新trust boundary・schema/network/auth/保存fieldは追加しない。独立security/phase gateは親の責務であり、本表をその完了表示にしない。

## Files Created/Modified

- `tests/test_cli.py`: max_length_legacy_repo、_MAX_LENGTH_COMPATIBILITY、test_max_length_compatibility、assert_max_length_fault_copy、test_max_length_mutations。新helperはこの2つ（fixtureを含めた新定義は上記4関数）、新製品symbolなし。
- 本SUMMARY。後続close-outのROADMAP/STATEは公式handlerで計画実行3/3・phase verification pendingだけを反映する。
- EVIDENCEのみ: run.py、task_gate.py、task1_audit.py、full_gate.py、audit.py、metrics.py、全JSON/log/JUnit、固定source/変異copy、build pycache。scratchはcommitしない。

## Decisions Made

新規なし。固定baselineと仕様oracleを勝手に変更せず、既実現behaviorの初回GREENを許容し、検出感度は隔離faultの真のAssertionErrorで別証明する。

## Deviations from Plan

None - plan executed within the specified test-only scope. task1の全直積をfullに加えてtask1受入前にも実行した。追加製品変更、旧試験の削除/skip/期待弱化、baseline/oracle変更はない。M6 selectorの局所訂正は新harnessの実装中修正で、失敗記録を保持し最終の両版全件を再確認した。

## Issues Encountered

- M6初回のbaseline件数assertは上記の通り。製品不具合・有効REDと混同しない。
- audit初回はpytestのcurrent symlinkを実faultと重複計数したため停止。resolve済みpath集合で重複を除き、全実8/旧13件/版を再照合した。製品や試験期待値は変更していない。
- 最初の長い複合commit commandはruntime approval parserで拒否され未実行。コマンドを短く分け、root/branch保護を確認して通常commitした。承認設定・hooksは変更していない。
- verification-before-completion skillはexecute-phase allow-listで拒否された。既読公式role/workflow/checkpoints/tddと実tool証拠で検証を継続。
- このsubagentにkanban_heartbeatの公開toolがなく、PATHにも同名commandなし。親へheartbeat対応を依頼した。cardの完了/遷移は行わない。
- background notifyはruntime非対応。process_manageで継続/完了を取得し、wait窓終了を試験timeout/失敗に読み替えなかった。

## Flags / Acceptance Boundary

REQ-22/23/24は各 `category=unclassified,status=unresolved,verification=null,resolution=null,reason=null,probe="unclassified — review manually",flagged=true` のまま。resolved0/unresolved3、auto-resolve/backstop化なし。requirements-completedは本planの禁止を優先して意図的に空、requirements.mark-completeは呼ばない。

禁止「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」はunresolved、下流unverified/flagged。Phase06/07/08/09のhuman_needed・unknown・全禁止flag、T-06-04/T-06-07 low OPEN2、No accepted risksを維持。機能試験成功・本SUMMARY completeは人の受入・利用者成果・全Python/OS保証を意味しない。

## User Setup Required

なし。新依存・認証・設計選択・preconditionのblocking checkpointは発生していない。

## Next Phase Readiness

12-03は2/2、Phase12の計画実行は3/3。独立phase verification/review/security・別post-wave gateと人受入は親へ返す。phase.complete、次phase、Kanban完了、push/PR/merge、requirements完了は行わない。

## Self-Check: PASSED

2task commitの現ブランチ祖先、指定scope、全verify/commit後Q1・再tracer・両版full、全31 Scenario、8故障/旧13故障の同node復元、旧node欠落0、固定6source/保護bytes、package全6files両版py_compileを実確認。目標を妨げるstub/TODO・新trust boundaryなし。SUMMARY書込み直後に公式SDKでcommitし、ROADMAP→STATEの順で計画進捗だけを更新する。
