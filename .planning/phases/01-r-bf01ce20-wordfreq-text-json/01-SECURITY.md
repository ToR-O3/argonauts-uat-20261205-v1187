---
phase: "01"
slug: "r-bf01ce20-wordfreq-text-json"
status: verified
threats_open: 0
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
created: "2026-12-05"
---

# Phase 01 — Security

公式secure-phase 01、State B。01-01/01-02-PLAN.mdのthreat_modelを統合し、重複するT-01-SCは1件に統合。先行成果物01-VALIDATION.md（validated、127件green）および両SUMMARYを参照した。ASVS L1の実装パターン確認であり、包括的脆弱性スキャンやL2/L3監査の合格は主張しない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → parser → read | argparseによる構文/top検証後だけ取得 | 未信頼の引数・ローカルパス |
| UTF-8 file → pure calculation → serializer → stdout | 内容はデータとして計数、CLIのみ出力と終了を所有 | ユーザーのローカル本文・集計 |
| read failure → stderr | InputErrorを捕捉し正常stdoutと分離 | 既存のパス/OS/UTF-8診断 |
| dependency installation | 今回は追加install/実行時依存なし | 新しい第三者コードなし |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation / Evidence | Status |
|---|---|---|---|---|---|---|
| T-01-07 | Tampering | __main__/aggregator/formatters | medium | mitigate | wordfreq/__main__.py:35-39 同じcountsからtop前のtotal。aggregator.py:11-18 sum/非破壊sort。tests/test_aggregator.py:7-26、test_cli.py:38-51 top1/3固定値 | closed |
| T-01-08 | Tampering | formatters.py | medium | mitigate | formatters.py:5-10 単一整数divmod/half-up、:23-29 json.dumps ensure_ascii。test_cli.py:22-35 両形式66.67/33.33、test_formatters.py:9-67 丸め/raw/型/escape/順序 | closed |
| T-01-09 | Denial of Service | CLI full processing | low | accept | 既存の全入力保持/全sort制約を下記Accepted Risks Logに引継ぎ。__main__.py:31,35-37で読取り/計数各1回、sources.py:19-20、aggregator.py:18 | closed |
| T-01-10 | Tampering | build_parser/main | medium | mitigate | __main__.py:11-31 store_true、parse/top検証がread前。test_cli.py:69-137 重複/省略/値拒否/help左右順/read非呼出し | closed |
| T-01-11 | Information Disclosure | InputError/CLI | medium | mitigate | sources.py:17-22 UTF-8/read-only、InputError化。__main__.py:30-34 stderrとexit1。test_cli.py:179-193 stdout空/同一single-line診断/tracebackなし。新しい全文ログや外送は変更対象にない | closed |
| T-01-12 | Tampering | input/serializer/state | medium | mitigate | formatters.py:13-29 pairs再順序化/更新なし、ASCII serializer。test_formatters.py:70-115 空/None/Unicode/不変。test_cli.py:354-386 text/json×flag有無で隔離入力/worktree不変 | closed |
| T-01-SC | Tampering | package installs | high | mitigate | pyproject.toml:8 dependencies=[]、:10-11 dev pytestのみ。test_cli.py:389-395依存契約。本hookでinstallなし、依存宣言変更なし | closed |

blocking-open=0、non-blocking-open=0。全7件closed（6 mitigate、1既承認accept）。PLAN由来の登録がありASVS=1、open=0なので、公式Step 3のshort-circuitでStep 6へ進行。auditor spawn・人への新規accept選択は不要。

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| AR-01-09 | T-01-09 | 全入力保持・全sortの既存資源制約。大容量保証はスコープ外。今回の任意割合機能は再読取り/二重計数を追加しない | 承認済み01-01-PLAN.md threat_modelのacceptを引継ぎ（本監査で新規承認せず） | 2026-12-05 |

## Summary Threat Flags

両SUMMARYに独立した`## Threat Flags`節はなく、`## Threat Review / Flagged Assumptions`に各登録IDの検証と「追加threat flagなし」が記載されている。未登録flagを創作しない。公式edge-probeのREQ-01〜04の4 unclassified/unresolvedは保持（01-VALIDATION.md参照）。これは新規security threatの自動分類・解消を意味しない。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-12-05 | 7 | 7 | 0 | secure-phase orchestrator / ASVS L1 |

実検査: 上記実装・テスト・pyprojectの実読取りで各パターンを確認。先行validate-phaseで実行したfull suiteは127 passed in 3.42s、collectionは127件。security専用scannerは使用していない。実装ファイルは変更していない。

## Sign-Off

- [x] 全脅威にdispositionあり。
- [x] 既承認accepted riskを引継ぎ記録。
- [x] threats_open: 0（high閾値）を確認。
- [x] status: verifiedを設定。

**Approval:** verified 2026-12-05（登録済み脅威に対するL1確認）。phase.complete、人の最終受入、push/PR/mergeや次phaseへの遷移は行わない。
