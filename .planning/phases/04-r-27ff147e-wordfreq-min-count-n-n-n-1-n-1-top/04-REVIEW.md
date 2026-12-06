---
phase: 04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top
reviewed: 2026-12-06T11:31:57Z
depth: standard
files_reviewed: 4
files_reviewed_list:
  - tests/test_aggregator.py
  - tests/test_cli.py
  - wordfreq/__main__.py
  - wordfreq/aggregator.py
findings:
  critical: 0
  warning: 1
  info: 0
  total: 1
  necessity: 0
status: issues_found
---

# Phase 04: Code Review Report

**Reviewed:** 2026-12-06T11:31:57Z
**Depth:** standard（明示指定、公式depth resolverのsource: flag）
**Files Reviewed:** 4
**Status:** issues_found

## Narrative Findings (AI reviewer)

### WR-01: 必須ではないTMPDIR環境変数への直接依存で新規試験が機能検証前に失敗する

**Classification:** WARNING
**Category:** test reliability
**File:** `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-27ff147e/work/tests/test_cli.py:15`, 同ファイル `:797`

**Issue:** `MinCountTracerTests.test_min_count_tracer` と `MinCountPipelineTests.test_min_count_pipeline` が `os.environ["TMPDIR"]` を直接参照する。TMPDIRを設定していない実行環境では、一時ディレクトリの作成やCLIの検証より先に `KeyError: 'TMPDIR'` になる。README.md、pyproject.tomlにTMPDIR必須の実行契約はなく、同じファイルの既存pytest試験はtmp_pathを使用している。TMP/TEMPが有効なscratchを指し、pytestのbasetempもscratchへ明示した同一Python・同一作業ツリーで再現したため、製品の動作とは無関係なテスト実行前提の追加である。これは対応OS/Python範囲の拡張要求ではなく、新規試験の環境依存による信頼性問題として扱う。

**Evidence:**

```bash
env -u TMPDIR TMP="$TMPDIR" TEMP="$TMPDIR" PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -p no:cacheprovider \
  --basetemp="$TMPDIR/phase04-review-no-tmpdir" -q \
  tests/test_cli.py::MinCountTracerTests::test_min_count_tracer \
  tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline
```

実結果: exit 1、`2 failed in 0.06s`。両方が上記の直接参照行で `KeyError: 'TMPDIR'`。シェル側のTMPDIRは保持し、子プロセスからだけ除外した。TMP/TEMPとbasetempはすべてこのprofileのscratch内であり、システムtmpへの書込みは行っていない。

同じ2試験を通常のTMPDIR設定下で実行した対照結果: exit 0、`2 passed in 0.12s`。ソース変更・mutationは行っていない。

**Fix:** TMPDIR設定時の明示配置を維持しつつ未設定時にも標準tempfileの解決を利用する。例えば両箇所を `tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR"))` とする。未設定時の標準解決先はTMP/TEMP等でも管理できるため、この工程では引き続きscratchを指定できる。必要ならTMPDIR未設定・TMP/TEMP設定済みの条件で当該2試験が実機能assertionまで到達することを確認する。本レビューでは修正を実施せず、採否を親のdispositionへ返す。

## Summary

製品2ファイルと試験2ファイルを全文読み、基点との差分、差分仕様、CONTEXTのD-01〜D-15、AD-101/102、呼出先のtokenizer/sources/formattersを照合した。製品コードについて再現・証明できるBLOCKERまたはWARNINGは見つからなかった。試験信頼性のWARNINGを1件報告する。試験成功を正しさの根拠に代用せず、以下をコード上で追跡した。

- `ascii_integer` のASCII全体一致とint変換、各重複指定の解析、最後の値採用、parse → top下限 → min_count下限 → readの順序。
- 新オプションだけの省略候補除外と、完全形・equalsの通常解析経路、既存top/format/sort/percentの候補維持。
- casefold合算後の包含比較 `>=`、別Counter生成と元counts不変、filter → topの接続、同数時順序と候補不足時の補充なし。
- 元countsを用いたpercent分母、選択後のword表示順、既存formatterとInputError経路、空結果の出力・終了値。
- 試験の固定出力oracle、subprocessとmainのstream/exit照合、read禁止、実関数を呼ぶpipeline spy、Counter同一性・整数保持。
- Pythonのbare except、危険なeval/exec、秘密値、可変default、無管理ファイル操作、新規外部入力実行を確認。新規該当問題なし。
- necessity-review.mdを読み、検証境界と設計上必要な純粋段階を確認。証拠のない不要コード指摘は追加しなかった。necessityは0件。

## Scope and Execution

- 指定workspaceへcdした状態で実施。branchは `argonauts/line/r-27ff147e`。
- 公式 `query init.code-review 04` はphase_found=true、commit_docs=true。phase検証後に `workflow.code_review=true` を確認した。
- 公式 `code-review-flags.cjs` はfix/all/auto=false、depth=standard、files空。`code-review-depth.cjs` はok=true、source=flag、4ファイル、downgraded=false。
- `check evaluation-scope --phase 04 --raw` の実結果は **degraded / phase-range / no-task-commit-rows**。rangeBaseは `c288ad78265711b4678b176d3f65f69653ef5df3`。`unparsedSummaries` は04-01-SUMMARY.mdと04-02-SUMMARY.md。任意のHEAD範囲は再計算せず、resolverの返した4ファイルを採用した。
- SUMMARYのkey-filesはinline配列で、workflowの行単位抽出では取り出せない形式だった。evaluation-scopeの4ファイルはSUMMARYに記録された製品/試験4パスと一致し、全対象がディスク上に存在する。missingOnDisk/outsideUnion/unreachableは空。planningやlockfileをレビュー件数へ含めていない。scope解決のdegradedは製品指摘の件数には加算しない。
- HERMES.md、プロジェクト内.hermes/skills/・.agents/skills/、.claudeignoreは存在しない。対象4ファイルはgit check-ignoreの除外対象ではない。`query agent-skills gsd-code-reviewer --skills-only` は空。
- この環境に追加subagent起動ツールがないため、依頼者が許可した **inline fallback** として全文読了した公式gsd-code-reviewer roleを適用した。別agentによるレビューと偽っていない。
- fallow_enabled=false、section_manifestはstructural-pre-pass/dispatch-fixを除外。外部reviewer-lane指定なし、render-hooksにcode-reviewer向けcontributionなし。fallow・外部lane・fixは実行していない。
- 上記2試験の欠落環境再現と通常環境の対照のみを実行。全件regression、disposition、verifierは親担当として実行しない。親が確認した460 passed・7 subtests、py_compile、Nyquist/security等を本レビューの独立実行結果とは表現しない。
- `git diff --check` はexit0。製品・試験・承認済み文書・既存dirty/untrackedは変更していない。新規成果物は本報告書のみ。一時resolverスクリプトと試験basetempはprofileのscratch内で非commit。
- 初回のnode -eを含む補助コマンドは承認機構に実行前拒否された。通常のgsd-tools呼出しとscratchの.cjsスクリプトへ切り替え、公式parser/depth resolverを実行した。承認機構の迂回や設定変更はしていない。

## Boundaries / Handoff

WR-01の採否と後続regression/verifierは親へ委ねる。修正、fix mode、Kanban lifecycle、push/PR/merge、phase.complete、次phaseへの遷移は実施しない。D-13に従い、新しい桁数保証・巨大整数parser・追加巨大桁数試験を要求していない。人の受入、helpの理解しやすさ、利用者成果の実証は未検証のままであり、レビュー完了をそれらの承認と見なさない。本工程でhuman必須選択肢は新たに発生していない。

_Reviewer: Hermes / gsd-code-reviewer role (inline fallback)_
_Depth: standard_
