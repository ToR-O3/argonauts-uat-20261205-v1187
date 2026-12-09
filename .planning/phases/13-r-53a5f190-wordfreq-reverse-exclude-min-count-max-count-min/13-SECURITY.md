---
phase: "13"
slug: "r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min"
status: verified
threats_open: 0
asvs_level: 1
register_authored_at_plan_time: true
block_on: high
---

# Phase 13 — Security

## Trust Boundaries

| Boundary | Description | Data Crossing |
|---|---|---|
| argv → argparse | 完全名と既存省略形、help/型/必須引数の優先順 | untrusted CLI strings |
| UTF-8 file → counts → display | 入力例外、Counter/分母の非破壊、最終表示反転 | local file / word-count pairs |
| git object → isolated copy → evidence | 固定旧製品・故障copy・子process・JUnit | local source and test evidence |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|---|---|---|---|---|---|---|
| T-13-01 | Tampering | WordfreqParser | medium | mitigate | __main__.py:87-89局所完全名限定、parse_args後の読込。test_reverse_parser/existing_argumentsの固定oracle。 | closed |
| T-13-02 | Tampering | main/display | medium | mitigate | __main__.py:178-184、top/sort後のlist(reversed(pairs))だけ。tracerとpipeline spy。 | closed |
| T-13-03 | Tampering | total_count/formatter | medium | mitigate | __main__.py:173で除外後・filter前分母を固定、既存formatterへ渡す。compositionとpipeline試験。 | closed |
| T-13-04 | Information disclosure | FileSource/CLI errors | medium | mitigate | __main__.py:166-170でInputErrorを捕捉しstderr単一通知/exit1。test_reverse_input_errors。 | closed |
| T-13-05 | Tampering | legacy fixture/oracle | medium | mitigate | test_reverse.py:13-28の固定e6f647f 6source取得、取得失敗assert、test_reverse_compatibilityで全stream比較。Task1はeab3701へcommit済み。 | closed |
| T-13-06 | Tampering / Repudiation | isolated faults/evidence | medium | mitigate | test_reverse.py:586-660の一意anchor/AST/同node/0-1-0/AssertionError/error0/skip0/finally原本不変は実在。ただし最終証拠監査はI1に従いmanual-only / unverified。完全な緩和確認とは扱わない。 | open — below high threshold (non-blocking) |
| T-13-SC | Tampering | package installs | high | mitigate | 固定変更前e6f647fとpyproject.tomlの差分なし。今回install/updateなし。I1に従いpytest不在のPython3.14へ導入せず未検証を保存。 | closed |

threats_openは公式templateの定義どおりhigh以上のOPEN件数=0。当フェーズのnon-blocking medium OPEN1を隠さない。先行T-06-04/07のlow OPEN2も未解除。全脅威が閉じた、リスク受容済み、全環境安全との宣言ではない。

## Accepted Risks Log

No accepted risks. Nyquistのmanual-only回答をセキュリティリスク受容へ読み替えない。

## Security Audit Trail

ASVS L1、計画時register実在、high以上OPEN0なのでsecure-phase Step3のshort-circuitによりStep6へ進んだ。独立security auditorによるL2/L3監査は未実施。PLAN3件のT-13-SC重複は同一脅威として統合。3 SUMMARYのThreat/Flags・I1例外を反映した。

## Sign-Off

- [x] 全脅威にmitigateのdispositionがある
- [x] 無断のaccepted riskなし
- [x] blocking threats_open: 0（high以上）
- [x] status: verified（L1の範囲のみ）
- [ ] T-13-06最終証拠監査、人の受入、Python3.14検証、先行low OPEN2は未解消
