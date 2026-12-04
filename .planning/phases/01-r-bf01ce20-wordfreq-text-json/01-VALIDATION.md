---
phase: "01"
slug: "r-bf01ce20-wordfreq-text-json"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-05"
---

# Phase 01 — Validation Strategy

実装時の検証契約。計画工程では新機能未実装のため実装合格を主張しない。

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

最終計画は2 plans / 2 waves / 5 tasks。共有ファイルのため01-02は01-01に依存する。各planの先頭tracerからRED→GREEN→REFACTORを行う。以下は実装前の対応表で、追加試験の合格を意味しない。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 01-01-01 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-07, T-01-08, T-01-09, T-01-SC | a a b両形式の2/3→66.67、1/3→33.33、同一Counter・選択前総数・CLI-only I/O | parameterized integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` | 既存、追加1 symbolの2ケースは未実装 | pending |
| 01-01-02 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-07, T-01-08, T-01-09, T-01-SC | top非依存・中間切上げ・2/3切上げ・全件総数・非破壊・合計非補正 | unit + integration | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-unit" -q tests/test_aggregator.py tests/test_formatters.py tests/test_cli.py` | 既存、追加6 symbolsは未実装 | pending |
| 01-01-03 | 01-01 | 1 | REQ-01, REQ-02, REQ-04 | T-01-08, T-01-SC | 一引数/None raw互換・キー順・ASCII serializer・型・pairs不変 | unit + tracer regression | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_formatters.py tests/test_cli.py` | 既存、追加1 symbolは未実装 | pending |
| 01-02-01 | 01-02 | 2 | REQ-01, REQ-02, REQ-03, REQ-04 | T-01-10, T-01-SC | 構文/help全説明・左右順・エラー前read非呼出し | integration + boundary unit | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py` | 既存、追加4 symbolsは未実装 | pending |
| 01-02-02 | 01-02 | 2 | REQ-01, REQ-02, REQ-04 | T-01-10, T-01-11, T-01-12, T-01-SC | 空/Unicode/旧raw出力、入力失敗分離・元診断・入力/worktree不変、a a b両ケース再実行 | unit + integration + full regression | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q` | 既存、追加5 symbolsは未実装 | pending |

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

- [ ] tests/test_aggregator.py に総数・空・Counter不変の試験を追加する。
- [ ] tests/test_formatters.py に割合あり/なし・2桁固定・half-up・空・型・順序・入力不変の試験を追加する。
- [ ] tests/test_cli.py に両形式の厳密出力・全件分母・top・正規化・Unicode・構文・help順・失敗境界を追加する。
- [ ] 01-01-01: a a b のtext/jsonパラメータ化2ケースと上記raw期待値を最初に追加し、実装前RED→実装後GREENを保存する。
- frameworkやconftestの追加installは不要。既存fixtureを再利用する。テストの一時ファイルはscratchに置く。

## Manual-Only Verifications

なし。全機能動作は自動試験で検証できる。計画承認を製品実装の検証に置き換えない。

## Validation Sign-Off

- [ ] 全タスクに automated verify または明示的 Wave 0 依存がある。
- [ ] 連続3タスクの検証欠落がない。
- [ ] Wave 0 が全不足参照をカバーする。
- [ ] watch-mode を使わない。
- [ ] 追加後 feedback latency を実測する。
- [ ] 実装後の validate-phase による検証まで nyquist_compliant は false を維持する。

**Approval:** pending（実装前）
