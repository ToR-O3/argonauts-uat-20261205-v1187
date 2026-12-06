---
phase: "06"
slug: "r-4cbf5335-wordfreq-min-length-n-n-n-1"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-06"
---

# Phase 06 — Validation Strategy

計画段階の検証契約。基線の成功と未実装の新機能の合格を区別する。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | pytest 9.2.0、既存 unittest / pytest |
| Config file | pyproject.toml（既存dev依存、追加設定不要） |
| Quick run command | 下記Command Registry C（成功済みprior commandを逐語再利用） |
| Full suite command | 下記Command Registry F（成功済みprior commandを逐語再利用） |
| Estimated runtime | 基線の全体18.39秒。新規試験追加後は再計測 |

## Sampling Rate

- 毎タスクコミット後：対象CLIまたはaggregator試験と既存min-countの焦点回帰。
- 毎wave後：全試験。実装後の検証に渡す前に全試験green。
- 目標feedback latency：30秒。新規追加後に再計測し、超過時は焦点実行と全体実行を分離する。
- 各自動コマンドの直後にXMLの失敗条件を置く。非ゼロ終了、0件収集、期待したstdout/stderr/終了の不一致を失敗とする。

## Per-Task Verification Map

3 plans / 3 waves / 7 tasks。06-01 → 06-02 → 06-03（共有CLI/testファイルのため並列不可）。文書先行はD-07の明示指定で、最初の製品変更は06-01-02のtracer。GREEN後に拡張する。全て未実行pendingであり、新機能合格の主張ではない。

| Task | Wave | Requirement | Threat Ref | Secure Behavior | Type | Command | File Exists | Status |
|---|---|---|---|---|---|---|---|---|
| 06-01-01 | 1 | REQ-12 | T-06-01 | G2許可のdelta省略形要件・2場面のみ訂正 | doc diff + review | D | 既存spec、製品未変更 | pending |
| 06-01-02 | 1 | REQ-12 | T-06-01,T-06-02 | 実CLI両形式tracer、局所候補制限、read前下限、両filter identity | e2e + unit + mock | C,U | 両試験ファイル既存、新試験W0 | pending |
| 06-01-03 | 1 | REQ-12 | T-06-02 | N-1/N/N+1、ß、NFCなし、top前除外、元Counter非破壊 | unit + e2e | F | ファイル既存、新試験W0 | pending |
| 06-02-01 | 2 | REQ-13 | T-06-04 | help説明とfilename/read不要 | e2e + mock | C | ファイル既存、新help試験W0 | pending |
| 06-02-02 | 2 | REQ-12 | T-06-03 | int全表記、重複、途中不正/欠落、完全形限定、既存文法維持 | e2e + mock | C,F | ファイル既存、新試験W0 | pending |
| 06-03-01 | 3 | REQ-12 | T-06-05 | 既定1互換/全直積、両filter前分母、top後sort、half-up | e2e matrix | C | ファイル既存、新試験W0 | pending |
| 06-03-02 | 3 | REQ-12,REQ-13 | T-06-05,T-06-06,T-06-07 | 空/単一/全除外、入力失敗、default10、full pipeline、入力/作業ツリー不変、help全回帰 | integration + mock | F | ファイル既存、新試験W0 | pending |

### Command Registry（全てcheckout rootで実行）

<automated>git diff --check HEAD -- openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md</automated>
<fails_when>非ゼロ終了または空白エラー。Dは当該タスク未コミット差分に対して意図的に実行し、差分が空または元81-94行の要件/2場面以外を変更していれば内容レビューでも不合格。</fails_when>
D — [VALIDATED: bash -n exit 0]。機能試験でなく文書の差分/範囲確認。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-cli" -q tests/test_cli.py</automated>
<fails_when>非ゼロ終了、no tests collected/0件収集、担当する新試験未収集、または固定stdout/stderr/終了/未読oracle不一致。</fails_when>
C — [VALIDATED: prior_verify_commands]。既存の成功コマンドを逐語再利用。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-unit" -q tests/test_aggregator.py</automated>
<fails_when>非ゼロ終了、0件収集、担当する新unit未収集、Counter内容/identity/非破壊oracle不一致。</fails_when>
U — [VALIDATED: bash -n exit 0]。研究にある実在ファイル対象。

<automated>PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-bf01ce20-baseline" -q .</automated>
<fails_when>非ゼロ終了、0件収集、新規長さ試験未収集、既存min-count回帰失敗、固定oracleまたは入力/作業ツリー不変の不一致。</fails_when>
F — [VALIDATED: prior_verify_commands]。waveごと・phase gateに使用。

### Plan-time audit evidence

- canonical frontmatter.validate/verify.plan-structure: 3 plansともvalid=true。全taskにread_first/files/action/acceptance_criteria/verify/doneと失敗方向を付与。
- 新規試験symbolと全将来変更ファイルは各PLANの「Artifacts this phase produces」に列挙。構造成功は実装合格ではない。
- API coverage: canonical api-coverage.cjsにROADMAP Phase6節＋3plansを入力し、exit1 / detected=false / signals=[]。skipではない。外部API統合なし、COVERAGE matrix不要。
- assumption-delta scan 06 --json: detected=false / signals=[]。generalized noun/no-change、追加providerやoptional既定へ変えない。
- ORM/schema-push: wordfreq全ソース検索一致0、実ソースはローカルCounter CLI。DB/migration非適用。
- edge-probe: featurePRDで解決した要求＋確認結果の本文でapplicable8/unclassified0。8件全てD決定からexplicit受入条件に解決し、PLAN must_haves.truthsへlift（8=8+0、dismiss0）。短縮入力でのunclassified診断を正本入力の結果と混同しない。対応表は06-03-PLAN.md。
- prohibition recallは20 raw候補、routine14/canon-referral3をdrop、bespoke3から重複1を統合し2 retained。projectProhibitions実出力を06-02/03へdescriptorなしで保存。dispositionはunverified/flagged=true。人の確認までhuman_needed、false pass禁止。
- estimate-calibrationはfactor1/sample0/confidence low。全commandをbash -nで構文確認済み。計画中にpytest/新機能試験は実行していない。

## Wave 0 Requirements

- [ ] 既存 tests/test_aggregator.py に長さ部品の境界、一致、既定1、非破壊、Unicode・空結果試験を追加。
- [ ] 既存 tests/test_cli.py にtracer、Unicode、引数全表記・欠落・重複、完全名限定、help、未読ガード、既存機能直積回帰を追加。
- [ ] 既存pipeline identity試験を両選別段階へ拡張する。元counts・回数選別の保証を弱めない。
- [ ] 各機能のREDを確認してから最小実装しGREENを確認する。試験未実装・未実行を合格としない。

依存・framework・fixtureファイルの新設不要。scratchは `$TMPDIR`、又は `.planning/tmp/`。実装前に許可されたOpenSpec delta箇所のみ方針Eへ最小訂正する。

## Manual-Only Verifications

全機能契約に自動検証を用意する。通知・helpの読みやすさの人の受入と、利用者成果の実証は未実施であり、自動試験や計画合格から推定しない。

## Validation Sign-Off

- [ ] 全タスクにautomated verifyかWave0依存がある。
- [ ] 3タスク連続で自動検証が抜けない。
- [ ] MISSING参照をWave0で解消する。
- [ ] watch-modeなし。
- [ ] feedback latencyを実装後に測定。
- [ ] nyquist_compliantは実装・監査後のみtrueにする。

**Approval:** pending（計画用draft、受入ではない）
