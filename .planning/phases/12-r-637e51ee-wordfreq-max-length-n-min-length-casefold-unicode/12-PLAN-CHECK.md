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
