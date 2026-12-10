---
phase: "15"
slug: r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
status: verified
threats_open: 0
asvs_level: 1
register_authored_at_plan_time: true
nonblocking_open: 1
created: "2026-12-10"
---

# Phase 15 — Security

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → parser → FileSource | 解析・値検証はread前、helpはread不要 | CLI文字列・入力bytes |
| Counter → pairs → formatter | 選別・分母・行順の後にtext列だけ変更 | 正規化単語・回数・割合 |
| git baseline → isolated subprocess → XML → claim | 固定6sourceと実行証拠、checkout非破壊 | ソース・exit・JUnit |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|---|---|---|---|---|---|---|
| T-15-01 | Tampering | parser/help | medium | mitigate | mainはparse_args/範囲確認後にread。store_true・完全名限定。test_word_first_parser/existing_arguments/help_contractでread禁止spyと実CLIを照合 | closed |
| T-15-02 | Tampering | main/format_text | medium | mitigate | main:190-194はtextかつflag時だけkeyword追加。format_text:18だけ2列交換、JSONは従来経路。tracer/formatter固定期待 | closed |
| T-15-03 | Tampering | final pairs/denominator | medium | mitigate | main:179分母は除外後・選別前、184-188選択/整列/反転後。pipeline identity/snapshot、columns_percent固定半端値期待 | closed |
| T-15-04 | Tampering | FileSource/read failure | medium | mitigate | main:172-176入力失敗exit1、空pairsはformatterの空join。input_errors/empty/json_legacyで実readと出力を固定 | closed |
| T-15-05 | Repudiation | baseline/oracle | medium | mitigate | tests/test_word_first.pyの固定4c37025fb6705054810a343193bde5141b9992e5、6source復元失敗はpytest.fail、独立固定期待。互換4612件の保存証拠 | closed |
| T-15-06 | Repudiation | XML/scope report | medium | mitigate | 15-audit.pyは欠落/不正XMLでAssertionError、全node照合と新旧失敗集合を分離。新機能証拠は成立するが旧25対30/各22 baseline不足は未検証、I1回答で未完了skip | open — below high threshold (non-blocking) |
| T-15-07 | Tampering | isolated fault copy | medium | mitigate | 15-audit.py:182-260は別copyで各故障baseline/fault/restored、finally実checkout hash比較。保存p03-faults.jsonは6故障の同selector0/1/0。実checkoutを改変しない | closed |
| T-15-SC | Tampering | package installs | high | mitigate | 依存追加なし、pyproject.tomlの固定baseline差分なし。Python3.14 pytest導入禁止を遵守、実装/試験は既存3.12のみ | closed |

`threats_open`は設定security_block_on=high以上のOPEN件数。mediumのOPEN1は受容/解消ではなく残置する。ASVS1かつ計画時registerあり・blocking OPEN0につき公式short-circuitで追加auditorを起動しない。

## Evidence

- 今回局所再実行: 指定3.12 pytestでtest_word_first.py（not compatibility）**326 passed / 4612 deselected / 10.25s / exit0**。上表のparser/main/formatter/readの挙動を含む。
- immutable互換・六故障・scope/JUnitは15-EXECUTION-EVIDENCE.md、15-SCENARIO-EVIDENCE.json、.planning/tmp/phase15-evidence/p03-*.jsonに採証済み。再実施していない証拠を今回新実行とは記さない。
- legacy監査の不完全さ・Python3.14未検証は解消せず、I1の明示指示どおり保持してphase検証へ進む。
- 先行low OPEN2（T-06-04/07）とPhase13 medium OPEN1/WR-01は別phaseの未解決事項であり、この報告でclose/acceptしない。

## Accepted Risks Log

No accepted risks. 人の受容は推定していない。

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-12-10 | 8 | 7 | 1 medium non-blocking | argonauts-uat-builder / ASVS1 static + existing runtime evidence |

## Sign-Off

- [x] 計画時registerを重複SCのみ同一化し全件確認
- [x] high以上のblocking OPEN0
- [x] 下位OPENと旧phaseのholdを残した
- [ ] 全リスク解消・人の承認

**Approval:** technical ASVS1 check only; human approval pending.
