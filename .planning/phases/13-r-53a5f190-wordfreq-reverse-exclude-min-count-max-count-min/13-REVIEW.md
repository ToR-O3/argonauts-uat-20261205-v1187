---
phase: 13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min
reviewed: 2026-12-09T18:05:25Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - tests/test_cli.py
  - tests/test_reverse.py
  - wordfreq/__main__.py
findings:
  critical: 0
  warning: 1
  info: 0
  total: 1
  necessity: 0
status: issues_found
---

# Phase 13: Code Review Report

**Reviewed:** 2026-12-09T18:05:25Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

対象3ファイルの全文を読み、追加前pin `e6f647f3a1c830c064dbf3ab39de910323cdba5f` との差分を区別して独立レビューした。`tests/test_reverse.py` の未コミット175行も対象に含めた。製品の今回追加差分に、再現可能な動作不良・セキュリティ欠陥は確認できなかったが、新規のScenario追跡試験に必要条件の消失を見逃す信頼性上の問題を確認した。

- **Scopeはdegraded:** 公式 `check evaluation-scope --phase 13 --raw` は `status: degraded`、`reason: no-task-commit-rows`、`source: phase-range`。返されたfilesは上記3ファイルと一致。resolverの `rangeBase` は `8eb798516f3b35d51863bdbb467984a49a84ab19` だが、今回変更の識別は依頼どおり固定pinを使用した。SUMMARY由来のtask-commit unionが正常解決したとは扱わない。
- Python向けのbare except、mutable default、eval/exec、文字列によるコマンド注入、ファイル操作の資源管理を確認。呼出先のaggregator、formatters、sources、tokenizerと仕様差分を参照し、選択・反転・分母・エラー境界を照合した。長い試験関数や書式の好み自体はfindingにしていない。necessity rubricは読込済みで、根拠を満たすfindingなし。
- `HERMES.md` とproject-localの `.hermes/skills` / `.agents/skills` は存在せず、configured agent-skills queryは空。fallowはdisabled、外部reviewer laneなし、fixなし。ignoredファイルはレビュー対象外。

## Narrative Findings (AI reviewer)

## Warnings

### WR-01: WARNING — Scenario追跡が必要node集合を検証せず、7故障のうち6件を失っても成功する

**File:** `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-53a5f190/work/tests/test_reverse.py:749-757`

**Classification:** WARNING

**Issue:** `test_reverse_scenario_traceability` は各Scenarioについてfunction名とS番号が合うnodeが1件以上あることしか検証しない。特にS30ではS番号照合も省略し、`test_reverse_faults` のどのparamでも1件あれば成功する。したがって正本S30が要求する7種類の検出条件や、他Scenarioの両形式・引数順序などの必須条件が一部消失しても追跡検査はGREENになる。単なる試験名や表記の問題ではなく、必要な回帰検出器の欠落を検出できない試験信頼性の問題。

**Evidence:** 原本は変更せずscratchへ試験2ファイルと実仕様をコピーし、scratch側の663行目だけを `@pytest.mark.parametrize("mutation", ["M1"])` に変更した。実際のcollect-onlyを内包する同追跡試験をPython3.12で実行すると **`1 passed in 2.16s` / exit 0**。生成された `scenario-nodes.json` のS30は `tests/test_reverse.py::test_reverse_faults[M1]` の1nodeだけだった。M2〜M7が存在しないのに追跡試験が成功することを再現した。これは現行の7故障が失敗しているという指摘ではなく、その完全性を保護するassertの不足である。

**Fix:** Scenarioごとに必須のexact qualified node集合、または仕様で必要な各軸の期待集合をテスト側に明示し、collectionとの集合包含をassertする。少なくともS30は `[M1]`〜`[M7]` の7nodeすべてを必須にする。両形式・反復・help順序等も必要条件ごとに照合し、存在するnodeから期待集合を自己生成しない。「必須paramを1件除去すると追跡試験が失敗する」局所回帰も追加する。実JUnitでの実行済み・非skip照合は別の監査責務として維持する。

## Verification / Limits

- 原本への局所実行：`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-independent-review-local" tests/test_reverse.py -k 'not wave_terminal and not test_reverse_compatibility'` → **302 passed, 1191 deselected in 44.90s / exit 0**。7故障harnessと追跡試験も含む。これはfull合格の代用ではない。
- 上記欠落注入probeの実行root：`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase13-review-trace-probe`。証拠：同scratch配下の `phase13-review-trace-evidence/test_reverse_scenario_traceabi0/scenario-nodes.json`。probeでは試験の故障paramを除去しただけで、製品変更なし・架空のcollection生成なし。
- 親が指定原形fullを実行中のため、子でfullを再実行していない。Python3.14はpytest未導入につき**この環境では未検証**、installなし。
- I1によりTask13-03-02の最終監査は **manual-only / incomplete / unverified** のまま。旧故障件数の期待25対実在30を訂正・再監査せず、今回の局所GREENから監査完了へ読み替えない。WR-01はその停止事由の再分類ではなく、対象ソースの独立した信頼性finding。
- 既存dirty、承認文書、state、製品・試験原本を変更せず、リポジトリへの新規書込は本レポートのみ。commit・board操作なし。原本 `tests/test_reverse.py` の未コミット差分は引き続き175行追加、対象sourceの `git diff --check` はexit 0。
- requirements、人の受入、help明瞭性、先行human_needed、未分類・禁止flags、low OPEN2は解除していない。本レポートはphase完了や全Python/OS対応・性能保証を認定しない。

---

_Reviewer: gsd-code-reviewer_
_Depth: standard_
