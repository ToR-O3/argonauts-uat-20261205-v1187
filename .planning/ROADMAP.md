# Roadmap

## Overview

## Phases

## Phase Details

## Progress

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. r-bf01ce20 wordfreq に、結果の各単語に割合も出す選択肢を足したい。割合を何に対する割合にするか（数えた全単語の数に対してか、表示した単語の回数の合計に対してか）と、小数点以下を何桁まで出すかは、まだ決めていない。text と json のどち | 2/2 | Complete    | 2026-12-05 |
| 2. r-eb5d076e wordfreq に --sort の選択肢を足す。値は count（既定。今と同じ並び）と word（単語の辞書順）の2つ。--top と一緒に指定された時は、先に今と同じ方法で上位を選んでから、その中を並べ替える。それ以外の値は arg | 1/1 | Complete    | 2026-12-05 |
| 4. r-27ff147e wordfreq に --min-count N の選択肢を足す。出現回数が N 回より少ない単語を結果から外す（ちょうど N 回の単語は残す）。既定は 1 で、指定しない時の結果は今と同じ。N が 1 より小さい時は、--top と同じく | 2/2 | Complete    | 2026-12-06 |
| 6. r-4cbf5335 wordfreq に --min-length N の選択肢を足す。文字数が N より少ない単語を結果から外す（ちょうど N 文字の単語は残す）。文字数は、今の数え方で大文字小文字をそろえた後の単語の文字数で数える。既定は 1 で、指定しな | 3/3 | Complete    | 2026-12-06 |
| 7. r-b97b2e06 wordfreq に --exclude WORD の選択肢を足す。何回でも指定でき、指定した単語を結果から外す。大文字小文字は区別しない（今の数え方と同じく、そろえてから比べる）。指定しない時の結果は今と同じ。--top と一緒に指定され | 3/3 | Complete    | 2026-12-07 |
| 8. r-90a78ef7 試験用の main で、プロジェクトの試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q、Python 3.1 | 1/1 | Complete    | 2026-12-08 |
| 9. r-6b75f5a5 wordfreq に --max-count N の選択肢を足す。出現回数が N 回より多い単語を結果から外す（ちょうど N 回の単語は残す）。指定しない時の結果は今と同じ。N が 1 より小さい時は、--min-count と同じく分かる | 3/3 | Complete    | 2026-12-08 |
| 12. r-637e51ee wordfreq に --max-length N の選択肢を足す。長さ（--min-length と同じく、casefold の後の Unicode のコードポイントの数）が N より長い単語を結果から外す（長さがちょうど N の単語は残 | 3/3 | Complete    | 2026-12-08 |
| 13. r-53a5f190 wordfreq に --reverse の選択肢を足す。値は取らず、既定では無効。指定した時は、表示する単語の並びを逆にする（--exclude・--min-count・--max-count・--min-length・--max-len | 3/3 | Complete    | 2026-12-10 |
| 15. r-4fa701dc wordfreq に --word-first の選択肢を足す。値は取らず、既定では無効。指定した時は、text 形式の各行を「単語<TAB>回数」の順にする（今は「回数<TAB>単語」）。--percent を一緒に指定した時は「単語<T | 3/3 | Complete    | 2026-12-10 |

### Phase 1: r-bf01ce20 wordfreq に、結果の各単語に割合も出す選択肢を足したい。割合を何に対する割合にするか（数えた全単語の数に対してか、表示した単語の回数の合計に対してか）と、小数点以下を何桁まで出すかは、まだ決めていない。text と json のどち

**Goal:** wordfreq に、結果の各単語に割合も出す選択肢を足したい。割合を何に対する割合にするか（数えた全単語の数に対してか、表示した単語の回数の合計に対してか）と、小数点以下を何桁まで出すかは、まだ決めていない。text と json のどち
**Requirements**: REQ-01, REQ-02, REQ-03, REQ-04
**Depends on:** Nothing
**Plans:** 2/2 plans complete

Plans:
**Wave 1**
- [x] 01-01-PLAN.md — a a b のtext/json両形式tracer（66.67/33.33）から全件分母・整数丸め・formatter互換へ拡張（3 tasks、wave 1）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 01-02-PLAN.md — help・構文の縦切りと空・互換性・失敗境界（2 tasks、wave 2）

### Phase 2: r-eb5d076e wordfreq に --sort の選択肢を足す。値は count（既定。今と同じ並び）と word（単語の辞書順）の2つ。--top と一緒に指定された時は、先に今と同じ方法で上位を選んでから、その中を並べ替える。それ以外の値は arg

**Goal:** wordfreq に --sort の選択肢を足す。値は count（既定。今と同じ並び）と word（単語の辞書順）の2つ。--top と一緒に指定された時は、先に今と同じ方法で上位を選んでから、その中を並べ替える。それ以外の値は arg
**Requirements**: REQ-05, REQ-06, REQ-07, REQ-08, REQ-09
**Depends on:** Phase 1
**Plans:** 1/1 plans complete

Plans:
- [x] 02-01-PLAN.md — test-first両形式top後word整列tracer → 境界・percent直積 → help・全引数優先順（3 tasks、REQ-05〜09、実装・自動検証済み、人の確認待ち）

### Phase 4: r-27ff147e wordfreq に --min-count N の選択肢を足す。出現回数が N 回より少ない単語を結果から外す（ちょうど N 回の単語は残す）。既定は 1 で、指定しない時の結果は今と同じ。N が 1 より小さい時は、--top と同じく

**Goal:** wordfreq に --min-count N の選択肢を足す。出現回数が N 回より少ない単語を結果から外す（ちょうど N 回の単語は残す）。既定は 1 で、指定しない時の結果は今と同じ。N が 1 より小さい時は、--top と同じく
**Requirements**: REQ-10, REQ-11
**Depends on:** Phase 2
**Plans:** 2/2 plans complete — phase verification / human acceptance pending

Plans:
**Wave 1**
- [x] 04-01-PLAN.md — 新規再計画：実CLI選別tracer、非破壊Counter・互換・指定percent分母/sort word組合せ2件（2 tasks、wave 1、REQ-10）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 04-02-PLAN.md — 新規再計画：入力なしhelp tracer、完全形/ASCII・重複・検査優先順・入力失敗（2 tasks、wave 2、depends_on: 04-01、REQ-10/REQ-11、実装・自動検証済み、phase検証/人の受入は未実施）

### Phase 6: r-4cbf5335 wordfreq に --min-length N の選択肢を足す。文字数が N より少ない単語を結果から外す（ちょうど N 文字の単語は残す）。文字数は、今の数え方で大文字小文字をそろえた後の単語の文字数で数える。既定は 1 で、指定しな

**Goal:** wordfreq に --min-length N の選択肢を足す。文字数が N より少ない単語を結果から外す（ちょうど N 文字の単語は残す）。文字数は、今の数え方で大文字小文字をそろえた後の単語の文字数で数える。既定は 1 で、指定しな
**Requirements**: REQ-12, REQ-13
**Depends on:** Phase 4
**Plans:** 3/3 plans complete

Plans:
**Wave 1**
- [x] 06-01-PLAN.md — 許可delta最小訂正→長さ選別の両形式tracer→Unicode・包含境界（3 tasks、wave 1、REQ-12）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 06-02-PLAN.md — 入力なしhelp tracer→整数全表記・重複・完全名限定・未読境界（2 tasks、wave 2、depends_on 06-01、REQ-12/REQ-13）

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 06-03-PLAN.md — 併用tracer・全互換直積→空・失敗・既定10・全計数経路（2 tasks、wave 3、depends_on 06-02、REQ-12/REQ-13）

### Phase 7: r-b97b2e06 wordfreq に --exclude WORD の選択肢を足す。何回でも指定でき、指定した単語を結果から外す。大文字小文字は区別しない（今の数え方と同じく、そろえてから比べる）。指定しない時の結果は今と同じ。--top と一緒に指定され

**Goal:** wordfreq に --exclude WORD の選択肢を足す。何回でも指定でき、指定した単語を結果から外す。大文字小文字は区別しない（今の数え方と同じく、そろえてから比べる）。指定しない時の結果は今と同じ。--top と一緒に指定され
**Requirements**: REQ-14, REQ-15, REQ-16
**Depends on:** Phase 6
**Plans:** 3/3 plans complete

Plans:
**Wave 1**
- [x] 07-01-PLAN.md — 除外の両形式tracer→Unicode・非分割・非破壊・top補充（2 tasks、REQ-14/16）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 07-02-PLAN.md — 除外限定ASCII負数文法tracer→既存parser境界・幅別help（2 tasks、depends_on 07-01、REQ-14/15）

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 07-03-PLAN.md — D-17/18承認済みsort/percent併用tracer→分母0・無除外互換・入力不変（2 tasks、depends_on 07-02、REQ-14/16）

Planning audit: `.planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-SOURCE-AUDIT.md`。D-17〜19を旧条件付き記述より優先し、承認済み製品文書・既存両下限/sort/percent本体は無変更。実装・受入は未実施。

### Phase 8: r-90a78ef7 試験用の main で、プロジェクトの試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q、Python 3.1

**Goal:** 試験用の main で、プロジェクトの試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q、Python 3.1
**Requirements**: REQ-17, REQ-18
**Depends on:** Phase 7
**Plans:** 1/1 plans complete

Plans:
- [x] 08-01-PLAN.md — 両版baseline→固定2か所の一括tracer→対象6件・外部JUnit・全試験前後集合差・厳密diffと引継ぎ（2 tasks、REQ-17/REQ-18）

### Phase 9: r-6b75f5a5 wordfreq に --max-count N の選択肢を足す。出現回数が N 回より多い単語を結果から外す（ちょうど N 回の単語は残す）。指定しない時の結果は今と同じ。N が 1 より小さい時は、--min-count と同じく分かる

**Goal:** wordfreq に --max-count N の選択肢を足す。出現回数が N 回より多い単語を結果から外す（ちょうど N 回の単語は残す）。指定しない時の結果は今と同じ。N が 1 より小さい時は、--min-count と同じく分かる
**Requirements**: REQ-19, REQ-20, REQ-21
**Depends on:** Phase 8
**Plans:** 3/3 plans complete

Plans:
**Wave 1**
- [x] 09-01-PLAN.md — 両形式の包含上限tracer・非破壊Counter・完全名/整数桁数/重複/検査優先順（2 tasks、wave 1、REQ-19/21）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 09-02-PLAN.md — 入力不要help・全選別AND・top/sort/分母・空/入力失敗（2 tasks、wave 2、depends_on 09-01、REQ-19/20/21）

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 09-03-PLAN.md — 追加前後の省略互換・全33 Scenario追跡・指定7故障と隔離復元（2 tasks、wave 3、depends_on 09-02、REQ-19/21）

### Phase 12: r-637e51ee wordfreq に --max-length N の選択肢を足す。長さ（--min-length と同じく、casefold の後の Unicode のコードポイントの数）が N より長い単語を結果から外す（長さがちょうど N の単語は残

**Goal:** wordfreq に --max-length N の選択肢を足す。長さ（--min-length と同じく、casefold の後の Unicode のコードポイントの数）が N より長い単語を結果から外す（長さがちょうど N の単語は残
**Requirements**: REQ-22, REQ-23, REQ-24
**Depends on:** Phase 9
**Plans:** 3/3 plans complete

Plans:
- [x] 12-01-PLAN.md
- [x] 12-02-PLAN.md
- [x] 12-03-PLAN.md

### Phase 13: r-53a5f190 wordfreq に --reverse の選択肢を足す。値は取らず、既定では無効。指定した時は、表示する単語の並びを逆にする（--exclude・--min-count・--max-count・--min-length・--max-len

**Goal:** wordfreq に --reverse の選択肢を足す。値は取らず、既定では無効。指定した時は、表示する単語の並びを逆にする（--exclude・--min-count・--max-count・--min-length・--max-len
**Requirements**: REQ-25, REQ-26, REQ-27
**Depends on:** Phase 12
**Plans:** 3/3 plans complete

Plans:
**Wave 1**
- [x] 13-01-PLAN.md — Wave 1: 最終反転・完全名parser・入力不要helpの両形式tracerと解析優先順（2 tasks、REQ-25/26/27）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 13-02-PLAN.md — Wave 2: 全選別・割合・空/入力失敗・Unicode・非破壊配線の固定oracle（2 tasks、depends_on 13-01、REQ-25/27）

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 13-03-PLAN.md — Wave 3: 固定変更直前との省略互換・7隔離故障/復元・全30 Scenario追跡（2 tasks、depends_on 13-01/13-02、REQ-25/26/27）

### Phase 15: r-4fa701dc wordfreq に --word-first の選択肢を足す。値は取らず、既定では無効。指定した時は、text 形式の各行を「単語<TAB>回数」の順にする（今は「回数<TAB>単語」）。--percent を一緒に指定した時は「単語<T

**Goal:** wordfreq に --word-first の選択肢を足す。値は取らず、既定では無効。指定した時は、text 形式の各行を「単語<TAB>回数」の順にする（今は「回数<TAB>単語」）。--percent を一緒に指定した時は「単語<T
**Requirements**: REQ-28, REQ-29, REQ-30, REQ-31, REQ-32
**Depends on:** Phase 13
**Plans:** 3/3 plans complete（計画のみ・実装未開始、先行human_needed/既知失敗/3.14未検証を保持）

Plans:
**Wave 1**
- [x] 15-01-PLAN.md — Wave 1: 固定baseline・単語先頭実CLI/help tracer、既存4help限定更新と完全名parser境界（2 tasks、REQ-28〜32）

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 15-02-PLAN.md — Wave 2: 割合/Unicode/全選別・空/入力失敗・JSON/未指定textの固定oracle（2 tasks、depends_on 15-01、REQ-28〜32）

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 15-03-PLAN.md — Wave 3: 固定省略互換・六隔離故障感度・全34 Scenario/外部JUnitとscope監査（2 tasks、depends_on 15-01/15-02、REQ-28〜32）
