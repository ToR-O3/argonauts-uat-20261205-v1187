---
phase: 08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si
plan: "01"
subsystem: testing
tags: [python, argparse, compatibility, mutation-testing, junit]
requires:
  - phase: 07
    provides: 既存CLI・除外parser・境界試験・隔離mutation harness
provides:
  - 固定2か所のみの試験保守で両指定Pythonの対象6件GREEN
  - 版別8run・Unicode故障・復元・全回帰集合差・全bytes照合証拠
  - PRD全受入再照合と未確認事項を保持した引継ぎ
affects: []
actuals:
  tokens: 4333
  tasks: 2
  commits: 2
plan_head_before: ad1fa5d2f636b64d3768c6ebceca6509ee49c4f5
plan_head_after: c9c5f8621158507b39c8d556f9c9c0fbe0936b90
tech-stack:
  added: []
  patterns: [versioned-baseline, exact-byte-diff, external-junit-evidence]
key-files:
  created:
    - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-BASELINE.md
    - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-ACCEPTANCE.md
    - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-HANDOFF.md
  modified: [tests/test_cli.py]
key-decisions:
  - 製品を変えず固定値と既存targetだけを変更し、外部JUnitで指定故障を実証した。
  - requirements完了禁止を優先しIDsをrequirements-coveredへ保持する。
patterns-established:
  - 証拠用basetemp/JUnitは各CLIへ明示しPYTEST_ADDOPTSで子へ継承しない。
requirements-completed: []
requirements-covered: [REQ-17, REQ-18]
coverage:
  - id: D1
    description: 両版の4境界・2変異と既存未読/Unicode/省略形/終端の検査保持
    requirement: REQ-17
    verification:
      - {kind: integration, ref: "312-post-target.xml + 314-post-target.xml (6 passed each)", status: pass}
      - {kind: integration, ref: "312-tracer-target.xml + 314-tracer-target.xml (6 passed each)", status: pass}
    human_judgment: false
  - id: D2
    description: 両版のUnicode故障3名・global診断不一致・復元と回帰集合差・厳密bytes証拠
    requirement: REQ-18
    verification:
      - {kind: other, ref: "verify-evidence.py --mode final --evidence E / verification-final.json", status: pass}
      - {kind: integration, ref: "312-post-full.xml + 314-post-full.xml (3437 passed / 10 subtests each)", status: pass}
    human_judgment: false
  - id: D3
    description: PRD全8 Scenario再照合と学び・未確認状態の引継ぎ文書
    verification:
      - {kind: other, ref: "08-ACCEPTANCE.md / 08-HANDOFF.md artifact existence and committed diff", status: pass}
    human_judgment: false
duration: 1301s
completed: 2026-12-07
status: complete
---

# Phase 08 Plan 01: Python 3.12・3.14 CLI試験互換性 Summary

**製品を変えず試験の固定2か所だけを修正し、両版の対象6件・全3437件と10 subtests、指定Unicode変異検出と復元、退行差集合なしを実証した。**

## Performance

- 開始シェル時刻: 2026-12-07T18:14:58Z。baseline原本採取からactuals計測まで1301秒。
- Task検証・actuals計測完了: 2026-12-07T18:37:08.074757Z（UTC、JSTでは2026-12-08）。
- Tasks: 2/2。Task変更は4ファイル、別途本SUMMARYを追加。
- `actuals.tokens=4333` はtask commit区間の実現diff **17329文字 / 4切上げ**。会話token数や推測ではない。
- `actuals.commits=2` は永続ledger `$(git rev-parse --git-dir)/gsd-plan-head-before-08-01` を読み、base..afterの `git rev-list --count` を実測。本metadata commitと親trackingは計測区間外。実測原本 `E/actuals.json`。

## Accomplishments

- `--min-length`の試験値 `-1_0`→`-10`、runtime-exclusion targetを `test_exclude_parser_tracer`→`test_exclude_parser` に変更。それ以外のソース全bytes不変。
- 両版の全4境界と2変異がGREEN。入力未読・終了2・stdout空・下限診断・全角top・省略形JSON改行/空stderr・引数終端とpear出力を保持。
- 両版fault.xmlの指定Unicode全3名、globalの全4境界とtop診断不一致、全AssertionError/errorなし、復元XML/GREENとharnessの子exit1/復元0を照合。
- 全suite前後の失敗集合差∅、error/skip増加なし。開始manifest347ファイルと期待全bytes照合で製品・依存・他試験・既存planning差分の不変を確認。
- BASELINE/ACCEPTANCE/HANDOFFに版別8run、PRD全8 Scenario、実行結果・学び・未確認事項を記録。

## Task Commits

| Task | Commit | Files |
|---|---|---|
| 08-01-01 | `92f165d733fa519cc068f14be5bb8c399a69caa3` | tests/test_cli.py、08-BASELINE.md、08-ACCEPTANCE.md |
| 08-01-02 | `c9c5f8621158507b39c8d556f9c9c0fbe0936b90` | 08-ACCEPTANCE.md、08-HANDOFF.md |

本SUMMARYは直後の独立metadata commit。全commitは供給root/正確branchを照合、SEQUENTIAL=true、個別path stage、通常hook付き。削除なし。STATE/ROADMAP/REQUIREMENTSは親所有または禁止につき含めない。

## Verification Results

証拠root E（絶対path）:
`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`

各labelの `.json`に完全argv/cwd/関連env/exit/runner秒、`.log`にstdout+stderr、`.exit`にreturncode、`.xml`にJUnit、`-temp/`に隔離コピーと内側証拠。秘密env全dumpなし。両版の実行ファイル・Python/pytest版はBASELINEと `E/{312,314}-environment.json`。

| run label | result | exit |
|---|---|---:|
| 312-pre-full | 6 failed, 3431 passed, 10 subtests passed | 1 |
| 314-pre-full | 3437 passed, 10 subtests passed | 0 |
| 312-pre-target | 6 failed | 1 |
| 314-pre-target | 6 passed | 0 |
| 312-post-target | 6 passed | 0 |
| 314-post-target | 6 passed | 0 |
| 312-post-full | 3437 passed, 10 subtests passed / 134.02秒 | 0 |
| 314-post-full | 3437 passed, 10 subtests passed / 175.25秒 | 0 |

- 312変更前は予定known-sixちょうど。失敗全名はBASELINE/ACCEPTANCEで列挙。未知障害なし。314 pre集合は∅、両版post集合は∅。
- tracer commit後再実行は両版各6 passed / exit0。end-of-phase + automated-only契約でTask2へ継続した。auto_advance/auto_chain=false。
- 312 runtime故障3件、314 runtime故障15件。両版とも `test_exclude_parser[-\uff15-space---exclude]` / `---e` / `---ex` の指定3名を実name属性で包含照合し、各版の全失敗名とreprをACCEPTANCE/verification-final.jsonへ記録。
- 両global faultはexclusion0〜3各4失敗。全角 `--top -５` の期待 `--top must be >= 1` と実際 `argument --top: expected one argument` の不一致とAssertionErrorを全件照合。
- runtime復元72、global復元4は両版GREEN。sys.executable、fault exit1、restored exit0、no error/AssertionErrorの既存assertは不変で外側GREEN。
- 両指定Pythonで `ast.parse` PASS。`verify-evidence.py --mode final --evidence E` はexit0。期待全bytes、manifest、未追跡前後差、8runの集合・env・子/復元XMLを検証し、原本と `E/final-verify.log` / `E/task2-verify.log`へ保存。
- 追加literal command `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` もrootで実行し **3437 passed, 10 subtests passed / 135.51秒 / exit0**。`E/312-literal-clean.log/.exit`。
- `git diff --check "$BASE_HEAD" --` exit0。
- metadata作成前の `hermes argonauts line check` exit0、C6/gsd_commits enforce errors=[]。gsd_unpublishedは意図したpending、gsd_execution warnはSUMMARY未作成/phase verification missing。SUMMARY commit後に再実行して親へ実結果を渡す。phase-wide verifierは親担当でここでは代行しない。

## Files Created/Modified

- `tests/test_cli.py`: 許可された2文字列だけ。新symbol/test/helper/fixtureなし。
- `08-BASELINE.md`: 版別変更前結果・環境・原本hash・失敗全名。
- `08-ACCEPTANCE.md`: 全8run/集合差、故障全名/Unicode/診断/復元、厳密diff、PRD再照合。
- `08-HANDOFF.md`: 結果・学びと先行未確認状態。
- `08-01-SUMMARY.md`: 本実行metadata。Scratch scripts/log/XMLは非commit。

## Decisions Made

計画の固定2か所をそのまま適用。requirements完了禁止をtemplateの一般規則より優先し、`requirements-completed: []`、`requirements-covered: [REQ-17, REQ-18]`とした。先行human_needed/FLAGGED/prohibitionsの解除や製品仕様の訂正なし。

## Deviations from Plan

製品/試験の差分範囲、2 task、正式8run、必須受入は計画どおり。追加literal commandの採取設定だけ一度失敗し、試験外envを修正して再実行した（下記）。ソース範囲拡張なし。STATE/ROADMAP/requirements更新は親の明示契約により実行しない。

## Issues Encountered

- 補助literal runへPYTEST_ADDOPTSでbasetemp/JUnitを渡したところ、子が祖先basetempをusage errorで拒否し15 failure/exit1となった。`E/312-literal.log/.exit`を保持。`E/literal-capture-diagnosis.json`でcollect-only exit4とconfig source=PYTEST_ADDOPTSを再現。envからartifact optionを除去しliteral commandを再実行してGREEN。正式8runは明示CLI引数/前後固定envで最初から正常、known-six/製品回帰へ混ぜない。
- `python -c`による構文確認commandは実行ポリシーで拒否。設定やhookを回避せずScratch `check-syntax.py`をwrite_fileで作り両指定PythonでAST確認成功。
- verification-before-completion skillのloadと新規学習skill保存はexecute-phaseのrole制限で拒否。スキルを変更せず公式executor手順で検証し、学びはHANDOFFに残した。
- 両版Fullは30秒超Nyquist WARNINGを保持。短縮やtimeout変更をしていない。

## Known Stubs / Threat Mitigations

新TODO/FIXME/placeholder/skipなし、未実行verifyなし。T-08-01は指定版とfresh baseline、T-08-02は厳密2置換/全manifest、T-08-03は分離証拠/実体重複排除/XML照合で対処。T-08-SCはinstallなし/依存無変更。新認証・ネットワーク・DB・schema・trust surfaceなし。ASVS認証の主張ではない。

## Unresolved / Human Judgments

REQ-17/18双方は `unclassified/unresolved/verification=null` のFLAGGEDを保持。Phase06/07と先行Phase01/02/04のhuman_needed、未確認prohibitions、Phase06 low security OPEN2、既存文書と実装差はHANDOFFに継承。今回の自動GREENは人の理解・受入・利用者成果や別環境/性能を実証しない。

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

08-01計画2 taskとmetadataを親へ返す。親が独立post-wave suite/gates/reviewer/verifierとtrackingを担当する。kanban lifecycle、push/PR/merge、次phase/milestone処理、親task closeは行わない。

## Self-Check: PASSED

BASELINE/ACCEPTANCE/HANDOFF/SUMMARYの存在、両task commitの現branch ancestry、evaluation-scope resolved/2 commits/unreachable空、永続ledger base..afterの実測actuals、版別8runと故障/復元/集合差/全bytesのfinal gateを確認。summary frontmatter validateはvalid=true、missing/invalidValue空。git diff --checkはexit0。最終照合ログは `E/summary-self-check.log`。本metadataを直後に通常hook付きでコミットする。
