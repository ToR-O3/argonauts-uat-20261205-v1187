# Phase 04 — 計画検証の引継ぎ

## 最新状態（G2回答反映後）

`8b7eadb` の2計画・2波・4taskを、独立した gsd-plan-checker が再検証し **VERIFICATION PASSED: BLOCKER 0 / WARNING 0 / INFO 0** と判定した。REQ-10/REQ-11、差分仕様23シナリオ、RULE-101〜105、D-01〜14を追跡した。旧A1はframework-answersのG2回答とCONTEXT D-13により解消した。既定intを使用し、極端桁数の受理保証・新桁数仕様・独自巨大整数parser・制限解除・この点の追加試験は設けない。D-14に従い既存2計画を再利用し、新計画は追加していない。

両PLANのfrontmatter/structureはvalid、8件のfailure-direction probeはok、bash構文も8件終了0。path probeのnot_applicableはPython対象の解決保証とは扱わない。見積りは32,000/28,000 tokensで予算100,000以内だが、標本0・confidence lowで精密な較正値ではない。U1/U2の分類不能flagとP1の成果・人の受入未確認flagは期末確認へ保持する。実装を止める未決の研究判断や欠落要求とは独立checkerが区別した。

計画担当の既存基線再実行はCLI311 passed in 20.29s、Full357 passed in 14.27s。新機能の動作成功ではない。VALIDATIONはdraft、各実装taskは未実行のまま。製品・試験コードは変更せず、実装・push・PR公開へ進まない。

post-planning gap-analysisはREQ-10/11の2/2を網羅。ただしCONTEXTの決定抽出は `extracted 0 of N — possible format mismatch` の注意となったため、D-01〜14の網羅は独立checkerによる内容照合を根拠とする。decision-coverage-planは設定falseによるskipであり、自動判定成功とは扱わない。STATEとROADMAPに計画完了・波依存を記録した。

以下は回答前の履歴であり、旧BLOCKER・Q-1の回答待ちは上記で解消済み。

## 前回状態（履歴）

計画は2本・2波・4taskを作成済みだが、独立した gsd-plan-checker の判定は **ISSUES FOUND: BLOCKER 1 / WARNING 0 / INFO 0**。公式ゲート未通過のため、STATEを計画完了へ更新せず実装も開始しない。

- `04-01-PLAN.md`: 実CLI tracer、純粋選別、順序・空・既定互換。
- `04-02-PLAN.md`: 完全形指定、ASCII字面、重複、エラー順、入力失敗、help。
- REQ-10/REQ-11、D-01〜12、差分仕様の全23シナリオを対応付け済み。
- 両計画の構造検査はvalid、全8 automatedにfails_whenとvalidate-only記録あり。path probeはPythonコマンドをnot_applicableと判定し、8件severity none、readErrorなし。対応していない検査を「全パス解決済み」とは呼ばない。
- 調査・計画時の既存基線はCLI311件・全体357件成功。新min-count機能は未実装。製品・試験コードは変更していない。

## 独立検証のBLOCKER

```yaml
issues:
  - plan: "04-02"
    dimension: research_resolution
    severity: blocker
    required_property: "計画検証を通過する前に、RESEARCH.mdのOpen Questionsに残る受入契約上の未解決事項が、明示的な根拠を伴って解決されていること。"
    description: "04-RESEARCH.md:204,208–210のA1は未承認。04-02-PLAN.md:99–100,146,170のprecision backstopと期末human_neededへの引継ぎは解決証拠ではなく、Dimension 11を満たさない。"
    fix_hint: "一例として、研究に記載された元の問いについて権限ある人の回答を得て、その根拠と整合する受入契約・計画を記録する。"
```

## 修正担当の返却

初回差戻しは `REVISION_CONFLICT`。既存資料から権限ある回答を取得できず、桁数上限・受入除外・無制限保証・グローバルガード解除のいずれも独断で追加しなかった。ファイル修正なし。共有Conflict Return規約に従い、衝突はrevision反復予算を消費しない。

`workflow.plan_review_convergence` のconfig-getは `Error: Key not found: workflow.plan_review_convergence`。そのため有効と推測せず、REVIEWSのwriter-owned slotを新造しない。人への確認はこの設定とは独立して必須。

## Q-1（回答待ち）

表示用の問い: `--min-count N` の N が4300桁を超える場合も、必ず受理する契約が必要ですか。公式資料には選択肢・推奨番号がないため補わない。

### source.question（研究Open Questions原文）

**極端な桁数の受理:** 仕様は ASCII 全体一致を規定するが桁数上限を明記していない。実環境の int 制限は上記の実失敗で確認した。通常の実装計画は開始可能だが、4300桁超も必ず受理する契約まで必要ならユーザー確認を行い、A1 を解消してからその境界を固定する。新しい桁数制限の仕様化、独自巨大整数パーサ、グローバルガード解除を黙って追加しない。[VERIFIED: spec.md:69-71; scratch probe] [ASSUMED: A1]

source.options: []

研究原文の「通常の実装計画は開始可能」は公式Dimension 11を解除する承認ではない。回答後は根拠をRESEARCH/CONTEXTへ記録し、計画と検証方針の整合を取り、独立checkerを再実行する。今回の依頼は計画までで、回答後も実装へ自動進行しない。

## 作業場所の検査

`git diff --check` 成功。`hermes argonauts line check` は終了0、C6/skill_reads/gsd_plans/gsd_commitsのerrorsは空、完了後検査のgsd_unpublishedのみpending。これらの機械検査成功は、上記の独立計画検証BLOCKERの解除を意味しない。
