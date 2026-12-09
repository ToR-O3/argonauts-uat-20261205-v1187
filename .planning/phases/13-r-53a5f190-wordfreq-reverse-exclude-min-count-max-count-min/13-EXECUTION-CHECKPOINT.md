# Phase 13 — Nyquist gap-plan checkpoint

## 再開の入力と実行境界

- 実行入口: `gsd-execute-phase 13`、追加flagなし。
- 枝: `argonauts/line/r-53a5f190`、公式protected判定false。
- `init.execute-phase` と `phase-plan-index` は3 PLAN/3 SUMMARY、13-01/02 complete、13-03 halted、runnable 0を返した。既存Task1を再実行しない。
- I1の同一停止事由への回答 `Skip (mark incomplete)` を適用。13-03-02最終監査はskipped / incomplete / unverified。旧故障件数期待25/実在30は修正しない。未コミットの試験175行は保存し、完了commitを作らない。
- 利用者の明示指示に従い `aggregate_results` からフェーズ検証へ進んだ。通常のhaltを自動解除したのではなく、この停止事由に限る明示継続である。

## verify_phase_goal / verify:post

公式hook順はNyquist（validate-phase）→security（secure-phase）→UI（ui-review）。先頭のNyquistで新しいgap-plan選択が必要になったため、後続hook・code review・regression gate・独立verifierはまだ実行しない。

`query verification.status` の実結果は `status: missing` / `route: execute-phase`。`13-VERIFICATION.md` はまだない。`human_needed`、フェーズ合格、全計画完了は主張しない。

## Nyquist discovery（State A）

既存 `13-VALIDATION.md` があるためState A。既存draftは人の選択前にvalidatedへ書き換えない。pytest環境はpyproject.tomlのdev extra、既存Python3.12環境を使用し、新規installなし。

全3 PLANの6 tasksと3 SUMMARYを照合し、実在 `tests/test_reverse.py` と旧 `tests/test_cli.py`、既存scratchの実JUnitを直接確認した。下表の件数はSUMMARYの転記ではなく、XMLのtestcase/failure/error/skipped要素を今回読み直した結果。全表行でfailure/error/skippedは0。

| Task | Requirements | 存在する試験・既存JUnit | 分類 |
|---|---|---|---|
| 13-01-01 | REQ-25/26/27 | tracer/help + 旧help、task1-verify.xml 15件 | COVERED（技術部分） |
| 13-01-02 | REQ-25/27 | parser/existing + 旧guards、task2-first.xml 100件 | COVERED（技術部分） |
| 13-02-01 | REQ-25/27 | tracer/composition、task1-verify.xml 10件 | COVERED（技術部分） |
| 13-02-02 | REQ-25/27 | output/empty/errors/pipeline + 旧pipeline、task2-first.xml 204件 | COVERED（技術部分） |
| 13-03-01 | REQ-25/26/27 | 固定pin互換、task1-all.xml 1191件 | COVERED（技術部分） |
| 13-03-02 | REQ-25/26/27 | 7故障+Scenario追跡、task2-verify.xml 8件はgreen。ただし最終証拠監査未完了 | PARTIAL（監査証拠） |

既存wave1/2/3のXMLはそれぞれ6507/6707/7906件でfailure/error/skipped 0。これを今回の全試験再実行の結果や独立verifier合格と混同しない。7故障のharnessと30 Scenario表は実ファイルに存在するが、Task2の未完了監査をgreenへ変更しない。

Python3.14はI1の既回答どおり **この環境で確かめられない（未検証）**。導入・再計画なし。この既回答やG2のfull待時間了承を、新しいNyquist gap-plan選択への包括承認には使わない。

## 公式の回答待ち

出典: `gsd-core/workflows/validate-phase.md` Step 4。

表示用の問い: 13-03-02は試験8件が成功していますが、最終証拠監査は指示どおり未完了・未検証です。Nyquist検証で、この検証不足をどう扱いますか？

公式の問いとして記載されている原文:

> Call AskUserQuestion with gap table and options:

選択肢（原文順）:

1. Fix all gaps
2. Skip — mark manual-only
3. Cancel

公式の推奨はない。前回は監査失敗時のRetry / Skip (mark incomplete) / Stop (investigate)であり、このNyquistの問いとは異なる。独断でmanual-onlyへの変更・試験追加・キャンセルを選択しない。Task2を未完了のままにする既回答は尊重したまま、公式の新しい問いを返す。

## 未解除の境界

REQ-25/26/27のunclassified/unresolved/flagged、禁止2件、人の受入・help明瞭性・先行human_needed、low OPEN2は解除しない。承認済み要求・仕様・設計・PLANは無変更。phase.complete、次フェーズ計画、マイルストーン完了、push、PR、mergeは行わない。

## 今回の試験

指定原形 `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` を追加pytest引数なしで再実行した。process `proc_0cf3403efd95` は終了0、**7906 passed, 10 subtests passed in 818.29s (0:13:38)**。これは機能試験の成功であり、未完了監査・Python3.14未検証・独立phase verification・人の受入を代替しない。fullの30秒超は既存G2了承の別評価を保持する。
