---
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
verified: 2026-12-06T18:15:57Z
status: human_needed
score: 12/12 must-haves verified
covered_files:
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-01-PLAN.md
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-01-SUMMARY.md
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-02-PLAN.md
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-02-SUMMARY.md
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-03-PLAN.md
  - .planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-03-SUMMARY.md
  - pyproject.toml
  - tests/test_cli.py
  - tests/test_exclusion.py
  - wordfreq/__main__.py
  - wordfreq/aggregator.py
  - wordfreq/formatters.py
  - wordfreq/sources.py
  - wordfreq/tokenizer.py
covered_digest: "v4:sha256:26fbce69a3314503df4ccffcaa6bcf8dc7754502718a91dc63ebabf05c3b20de"
behavior_unverified: 0
overrides_applied: 0
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
  skipped: true
  reason: workflow.context_coverage_gate is false
flagged_assumptions:
  - {requirement_id: REQ-14, category: unclassified, status: unresolved, verification: null, flagged: true}
  - {requirement_id: REQ-15, category: unclassified, status: unresolved, verification: null, flagged: true}
  - {requirement_id: REQ-16, category: unclassified, status: unresolved, verification: null, flagged: true}
flagged_prohibitions:
  - statement: "除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。"
    status: unverified
    flagged: true
    source_status: unresolved
    verification: null
  - statement: "helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。"
    status: unverified
    flagged: true
    source_status: unresolved
    verification: null
  - statement: "自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。"
    status: unverified
    flagged: true
    source_status: unresolved
    verification: null
human_verification:
  - test: "除外helpを読み、繰返し・受理と一致・Unicode比較の違いを理解できるか確認する。"
    expected: "--exclude=-wordは受理されてもwordと一致せず、値全体casefoldであり非分割・非trim・NFC/NFD非同一視であることを説明から理解できる。"
    why_human: "意味要素と幅別出力の機械検査は読み手の理解・明瞭性を実証しない。"
  - test: "値なし--exclude、空白区切り--exclude -word、不正topの通知を読み、原因と修正方法を確認する。"
    expected: "除外値欠落・filename欠落・不正topを区別し、必要な等号形式や正しい件数への修正を理解できる。"
    why_human: "終了値・通知文字列・入力未読は自動検証済みだが、エラーの明瞭性は人の判断。"
  - test: "REQ-14/15/16の分類不能assumption各1件を、元のunclassified/unresolved/null/flagged状態のまま人が確認する。"
    expected: "具体的試験の成功だけで3件をresolved/dismissedへ変換しない。A1 resolvedとは区別する。"
    why_human: "classifierの未分類を検証者が独断で解消する権限も、対応する明示判定資料もない。"
  - test: "07-01の禁止条件について、指定していない語を隠す道具への黙った拡張がないか人が確認する。"
    expected: "除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。"
    why_human: "descriptor-less禁止条件。コードと試験からのLLM判断は非権威的であり、unverified-prohibition — human review recommendedを保持する。"
  - test: "07-02の禁止条件について、helpが値の受理・一致・casefoldを誤解させないか人が確認する。"
    expected: "helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。"
    why_human: "説明要素の存在は確認したが、descriptor-less禁止条件の受入判断は未実施。unverified-prohibition — human review recommended。"
  - test: "07-03の禁止条件について、本報告とSUMMARYの技術成功・受入・成果の区別を人が確認する。"
    expected: "自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。"
    why_human: "検証者の自己評価は人の受入にならない。descriptor-less禁止条件をunverified-prohibition — human review recommendedのまま引き継ぐ。"
  - test: "先行Phase01/02/04/06のhuman_needed・未確認prohibitionsをマージ時の人受入へ引き継ぐ。"
    expected: "helpの明瞭性・受理と一致の区別・エラー修正の理解は人の確認待ち。先行Phase01/02/04/06のhuman_neededと未確認prohibitionsは保持し、技術GREENで解除しない。"
    why_human: "07-03-PLANのhuman-check原文を保持。06-UATのpass/completeと本文の人判断未実施の不整合も承認の根拠にはしない。"
---

# Phase 07: 除外語指定 — 最終独立検証報告

**状態:** human_needed（人の確認待ち）  
**得点:** 技術truth 12/12 VERIFIED、behavior-unverified 0。禁止条件と未分類assumptionの人判断はこの技術得点に含めない。  
**検証日時:** 2026-12-06T18:15:57Z  
**再検証:** いいえ。開始時に本phaseの既存VERIFICATIONはなく、初回独立検証として実施した。親が伝えた先行回帰結果は本検証者の実行結果と混同しない。

## 目標と権威の照合

`query roadmap.get-phase 07`のGoal原文：

> wordfreq に --exclude WORD の選択肢を足す。何回でも指定でき、指定した単語を結果から外す。大文字小文字は区別しない（今の数え方と同じく、そろえてから比べる）。指定しない時の結果は今と同じ。--top と一緒に指定され

公式queryは`success_criteria: []`、`mode: null`を返した。存在しないSCを捏造せず、3 PLANの全12 truthsを契約として採用した。省略されたGoal末尾をスコープ削減の理由にせず、`.argonauts-line/request.md`全文の「先に除外してから上位」「上位選択後のsort」「helpと試験」、PRD FR-101〜103、規範27 Scenarioを併せて検査した。

G2回答とCONTEXT D-17〜19を旧domain/deferred/AD-104の導入前記述より優先する。既存sort/percentの導入条件は成立済みで、今回の対象は除外との接合・併用試験。分母は**除外後、min-count・min-length・top前**。回答済みOQ-101を未決へ戻さず、親AD-5・承認済みPRD/spec/design・既存機能本体は訂正しない。I1の直接CLI試験追加承認も確認した。

## Goal Achievement

### Observable Truths

全truthはPLAN原文。重なる事項も付加条件を落とさないため各PLANの行として保持した。VERIFIEDは実製品の読解・実配線・本検証者の実行を合わせた技術判断であり、人受入を意味しない。

| # / 出典 | Truth | 判定 | 証拠 |
|---|---|---|---|
| 1 / 07-01 | 繰り返した指定値全体をcasefold完全一致で除外でき、指定しなければ従来の結果になる。 | VERIFIED | tokenizer:9–11、aggregator:11–13、CLI:72/118/125。`test_normalize_exclusions_contract`、`test_exclude_counts_contract`、`test_exclusion_core_boundaries`、`test_exclude_outputs`、互換行列を実行。Unicode/非分割/非trim/NFC非同一視・指定なしを固定値で検査。 |
| 2 / 07-01 | 除外後の候補から上位を補充し、text/JSONは同じ語・整数回数・順位を出す。 | VERIFIED | CLI:124–133。`test_exclude_tracer`の両形式b:2,c:2、`test_exclude_outputs`の符号位置順・型検査が成功。 |
| 3 / 07-01 | 除外後Counterを既存割合の総数と両下限選別へ渡し、選別本体と書式は変えない。 | VERIFIED | CLI:125–128、`test_exclude_pipeline`の新Counter identity・呼出し回数・順序、既存`test_min_length_full_pipeline`の分母12を実行。baseから既存選別本体・formattersへの変更なし。 |
| 4 / 07-01 | 全語除外はtext空、JSONは[]と改行、stderr空、終了0になる。 | VERIFIED | outputs S55、`test_exclude_percent`、空反復のformatter:13–29。実subprocessの全ストリーム・終了値を検査。 |
| 5 / 07-02 | 除外値の空白区切り負数形はASCII整数・小数だけ、等号形式は値全体を受け付ける。 | VERIFIED | parser:39–59のaction限定fullmatchとraw保持。`test_exclude_parser`の全列挙値・空白/等号・完全形/e/ex、raw試験が成功。 |
| 6 / 07-02 | 除外のe/exと従来のt/f省略を受理し、既存min-count/min-lengthの完全名限定と負数文法を変えない。 | VERIFIED | parser:61–63保持。`test_exclude_abbreviation_removes_matching_word`、`test_exclude_legacy_parser_boundaries`、`test_exclude_min_exact_names`、`test_exclude_legacy_raw_numbers`を実行。 |
| 7 / 07-02 | helpは入力不要で、幅20/40/80でも説明欄の2語例1個と等号例をトークン分割せず表示する。 | VERIFIED | formatter:20–25とhelp:72–82。`test_exclude_help`全3幅、環境継承・説明欄抽出・例数1・生トークン・no-readが成功。人の明瞭性は別途未確認。 |
| 8 / 07-02 | 欠落・不正top等は入力取得前にstderr/終了2/空stdoutとなる。 | VERIFIED | main:109–120。`test_exclude_diagnostic_order`、`test_exclude_errors`、`test_exclude_priority_pairs`の実CLIとno-read guardを実行。help先行/欠落先行・型エラー順も確認。 |
| 9 / 07-03 | a a a b b cからaを除外してtop1/percentならbの割合は両形式66.67となる。 | VERIFIED | `test_exclude_integration_tracer`両形式が固定stdoutと一致。textは`2\tb\t66.67%\n`、JSONはpercent文字列`66.67`。 |
| 10 / 07-03 | 割合分母は除外後でmin-count/min-length/top前の総出現回数、sort wordは上位集合の表示順だけを変える。 | VERIFIED | `test_exclude_pipeline`がnormalize→count→exclude→total→min-count→min-length→top→sort→formatterとidentityを検査。`test_exclude_integration`が残存分母8の37.50とb,zの上位集合/表示を検査。percentなしはtotal未呼出し。 |
| 11 / 07-03 | 除外なしの出力・引数・入力失敗は従来と同じで、全除外/空入力/記号だけは割合ありでも正常空結果。 | VERIFIED | `test_exclude_compatibility`、large、legacy境界、errors、percentの全sort/両形式をfullで実行。期待値は固定候補表で製品関数から生成していない。 |
| 12 / 07-03 | 呼出しは入力を変更せず、除外値や入力を永続化・外部送信しない。 | VERIFIED | sources:17–22はread-only、製品全モジュールに保存・通信経路なし。`test_exclude_read_only`がcold-copy入力bytes・隣接・git状態・製品bytes不変を実行検査。これは現行ソースとローカル実行に限定した証拠で、ホスト全体の通信不存在の包括的動的証明ではない。 |

**得点: 12/12技術truth。** 順序・parser例外後復元・非破壊状態は名前付き行動試験で裏付けた。presenceだけからVERIFIEDにした順序/状態truthはない。overrideは既存報告がないため該当なし、適用0。coincidental-relianceに相当する未宣言前提・偶発順序・fixture-onlyの根拠は検出しなかった。既存parser再利用と明示的逐次呼出しが実経路の条件を保証している。

### Required Artifacts（存在・実体・配線・実データ）

| Artifact | 期待 / 所有PLAN | 判定 | 詳細 |
|---|---|---|---|
| `wordfreq/tokenizer.py` | normalize_exclusions / 01 | VERIFIED | Iterable値全体をcasefoldしたfrozenset。CLI importと118行の実呼出し、unit/実CLIが接続。本文抽出は不変。 |
| `wordfreq/aggregator.py` | exclude_counts / 01 | VERIFIED | 非一致キーを元回数の新Counterへ。CLI125行で使用し、その返値が総数と選別へ到達。unitでidentity/元不変/大整数も検査。 |
| `wordfreq/__main__.py` | 共通pipeline、局所parser、help、接合 / 01–03 | VERIFIED | 実argv・ファイル入力から両stdoutまで接続。局所pendingはfinally復元。別parser/argv書換え/全体matcher置換/parse後一括検証なし。 |
| `tests/test_exclusion.py` | 純粋契約と境界 / 01 | VERIFIED | 固定集合・Counter期待値と非破壊assertions。実収集・実行される。 |
| `tests/test_cli.py` | parser/help/no-read、接合、分母0、互換、read-only / 02–03 | VERIFIED | 実subprocessと実関数を通すspy、固定stdout・stderr・終了値。Nyquist追加を含めfullで実行。 |

公式`verify.artifacts`は01が4/4、02が2/2、03が2/2、各exit0。重複パスは上表で統合した。ファイル存在だけを判定根拠にしていない。

### Key Link Verification

| 出典 | From → To | Via | 手動/行動判定 |
|---|---|---|---|
| 01 | CLI → tokenizer | parse後normalize_exclusions一回 | WIRED。import:10、検証後118行。pipeline spyのraw値・一回性とraw/reuse試験。 |
| 01 | CLI → aggregator | count→exclude→total/min-count→length→top | WIRED。7/124–129行、順序・identity試験。 |
| 02 | CLI → tokenizer | argparse確定値全体を渡す | WIRED。append72行→118行、raw値・等号・非分割境界試験。 |
| 02 | tests → CLI | python -m wordfreq / main(argv) no-read | WIRED。runner43–47行、help/errors/diagnostic guardsの実行。 |
| 03 | CLI → aggregator | exclude返値を総数と既存選別へ | WIRED。125–129行、除外あり分母8・無除外12を行動検証。 |
| 03 | CLI → formatters | top後sort済みpairsとtotal_count別渡し | WIRED。8/130–134行。同じpairs identity、percentなしkeywordなしを検査。 |

**公式queryの負判定を隠さない:** `verify.key-links`は01=0/2、02=1/2、03=0/2、各exit1、未検出のdetailはすべて`Target not referenced in source`。Pythonの相対import（`.tokenizer`/`.aggregator`/`.formatters`）とPLANのファイルパス表現を文字列照合で拾えていない。これは承認overrideによる免除ではなく、実際のimport・呼出し・引数・返値・実行済み行動試験によって6行すべてを独立に確認した手動判定である。未検出を黙ってquery成功と書き換えない。

### Data-Flow Trace（Level 4）

| 出力値 | 実データ源と経路 | 判定 |
|---|---|---|
| text/JSONの語・整数回数 | `FileSource.read_text()`のUTF-8本文→`iter_tokens`抽出/casefold→`count_words`→除外Counter→既存両下限→頻度top→表示sort→既存formatter→stdout | FLOWING。固定返値やmockだけで終わらず、実ファイルのsubprocessで確認。 |
| 除外集合 | 実argvのappend→raw指定値→normalize_exclusions→exclude_countsの集合照合 | FLOWING。値全体casefold、重複集合化、部分/意味/regex除外なし。 |
| 割合文字列 | 除外後Counter→`total_words`→keyword `total_count`→既存整数half-up helper | FLOWING。分母8/割合37.50、分母3/66.67。top/minima後から再計算していない。 |
| 正常空結果 | 実入力全除外/空/記号→空Counter→空pairs→formatterの空反復→text空/JSON改行 | FLOWING。NaN/0除算なし、固定空のstubではなく入力に応じる。 |

### Behavioral Spot-Checks（本検証者の新規実行）

共通prefixは`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider`。各focused実行は10秒未満。すべてrepository root、basetempは指定TMPDIR内。

| 行動 | コマンド末尾 | 実結果 | 判定 |
|---|---|---|---|
| 順序・identity・例外後parser復元 | `--basetemp="$TMPDIR/07-verifier-order" -q tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::test_exclude_raw_and_reuse tests/test_cli.py::test_exclude_diagnostic_order tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline` | 37 passed / 1.37秒 / exit0 | PASS |
| Unicode・全体値・top補充・分母・Nyquist直接値 | `--basetemp="$TMPDIR/07-verifier-values" -q tests/test_exclusion.py tests/test_cli.py::test_exclude_tracer tests/test_cli.py::test_exclude_outputs tests/test_cli.py::test_exclude_integration_tracer tests/test_cli.py::test_exclude_integration tests/test_cli.py::test_exclude_equals_hyphen_preserves_word tests/test_cli.py::test_exclude_abbreviation_removes_matching_word` | 56 passed / 2.54秒 / exit0 | PASS |
| help・no-read・文法・正常空・入力不変の代表 | `--basetemp="$TMPDIR/07-verifier-boundaries" -q tests/test_cli.py::test_exclude_help tests/test_cli.py::test_exclude_errors tests/test_cli.py::test_exclude_parser tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_exclude_percent tests/test_cli.py::test_exclude_read_only -k 'not wave_terminal'` | 105 passed / 32 deselected / 6.94秒 / exit0 | PASS。ここだけの代表フィルタで全件成功とはしない。 |

その後、全直積・故障感度・既存回帰も確認するため**full suiteを最大1回という制約内の1回だけ**実行した：

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider \
  --basetemp="$TMPDIR/07-verifier-full" \
  --junitxml="$TMPDIR/07-verifier-full.xml" -q .
3437 passed, 10 subtests passed in 290.43s (0:04:50)
exit 0
```

fullはtimeout600秒でフィルタなし。上記の32代表除外も含めて実行した。Nyquist/reviewの3437成功、親の5ファイル回帰3420成功とは別の実測であり、これらを本検証者の実行回数・所要時間に足していない。別OS/Python・性能目標は検証しない。実行環境はPython3.14.9 / pytest9.2.0と直接確認した。

### Probe Execution

PLAN/SUMMARYと全ファイル名を探索したが、恒久`probe-*.sh`の宣言/ファイルはない。A1の一時`.planning/tmp/07-a1-localized-probe.py/json`は07-02-PLAN:82とSOURCE-AUDIT:99が恒久存在・実行依存を明示的に否定している。これをMISSING_PROBEにしないし、研究852 checksを本検証の成功として再利用しない。実装の意味・順序・状態は恒久試験を自分のプロセスで実行した。

| 恒久故障probe（tests/test_cli.py） | 今回の実行 | 結果 |
|---|---|---|
| `test_exclude_mutations` | 上記fullの4 parameter cases | PASS。lower化/値分割/元Counter変更/top先行をscratchコピーだけで投入、assertion RED→復元GREENを要求。 |
| `test_exclude_parser_mutations` | 同fullの3 cases | PASS。runtime任せ/全体負数matcher変更/help hyphen分割を検出・復元。 |
| `test_exclude_integration_mutations` | 同fullの3 cases | PASS。除外前分母/下限後分母/word先行topを検出・復元。 |
| `test_exclude_regression_mutations` | 同fullの2 cases | PASS。分母0先行演算/隠れた既定除外を検出・復元。 |
| `test_exclude_nyquist_gap_mutations` | 同fullの3 cases | PASS。ハイフン除去/ex無視/e無視を検出・復元。 |

probeのassertionは故障側exit1・JUnit assertion failure・errorなし、復元側exit0を要求する。製品treeへ故障投入せず、復元成功だけで故障検出を省略していない。

### 規範Scenario対応

27 Scenario全文と恒久試験の固定値を照合。今回fullで全て実行した。

| spec行 | 恒久試験 |
|---|---|
| 15,19,23,27,31,35,45,55,59 | `test_exclude_outputs`の対応S-ID、`test_exclude_tracer`、純粋境界 |
| 69,73 | `test_exclude_errors`（入力/復号/ディレクトリ、top0/-1、no-read、除外有無） |
| 83,121,135 | `test_exclude_help`（全説明要素、例1個、3幅、環境継承、入力不要） |
| 87 | `test_exclude_equals_hyphen_preserves_word`の実入力word pear、両形式 |
| 91,103 | `test_exclude_diagnostic_order`で除外値欠落とfilename消費後欠落を区別 |
| 95,99,107,111 | `test_exclude_parser`とtracerで全12列挙値・空白/等号・e/ex |
| 131 | `test_exclude_abbreviation_removes_matching_word`でapple pearからapple除外、両形式・両省略 |
| 139 | `test_exclude_legacy_parser_boundaries`のt/fと既存負数・区切り |
| 149 | `test_exclude_integration`の頻度top後b,z表示 |
| 160 | `test_exclude_integration_tracer`の66.67 |
| 165,170 | `test_exclude_percent`の全除外/空/記号、割合有無、全sort、両形式 |

I1のcoverage2 gapsは実ファイル409–450行の直接6ケースと3故障ケースを確認し、自分でも実行したため技術上は解消。旧SUMMARYの「27すべて」の過大主張を根拠にせず、VALIDATIONの補正と現物oracleを優先した。

### Requirements Coverage

| Requirement | Source Plan | 要求原文の意味 | 判定 | 証拠 |
|---|---|---|---|---|
| REQ-14 / r-b97b2e06/FR-101 | 01,02,03 | 繰返し指定の複数語除外 | SATISFIED（自動機能）。説明理解とflag判断はNEEDS HUMAN | 全体casefold・非破壊・順位補充・文法・空・互換・入力失敗、規範各Scenario。 |
| REQ-15 / r-b97b2e06/FR-102 | 02 | helpで指定法・繰返し・比較・2語例を確認 | SATISFIED（機械的内容/3幅）、明瞭性はNEEDS HUMAN | `test_exclude_help`全3幅とno-read、意味要素・例数・トークン非分割。 |
| REQ-16 / r-b97b2e06/FR-103 | 01,03 | 既存percentとの併用で除外後分母の割合 | SATISFIED（自動機能）、受入判断はNEEDS HUMAN | 66.67、37.50、分母8/12、分母0・sort接合。G2/D-17〜19適用。 |

PLANのrequirements和集合とREQUIREMENTSのPhase07割当はREQ-14/15/16で一致し、ORPHANED要求なし。REQUIREMENTSのPending/未チェック状態は変更していない。技術coverageを完了登録や人の受入へ変換しない。

### Decision Coverage

Decision coverage gate disabled by config.

公式`check.decision-coverage-verify`は`skipped:true / blocking:false / reason:"workflow.context_coverage_gate is false"`。honored/totalの返値0/0は**19決定すべての合格を意味しない**。補助的にD-01〜19を現物・試験・差分と照合した：D-01〜07はAPI/outputs、D-08〜10はparser/diagnostic/no-read/reuse、D-11/12はhelp3幅、D-13/14/17/18はintegration/pipeline/percent、D-15/19は依存・承認済み文書無変更、D-16はunit/実CLIと未確認事項保持。研究A1の解消を分類不能3件へ波及させない。

### Test Quality Audit

| Test File | Linked Req | Active | Skipped | Circular | Assertion Level | 判定 |
|---|---|---|---|---|---|---|
| tests/test_exclusion.py | REQ-14 | 契約2件と境界12件を実行 | 0 | なし | 値・型・identity・入力不変 | 適合 |
| tests/test_cli.py | REQ-14/15/16 | fullで全収集ケースを実行 | 0 | 下記限定を除きなし | 固定stdout/stderr/exit、行動順序、状態、実ファイル不変 | 適合 |

変更5ファイルと要求関連試験にskip/debt markersは検索該当なし。期待stdoutは規範固定値/固定候補表を標準jsonで直列化しており、製品selector/formatterを期待値生成に流用しない。fault/result XMLとログのwriteはscratch証拠であり、期待fixtureの生成ではない。

`test_exclude_legacy_raw_numbers`/priorityは現行の除外なし経路との比較なので、単独では旧版仕様の正しさを証明しない。この限定を認識し、既存固定診断oracle、baseとの差分、直接no-read/順序試験と併用した。生の値保持・機能型・終了値だけでなく、実際の語が消えるNyquist試験も実行済み。

### Anti-Patterns Found / 反証確認

| 範囲 | 観測 | 区分 | 影響 |
|---|---|---|---|
| 変更5ファイル | TBD/FIXME/XXX、TODO/HACK/PLACEHOLDER、未実装文言、skipは該当なし | なし | debt-marker BLOCKERなし。 |
| 製品の空値 | parser既定[]、空Counter、空pairsの正常出力 | 正常契約 | 入力で埋まる/空入力に応じるものでstubではない。 |
| Python link query | 相対importを検出できず5行が負判定 | 検出器の制限 | 上述の実import/使用/データフロー/行動試験で検査。queryを成功と偽記しない。 |
| review scope | `degraded / no-task-commit-rows / source=phase-range` | WARNING（既報の検査範囲精度） | standard5ファイル指摘0をtask-commit union厳密確定と誤称しない。本検証はbaseからの実変更5ファイルも独立照合。 |
| 人判断 | help・禁止条件・未分類仮定・先行人受入 | UNCERTAIN / WARNING | 技術GREENでもhuman_needed。 |

反証候補を順に検査した：(1)top前除外で枠補充されない、(2)分母を除外前/下限後へ接続、(3)parser pendingが例外後へ漏れる。固定E2E・pipeline identity/順序・raw/reuse・故障感度試験はいずれも成功した。部分的要求として残るのはhelp等の**人の理解/受入**であり、自動機能未実装とは混同しない。循環性のある比較だけで旧文法を証明したとはしない。入力エラーはmissing/invalid-UTF8/directoryを検査し、stdout書込失敗・巨大入力保証は承認済み対象外であって今回の未実装gapへ拡張しない。

### 差分・Security・UIの境界

`git diff f7bcb501d4061e21e8181685bd8c035b61d298f1..HEAD -- wordfreq pyproject.toml openspec _bmad-output`を読み、変更はCLI/tokenizer/aggregatorの除外部分のみ。既存count/total/min-count/min-length/top本体、本文抽出、sort/percent本体、formatters/sources、依存宣言、承認済み製品文書は無変更。試験込み実変更はtest_cli/test_exclusionを加えた5ファイル。`git diff --check`はexit0。

SECURITYはASVS L1 / block high / threats_open0。T-07-09のacceptは承認済み07-03-PLAN:138の全読込み/全計数限界だけを転記した記録であり、新たな人受容ではない。先行low2件T-06-04/07は受容/解除していない。該当する技術安全境界を今回の試験と製品読解でも確認したが、ASVS認証や包括的通信不存在の動的証明は主張しない。

UI-REVIEWのCLI-only N/Aは妥当。ブラウザUI・視覚スコアは存在せず、N/Aを合格点に換算しない。CLI help理解が未確認である点は本報告にも残す。

## Human Verification Required

**人確認7項目（frontmatterと同一）。** 技術truthのbehavior-unverifiedは0であり、以下は人の明瞭性・禁止条件/仮定の権限判断・先行受入の持越しである。マージ工程へ引き継ぎ、この検証から後続工程を起動しない。

### 1. 除外helpの明瞭性
**Test:** `python3 -m wordfreq --help`を読み、繰返し指定、値全体比較、`--exclude=-word`の受理と語への一致の違いを確認する。  
**Expected:** casefoldとNFC/NFD、非分割/非trim、自然言語の意味判断ではないことを理解できる。  
**Why human:** 文字列要素と3幅の自動合格は読み手の理解の証明ではない。

### 2. エラー原因と修正方法の明瞭性
**Test:** 値なし`--exclude`、`--exclude -word`、`--exclude in.txt`のfilename欠落、不正topの通知を読み比べる。  
**Expected:** 値欠落とfilename欠落を区別し、等号形式や正しい件数への修正を理解できる。  
**Why human:** 通知内容・未読・終了値は検証済みでも、理解のしやすさは人判断。

### 3. 分類不能assumption3件
**Test:** REQ-14/15/16それぞれの`category=unclassified / status=unresolved / verification=null / flagged=true`を確認する。  
**Expected:** 3件とも未確認保持。研究A1のresolved/flagged=falseや具体試験のGREENで解消扱いしない。  
**Why human:** 無記述の未分類edgeをLLMが権威的に解消できない。新しい製品方針の未決を作るものでもない。

### 4. 07-01禁止条件
**Test:** 除外指定の意味が、指定されていない語を黙って隠す道具へ変わっていないか確認する。  
**Expected:** 「除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。」  
**Why human:** descriptor-less禁止条件のため**unverified-prohibition — human review recommended**。現物にその拡張は見えないという判断は非権威的LLM-judgeの参考所見であり、合格/受入ではない。

### 5. 07-02禁止条件
**Test:** helpの表現が受理・一致・casefoldを誤解させないか確認する。  
**Expected:** 「helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。」  
**Why human:** **unverified-prohibition — human review recommended**。機械的要素は満たすという非権威的所見であり、人の受入ではない。

### 6. 07-03禁止条件
**Test:** 本報告とSUMMARYが試験成功を人の受入・成果へ変換していないか確認する。  
**Expected:** 「自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。」  
**Why human:** **unverified-prohibition — human review recommended**。検証者自身が区別を記したという非権威的自己評価では解除しない。

### 7. PLANのhuman-checkと先行人受入
**Test:** 07-03-PLAN:143の繰越事項をマージ工程で確認し、先行Phase01/02/04/06の未確認記録を維持する。  
**Expected（原文）:** helpの明瞭性・受理と一致の区別・エラー修正の理解は人の確認待ち。先行Phase01/02/04/06のhuman_neededと未確認prohibitionsは保持し、技術GREENで解除しない。  
**Why human:** 先行UATの機械pass/completeは人判断未実施という本文を覆さない。今回の併用承認は先行受入の承認ではない。

## Gaps Summary / 最終判断

実装truthのFAILED、欠落/stub、実際のNOT_WIRED、未参照debt-marker BLOCKERは検出しなかった。公式`roadmap.analyze --raw`ではPhase07より後のphaseはなく、技術gapを後続へ隠すdeferred項目もない。

ただし、人項目が存在するため決定順序は「FAILEDなし→人項目あり→**human_needed**」。12/12を根拠にpassedへしない。3禁止条件・3未分類仮定・help/通知理解・先行受入は未確認のまま。利用者成果の測定は承認済み範囲外で未検証。

書込みは本VERIFICATIONのみ。製品/試験/要求/状態/承認済み文書は変更せず、commit・board・UAT永続化・phase.complete・次phase/milestone・後続工程の起動は行わない。UAT永続化とcommitは親の担当、人確認はマージ工程へ引き継ぐ。

---
_Verifier: gsd-verifier（独立検証。人の受入判断の代行なし）_
