# Phase 13 — 計画検査・G2解決反映

## 作成物と検査

3 PLAN / 3 waves / 6 tasks。REQ-25/26/27、D-01〜D-11、正本全30 Scenarioを計画へ割当済み。製品・試験実装は未実行。

- 初回独立checker: blocker 1（RESEARCH Open Questionsの解決記録不足）、warning 1（Check8b待時間）。
- revision1: 研究側にRESOLVEDと既存計画での扱いを追記、短時間候補・計測・例外台帳を具体化。commit ee61d3b。
- 再独立checker: blocker 0 / warning 1 / info 0。研究解決記録はPASS。全30 Scenarioと構造・依存・責務・互換境界を確認。
- 公式verify-command-paths: 10件すべてnot_applicable、readError null、blocker/warning 0。Python対象パスの実在確認を意味しない。
- 公式verify-failure-directions: 10件すべてok、readError null、blocker/warning 0。
- revision2: REVISION_CONFLICT。変更なし、iteration消費なし。人の制約判断待ちでchecker再実行しなかった（下記G2で解決）。

## P13-NYQUIST-8B — G2解決適用・独立再検査完了

必須full-suite gateの追加前3.12実測は480.09秒。G2により30秒基準はこの依頼の試験範囲の局所確認だけへ限定され、各wave末の両Python fullは別評価の必須gate、その30秒超WARNINGは明示了承済みとなった。新しい短時間selectorは未作成・未計測で、30秒以内達成や独立checker合格は宣言しない。計画工程で実装・高速化を行わず、試験省略・oracle弱化・automated外への隠蔽・速度捏造も行わない。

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

当時は現出力を警告付きで承認する選択肢を提示せず、公式どおり制約解決の回答を待った。現在は `.argonauts-line/framework-answers.json` のG2 choice=1およびnotesが「短時間の確かめと、全回帰の関所を別々に評価する」案を明示選択済み。notesの指定を解決の根拠とし、番号や表示labelだけから別案を推定しない。

### G2反映済みの範囲

- CONTEXT、既存3 PLAN、VALIDATION、RESEARCH、SOURCE-AUDITに同じ評価分離を反映。3 PLAN / 3 waves / 6 tasks、REQ-25/26/27、D-01〜D-11、全30 Scenario、7故障・全直積・旧node保持は変更しない。
- 各wave末の3.12 fullコマンドを保持し、3.14 fullと版/pytest前提確認もautomated内へ明示、直後fails_whenを付けた。3.14 pytest未導入の観測を残し、不足なら停止して親へ実行準備不足を返す。無断install・3.12だけでの合格なし。
- full超過WARNINGのみ了承済み。新局所selectorの実測、3.14環境整備、その他の未承認flags、人受入を承認済みにはしない。高速化調査・新PLAN・実装・研究の再実行なし。
- この継続はworkflow §12 / Conflict Return §5に基づくrevision再開。Existing Plansの選び直しを求めず、最終checker・状態完了・commitは親担当。

補足（前回の判断記録）: `query config-get workflow.plan_review_convergence --raw` は Key not found。公式の失敗閉鎖に従い、収束モードを推定せずREVIEWSのconflict slotを作成/更新せず、直接の人判断要求を返した。今回の解決はG2 notesに基づき適用済みで、同じ選択を再要求しない。

## G2反映後の構造検証

- 既存3 PLANそれぞれに `query frontmatter.validate <path> --schema plan` と `query verify.plan-structure <path>` を実行。全6呼出しexit0、全valid:true、structure errors/warnings空、task_countは各2。
- 13個のautomated本文すべてをbash -nで検査しexit0、直後fails_whenを全件確認。各waveの両版fullコマンドを確認した。これはshell構文検査であってpytest実行ではない。
- Git HEADとの比較で全6 task本文・3 PLAN frontmatter・D-01〜D-11・RESEARCH/SOURCE-AUDITの各30 Scenario対応表の不変を確認。15個の異なるcontext参照は実在し、既存製品/試験参照はtracked、新tests/test_reverse.pyは作成予定と明示。集約PRDは既存の未追跡入力であり本改訂では変更していない。
- revision担当の `git diff --check` exit0。revision変更は本phaseの計画文書8ファイルだけ、製品・試験の変更/実行なし。

## 最終独立checkerと計画完了ゲート

- 独立gsd-plan-checker: `## ISSUES FOUND`、blocker 0 / warning 0 / info 1。INFOのみのため公式revision-loopに従い再改訂なしで受理。REQ-25/26/27、D-01〜D-11、正本全30 Scenario、3 PLAN / 3 waves / 6 tasks、依存・責務・固定oracle・patternを確認した。
- INFO: 局所確認の30秒達否と、G2で超過了承された必須full gateの結果を分けて報告する。新局所selectorは未作成・未計測で、違反ではなく実装時の記録上の助言。G2解決は一貫して反映済み。
- 親が公式probeを再実行し、verify-command-pathsは13件すべてnot_applicable、verify-failure-directionsは13件すべてok、両方readError null・blocker/warning 0。Python対象パスの実行可能性を証明する結果ではない。
- 公式decision coverage gateは既存configで無効のためskipped。D-01〜D-11の網羅は独立checkerで確認し、自動合格とは称さない。
- 公式post-planning gap analysisはREQ-25〜27を3/3 covered、uncovered 0。CONTEXT決定の抽出0件はformat mismatch advisoryとして保持し、独立照合で補う。
- 公式state.planned-phaseによりPhase13の計画完了を記録し、roadmap.annotate-dependenciesで3 wavesを記録した。実装開始・人の受入・製品の合格を意味しない。

## 保持状態

STATEの計画完了だけを公式APIで記録した。VALIDATIONはdraft、nyquist_compliant:false、wave_0_complete:false、Approval pending（局所未計測・全gate未実行、full超過の了承とは別）。人受入・未分類3件・禁止2件・先行human_needed・low OPEN2は未解除。3.14はpytest未導入の観測のまま、必須fullを削らず対応保証を追加しない。push・PR・branch操作・実装工程への遷移なし。

line checkの最終結果は本カードの完了metadataへ記録する。gsd_unpublishedは結果返却前にはpendingになり得るため、未確認状態を合格と断定しない。
