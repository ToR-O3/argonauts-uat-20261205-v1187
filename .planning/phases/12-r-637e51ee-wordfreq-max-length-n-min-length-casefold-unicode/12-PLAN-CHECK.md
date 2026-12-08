# Phase 12 — 計画検査と停止位置

## 作成物

3 plans、3直列waves、6 tasks。12-01は最大長E2E tracerと局所parser、12-02はhelp/既存機能併用、12-03は固定baseline省略互換と8故障検出。実装・公開は未実施。

## 独立checker結果

`## ISSUES FOUND` — blocker0、warning1。REQ-22〜24、D-01〜11、S01〜31を確認。3計画構造はvalid。26コマンドのfailure-directionsはok、path probeはnot_applicableであり実行可能性証明ではない。

```yaml
issues:
  - plan: "12-01, 12-02, 12-03"
    dimension: nyquist_compliance
    severity: warning
    required_property: "自動検証の30秒超の待時間は、Dimension 8bの警告として扱い、例外扱いには当該Phaseの明示的な判断根拠が必要である。"
    description: "各wave両Python全回帰を必須としている。追加前実測250.16秒/341.53秒はCheck8bの30秒を超える。Phase12固有の例外承認なし。quick分離と警告記録だけでは解消しない。新設試験時間も未測定。"
    task: "各planのwave終端verification"
    fix_hint: "両版全回帰を削らず、quick/終端gateの区別と既知待時間・新設試験の測定/分割方針を示し、人の例外判断を求める（非拘束の例）。"
```

## Revision返却

`## REVISION_CONFLICT`、変更なし。D-09/D-10と各wave両版全回帰の固定条件を守ると、現時点で30秒以内の待時間・例外成立を自律的には示せない。

代替案（判断未実施）:
- 両版各wave全回帰を維持し、Phase12固有の例外判断を人へ求める。
- 例外を認めず、全件保持で30秒以内を満たす方式の変更を検討する（現時点未証明、固定条件変更には人の承認が必要）。
- 警告未解決のまま判断まで保留する（解消としない）。

iteration_count=1、prev_issue_count=1、conflict_return_count=1。衝突は修正回数を消費しない。checker再起動/要件ゲート/STATE planned更新には進んでいない。

## 公式§12で停止

衝突処理の前提として実行した `query config-get workflow.plan_review_convergence --raw` は終了1:

`Error: Key not found: workflow.plan_review_convergence`

公式手順のfail-closed停止文:
`BLOCKED: cannot read workflow.plan_review_convergence.`

設定値を推定・補完せず保持。convergence記録先の判定ができないため衝突記録の条件分岐には進まない。再開時は人の設定回答を得て公式§12のConflict Returnへ戻り、上の待時間衝突を人へ提示する。先行Phaseの承認は流用しない。設定をfalseへ自己決定しない。

表示用の設定問いはgate-prompts.mdのtoggle-confirm（Enable {feature_name}? / Enable / Disable）を適用し、推奨は付けない。設定回答は待時間例外の承認を意味しない。nyquist_compliant:false / approval pendingを維持し、技術的計画検査を人受入・実装成功と呼ばない。

## 再開：設定回答の適用とConflict Return gate

framework-answers.json のG2回答「無効にする」と追記を受領。今回の計画では `CONVERGENCE_ENABLED=false` として扱う。`.planning/config.json` は変更しない。収束処理用REVIEWS記録は行わない。この回答はNyquist待時間警告の例外承認ではない。

公式 revision-loop.md のConflict Return §3へ復帰。既存の衝突は未解決で、iteration_count=1 / prev_issue_count=1 / conflict_return_count=1 を保持する。checkerの再起動・計画の完成扱い・実装・公開へは進まない。

公式の動的な衝突解決問い（同文を回答メタデータのsourceへ転記）:

Question: Which resolution should be applied to the Phase 12 validation-latency conflict?

1. Adopt the named alternative: retain full regression on both Python versions at every wave and explicitly approve a Phase 12 exception to the 30-second validation-latency target (existing measurements: 250.16 seconds / 341.53 seconds; new tests remain unmeasured).
2. Override the named constraint: authorize changing D-09/D-10 and the per-wave full-regression requirement so the planner can propose a different validation strategy for the 30-second target.
3. Amend the constraint itself: provide revised validation-latency and regression requirements before the planner resumes.

推奨なし。1は当該Phaseの例外を明示承認する選択で、警告未解決のまま無条件に出力を受け入れる選択ではない。2/3も選択のみで30秒達成を証明した扱いにはしない。人の選択後は同じplanner修正ステップに戻り、選択を適用した実際の返却を確認する。

## 再開：Phase12固有の例外承認を適用したplanner修正

上記checker結果・REVISION_CONFLICT・設定停止は当時の履歴として保持する。今回 `.argonauts-line/framework-answers.json` のG2第2エントリ choice="1" を受領し、同じ修正ステップへ復帰した。依頼者の追記原文:

> 30秒の目標の例外を承認します。両方の Python での全回帰は依頼の確かめに要るので、各 wave でそのまま残してください。新しい計画は足さずに、計画の確認に進めてください。

required_propertyへの対応: 30秒超をDimension 8b warningとして残し、依頼の確認に両版全回帰が必要とのPhase12固有の明示的判断根拠を3 PLAN・VALIDATION・SOURCE-AUDITへ記録した。全waveでPython3.12/3.14の全回帰を維持し、quick/終端gateを区別する。追加前250.16秒/341.53秒は既知、新設試験時間は未測定。実装時の各command測定、quick超過時のparam/故障分割・全件保持、重い直積の終端full実行方針を維持する。30秒達成や高速化は主張しない。

この承認により、例外判断欠如によるpending REVISION_CONFLICTはplanner側で解消。新plan・新task・新研究・実装・設定編集なし。D-01〜D-11/REQ-22〜24/S01〜S31、全task/commandは維持する。CONVERGENCE_ENABLED=falseは今回の回答適用だけでconfigを変更しない。再開時のiteration_count=1 / prev_issue_count=1 / conflict_return_count=1を履歴として保持し、この修正でカウンタを自律更新しない。

nyquist_compliant:false / wave_0_complete:false / 技術sign-off pendingは維持。先行human_needed・未分類/禁止flag・low OPEN2と機能受入は未確認。この記録はchecker再検査の合格ではなく、親へ計画再確認を返すための修正記録。Kanban/STATE進行・公開なし。

修正後の実ファイル検証: 公式CLIのfrontmatter.validate --schema planとverify.plan-structureは全3 PLANでvalid:true、構造errors/warningsなし、各2 tasks。HEAD比較で全PLANのfrontmatter・tasks本文・26 automated commandsが不変、26件のbash -nがexit0。REQ-22〜24/S01〜S31のfrontmatter unionとD-01〜D-11の参照を機械確認した。git diff --checkと製品/試験/pyproject差分検査はexit0。configのSHA-256は開始時と同一で、既存の他者dirty差分を変更していない。製品試験・新設試験は未実行。

## 独立checker再検査と公式§12の停滞gate

修正後の独立gsd-plan-checkerは `## ISSUES FOUND`、BLOCKER 0 / WARNING 1 / INFO 0を返した。承認根拠欠如は解消したが、canonical nyquist-compliance.md Check8bが30秒超をWARNINGとするため、Phase12の例外承認後も待時間警告は残る。REQ-22〜24、D-01〜11、S01〜31、全3計画のfrontmatter/構造、依存順・責務・検証手段に新規阻害事項なし。26 failure-directionsはok、26 path verdictはnot_applicable（実行可能性の証明ではない）。新設試験時間は未測定でありnyquist_compliant:falseを維持する。

通常修正完了とchecker再検査を受け iteration_count=2 / prev_issue_count=1 / issue_count=1 / stall_reentry_count=0。衝突チェーンは通常修正で終了した（previous_conflict_property=null）。issue_countが減少していないため、公式§12の停滞gateへ移行。待時間例外の承認は、残存警告を伴う計画受理の同じ問いへの回答ではないため流用しない。

Question: Issues remain after 2 revision attempts with no progress. Proceed with current output?

1. Proceed anyway
2. Adjust approach

推奨なし。人の回答待ちのため要件完了gate・STATE planned更新・実装・公開には進まない。line checkは終了0、検査errors空、gsd_unpublishedのみ完了後確認pending。

## 再開：現在の計画の受理と終了gate

framework-answers.json G2第3エントリは、直前の同じPhase12停滞gateに対し「Proceed anyway」と回答し、現在の計画の受理を明示した。公式§12に従って既存3計画を採用し、§13へ進む。新計画・再研究・実装は行わない。独立checkerの結果はPassed with override相当であり、BLOCKER 0 / WARNING 1を無警告合格へ書き換えない。

§13の要求coverageはREQ-22/23/24の3/3。D-01〜11は全て計画中に参照され、既存の独立checkerによる照合も保持する。§13aの自動decision gateは既存configで無効のためskipped（決定網羅の自動合格とは呼ばない）。§13eのgap-analysisは要求3/3 covered・block:falseだが、CONTEXT決定抽出0件のformat mismatch advisoryがある。§13bの公式state.planned-phaseを実行し、残存していたPhase09完了表示はPhase12計画終了・実装未着手へ補正した。§13cのROADMAP注記は3waves・updated:false。

全wave両版全回帰、新設試験未測定、nyquist_compliant:false / wave_0_complete:false、先行human_needed・未分類/禁止flag・low OPEN2は維持。自動進行はINITでfalse、かつ依頼は計画限定のため§15の実装起動や設定書換えは行わない。この受理は計画のみで、製品の動作確認・機能受入・人の先行確認完了を意味しない。
