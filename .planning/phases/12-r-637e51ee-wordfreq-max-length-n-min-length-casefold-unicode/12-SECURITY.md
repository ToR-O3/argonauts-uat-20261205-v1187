---
phase: "12"
slug: "r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode"
status: verified
threats_open: 0
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
threats_total: 12
threats_closed: 10
threats_open_nonblocking: 2
phase_threats_total: 10
inherited_threats_total: 2
created: "2026-12-08"
evidence: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-security-xqRgyPDA
---

# Phase 12 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

公式 `gsd-core/workflows/secure-phase.md` の verify:post / secure-phase のみ実施。State B（SECURITY未作成、PLAN/SUMMARY各3件あり）。active step hookを実照会し、security有効・ASVS L1・block_on highを確認した。計画時の3つの `<threat_model>` を統合し、3回記載されたT-12-SCは一意な1件として数える。Phase12固有10件はclosed、継承low OPEN2件は未解消・未受容のまま。全12件中closed10、non-blocking OPEN2、blocking OPEN0。

`threats_open` は全OPEN数ではなく、severityがhigh以上のOPEN数。公式Step 3の `register_authored_at_plan_time: true / asvs_level: 1 / threats_open: 0` を満たすためStep 6へ直接進む。追加auditorの起動、Step 4の受容選択、新規脅威の無差別scanは行っていない。security gateの検証であり、phase完了・人の受入・利用者成果の承認ではない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| argv → argparse → main → read | 最大長の型変換・局所分類・下限を入力前に検査 | 未信頼argv、整数文字列、ローカルfilename |
| argv/help → input read | help actionと先行解析エラーの処理順を保持 | help、無効値、read副作用 |
| CLI → aggregator → top → formatter | 独立Counter、全選別後の頻度top、表示sortと分母を分離 | casefold後Unicode語、回数、除外後分母 |
| OS file → CLI stdout/stderr | 有効な上下限逆転でも入力取得・復号失敗を隠さない | ファイルbytes、InputError |
| Git fixed object → legacy CLI | 固定追加前6sourceと同条件で互換比較 | 固定Git object、同argv・入力bytes |
| harness → mutated subprocess → JUnit | 起動/構文障害でなく対象AssertionErrorを確認 | command、exit、failure、node集合 |
| scratch copy → real worktree | 故障注入はTMPDIR配下、実source/test不変 | sourceコピー、変異、復元bytes |
| package installation | 新依存・installを追加しない | 既存pyproject、既存runner |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|-----------|----------|-----------|----------|-------------|------------|--------|
| T-12-01 | Denial of Service | WordfreqParser/int | high | mitigate | `wordfreq/__main__.py:57-63,124-129,146-161` はstdlib intの変換上限を保持。`tests/test_cli.py:457-473` は有限上限・正負/両形式/反復・変換失敗/read0・設定不変をassert。今回 `boundaries.xml` のS14全8条件成功 | closed |
| T-12-02 | Tampering | WordfreqParser | medium | mitigate | `wordfreq/__main__.py:41-89` は親分類を先に実行、最大長action identityかつ等号なしだけpending、parse単位reset/finally復元、既存完全名限定を保持。今回 `boundaries.xml` のparser/validation、`legacy-parser.xml` の旧3変異が成功 | closed |
| T-12-03 | Tampering | filter_max_length/pipeline | medium | mitigate | `wordfreq/aggregator.py:37-40` の包含比較・新Counter、`wordfreq/__main__.py:165-172` の常時top前配線。`tests/test_aggregator.py:10-32` のNone/空/巨大値/入力不変と `test_max_length_pipeline` のidentityを今回再実行。M1/M2の実AssertionErrorと同node復元も確認 | closed |
| T-12-04 | Tampering | help/main validation | medium | mitigate | `wordfreq/__main__.py:124-129,146-158` は既存argparse action順とread前検査。今回 `test_max_length_help_contract` / `test_max_length_help_order` がS26〜29・read0を検証、M8はusageを残した説明欠落をAssertionErrorで検出 | closed |
| T-12-05 | Tampering | main/FileSource | medium | mitigate | `wordfreq/__main__.py:159-164` に逆転時の早期成功なし、InputErrorはstderr/exit1。`tests/test_cli.py:496-522,544-573` は逆転でもread一回、存在しない入力/不正UTF8、入力bytes不変をassert。今回 `boundaries.xml` で成功 | closed |
| T-12-06 | Tampering | main/formatters | medium | mitigate | `wordfreq/__main__.py:165-177` は除外後分母→全選別→top→表示sort→共通formatter。`tests/test_cli.py:476-541,576-679` の固定S18〜24・分母6/33.33・identity/各段一回を再実行。M3/M4/M5の実AssertionErrorと同node復元を確認 | closed |
| T-12-07 | Tampering | max_length_legacy_repo | medium | mitigate | `tests/test_cli.py:14-29,66-117` は固定 `01868c4398b998b50a87d174fffe99bd16ca996e` の許可6source、取得失敗fail、同argv/入力bytes。今回 `baseline.xml` は32件成功、`audit.json` は復元6sourceを正確なGit object bytesと独立照合 | closed |
| T-12-08 | Repudiation | assert_max_length_fault_copy | high | mitigate | `tests/test_cli.py:120-189` は一意anchor、AST、baseline/fault/restored終了0/1/0、全対象AssertionError、error/skip0、同command/同node集合をassert。今回M1〜M8全件成功し、子JUnit/runs.jsonを `check.py` でも独立解析 | closed |
| T-12-09 | Tampering | scratch mutation copies | high | mitigate | `tests/test_cli.py:127-142,188-189` はscratchのproduct-copyのみ変異、実6sourceと両testのfinally bytes不変。今回全変異copyは証拠root配下。`before.json` / `audit.json` は監査開始時の全worktree既存ファイルのhash不変・新規worktreeファイル0をレポート作成前に確認 | closed |
| T-12-SC | Tampering | npm/pip/cargo installs | high | mitigate | `pyproject.toml:1-14` は既存依存のまま、固定追加前object→監査時HEADの同file差分なし。全3SUMMARYのadded=[]/installなしを照合。今回も既存指定runnerのみ利用しinstall未実行。installが必要なら停止・legitimacy gateと[ASSUMED]/[SUS] blocking-human checkpointを先置する計画制約を維持 | closed |
| T-06-04 | Information Disclosure | help/error output | low | accept | 継承 `06-SECURITY.md:37,45-49`。計画のaccept指定だけでは受容logを満たさず、人の明瞭性判断は未検証。今回もAccepted By/承認日を作成しない | open — below high threshold (non-blocking) |
| T-06-07 | Denial of Service | 全読込み/全件sort | low | accept | 継承 `06-SECURITY.md:40,45-49`。既存ローカル全読込み/全件sortについて受容logなし。性能/streaming/桁数制限解除を保証せず、受容・解消しない | open — below high threshold (non-blocking) |

Severity: critical > high > medium > low。今回のunique Phase12脅威10件と継承2件を区別している。継承low2件は `threats_open: 0` によってclosedへ変わらない。

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|

No accepted risks.

T-06-04/T-06-07のdisposition acceptは継承値であって、受容済みを意味しない。既存受容logがないためOPENを保持する。新たなaccepted riskや人の選択を捏造しない。

## Threat Flags

3件のSUMMARYを全文読込。独立した `## Threat Flags` 見出しはないため、各Accomplishments・Verification Results・Flags / Acceptance Boundary・脅威参照を照合した。parser/int/Counter、help/read、逆転入力、分母、固定baseline、mutation証拠、scratch隔離、依存追加禁止は上記T-12-01〜09/SCへ対応する。SUMMARYに未対応の新network/auth/schema/永続field/依存追加の記載はない。unregistered_flag: none（SUMMARY照合の範囲。新規脆弱性の網羅scanではない）。

以下は未解除で引き継ぐ。

- REQ-22/23/24各件: `category=unclassified,status=unresolved,verification=null,resolution=null,reason=null,probe="unclassified — review manually",flagged=true`。resolved0/unresolved3。自動resolve・backstop化・requirements.mark-completeはしない。
- 禁止「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」はunresolved、下流unverified/flagged。
- Phase06/07/08/09のhuman_needed・unknown・全禁止flag、help/通知の人による明瞭性判断を保持する。
- `nyquist_compliant: false` を維持。Phase12固有の承認済み30秒待時間例外は時間目標の例外だけであり、リスク受容・人の受入・準拠達成ではない。
- security verifiedは独立code-review・regression・verifier・UAT・phase.complete・Kanban完了を意味しない。本監査ではそれらを実行しない。

## Verification Evidence

監査開始HEAD: `1fdf90c`。公式queryで `commit_docs: true`、security hook有効、ASVS1/highを確認。承認済みrequirements/spec/design/PLAN、製品、testsは読取専用。既存dirty REQUIREMENTS.md/config.json/state.json、初期untracked資料を含む全worktree既存ファイルを `before.json` に記録し、再試験後bytes不変を確認した。

今回の証拠root:

`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-security-xqRgyPDA`

実行:

```sh
/usr/bin/python3 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase12-security-xqRgyPDA/check.py
```

runnerは全commandで `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider`。basetemp/JUnitは各証拠root配下。完全command・cwd・env・開始時刻・exit・wall秒は `runs.json`、未加工出力は各log、runner生成結果は各xml。子pytestも同じsys.executableを使う。

| 今回の再試験 | 結果 | wall秒 | 証拠 |
|-------------|------|--------|------|
| 境界・tracer・parser・validation・桁数・help・併用・空・入力失敗・配線 | 164 passed | 5.8869 | boundaries.xml/log |
| 新8故障M1〜M8 | 8 passed | 21.8352 | mutations.xml/log、mutations-temp配下の子baseline/fault/restored XML・runs.json |
| 旧parser3変異 | 3 passed | 10.9806 | legacy-parser.xml/log |
| 固定baseline quick互換（重いwave_terminal直積は対象外） | 32 passed | 2.4158 | baseline.xml/log |

全command exit0、failure/error/skip0。今回full suiteや3.14を再実行したとは称さない。過去の両版full6413 passed/10subtests・全31 Scenarioの記録は12-03-SUMMARYと既存wave3/validation証拠であり、今回の独立再試験結果とは区別する。

`check.py` の最終出力は `SECURITY_EVIDENCE_OK: all original worktree files byte-preserved; eight real assertion faults and same-node restoration verified`。`audit.json` は8件の正規化済み子証拠path、同node/command、exit0/1/0、実AssertionError、復元GREEN、固定6source byte照合、changed_existing_files=[]、new_worktree_files=[]を記録。レポート自身はその後に作成した唯一の許可されたworktree変更。

補助skill `verification-before-completion` の読込は現パートallow-listにより拒否された。公式secure-phase・ASVS referenceと実tool証拠に基づき実行し、設定や権限を変更していない。試験・監査scriptの失敗はなし。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-12-08 | 12 (10 phase / 2 inherited) | 10 | 2 non-blocking / 0 blocking | Hermes secure-phase orchestrator (ASVS L1 Step 3 → Step 6) |

## Sign-Off

- [x] 全脅威に計画時dispositionがある
- [x] Phase12固有10件の対策を実code/testsと今回の実行証拠で確認
- [x] Accepted Risks LogはNo accepted risks、継承accept指定2件は未承認OPEN
- [x] severity-aware `threats_open: 0` を確認
- [x] `status: verified` を設定（ASVS L1 security gateのみ）
- [ ] help/通知の明瞭性、人の受入・利用者成果、未分類要求・禁止条件の人確認
- [ ] 独立code-review/regression/verifierおよびphase完了（親担当、本監査の範囲外）

**Approval:** security gate verified 2026-12-08; risk acceptance and phase acceptance not granted.
