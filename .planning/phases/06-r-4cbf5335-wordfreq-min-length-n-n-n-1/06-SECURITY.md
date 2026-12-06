---
phase: "06"
slug: "r-4cbf5335-wordfreq-min-length-n-n-n-1"
status: verified
threats_open: 0
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
threats_total: 8
threats_closed: 6
threats_open_nonblocking: 2
created: "2026-12-06"
---

# Phase 06 — Security

計画時の3つの`<threat_model>`を統合し、重複T-06-SCを一件として検証。ASVS L1、block_on high。`threats_open`は閾値以上のOPEN件数であり、全OPEN件数ではない。全8件中CLOSED 6件、non-blocking OPEN 2件、blocking OPEN 0件。

公式secure-phase Step 3の短絡条件（register_authored_at_plan_time true / asvs_level 1 / threats_open 0）を満たしStep 6へ進む。新しい受容判断は行わない。これはphase verifier・人の受入・利用者成果の合格を意味しない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| argv → parser → read | 閾値・完全名の検証後にだけファイル取得 | 未信頼argv、ローカルfilename |
| counts → filters → top → formatter | 全計数保存、別Counterで選別、top後表示順 | 正規化済み語、整数回数、全語分母 |
| FileSource → CLI | 既存InputErrorを単一行stderr/exit1へ | ローカルファイル・decode失敗 |
| package installation | このphaseにinstall/依存追加なし | 新しい第三者packageなし |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|-----------|----------|-----------|----------|-------------|------------|--------|
| T-06-01 | Tampering | WordfreqParser/main | medium | mitigate | `wordfreq/__main__.py:22-24,59-67`完全名制限・read前下限。`tests/test_cli.py:1022-1074`直接mainでread.assert_not_calledと実CLI比較 | closed |
| T-06-02 | Tampering | filter_by_length/pipeline | medium | mitigate | `wordfreq/aggregator.py:21-23`別Counter/包含境界。`tests/test_aggregator.py:10-46`元counts保存・実回数。`tests/test_cli.py:1358-1382`両段identity | closed |
| T-06-03 | Tampering | argparse/main | medium | mitigate | `wordfreq/__main__.py:12-16,33-40,59-67`min-count既存型保持・min-length int/最終下限。`tests/test_cli.py:1047-1102,1452-1472`欠落/重複/prefix/no-read | closed |
| T-06-04 | Information Disclosure | help/error output | low | accept | 計画のaccept指定だけでは既存SECURITY受容logを満たさない。help/no-readの自動証拠はあるが人の明瞭性判断は未検証 | open — below high threshold (non-blocking) |
| T-06-05 | Tampering | CLI percent/selection pipeline | medium | mitigate | `wordfreq/__main__.py:71-79`分母を両filter前に取得。`tests/test_cli.py:1330-1413`full12/identity/順序/非破壊、既存直積・丸め試験あり | closed |
| T-06-06 | Information Disclosure | FileSource/CLI | medium | mitigate | `wordfreq/__main__.py:66-70`InputError処理。`tests/test_cli.py:1301-1326`missing/invalid UTF-8/directoryのstdout空・単一行stderr・exit1、`:1419-1449`入力/git不変 | closed |
| T-06-07 | Denial of Service | 全読込み/全件sort | low | accept | 計画は既存ローカル全読込み/全件sortを範囲外としているが既存SECURITY受容logなし。性能/streaming/桁数制限解除は保証しない | open — below high threshold (non-blocking) |
| T-06-SC | Tampering | package installs | high | mitigate | phase基点`a6da755f20f152e2588ee0cd1220f21b48132e1b`→監査時HEAD`0352bb072fb9e4737564bfdcb5f6fc44a0a9d28f`の非planning差分は製品/tests4ファイルのみ。`pyproject.toml:8-11`既存依存不変、install実行なし | closed |

Severity: critical > high > medium > low。OPENかつseverity >= highだけを`threats_open`へ算入する。low2件をCLOSEDや承認済みとは扱わない。

## Accepted Risks Log

No accepted risks.

T-06-04/T-06-07はPLANでdisposition acceptだが、既存SECURITY受容logがないためOPENを保持。本監査でAccepted Byや承認日を作らない。

## Threat Flags

SUMMARY3件の脅威説明を照合。T-06-01/02/03/05/06/SCへ対応。新network/auth/schema/入力経路/依存の追加記載なし。SUMMARY内の「受容済み」表現だけではT-06-04/07のSECURITY受容logの代わりとしない。新規脅威の無差別scanは行っていない。

## Verification Evidence

ソースと試験を本監査で再読し、上記箇所を確認。自動再試験:

```sh
PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1 pytest -q -p no:cacheprovider --basetemp "$TMPDIR/phase06-security-recheck-fixed" tests/test_aggregator.py tests/test_cli.py -k 'filter_by_length or min_length_usage_errors or min_length_exact_option_names or min_length_input_errors or min_length_full_pipeline or min_length_leaves_input_and_git_worktree_unchanged or min_length_help_contract or MinLengthTracer or MinCountValidation'
```

実測: **211 passed, 1300 deselected, 3 subtests passed in 20.12s**。初回はpytest executableのimport path不足で54 failed/157 passed。製品を変更せずPYTHONPATHをrepo rootへ明示し同じ選択を再実行して解消。過去子の210件という数値を本監査の実測として転記しない。

G2方針E/I1を維持。06-01-01仕様訂正skip、`--min-length`完全形のみ、省略はunknown/exit2。承認済み仕様・製品・testsを変更しない。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-12-06 | 8 | 6 | 2 non-blocking / 0 blocking | Hermes secure-phase orchestrator (ASVS L1 Step 3 → Step 6) |

## Sign-Off

- [x] 全脅威に計画時dispositionがある
- [x] 未承認accept指定はnon-blocking OPENとして明示（受容判断なし）
- [x] `threats_open: 0`をseverity-awareで確認
- [x] `status: verified`（ASVS L1脅威gateのみ）
- [ ] help/通知の明瞭性・受入・利用者成果・prohibitionsの人確認

**Approval:** security gate verified 2026-12-06; risk acceptance and phase acceptance not granted.
