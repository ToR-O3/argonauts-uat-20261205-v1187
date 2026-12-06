---
phase: "04"
slug: "r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top"
status: verified
threats_open: 0
asvs_level: 1
created: "2026-12-06"
---

# Phase 04 — Security

## SECURED

公式 `gsd-secure-phase 04`、State B。active security step / onError=haltを確認し、config-getの実出力はASVS1、block_on=high。register_authored_at_plan_time=true。両PLANのthreat_modelを統合し共通T-04-SCを重複除外した。6件closed（mitigate5、計画時accept1）、blocking open0、non-blocking open0。これは当該登録脅威のL1確認であり包括的スキャン・ASVS認証・L2/L3監査ではない。

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv→parser→採用N | 未信頼字面・省略・重複・最後値下限 | ローカルCLI文字列→整数 |
| 検証済みargv→入力 | help/引数失敗は読取なし、InputErrorは正常出力と分離 | 単一UTF-8ファイル、OS権限 |
| counts→filtered→top→formatter | 実回数・集合・全件分母の完全性 | 一回の呼出し内Counterとpairs |

## Existing Architecture / Scope Cross-Check

- `_bmad-output/product/architecture-product/architecture-product.md` AD-1/3/4/5/7、Structural Seedの境界を読取照合。ローカル単一同期、入力read-only、永続化/network/provider/auth追加なし、全件分母・選択後表示順を保持する。
- `_bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md` AD-101/102、Inherited AD-1〜4を照合。CLI検査→入力、純粋新Counter選別、filter→top、既存InputError経路を実装で確認。来歴のsort/percent未実装表記は現在コードの実在と最新PLANに優先させず、設計文面は変更しない。
- 正式STRIDE registerは04-01/02-PLAN.md threat_modelを使用。設計文書に別のSTRIDE一覧はないため、新規登録を創作しない。
- `git diff eac25a105b03bc1a9591da0d74c5e68caed128f5 HEAD -- wordfreq pyproject.toml` を実確認。製品差分はCLIのmin-count解析/help/検査/配線とaggregatorの純粋filterのみ。sources/formatters/tokenizer/pyproject変更なし。新network/auth/file IOなし、installなし。

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation / Evidence | Status |
|---|---|---|---|---|---|---|
| T-04-06 | Tampering | filter_min_count/pipeline | medium | mitigate | aggregator.py:16-18の>=と新Counter、__main__.py:64-67のcount→filter→top。tests/test_aggregator.py:10-39の境界/非破壊/整数、test_cli.py:765-809の元関数spy/同一性 | closed |
| T-04-07 | Tampering | counts/total_count | medium | mitigate | __main__.py:65で元countsから分母、:68-71で既存sort/formatter保持。test_cli.py:751-762の指定percent50.00/33.33/c不在とword a,b順 | closed |
| T-04-08 | Tampering | WordfreqParser/ascii_integer | medium | mitigate | __main__.py:12-24のASCII fullmatch/既定int/新flagのみ候補除外、:54-58の全解析後top→min検査。test_cli.py:838-915の字面/重複/優先診断 | closed |
| T-04-09 | Information Disclosure | main/FileSource | medium | mitigate | __main__.py:54-63の検証後read/InputError、sources.py:17-22の既存read-only UTF-8。test_cli.py:812-835,861-930のhelp/read禁止/失敗stream/終了値 | closed |
| T-04-10 | Denial of Service | int conversion | low | accept | 04-02-PLAN.md:150の既承認accept、下記AR-04-10。__main__.py:16は既定int、制限解除/独自巨大整数parserなし | closed |
| T-04-SC | Tampering | package installs | high | mitigate | pyproject.toml:8 dependencies=[]、:11既存devのみ。上記git diffで宣言変更なし。新runtime importは標準reのみ。今回installなし | closed |

critical > high > medium > low。threats_openはOPENかつhigh以上のみ計上する。今回は全open0。transferはない。

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| AR-04-10 | T-04-10 | ローカル極端入力への新性能/無制限受理保証なし。既定int保護を維持。巨大桁数追加試験も行わない | 既存04-02-PLANのacceptとD-13/framework-answers回答を引継ぎ。本監査で新たなacceptはしない | 2026-12-06 |

## Summary Threat Flags

両SUMMARYに独立`## Threat Flags`節なし。`## Security / scope review`を読み、登録IDへの証拠と新surfaceなしを照合した。未登録flagを捏造せず、unregistered_flags=none identified in supplied summaries。

## Actual Verification

実行（checkout root）:

`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/04-post-security" -q tests/test_cli.py tests/test_aggregator.py -k 'min_count and (usage_errors or input_errors or help or syntax or pipeline or contract or percent_denominator or sort_word)'`

結果: **exit0、75 passed, 345 deselected, 7 subtests passed in 3.23s**。先行nyquist対象103件+7subtestsの結果とは別実行。全体regression・code-review・phase verifierは親担当のため実行していない。実装/試験ファイルを変更せず、D-13禁止の極端桁数試験なし。

## Workflow Gate / Dispatch

L1・計画時registerあり・blocking open0のため公式Step3のshort-circuitでStep6へ進んだ。Step4のopen threat質問は非該当、framework-answersに新規回答が必要な問いなし。Step5のspawnも不要。subagentツールなしにつきrole読取の同role inline fallbackで照合し、独立subagent実行とは主張しない。リスクを新たに自選acceptしていない。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-12-06 | 6 | 6 | 0 | verify:post secure-phase / L1 inline artifact audit |

## Sign-Off

- [x] 全threatのdispositionと実証を照合
- [x] 計画時accepted riskを明記
- [x] threats_open: 0（high閾値、non-blockingも0）
- [x] status: verified

**Technical approval:** verified。人のUAT/利用者成果は未実施。descriptorなしtransparency prohibitionはunverified/flaggedのまま。phase.complete・次phase・milestone完了・Kanban lifecycle・push/PR/mergeはしない。
