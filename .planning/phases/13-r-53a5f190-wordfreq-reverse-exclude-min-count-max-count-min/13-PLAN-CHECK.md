# Phase 13 — 計画検査・回答待ち

## 作成物と検査

3 PLAN / 3 waves / 6 tasks。REQ-25/26/27、D-01〜D-11、正本全30 Scenarioを計画へ割当済み。製品・試験実装は未実行。

- 初回独立checker: blocker 1（RESEARCH Open Questionsの解決記録不足）、warning 1（Check8b待時間）。
- revision1: 研究側にRESOLVEDと既存計画での扱いを追記、短時間候補・計測・例外台帳を具体化。commit ee61d3b。
- 再独立checker: blocker 0 / warning 1 / info 0。研究解決記録はPASS。全30 Scenarioと構造・依存・責務・互換境界を確認。
- 公式verify-command-paths: 10件すべてnot_applicable、readError null、blocker/warning 0。Python対象パスの実在確認を意味しない。
- 公式verify-failure-directions: 10件すべてok、readError null、blocker/warning 0。
- revision2: REVISION_CONFLICT。変更なし、iteration消費なし。人の制約判断待ちでchecker再実行しない。

## 残件 P13-NYQUIST-8B

必須full-suite gateの追加前実測は480.09秒で、Check8bの30秒超WARNINGが残る。新しい短時間selectorは未作成・未計測で、例外台帳や将来計測の約束だけで解消しない。公式VALIDATIONテンプレートと既存PLANは各wave末full-suiteを要求する。計画工程で実装・高速化を行わず、試験省略・oracle弱化・automated外への隠蔽・速度捏造も行わない。

## 公式Conflict Returnの人判断

根拠: gsd-core/references/revision-loop.md、Conflict Return §3（142〜146行）。

> present the conflict and its alternatives to the user and ask which to take

公式選択肢（同順）:
1. adopt a named alternative
2. override the named constraint and apply the hint
3. amend the constraint itself

計画担当の代替案:
- 別途承認した実装工程で短時間経路を作成・実測（必須fullの警告はなお残るため、それ単独で解消とはしない）。
- 全回帰・oracleを保持する高速化調査・実測工程を別途承認（30秒以内達成は未確定）。
- 短時間経路と長時間full gateを別評価するよう、人が待時間要件の適用範囲を改定して再評価。

現出力を警告付きで承認する選択肢はこのConflict Returnでは提示せず、公式どおり制約解決の回答を待つ。公式に推奨番号はない。どの案も選んでいない。

補足: `query config-get workflow.plan_review_convergence --raw` は Key not found。公式の失敗閉鎖に従い、収束モードを推定せずREVIEWSのconflict slotを作成/更新していない。直接の人判断要求を返す。

## 保持状態

STATEをReady to executeへ更新していない。VALIDATIONはdraft、nyquist_compliant:false、wave_0_complete:false、Approval pending。人受入・未分類3件・禁止2件・先行human_needed・low OPEN2は未解除。3.14はpytest未導入で保証を追加しない。push・PR・branch操作・実装工程への遷移なし。

`hermes argonauts line check` 終了0、C6/skill_reads/gsd_plans/gsd_commitsはerrors空。gsd_unpublishedは結果返却前pending（合格と断定しない）。
