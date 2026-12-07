---
phase: "09"
slug: "r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count"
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
---

# Phase 09 — Security

**SECURED（Phase09の宣言済み脅威10/10 CLOSED、blocking OPEN 0）。継承low OPEN2件は未受容のまま維持。**

## Scope / Workflow gates

- 公式`secure-phase.md`を読み、verify:postのsecurity hookがactiveであることを確認。公式config-getの実値はASVS 1 / block_on high。
- State B: SECURITY未作成、3 PLAN / 3 SUMMARYあり。全PLANのparseable `<threat_model>`を読み、T-09-SCの3重複を一件へ統合。T-09-01〜09 + T-09-SCの10件。継承T-06-04/07は別に追跡し、表の総数12件の内訳を明示する。
- 専門`gsd-security-auditor` personaを読んで同等の検証方針を適用。すべてmitigateのPhase09脅威についてsource/試験に実対策を確認。`threats_open=0 AND register_authored_at_plan_time=true AND asvs_level=1`の公式Step3短絡→Step6。新たな受容選択質問は不要。nested delegate呼出しなし。
- 無差別な新規脅威scan、Web認証/DBの架空要件、新規依存installは行っていない。ASVS認証や製品全体の完全な安全性を意味しない。commit/phase.complete/Kanban/受入操作なし。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → parser → read | 各出現の文法/変換を先行、採用値の範囲を順に検査してから取得 | 未信頼option・ASCII整数・filename |
| FileSource → CLI | UTF-8/OS失敗をInputErrorとしてstderr/exit1へ | ローカル本文・失敗通知 |
| counts → filters → pairs → stdout | 非破壊Counter、除外後分母、選別後top/表示順を分離 | casefold済み語と実回数 |
| 固定Git object → legacy-product | 許可6sourceを固定commitからのみ取得 | tracked追加前ソース |
| scratchコピー → 子pytest → JUnit | 構文正常な変異・対象assertion失敗・同一selector復元を検査 | 隔離sourceと未加工証拠 |
| package installs | Phase09はinstallしない、依存も追加しない | 新規packageなし |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation / verified evidence | Status |
|---|---|---|---|---|---|---|
| T-09-01 | D | max_count_integer | high | mitigate | `wordfreq/__main__.py:20-27` ASCII全文一致→int→原因付きArgumentTypeError。`tests/test_cli.py:441-474` 有限実上限+1の正負・重複・解析順、制限値不変。独立pytestで全digit_limit成功、両版full原本も成功 | closed |
| T-09-02 | T | main/read boundary | medium | mitigate | `wordfreq/__main__.py:124-137` parse→top/min-count/min-length/max-count範囲→read。`tests/test_cli.py:422-438,495-530` 実CLI/direct main同一通知・read0・stdout空・exit2 | closed |
| T-09-03 | T | filter_max_count | medium | mitigate | `wordfreq/aggregator.py:26-29` 新Counter・Noneコピー・包含上限。`tests/test_aggregator.py:10-32` 入力不変・空・巨大値。`tests/test_cli.py:320-419` 常時接続/各Counter別identity/一度計数のspy | closed |
| T-09-04 | T | total_count/pairs wiring | medium | mitigate | `wordfreq/__main__.py:142-151` 除外後total→min/max/length→top→sort→formatter。`tests/test_cli.py:228-275,320-419` 固定33.33/28.57と分母6/7、identity、word先行選択の変異も検出 | closed |
| T-09-05 | T | input/output failure boundary | medium | mitigate | `wordfreq/sources.py:17-22` 読取専用UTF-8とInputError、`wordfreq/__main__.py:136-140` exit1。`tests/test_cli.py:255-314` 上下限逆転read1/exit0、missing/不正UTF-8をexit1へ、input bytes不変 | closed |
| T-09-06 | R | help/result explanation | low | mitigate | `wordfreq/__main__.py:98-102` 全意味help、`tests/test_cli.py:201-225` 3幅/未読/意味を実検査。3 SUMMARYのHuman Judgments節は機械成功と人の明瞭性/受入を分離し、未検証を保持。本artifactも同様。人の理解をCLOSEDとしたのではなく、計画で指定された分離対策が存在 | closed |
| T-09-07 | T | legacy-product fixture | medium | mitigate | `tests/test_cli.py:14-86` 固定`d1dca5c0a6d6c62fd1157b0b00c3993666a080e1`から許可6sourceのみ、欠落はfail、同一Python/入力/argv、bytes不変、固定oracle。両版full XMLに648直積と失敗比較あり | closed |
| T-09-08 | R | mutation proof | high | mitigate | `tests/test_cli.py:89-179` 7変異の一意anchor/AST・fault exit1/対象AssertionError/error0/skip0・同command/node集合で復元exit0。両版未加工XMLを独立解析、新規168件runもM1〜7成功 | closed |
| T-09-09 | T | product-copy isolation | medium | mitigate | `tests/test_cli.py:94-142` tmp_pathへコピー、コピーのみ置換、実製品/test bytesをfinally照合。子basetemp/JUnit明示。親treeの製品/試験は本監査で編集なし | closed |
| T-09-SC | T | package installs | high | mitigate | phase基点→HEADの製品diffは`__main__.py`/`aggregator.py`だけ、`pyproject.toml`差分なし、`dependencies=[]`/既存dev pytest維持。本監査もinstallコマンドなし。将来install必要なら停止しlegitimacy audit/human gateへ | closed |
| T-06-04 (inherited) | Information Disclosure | help/error output | low | accept (not granted) | `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-SECURITY.md`に受容logなし。人の明瞭性未確認を維持。Phase09自動help成功で受容済みにしない | open — below high threshold (non-blocking) |
| T-06-07 (inherited) | Denial of Service | 全読込み/全件sort | low | accept (not granted) | 同Phase06 SECURITYで受容logなし。既存ローカル全読込/sortは今回の対象外。性能/streaming保証や桁数制限解除は行わない | open — below high threshold (non-blocking) |

Severityはcritical > high > medium > low。`threats_open`はOPENかつseverity >= highだけを数える。OPEN総数2をゼロと呼ばず、blocking OPEN 0と区別する。

## Accepted Risks Log

No accepted risks.

T-06-04/07を独断受容しない。Accepted By/承認日を作らない。Phase09脅威は既存実装対策の存在によるCLOSEDであり、新たなrisk acceptanceではない。

## Threat Flags

3 SUMMARYに独立した`## Threat Flags`見出しはないが、Known Stubs / Threat MitigationsとUnresolved / Human Judgmentsを全読。T-09-01〜09/SCへの対応、継承low OPEN2、人の理解/受入未検証を照合した。差分に新network/auth/schema境界や依存追加は見られず、unregistered_flagなし（このscope内の判定）。

## Verification Evidence

- 監査対象HEAD: `7d3ef00e9a710b2fb97209a80d9fa969ade76222`、branch `argonauts/line/r-6b75f5a5`。
- `A=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-posthooks-y079Ux`。
- `A/audit.py`を/usr/bin/python3で実行、exit0。`A/audit.json`には両版4265件fullのsuite属性/完全runner record、全33Scenario node、全7fault/restoreの直接解析結果、保護対象SHA256を保存。自己申告だけの採用ではない。
- 新規実pytest: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$A/nyquist-temp" --junitxml="$A/nyquist.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_count and not wave_terminal'` → **168 passed, 4043 deselected in 17.09s、exit0**。argv未読、桁数・分母・隔離等のsecurity境界を含む。全回帰を縮小したのではなく追加の独立チェック。
- 既存全回帰原本は`phase09-execute-5ZewYN/wave3/{312,314}-post-full.{xml,json,log}`、各4265 passed/10 subtests、failure/error/skipped=0。pytest秒218.68/297.73。30秒超WARNINGとG2「Proceed anyway」を保持。
- 本監査で製品・試験・承認要求/仕様/設計/PLAN変更なし。既存dirty REQUIREMENTS/config/state.jsonを保持。承認待ちFLAGGED/prohibitions/先行human_neededを解除しない。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-12-08 | 12 (Phase09 10 + inherited 2) | 10 | 2 non-blocking / 0 blocking | Hermes secure-phase L1 Step3→6、source/実JUnit独立監査 |

## Sign-Off

- [x] 全宣言脅威のdispositionと実対策/未受容を照合
- [x] 受容logなし（独断受容なし）
- [x] severity-aware `threats_open: 0`
- [x] `status: verified`（ASVS L1宣言脅威gateのみ）
- [ ] 人のhelp/通知理解・依頼者受入・利用者成果・prohibitionsの確認

**Approval:** security gate verified 2026-12-08; risk acceptance / phase acceptance not granted.
