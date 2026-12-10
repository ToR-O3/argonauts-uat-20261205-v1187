# Phase 15 — Execution Gate Results

## Resume / explicit decisions

2026-12-10の再実行。公式`query init.execute-phase 15`は3計画・3 SUMMARY・未実行0を返し、`query verification all-summarized <phase_dir> --phase-marked false --plan-index <actual index JSON>`は **decision:resume-at-gates / status:missing**。計画を再実装せずaggregate_resultsから検証ゲートを再開した。

| Wave | Plan | Outcome |
|---|---|---|
| 1 | 15-01 | 実装・認可済み27期待更新が完了 |
| 2 | 15-02 | 固定境界試験が完了 |
| 3 | 15-03 | 互換4612件・六故障・34 Scenarioは実証済み。Task2旧監査のみ未完了・未検証として明示skip |

`.argonauts-line/framework-answers.json` I1の同一gateへの第4回答に従い旧監査を直さず、新計画を追加せずフェーズ検証へ進む。要求・仕様・設計は変更しない。全3計画成功とは主張しない。

## verify:post hooks

- Nyquist: 15-VALIDATION.mdをstatus:validatedへ更新。REQ-28〜32すべて既存自動試験coverageあり。今回局所326 passed / 4612 deselected / 10.25s / exit0。旧監査・3.14はmanual-only/未検証を保持しnyquist_compliant:false、wave_0_complete:false。
- Security: ASVS1、計画時registerあり、high以上OPEN0。medium T-15-06は旧証拠不足を保持してOPEN（非blocking）。15-SECURITY.mdを作成。先行OPENの受容・解消なし。
- UI: 独立gsd-ui-auditorがCLI-onlyをコード・依存・検索で確認、全6pillar N/A。無関係な既存サービスへ接続せず、キャプチャなし。15-UI-REVIEW.md。

## execute:post code review

独立gsd-code-reviewer、standard、製品2+試験3の5ファイル。critical0 / warning0 / info0、status:clean。評価scopeはdegraded/no-task-commit-rows・phase-range fallbackであり、15-REVIEW.mdに明記。構造prepassはinactive、外部lane指定なし。指摘/既存ledger/fix reportなしのためper-finding dispositionはcleanでskip。TDD capability hookはinactive（実装のtests-first証拠は既SUMMARYで保持）。

## Regression gate / required exact full suite

prior VERIFICATIONは9ファイルあり、参照する試験は以下の6ファイルである：

- tests/test_aggregator.py
- tests/test_cli.py
- tests/test_formatters.py
- tests/test_reverse.py
- tests/test_sources.py
- tests/test_tokenizer.py

ユーザー指定の次の**原形fullコマンド**をworkspace rootで実行し、上の全先行ファイルと新機能を含むsupersetとして回帰評価した。別のscope-only実行を行ったとは主張しない。normalize-test-commandの出力も同じone-shot commandで、watchなし。

```sh
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q
```

**実結果: 1 failed, 12843 passed, 10 subtests passed in 1051.28s (0:17:31) / exit1**。

失敗は **tests/test_reverse.py::test_reverse_scenario_traceability** のみ。tests/test_reverse.py:747が既存旧仕様 `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` を開く際のFileNotFoundError。土台G1から同一の既知範囲外1件であり、I1第2回答どおり修復せず残す。**新回帰0、full greenではない**。前回12843 passed/既知1 failedと同一件数・同一失敗であり、新たなskip/errorはpytest summaryにない。

実行handle: process_manage session **proc_4c645626f848**、commandは上記原形、completion_reason:exited、exit_code:1。terminalは1800秒の上限を指定して開始。途中process_manageの180秒wait timeoutは待機windowのみで、試験timeout/exit124ではない。最終実行は正常にexit1で終了した。既存workflow.test_gate_timeoutキーは未設定（照会Error: Key not found）、設定は書き換えていない。これはユーザー指定fullの実行・superset証拠であり、既定600秒のscoped gateを走らせたという主張ではない。

Python3.14は今回I1第1回答に従いpytestを入れず、**この環境で確かめられない（未検証）**。成功を代替しない。

## Preserved holds / terminal boundary

旧監査期待25対実在30+reverse7、pre/post各22件baseline不足は未完了・未検証。旧known failure、先行human_needed、REQ FLAGGED、禁止2件unverified/flagged、edge3件unresolved/null/flagged、先行low OPEN2とmedium OPEN1/WR-01を解除しない。利用者成果・人承認を自動試験成功から推論しない。

この後は独立verifierに渡す。human_neededならUAT項目を保存して本パート停止。phase.complete・次フェーズ計画・マイルストーン完了・push/PR/mergeは実行しない。
