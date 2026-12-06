---
phase: "02"
slug: "r-eb5d076e-wordfreq-sort-count-word-2-top-arg"
status: verified
threats_open: 0
asvs_level: 1
created: "2026-12-05"
---

# Phase 02 — Security

## Audit Scope

State B: PLAN/SUMMARYあり、既存SECURITYなし。承認済み02-01-PLAN.md:266-288の計画時registerを実コードで照合。`register_authored_at_plan_time: true`、`workflow.security_asvs_level=1`、`workflow.security_block_on=high`をresolverで確認した。全5件CLOSEDにつき公式Step 3のL1 short-circuitを適用し、追加auditor dispatchは不要。実装していない本audit担当が確認した（別の独立agentを起動したという主張はしない）。

製品対象: wordfreq/__main__.py、試験対象: tests/test_cli.py。aggregator/formatters/sources/pyprojectは読取りのみ。新しい脅威の無差別scanや実装修正は行わない。これは局所ASVS L1選別でありASVS認証・全面適合ではない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → argparse → read | 不信CLI値をallow-list、help/診断はread前に終了 | filename/top/format/sort/percent |
| local UTF-8 input → CLI output | OS権限のread、復号失敗を正常結果から分離 | 入力text、InputError |
| selected pairs / total → serializers | 選択済み列のみ並替え、全件分母と型/escape維持 | word/count、任意percent |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|---|---|---|---|---|---|---|
| T-02-01 | Tampering | build_parser/main argv→read | medium | mitigate | wordfreq/__main__.py:16-22 標準choices/count default/store、:34-38 parse→top検査→read。tests/test_cli.py:599-678 全値/最後値/優先順/Mock未read、:567-589 help未read。実Full green。独自Action/先読み/コード実行なし。 | closed |
| T-02-02 | Information disclosure | InputError→streams | medium | mitigate | wordfreq/__main__.py:37-41 既存InputError境界、stderr通知/exit1。sources.py:17-22 既存読取り/復号例外。tests/test_cli.py:552-564 missing/不正UTF-8×format×percent×sort、stdout空/1行stderr/tracebackなし/同一診断。実Full green。 | closed |
| T-02-03 | Tampering | pairs→formatters | medium | mitigate | wordfreq/__main__.py:42-48 同じcountsの全件分母、top後のみword sort、共通列をformatterへ。aggregator.py:16-18 既存tie選択、formatters.py:23-29 json.dumps ensure_ascii=Trueと順序保持。tests/test_cli.py:402-546 固定集合/出力/Unicode/分母/型/escape。実Full green。 | closed |
| T-02-04 | Denial of service | local whole-file counting | low | accept | 下記AR-02-01。wordfreq/__main__.py:38-46は1 read/1 countのまま、追加整列は選択済みpairsのみ。 | closed |
| T-02-SC | Tampering | dependency/build declarations | high | mitigate | git diff 9724f2f HEADの非planning変更はtests/test_cli.pyとwordfreq/__main__.pyのみ。pyproject.toml/lockfile/依存変更なし、project.dependencies=[]。auditはinstall/uvを使わない。SUMMARYのtask履歴も依存追加なし。 | closed |

severity順: critical > high > medium > low。openかつhigh以上のみthreats_openへ算入。全open（閾値未満も含む）0、closed5（mitigated4、計画時accepted1）。

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| AR-02-01 | T-02-04 | 親AD-4/Structural Seedの既存全件保持を維持。容量/速度保証を追加せず、再read/再計数なし。今回新規のrisk acceptance判断ではない。 | 承認済み02-01-PLAN.md:284のacceptを継承 | 2026-12-05 |

## Summary Threat Flags

SUMMARYに`## Threat Flags`見出しはない。代わりに`## Threat Mitigation / Scope Review`の5既存IDと新network/auth/schema/file-access経路なしの記録を照合。unregistered flags: 0。記録がないことだけで安全とは判断せず、上記コードと差分を確認した。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-12-05 | 5 | 5 | 0 | 独立audit担当（公式L1 short-circuit） |

実行証拠: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-audit" -q` → **357 passed in 26.95s**, exit0。git diff --check成功。実装/試験ファイルは変更しない。

## Sign-Off

- [x] 全脅威にdispositionあり
- [x] 計画時accepted riskをlogへ記録
- [x] threats_open: 0（非blocking openも0）
- [x] status: verified

**Approval:** verified 2026-12-05（局所security gateのみ）。英語help明瞭性・P-02-01の人の確認は未承認のまま。phase完了・進捗変更はしない。
