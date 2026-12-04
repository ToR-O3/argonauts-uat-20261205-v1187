---
phase: "01"
slug: "r-bf01ce20-wordfreq-text-json"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-05"
---

# Phase 01 — Validation Strategy

実装時の検証契約と実装後監査。下記の計画時記録は来歴として保持し、実装後の状態は更新済みPer-Task Mapと最終Sign-Offに記す。validate-phase 01（State A）で両PLAN/SUMMARYと実テストを照合した。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0 / Python 3.14.9（研究時実測） |
| Config file | pyproject.toml（dev依存）、専用設定新設不要 |
| Quick run command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-unit" -q tests/test_aggregator.py tests/test_formatters.py` |
| Full suite command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` |
| Observed baseline | 43 passed in 0.84s。将来の追加試験時間は追加後再測定 |

## Sampling Rate

- 各タスクでまず追加試験の RED を確認し、実装後 GREEN を確認する。
- 各タスク commit 前に quick と変更した CLI 試験群を実行する。
- 各 wave 完了時と最終検証前に full suite を実行する。
- feedback latency 目安30秒。追加後実測し、30秒以上なら分割する。これは製品性能保証ではない。
- 全 runnable automated verify に直後の fails_when を付け、非0終了と0件収集を失敗とする。

## Per-Task Verification Map

最終計画は2 plans / 2 waves / 5 tasks。共有ファイルのため01-02は01-01に依存する。各planの先頭tracerからRED→GREEN→REFACTORを行う。以下は実装後の対応表。全5タスクの既存・追加テストを実行しgreenを確認した。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 01-01-01 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-07, T-01-08, T-01-09, T-01-SC | a a b両形式の2/3→66.67、1/3→33.33、同一Counter・選択前総数・CLI-only I/O | parameterized integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` | 既存、追加1 symbolの2ケースを実装・収集・実行済み | green |
| 01-01-02 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-07, T-01-08, T-01-09, T-01-SC | top非依存・中間切上げ・2/3切上げ・全件総数・非破壊・合計非補正 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-unit" -q tests/test_aggregator.py tests/test_formatters.py tests/test_cli.py` | 既存、追加6 symbolsを実装・収集・実行済み | green |
| 01-01-03 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-08, T-01-SC | 一引数/None raw互換・キー順・ASCII serializer・型・pairs不変 | unit + tracer regression | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_formatters.py tests/test_cli.py` | 既存、追加1 symbolを実装・収集・実行済み | green |
| 01-02-01 | 01-02 | 2 | REQ-01, REQ-02, REQ-03, REQ-04 | T-01-10, T-01-SC | 構文/help全説明・左右順・エラー前read非呼出し | integration + boundary unit | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` | 既存、追加4 symbolsを実装・収集・実行済み | green |
| 01-02-02 | 01-02 | 2 | REQ-01, REQ-02, REQ-04 | T-01-10, T-01-11, T-01-12, T-01-SC | 空/Unicode/旧raw出力、入力失敗分離・元診断・入力/worktree不変、a a b両ケース再実行 | unit + integration + full regression | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` | 既存、追加5 symbolsを実装・収集・実行済み | green |

全行共通fails_when: 非0終了（pytest exit5の0件収集を含む）、指定された新test symbolの未収集、固定期待値不一致、または既知の誤分母/桁不足/互換破壊mutationを検出できない場合。新symbol全量は01-01-PLAN.mdのArtifacts節に記載。既にGREENのケースは局所mutation→RED→復元→GREENを記録する。
再計画時baseline実測: full 43 passed in 0.82s。新機能の実装合格ではない。追加symbolは合計17（1+6+1+4+5）で、parametrizeによる実行ケース数とは区別する。

### 必須受入: a a b の2/3切上げ（統合PRD末尾 / CONTEXT L31）

01-01-01で製品変更前に `test_percent_two_thirds_e2e` を追加し、`pytest.mark.parametrize("output_format,expected", ...)` のtext/json両ケースで同じUTF-8入力 `a a b` を処理する。

| output_format | CLI options | 固定raw stdout（エスケープ表記） |
|---|---|---|
| text | --percent --format text | `2\ta\t66.67%\n1\tb\t33.33%\n` |
| json | --percent --format json | `[{"word": "a", "count": 2, "percent": "66.67"}, {"word": "b", "count": 1, "percent": "33.33"}]\n` |

両ケースで `(returncode, stdout, stderr) == (0, expected, "")`。a=2,b=1の語・回数とJSON型を確認し、a66.66を不合格とする。期待値は製品helper/float/serializerから生成しない。RED（未対応flag、両ケース）→GREEN→REFACTOR後GREENの実出力をSUMMARYに残す。01-01-02では単体にもa2/b1,total3を含め、2/3切捨てmutationがREDになることを確認して戻す。01-02-02のfull regressionでも両ケースが収集・実行されることを確認する。現時点では未実装・未実行であり合格とは記録しない。

### Flagged assumptions / probe caveats

公式edge-probeのREQ-01、REQ-02、REQ-03、REQ-04は全件unclassified/unresolved（verification/resolution/reason=null）。4 applicable / 0 resolved / 4 unresolved / 4 unclassified、explicit/backstopとも0を保持する。各行のprobeは `unclassified — review manually`。正規OpenSpecで具体的試験を計画しても自動resolved/dismissedにしない。追加後feedback latencyは未実測。Prohibitionは二段階recall/precision後、routine correctnessとcanon securityへのbreadcrumbでdropしbespoke kept0（詳細01-01-PLAN.md）。未配線のcheckを捏造していない。

## Wave 0 Requirements

- [x] tests/test_aggregator.py に総数・空・Counter不変の試験を追加する。
- [x] tests/test_formatters.py に割合あり/なし・2桁固定・half-up・空・型・順序・入力不変の試験を追加する。
- [x] tests/test_cli.py に両形式の厳密出力・全件分母・top・正規化・Unicode・構文・help順・失敗境界を追加する。
- [x] 01-01-01: a a b のtext/jsonパラメータ化2ケースと上記raw期待値を最初に追加し、実装前RED→実装後GREENを保存する。
- frameworkやconftestの追加installは不要。既存fixtureを再利用する。テストの一時ファイルはscratchに置く。

## Manual-Only Verifications

なし。全機能動作は自動試験で検証できる。計画承認を製品実装の検証に置き換えない。

## Validation Sign-Off

- [x] 全タスクに automated verify または明示的 Wave 0 依存がある。
- [x] 連続3タスクの検証欠落がない。
- [x] Wave 0 が全不足参照をカバーする。
- [x] watch-mode を使わない。
- [x] 追加後 feedback latency を実測する。
- [x] 実装後の validate-phase による検証まで nyquist_compliant は false を維持する。

**Approval:** validated（自動検証範囲。phase完了承認・human verificationの代替ではない）

## 実装後の要求カバレッジ

| Requirement | 実在テスト | 分類 |
|---|---|---|
| REQ-01 | test_percent_two_thirds_e2e[text], test_percent_top_denominator, test_percent_compatibility_matrix | COVERED |
| REQ-02 | test_percent_two_thirds_e2e[json], test_percent_rounding_boundaries, test_percent_formatters_contract | COVERED |
| REQ-03 | test_percent_help_contract, test_percent_parser_variants, test_percent_help_error_order, test_percent_invalid_before_read | COVERED |
| REQ-04 | 上記およびtest_total_words_nonmutating_full_count, test_total_words_empty_and_large, test_percent_no_sum_adjustment, test_percent_rounding_e2e, test_percent_empty_and_legacy, test_percent_unicode_and_pairs, test_percent_input_errors, test_percent_existing_argument_diagnostics, test_cli_leaves_input_and_git_worktree_unchanged | COVERED |

今回の実コマンド: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-validate-post" -q` → **127 passed in 3.42s**。`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --collect-only -q` → **127 tests collected in 0.03s**。全17追加symbolとa a b両ケースを確認。既存Mapの各file-level verifyを包含する全suiteで全行green。追加テスト・実装修正なし。gap=0のため公式Step 3からStep 6へ進み、gap選択質問とauditor spawnは不要。

RED/mutation来歴は01-01-SUMMARY.md「TDD Evidence and Verification」と01-02-SUMMARY.md同節を参照。今回mutationは再投入していない。計画時の「未実装」「latency未測定」は履歴であり、現在は上記結果と両SUMMARYにより更新された。edge-probeの4 unclassified/unresolvedは分類の未解消として保持し、機能テストの欠落と混同しない。後続secure-phase/ui-reviewから参照可能。phase.complete・次phaseへの遷移は行わない。

## Validation Audit 2026-12-04

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
