---
phase: "07"
slug: r-b97b2e06-wordfreq-exclude-word-top
status: verified
threats_open: 0
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
---

# Phase 07 — Security

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → parser → input | 引数検証をファイル読取り前に完了 | 未信頼の文字列・ローカルpath |
| text → tokenizer → Counter | 既存語境界、除外値全体casefold一致 | 入力本文・除外値 |
| Counter → selection → serializer | 除外後分母、両下限、top、表示sort | 整数計数・出力文字列 |
| env → help | 環境継承、トークン非分割 | COLUMNS幅 |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|---|---|---|---|---|---|---|
| T-07-01 | Tampering | normalize_exclusions/exclude_counts | medium | mitigate | tokenizer.py:9–11、aggregator.py:11–13。値全体casefold、新Counter、非破壊。純粋14件とmutations4件 | closed |
| T-07-02 | Tampering | CLI denominator/top | medium | mitigate | __main__.py:124–133。除外Counter同一性、分母/両下限前接合。pipeline4、tracer2、outputs28件 | closed |
| T-07-03 | Information disclosure | WordfreqParser/main | medium | mitigate | __main__.py:109–120、tests/test_cli.py:494–516,636–651。入力前検証・no-read・診断順。diagnostic16/errors10/priority192件 | closed |
| T-07-04 | Tampering | exclusion parser | medium | mitigate | __main__.py:31–59。除外action限定ASCII全体一致、finally復元。parser72/legacy4/raw114/reuse14件 | closed |
| T-07-05 | Tampering | help formatter | low | mitigate | __main__.py:20–25,71–83。help3幅とparser mutations3件。人の明瞭性は別途未確認 | closed |
| T-07-06 | Tampering | denominator/sort wiring | medium | mitigate | __main__.py:125–133。固定66.67/37.50、top後sort、identity。integration6/pipeline4/mutations3件 | closed |
| T-07-07 | Denial of service | zero denominator | medium | mitigate | formatters.py:13–29。空pairsは割合演算しない。percent36/regression mutations2件 | closed |
| T-07-08 | Tampering | local input/state | medium | mitigate | sources.py:17–22、tests/test_cli.py:340–377。入力bytes/隣接/git状態。read_only12件 | closed |
| T-07-09 | Denial of service | large input/exclusion list | low | accept | 下記R-07-01。現行全読込み/全件計数の限界のみ継承 | closed |
| T-07-SC | Tampering | package installs | high | mitigate | 新規依存なし。実装前f7bcb501からpyproject/lock/requirements/setup宣言diff空・exit0。dependency declaration1件 | closed |

`threats_open`はhigh以上のOPEN件数。新規脅威scanは行わず、PLANの重複SCを除いた10件を照合した。

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| R-07-01 | T-07-09 | sources.py:19–20の全読込み、tokenizer.py:11,16の集合/全抽出、aggregator.py:8,33の計数/sortの現行限界を継承。上限・streaming・新しい性能保証を加えない | 承認済み07-03-PLAN.md:138のplan-time acceptを転記（新たな人判断ではない） | 原承認記録に従う。新たな承認日時は付与しない |

この受容は先行Phase06のlow2件や未確認prohibitionsの受容ではない。

## Security Audit Trail

- 独立収集担当が全PLAN/SUMMARY・製品・対応試験を照合。親も製品全5モジュールと承認済みT-07-09記載、依存diffを確認した。
- 独立実行：`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-secure-independent" --junitxml="$TMPDIR/07-secure-independent.xml" -q tests/test_exclusion.py tests/test_cli.py -k 'exclude and not compatibility'` → 569 passed / 2819 deselected / 86.13秒 / exit0。
- 純粋契約全件と依存宣言の直接実行は15 passed / 0.38秒 / exit0。両JUnitのfailure/error/skipは0。重複を含むため件数は合算しない。
- 収集時点9 CLOSED・low1 OPENを、上記既承認acceptのログ記録により10 CLOSED・OPEN0へ反映。blocking OPENは一貫して0。
- ASVS L1、plan-time registerあり、blocking OPEN0のため公式Step3 short-circuitを適用。新たな人選択・深度L2/L3 auditorは不要。ASVS認証、外部送信不存在の包括的動的証明、未測定OS/Python保証ではない。

## Sign-Off

- [x] 全10件にdispositionと根拠あり
- [x] 既承認の限定acceptをログへ記録
- [x] threats_open: 0
- [x] status: verified

**Approval:** L1技術照合済み。人のhelp理解・受入・利用者成果・先行未確認事項は維持。
