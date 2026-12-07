---
phase: "08"
slug: "r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si"
status: verified
threats_open: 0
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
threats_total: 4
threats_closed: 4
open_nonblocking: 0
created: "2026-12-08"
---

# Phase 08 — Security

公式 secure-phase 08、State B（PLAN/SUMMARYあり、SECURITYなし）。ASVS L1の「宣言済みmitigationが実在する」深度で照合した。全4件CLOSED、blocking OPEN=0、non-blocking OPEN=0。ASVS認証やプロジェクト全体の脆弱性不存在の主張ではない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| CLI argv → parser → input | 下限・除外・Unicode値の分類後、入力読取へ | 公開CLI引数、ローカルテキスト |
| 親pytest → 同版子の隔離コピー | sys.executableでコピーを実行し製品正本を保護 | ソースコピー、argv、制限した実行環境記録 |
| JUnit/log → 試験外判定 | 故障と復元、版別・前後別実行を区別 | XML、exit、command/env metadata、原本hash |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation / Evidence | Status |
|---|---|---|---|---|---|---|
| T-08-01 | Spoofing / Repudiation | Python実行環境とbaseline | high | mitigate | E/312-environment.jsonと314-environment.jsonの実行ファイル・Python/pytest版・cwdを読取。verify-evidence.py:30-63で8runのlog/exit/XML、版内env/executable一致、312 known-six/314空集合、前後集合差をassert。監査再実行exit0 | closed |
| T-08-02 | Tampering | tests/test_cli.py と入力検証 | high | mitigate | tests/test_cli.py:533-554に-10/全角top/JSON/終端、1666-1686に終了2/stdout空/下限診断/入力未読assert実在。verify-evidence.py:11-29で原本への固定2置換と期待全bytes、347 manifest照合。git diffで2か所のみを確認 | closed |
| T-08-03 | Tampering / Repudiation | fault.xml と復元証拠 | high | mitigate | tests/test_cli.py:699-736に隔離copy、sys.executable、fault終了1/failureあり/errorなし/AssertionError、復元終了0が実在。verify-evidence.py:64-99に版別実体path重複排除、指定Unicode3名/global全角top診断/復元XML照合。両版各6件GREENと外部照合PASS | closed |
| T-08-SC | Tampering | npm/pip/cargo installs | high | mitigate | pyproject.tomlのdependencies=[]、dev既存pytestのみ。原本manifest照合PASS、git diffで依存宣言・lock・製品変更なし。Taskのinstallなし記録と変更集合を照合。本gateでも導入なし | closed |

E = `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`。

## Accepted Risks Log

No accepted risks. 今回の4脅威でaccept/transferを選択したものはない。

## Summary Threat Flags

08-01-SUMMARY.mdには独立した `## Threat Flags` 節はなく、`## Known Stubs / Threat Mitigations`（141-143行）に4 IDの対応がある。そこに新認証・network・DB・schemaなしと記載され、実ソース差分も試験2か所だけで新surfaceなし。unregistered_flag=0。記載だけでCLOSEDとはせず上表のコード・機械証拠を照合した。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---:|---:|---:|---|
| 2026-12-08 | 4 | 4 | 0 | 内部品質gate leaf、ASVS1 / high |

公式workflow Step 3の `threats_open: 0 AND register_authored_at_plan_time: true AND asvs_level == 1` を満たすためStep 6へ直進。追加auditor dispatch・人によるaccept選択は不要。role正本gsd-security-auditor.mdとsecurity-asvs-levels.mdも読取済み。nested delegateなし。

検証実行: `/usr/bin/python3 "$E/verify-evidence.py" --mode final --evidence "$E"`、exit0。監査ログ: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-nyquist-final-check.log`。VALIDATION/SECURITY等の正式gate文書を更新する前に採取した結果で、以後の意図した文書変更は開始manifest不変条件の対象外として分離する。

## Sign-Off

- [x] 全4脅威のseverity/disposition/mitigationを照合
- [x] Accepted Risks Logに無断acceptなし
- [x] threats_open: 0、open_nonblocking: 0
- [x] status: verified

**Audit approval:** verified 2026-12-08（自動security gateのみ）。Phase06の既存low OPEN2、先行human_needed、未確認prohibitions、REQ-17/18のunclassified FLAGGEDは保持する。本phaseのCLOSEDへ混入・解除しない。human acceptance、phase verifier、STATE/ROADMAP/REQUIREMENTS更新、kanban lifecycle、push/PR/mergeは実施していない。
