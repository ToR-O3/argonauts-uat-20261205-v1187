---
phase: 12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode
reviewed: 2026-12-08T11:25:49Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - tests/test_aggregator.py
  - tests/test_cli.py
  - wordfreq/__main__.py
  - wordfreq/aggregator.py
findings:
  critical: 0
  warning: 0
  info: 0
  total: 0
  necessity: 0
status: clean
---

# Phase 12: Code Review Report

**Reviewed:** 2026-12-08T11:25:49Z  
**Depth:** standard  
**Files Reviewed:** 4  
**Status:** clean

## Summary

指定4ファイルの全文と実差分を読み、3 PLAN・3 SUMMARY、最大長の正本spec、VALIDATION、および呼出先のtokenizer/sources/formattersと照合した。今回の変更に起因する、再現・根拠のあるバグ、セキュリティ欠陥、試験信頼性の問題、不要な防御処理は認めなかった。指摘IDなし。これは対象範囲のコードレビュー結果であり、機能受入・人の明瞭性判断・未確認flagの解消ではない。

**スコープ警告（未解消）:** 公式evaluation-scopeの受領結果は `degraded` / `phase-range` / `no-task-commit-rows`。SUMMARYのTask Commits表形式がresolverと不一致であり、task-commit unionの解決成功とは扱わない。指定baseは `491aa06f8b99b986d0e688ed83782c69198eed06`。明示された上記4ファイルをレビューし、機能実装の `3621ba3..HEAD` 差分も補助照合した。受領結果ではmissingOnDisk/unreachable/outsideUnionなしだが、この補助照合によってdegraded警告を解除していない。fallow・外部reviewer evidenceは提供されておらず、その実行・検証を主張しない。

## Narrative Findings (AI reviewer)

該当なし。BLOCKER / WARNINGとして報告できる実欠陥は0件、Info・necessityも0件。

### 確認した境界と根拠

- `wordfreq/aggregator.py:37-40` は正規化済みキーに包含上限を適用し、None/空でも独立Counterを返す。`tests/test_aggregator.py:10-32` は境界一致、casefold後キー、大整数、None/空、入力不変と結果変更後の独立性を固定期待値で検査する。
- `wordfreq/__main__.py:41-89,124-129,146-158` は最大長actionだけの次値分類、parse単位の状態復元、完全名限定、stdlib int変換、既存下限優先順を維持する。実action・曖昧候補を消費しない条件と再利用試験（`tests/test_cli.py:338-471`）を照合した。局所分類は3.12の実際の負整数表記差への対処であり、不要な防御処理とは判定しない。
- `wordfreq/__main__.py:165-176` は除外後分母を選別前に取得し、回数上下限→最小長→最大長→頻度top→表示sort→既存formatterの順を保つ。逆転による入力読込の迂回はなく、入力取得失敗の経路も維持する。
- `tests/test_cli.py:14-117` の固定6source fixture・遅延取得・旧新比較はHEADをbaselineへ代用しない。具体oracleと既存help説明の比較を備える。`120-233` の8故障harnessは一意anchor/AST、baseline/fault/restoredの終了0/1/0、対象件数・同node集合、全対象AssertionError、error/skipなし、実checkoutのbytes不変を要求する。
- 既存spy/故障注入点の移行も実差分と照合した。`test_max_count_pipeline`、`test_exclude_pipeline`、`MinCountPipelineTests`、`test_min_length_full_pipeline` は新Counter直前identityを追跡し、既存出力・分母oracleを緩めていない。

### 今回の実行確認と限界

checkout rootで以下を実行した。全commandは `PYTHONDONTWRITEBYTECODE=1`、`-p no:cacheprovider`、basetempはTMPDIR配下。3.12には指定の `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages` を使用した。

| Runner / selector | 実結果 |
|---|---|
| `/usr/bin/python3 -m pytest -q ... tests/test_aggregator.py tests/test_cli.py -k 'max_length and not wave_terminal'` | 204 passed、6155 deselected、31.11秒、exit 0 |
| PLAN指定3.14 venvの `python3 -m pytest -q`、同selector | 204 passed、6155 deselected、27.45秒、exit 0 |
| 3.12、既存4配線群 `test_max_count_pipeline test_exclude_pipeline test_min_length_full_pipeline MinCountPipelineTests`（各 `tests/test_cli.py::` qualified） | 15 passed、0.50秒、exit 0 |
| `git diff --check` | exit 0 |

両版の204件は8故障harnessを含む。今回full suiteと重いwave_terminal直積は再実行していない。親から受領した独立全回帰6413 passed / 10 subtests、両runner full成功・package compile成功は別工程の証拠として区別し、このレビュー自身の実行数に加算しない。

**待時間の留保:** 今回の3.12集約selectorは31.11秒で30秒目標を超えた。behaviorとmutationを一緒に走らせたレビュー用commandであり、分割した既存quick commandの所要時間を否定・置換するものではない。`12-VALIDATION.md:35-55,107-111` のPhase12固有の全回帰待時間例外、待時間WARNING、`nyquist_compliant: false` を保持する。高速化・30秒準拠を主張しない。性能自体は今回の欠陥分類対象外であり、既知の待時間警告を新しいソースfindingとして二重計上しない。

継承low OPEN2、未分類REQ・禁止flag・human_neededは本レビューで閉じない。追加verification-before-completion skillは現在パートのallow-listで読込拒否されたため、既読reviewer roleと上記実tool出力で完了を確認した。製品・テスト・要求・設定・state・PLANは編集せず、本レポートのみ作成。commit/push/PR/merge・phase完了操作なし。

---
_Reviewer: gsd-code-reviewer_  
_Depth: standard_
