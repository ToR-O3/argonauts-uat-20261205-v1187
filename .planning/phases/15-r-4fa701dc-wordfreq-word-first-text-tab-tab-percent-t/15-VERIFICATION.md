---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
verified: 2026-12-10T07:22:45Z
status: human_needed
score: 15/17 must-haves verified
covered_files: [".argonauts-line/framework-answers.json", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-01-PLAN.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-01-SUMMARY.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-02-PLAN.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-02-SUMMARY.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-PLAN.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-COVERAGE.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EDGE-PROBE.json", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-EXECUTION-EVIDENCE.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-GATE-RESULTS.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-PROHIBITIONS.json", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-REVIEW.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-SCENARIO-EVIDENCE.json", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-SECURITY.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-UI-REVIEW.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-VALIDATION.md", ".planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-audit.py", ".planning/tmp/phase15-evidence/p03-faults.json", ".planning/tmp/phase15-evidence/p03-junit.json", ".planning/tmp/phase15-evidence/p03-legacy.json", ".planning/tmp/phase15-evidence/p03-scope.json", ".planning/tmp/phase15-evidence/pre312.xml", ".planning/tmp/phase15-evidence/retry-junit312.xml", ".planning/tmp/phase15-evidence/wave2-312.xml", ".planning/tmp/phase15-evidence/wave3-312.xml", ".planning/tmp/phase15-verifier-evidence.py", ".planning/tmp/phase15-verifier-spotchecks.json", "pyproject.toml", "tests/test_cli.py", "tests/test_reverse.py", "tests/test_word_first.py", "wordfreq/__init__.py", "wordfreq/__main__.py", "wordfreq/aggregator.py", "wordfreq/formatters.py", "wordfreq/sources.py", "wordfreq/tokenizer.py"]
covered_digest: "v4:sha256:30ae4f23721e6cccc70c431d52092778eb1187c5d86dd3582ca6f96a7148e8bb"
behavior_unverified: 0
overrides_applied: 0
roadmap_truths: []
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
  skipped: true
  reason: workflow.context_coverage_gate is false
prohibitions:
  - statement: "MUST NOT treat inherited pass/complete, current technical tests, or this plan as human approval or user-outcome evidence."
    status: unverified
    verification: null
    flagged: true
  - statement: "MUST NOT advertise unmeasured portability, performance, distribution, or outcome guarantees in help or completion evidence."
    status: unverified
    verification: null
    flagged: true
human_verification:
  - test: "H1：入力なしの --help を人が読み、単語先頭表示の六意味を理解できるか確認する。"
    expected: "値なし・既定無効・完全名限定・textの2列・percentの第3列・JSON不変を区別できる。既存説明も理解できる。"
    why_human: "文字列の存在・幅別合格は利用者による理解・受入を証明しない。"
  - test: "H2：値付き指定、短縮形、不正範囲、入力失敗の通知を人が読み、原因と修正方法を理解できるか確認する。"
    expected: "引数エラー終了2と入力失敗終了1、helpの優先関係を誤認しない。診断全文の新契約は追加しない。"
    why_human: "自動試験でstreams/code/read順は確認したが、通知の明瞭性は人判断。"
  - test: "H3：REQ-30のA-15-01 / E7を人が確認する。"
    expected: "unclassified/unresolved/verification:null/resolution:null/reason:null/flagged:trueを維持し、JSON試験成功を分類解消としない。"
    why_human: "probe=unclassified — review manually。権威的な解決記録なし。"
  - test: "H4：REQ-31のA-15-02 / E8を人が確認する。"
    expected: "unclassified/unresolved/verification:null/resolution:null/reason:null/flagged:trueを維持する。help合格を人の理解に変換しない。"
    why_human: "分類不能probeに対する人判断は未実施。"
  - test: "H5：REQ-32のA-15-03 / E9を人が確認する。"
    expected: "unclassified/unresolved/verification:null/resolution:null/reason:null/flagged:trueを維持する。技術coverageで解除しない。"
    why_human: "全node成功と未分類仮定の解決は別。"
  - test: "H6：禁止1についてhelp・SUMMARY・本報告の技術成功と受入境界を人が確認する。"
    expected: "先行pass/complete・現在の技術試験・計画を、人の承認または利用者成果の実証と扱ってはならない。"
    why_human: "unverified-prohibition — human review recommended。descriptor/enforcementなし、unverified/flagged。LLMの所見は非権威的。"
  - test: "H7：禁止2についてhelp・完了説明が測定していない保証へ拡張されていないか人が確認する。"
    expected: "未測定の可搬性・性能・配布・利用者成果を保証してはならない。"
    why_human: "unverified-prohibition — human review recommended。descriptor/enforcementなし、unverified/flagged。"
  - test: "H8：旧監査不足を未完了・未検証として引き継ぐ。今回の修復・再質問・新計画は行わない。"
    expected: "期待25対旧30+reverse7、pre/post各22 baseline不足、audit exit1を保持する。I1のSkip (mark incomplete)は監査成功・legacy受容ではない。"
    why_human: "I1第4回答は進行方法の明示指示であり、証拠不足の完了承認ではない。"
  - test: "H9：Python3.14の未検証境界を保持する。今回pytestを導入しない。"
    expected: "この環境で確かめられない（未検証）。3.12の成功を3.14対応・全OS保証へ転用しない。"
    why_human: "I1第1回答。実行証拠不足を自動補完しない。"
  - test: "H10：先行9 phaseの全未解除人確認・要求flags・禁止事項を本文の引継ぎ一覧と元VERIFICATIONのまま親へ渡す。"
    expected: "Phase01/02/04/06/07/08/09/12/13のhelp・通知・受理と一致/Unicodeの理解、未分類要求・未確認prohibitions・人受入は未確認のまま。過去UAT/pass/completeを承認にしない。"
    why_human: "先行VERIFICATIONにはfrontmatter passedと本文human_neededの不整合もある。受入の直接記録なし。"
  - test: "H11：先行riskと証拠スコープ制約の処遇を親へ引き継ぐ。"
    expected: "low OPEN2（T-06-04/07）、Phase13 medium OPEN1/WR-01、Phase15 T-15-06 medium OPEN、Nyquist PARTIAL/false、source-scope/UI保留を解除しない。"
    why_human: "新機能成功と独立レビューcleanはリスク受容・旧監査完了ではない。"
---

# Phase 15 — 単語先頭表示の独立検証報告

**目標:** 値なし・既定無効・完全名限定の `--word-first` を追加し、指定時だけtextを `単語<TAB>回数`、割合併用時は `単語<TAB>回数<TAB>割合%` とする。JSONの生文字列、選択語・行順・回数・分母・丸め、未指定出力、空/失敗と既存引数を維持し、helpと実挙動試験で裏付ける。

**判定:** `human_needed`。技術truth **15/17**、不確定2件、FAILED 0。実装された動作に新しい不具合・欠落・stub・実際の未配線は見つからなかった。ただしPython3.14前提と旧総合監査を成功に数えず、人の理解・禁止2件・未分類3件・継承受入を残す。**全技術gate green、人受入済み、利用者成果実証済みとは判定しない。**

**検証開始時点:** 2026-12-10T07:22:45Z。初回検証。公式 `verification.status` は開始時 `missing`。既存overrideなし。技術スコアは人の確信度・受入率ではなく、下記truthの証拠充足数である。

## 契約・証拠とI1の優先関係

- installed `agents/gsd-verifier.md` 全文、必須references、3 PLAN/SUMMARY、REQ、PRD/4仕様/設計集約、CONTEXT/COVERAGE、実ソース・試験・監査、verify:post各報告とgate結果を読んだ。SUMMARYの主張単独を証拠にしていない。
- 公式 `node "$HOME/.hermes/profiles/argonauts-uat-builder/gsd-core/bin/gsd-tools.cjs" query roadmap.get-phase 15` は目標が「単語<T」で途切れ、`success_criteria: []`、`mode: null`を返した。独立SCは0件であり、SC達成を捏造しない。完全な意図は承認済み `.planning/argonauts/r-4fa701dc-prd.md:60-107,181-333,402-418` のFR-401〜405/RULE/34 Scenario/AD-401〜403で復元した。PLAN17 truthsを削減せず照合した。
- I1第1回答：3.14へpytestを導入せず未検証。第2回答：土台からの旧spec不在1失敗だけなら追加質問・範囲外修復なし。第3回答：reverseのusage23/help3/M5の計27期待だけを限定更新可、第4回答：同15-03-02旧監査gateを **Skip (mark incomplete)**、修復・追加計画なしで検証へ進む。
- これらは今回の進行・限定差分の認可であって、未検証をPASSED (override)へ昇格する認可ではない。承認済み要求・仕様・設計・PLANは変更しない。03 SUMMARYの元halt履歴と末尾partial dispositionは意図的に併存する。EXECUTION-EVIDENCE/UI報告中の「未回答/停止」は履歴で、最新判断はframework-answersと03 SUMMARY末尾を優先する。
- rootの `HERMES.md`、`.hermes/skills/`、`.agents/skills/` は独立存在確認で不在。`query agent-skills gsd-verifier --skills-only` はexit0・出力なし。verification-before-completion skillはパート制限で拒否され、迂回せず許可されたgsd-execute-phaseとinstalled verifier手順を適用した。

## 目標達成 — 全Observable Truths

01/02/03は各PLAN、D/EはCONTEXT/COVERAGEの原ID。仕様の表現を日本語で保持し、T5/T17の未確定部分を隠さない。

| # | Truth | 判定 | 実証 |
|---|---|---|---|
| T1 | 01 D-01/03：store_true・既定False・完全名限定、反復同値、filename非消費 | ✓ VERIFIED | `__main__.py:87-89,149-154`。tracer/existing_arguments実CLI・read spy、保存全4942nodeと今回parser21条件。全体allow_abbrevは維持。 |
| T2 | 01 D-04/05：apple2/banana1が単語先頭、text指定時だけTrue | ✓ VERIFIED | `__main__.py:189-194`、`formatters.py:13-22`。tracer固定bytes、pipelineのkwargs/pairs identity、今回percent/formatter/JSON固定期待。 |
| T3 | 01 D-02：true/false/空は両形式でread前終了2、help先行優先・逆順error、prefix/helpは両順help | ✓ VERIFIED | `test_word_first_parser` の21条件を独立実行。subprocessとmainのstreams/int code一致、read Mock未呼出し。24件のparser+help群が成功。 |
| T4 | 01 D-09/11：入力不要help六意味、旧help4件だけ限定変更・従来説明非弱化 | ✓ VERIFIED | `__main__.py:149-154`、`test_cli.py:111-125,2093-2105`。幅20/40/80で六意味、残余辞書全文一致・必須key、旧%2/全体%%禁止。今回help3件と保存help4成功。 |
| T5 | 01 D-13：Python3.14 pytestと固定変更前製品の前提、不成立時は導入/成功主張なし | ? UNCERTAIN（WARNING） | 固定6sourceは存在し照合済み、停止→今回I1第1回答の履歴あり、導入なし。**3.14 pytestの成立・3.14試験は未検証**。進行認可を前提充足とは数えない。H9。 |
| T6 | 02 E1：空text0bytes、単一apple1、null入力の新契約なし | ✓ VERIFIED | `formatters.py:16-22`。formatter_empty9条件とsingle-apple固定期待を今回実行。empty168条件は現JUnit成功。 |
| T7 | 02 E2：casefold/符号位置長と語内TAB/改行を保ち、出力再分割なし | ✓ VERIFIED | `tokenizer.py:19-23`、`aggregator.py:32-40`、formatterのpair直接整形。今回Unicode/TAB/改行を含むformatter9条件とcasefold境界の固定値成功。 |
| T8 | 02 E3：回数/長さ包含境界、分母は除外後・全bounds/top前 | ✓ VERIFIED | `__main__.py:177-184`。閾値1/2/3、全条件 `bb\t2\t33.33%\n`、pipeline分母12と同一Counter/totalのspy。今回実行成功。 |
| T9 | 02 E4：空None/0ではhelper未呼出し、apple2は100.00% | ✓ VERIFIED | formatter_empty9条件とcolumnsの単一語percentを独立実行。空はループ0回で除算経路へ入らない。 |
| T10 | 02 E5：割合はASCII数字/点の小数2桁、Unicode語不変 | ✓ VERIFIED | `_format_percent:5-10`は固定pinとsource segment一致。今回Unicode全stdoutと割合literal成功。 |
| T11 | 02 E6：apple1/z31、max-count1で3.13% half-up | ✓ VERIFIED | divmod整数half-upを再利用。今回 `W11-E6-half-up` と直接formatterで3.13固定期待が成功。 |
| T12 | 02 D-04/07/10：JSON raw±同一、未指定text count-first、kwargs/pairs/total同一 | ✓ VERIFIED | JSON literalの型/キー/順/空白/escape/改行、byte-mode固定pin比較。今回json_legacy10と固定unicode-json互換、pipeline exact1成功。保存pipeline48条件も全成功。 |
| T13 | 02 D-08/13：有効逆転条件でもmissing/UTF8はreadして終了1、既存holds不解除 | ✓ VERIFIED | `__main__.py:172-176`と実FileSource wrap。今回input_errors4条件でstdout空/既存診断/read1、前後bytes不変。holdsを本報告でも保持。 |
| T14 | 03 D-07/10：省略出力をmutable HEAD/旧reverse pinでなく4c37025の6sourceと比較 | ✓ VERIFIED | `tests/test_word_first.py:544-623`。git show失敗は明示fail、6sourceのみ、同argv/interpreter/env・入力絶対path/別cwd、raw streams/code。4612件保存結果を照合し、今回fixed-unicode-jsonも成功。 |
| T15 | 03 D-10：六種の列未交換/割合移動/行順/選択/JSON raw/省略text変異を検出 | ✓ VERIFIED | `15-audit.py:164-260`。M1〜M6の実子XML/metadata全18組を独立解析、各同selector/input/source復元、0/1/0、faultのみ意図したAssertionError、error/skip0。現在の通常oracleも独立実行成功。 |
| T16 | 03 D-11/12：許可help4以外は旧機構・全target不変 | ✓ VERIFIED（今回I1の限定例外込み） | 実git diffを精査。旧CLIは2関数だけ、全target3値不変。reverseは第3回答のexact `b68f9d31e6afc56c23dc2fab21dd9f2a344a1926` と現bytes一致、usage/help/M5以外は不変。無許可差分やassert弱化ではない。 |
| T17 | 03 D-12/13：実interpreter/command/output/JUnitの前後監査で旧失敗と新回帰を分離、legacy承認を偽称しない | ? UNCERTAIN（WARNING、部分実証あり） | current JUnit/node/新回帰0は独立全件照合済み。**旧総合監査は期待25対30+7、各22 baseline不足で未完了・未検証**。3.14も不足。分離/非偽称は成立するが完全な前後監査の成功には数えない。I1第4回答でskip、H8へ保持。 |

**Score: 15/17**。UNCERTAIN 2件は環境・監査証拠の不足であり、実装のstate/orderを未実行としたものではないため `behavior_unverified: 0`。accepted override 0。全動作の無限入力保証・全環境保証ではない。依存順・既定値はコードが明示的に確立し、fixture-onlyの前提や偶然の順序への依存は見つからなかった。

## Required Artifacts — 存在・実質・配線

公式 `query verify.artifacts <各PLAN>` は順に **5/5、4/4、4/4、各exit0**。重複を含む存在検査だけで終えず、以下を全文または構造化全件照合した。

| Artifact | 実質 | 配線・実データ | 判定 |
|---|---|---|---|
| `wordfreq/__main__.py` | 新action/候補除外/形式分岐。既存pipelineを再利用 | `python -m wordfreq` → main → FileSource/aggregator/formatter → stdout。正常/失敗を実行 | VERIFIED |
| `wordfreq/formatters.py` | keyword-only既定False、pair直接整形、割合helper共有 | mainからtextだけTrue。JSON/helper source segmentはpin一致 | VERIFIED |
| `tests/test_word_first.py` | 固定oracles、read/no-read spy、pipeline snapshot、固定pin全直積 | sys.executable実CLIとin-processを両方検証。今回80件、保存4938新nodeの成功 | VERIFIED |
| `tests/test_cli.py` | 許可help4nodeの限定免除と新block検査 | 既存helpを実CLIから取得し旧辞書全文/記号数比較。target表を変更しない | VERIFIED |
| `15-audit.py` | stdlib実装。fault/scope/JUnit/legacy/scenarioの検査を実装 | 隔離copy実pytest→実XML→報告。metadata/子XMLを独立解析。総合exit1を隠さない | VERIFIED（総合成功は未確定） |
| `15-SCENARIO-EVIDENCE.json` | 34見出し/実argv・期待・read/node/JUnit。5.3MBの実質資料 | 正本source行・見出し・Scenario本文、catalog255+supplemental4687=4942の全nodeと実XMLを独立一致確認 | VERIFIED（C01旧監査はincomplete） |
| `15-EXECUTION-EVIDENCE.md` | baseline/RED/GREEN/command/結果/失敗履歴 | raw metadata/ログ/XMLへ到達。最新I1 dispositionは03 SUMMARY末尾とframework-answersで補う | VERIFIED |

補助の`tests/test_reverse.py`は今回許可snapshotとbyte一致。依存宣言・葉4source・共通helper/JSONは独立pin照合で不変。source存在だけのstub成功はない。

## Key Link Verification — 全7宣言

公式 `query verify.key-links <各PLAN>` は01 **0/2 exit1**、02 **0/2 exit1**、03 **1/3 exit1**。主な診断は `Target not referenced in source`。これはPythonのmodule表記・相対importや仕様集約の間接参照をliteral pathで拾えない検査の限界であり、結果をgreenに書換えていない。以下は実import・call・dataflow・実試験で独立判定した結果。

| 宣言 | 接続証拠 | 判定 |
|---|---|---|
| 01 main → formatters | `__main__.py:8,189-194` importと実call、pipelineが最終pairs/total/kwargsを照合 | WIRED |
| 01 tests → main | `test_word_first.py:19-21,26-46,78-99`、実CLI/直接main/read spy。今回実行 | WIRED |
| 02 main → aggregator | `__main__.py:7,177-188` と実48条件pipeline、今回reverse-word-percent exact1 | WIRED |
| 02 tests → formatters | `test_word_first.py:222-251,439-452` 固定literal/非破壊/helper spy、今回実行 | WIRED |
| 03 compatibility → current CLI | `:544-623` pin6source復元と同command current/old、fixed例を今回実行 | WIRED |
| 03 audit → feature tests | `15-audit.py:164-247` exact selectorsと実子XML。全六故障の0/1/0照合 | WIRED |
| 03 scenario evidence → PRD集約 | 各sourceは4正本specへの参照。PRD集約は同4仕様全文を収録。34見出し/本文/行番号と4942 JUnit nodeを照合 | WIRED（直接PRD path参照ではなく正本経由） |

## Data-Flow Trace — Level 4

| 出力 | 変数 | 本物の入力からの連鎖 | 判定 |
|---|---|---|---|
| text/JSONの語と回数 | `pairs` | UTF8 file read → iter_tokens/casefold → Counter → exclude → bounds → top → sort → reverse → selected formatter → stdout | FLOWING |
| 割合 | `total_count` | 除外後remaining_countsのsum → 選別前に保持 → formatterへ別渡し → 共通整数half-up | FLOWING |
| 列順だけの選択 | `args.word_first` | parser store_true/defaultFalse → text限定keyword → pairのword/countを直接整形 | FLOWING |
| 空 | `pairs=[]` | 実ファイル/選別結果から空list → ループ0回 → text空、JSON[]改行 | FLOWING（hardcoded入力の偽装ではない） |
| 入力失敗 | `InputError` | FileSourceのOSError/UnicodeDecodeError → stderr/exit1。逆転boundsで入力を先に省かない | FLOWING |

## Behavioral Spot-Checks — 今回の独立実行

共通prefixを `P=PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider` と略記する。各commandは10秒以内に終了し、サーバー・依存導入なし。pytest入力・baselineコピーはTMPDIRのみ、cacheprovider無効、製品・試験は変更しない。

| 挙動 | 実command（Pの後） | 実出力/exit | 判定 |
|---|---|---|---|
| parser/help優先・未読・六意味 | `--basetemp="$TMPDIR/phase15-verifier-parser" tests/test_word_first.py::test_word_first_parser tests/test_word_first.py::test_word_first_help_contract` | `24 passed in 1.09s` / 0 | PASS |
| 列/割合/Unicode/空formatter/JSON/入力失敗 | `--basetemp="$TMPDIR/phase15-verifier-columns" tests/test_word_first.py::test_word_first_columns_percent tests/test_word_first.py::test_word_first_formatter tests/test_word_first.py::test_word_first_formatter_empty tests/test_word_first.py::test_word_first_json_legacy tests/test_word_first.py::test_word_first_input_errors` | `54 passed in 1.25s` / 0 | PASS |
| 順序/identity/分母と固定pin raw JSON | `--basetemp="$TMPDIR/phase15-verifier-pipeline" 'tests/test_word_first.py::test_word_first_pipeline[reverse-word-percent-text-word-first]' 'tests/test_word_first.py::test_word_first_compatibility[fixed-unicode-json]'` | `2 passed in 0.30s` / 0 | PASS |

計80件。toolの出力は統合表示でエラー表示なし。**今回別stderrファイルを採取したとは主張しない**（保存spotchecks JSONのstderrはnull）。試験内部のCLI stdout/stderr/exitはliteral/assertで別々に検証される。生のtool返却に基づく記録は `.planning/tmp/phase15-verifier-spotchecks.json`。

### 保存証拠の独立再計算

`PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 .planning/tmp/phase15-verifier-evidence.py` → exit0。これは既存成功文の転記ではなく、実XML/collection/子metadata/正本specを読み取る新しいread-only照合である。

- 全JUnitと全collectionの集合・件数・重複を照合：**7906 → 7962 → 8232 → 12844**、旧node欠落0、各error/skip0、失敗は常に `tests.test_reverse::test_reverse_scenario_traceability` のみ。
- M1〜M6すべてbaseline/fault/restoredの同command・input hash・復元source hash、各1 testcase、0/1/0、faultのAssertionErrorを確認。六故障の今回再注入はしていない。
- 34正本見出し・本文・source行番号、catalog255とsupplemental4687の全4942 node、実JUnit非failureを照合。Scenarioの自己申告passedだけでは合格にしていない。
- 旧監査canonical74＝pre/post各旧30+reverse7、各22 baseline不足。`p03-legacy.json` はincompleteのまま。
- `p03-terminal`: **4942 passed / 343.27s / exit0 / 保存stderr空**。`p03-compat.all`: **4612 passed / 336.55s / exit0 / 保存stderr空**。
- `p03-audit-terminal-final`: **exit1 / 保存stderr空 / legacy incomplete**。`exact-post312-final`: **1 failed, 12843 passed, 10 subtests passed in 1023.02s / exit1 / 保存stderr空**。これは先行wave3原形実行で、今回の親regression1051.28秒と区別する。

## Probe Execution

`probe-*.sh`のファイル検索は0件。PLAN/SUMMARYに必須shell probe宣言はなく、shell probe gateは非該当。Pythonの `15-audit.py --faults --scope --junit` は計画のterminal監査であり、保存された実exit1と子XMLを上記で検証した。今回full/監査terminalは依頼どおり再実行しない。監査の終了1を別のquick/dry-runの成功へ置き換えない。

## Requirements Coverage

全3 PLANがREQ-28〜32を宣言。REQUIREMENTSのPhase15割当も同5件で、ORPHANED 0。各要求を網羅したことと人の受入済みを分ける。

| Requirement | 正本の内容 | Source Plan | 技術証拠 | 状態 |
|---|---|---|---|---|
| REQ-28 / FR-401 | 値なし単語先頭text | 01/02/03 | T1-3/6-8/12-14、tracer/formatter/parser/read境界/固定pin | 技術挙動SATISFIED、要求完了・人受入はFLAGGEDのまま |
| REQ-29 / FR-402 | percent併用の第3列、既存割合 | 01/02/03 | T8-11、33.33/50.00/100.00/3.13固定値、分母/pairs spy | 技術挙動SATISFIED、人受入は未確認 |
| REQ-30 / FR-403 | JSON raw不変 | 01/02/03 | T12/14、literal escape/空白/順序/改行、固定pin JSON全比較 | 技術挙動SATISFIED、E7/A-15-01 unresolved/null/flagged |
| REQ-31 / FR-404 | helpで操作確認 | 01/02/03 | T4、六意味・3幅・旧説明維持・help/error優先 | 説明要素SATISFIED、明瞭性/H1・E8・禁止2はNEEDS HUMAN |
| REQ-32 / FR-405 | 具体期待の実行可能試験 | 01/02/03 | T14-16、全34見出し/4942node、6故障感度/復元、今回80件 | 新機能coverage成立、旧総合監査は未完了。E9・禁止1・受入はNEEDS HUMAN |

REQUIREMENTS.mdの5要求は未チェック/Pendingを維持し、本検証はrequirements-completedを宣言しない。

## Test Quality Audit

| 試験/証拠 | 関連要求 | Active | Skipped | Circular | Assertion level | 所見 |
|---|---|---|---|---|---|---|
| `tests/test_word_first.py` | REQ-28〜32 | 現JUnit4938、今回80件の一部 | 0 | なし | Value + Behavioral | 独立literal。実CLI+in-process・read spy・identity/snapshot。期待値を製品formatterから生成しない |
| `tests/test_cli.py` 許可help4 | REQ-31/32 | 4 | 0 | なし | Value | 旧help辞書全文の外部固定pin比較、限定block免除、残余説明・記号数維持 |
| `15-audit.py` と子XML | REQ-32 | 6故障×3段の実記録 | 0 | なし | Behavioral | 固定inputと既存exact nodesを隔離実装へ実行。故障をimport/setup失敗で代用しない |
| `tests/test_reverse.py` 認可27期待 | 互換境界 | 現fullに存在 | 0 | なし | Value + Behavioral | usageの追加tokenだけ免除、残余全文保持。M5のreverse guardだけ注入、既存target保持 |

独立tokenize/AST監査で要求関連変更ファイルのskip/xfail decorator 0、未参照TBD/FIXME/XXXコメント0。監査の禁止語regex文字列を実装stubと誤認しない。ファイルwriteは入力fixture/隔離復元/実行証拠生成であり、製品から期待fixtureを再生成する循環ではない。差分互換の期待は固定pinの旧製品で、独立literal4件を併用し同時バグも抑制する。将来すべての故障・入力を保証するとは主張しない。

## Quality Gates / 回帰結果

| Gate | 実結果と評価 | 残る制約 |
|---|---|---|
| verify:post validation | status:validated、新機能全5要求の自動coverage。別担当の局所326 passed/4612 deselected/10.25s | nyquist_compliant:false、wave_0_complete:false。旧監査/3.14 manual-only未検証 |
| verify:post security | ASVS1、計画時register、high以上OPEN0、8件中7 closed/1 medium OPEN | T-15-06は旧証拠不足でOPEN。先行low OPEN2/medium OPEN1/WR-01は未受容 |
| verify:post UI | CLI-only、全6pillar N/A、画像なし | UI成功点を捏造しない。先行UI/source-scope保留は解除しない |
| execute:post code review | standard/5 files、critical0/warning0/info0、clean | degraded/no-task-commit-rows、phase-range fallback。cleanを全phase受入にしない |
| 公式artifact query | 01 5/5、02 4/4、03 4/4、exit0 | 内容と配線は別途独立検証済み |
| 公式key-link query | 0/2、0/2、1/3、各exit1 | literal path検査のnegativeを保持。全7接続を実import/call/挙動で手動確証 |
| git diff --check | exit0 | 親所有dirtyを修復・stageしない |
| 親regression gate | 下記指定原形fullのsuperset実行、exit1 | 既知1失敗、新回帰0。full greenではない |

### 親が今回実行した指定原形full（再実行なし）

```sh
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q
```

`15-GATE-RESULTS.md:25-48`に記録された親の実終了を引継ぐ：**1 failed, 12843 passed, 10 subtests passed in 1051.28s (0:17:31)、exit1**。実handle `proc_4c645626f848` はexited。先行9 VERIFICATIONの参照test6files（aggregator/cli/formatters/reverse/sources/tokenizer）を含む全suite supersetであり、別scope-only runの成功ではない。

唯一の失敗は `tests/test_reverse.py::test_reverse_scenario_traceability`、旧 `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` 不在のFileNotFoundError（現test:747）。土台preの実XMLでも同一失敗を独立確認した。I1第2回答に従い修復/除外/skip/xfailしない。**この1件だけでPhase15の新gapにはしない。** 親の1051.28秒は直接再実行した値ではなく提供された実tool結果の引継ぎであり、独立では保存wave3 XMLの同件数/同失敗を裏取りした。

### Decision Coverage

公式 `query check.decision-coverage-verify <phase_dir> <15-CONTEXT.md>` のmessage：`Decision coverage gate disabled by config.`。`skipped:true`、`blocking:false`、honored/total=0/0。設定を変更しない。0/0をD-01〜13全合格の自動判定と誤称しない。手動ではD-01〜10をT1-15の実装/実試験、D-11/12を差分/例外/旧監査残置、D-13を環境/依存/責務/未解除flagsに追跡した。

## Anti-Patterns / 反証確認

| 対象 | 所見 | 重み/処遇 |
|---|---|---|
| 製品2ファイル・試験3ファイル・監査script | stub、未配線、期待自己生成、無参照debt、disabled testの新規問題なし | BLOCKER 0 |
| 総合監査 | 監査scriptがデータを検査しても最後はargs.junitなら必ずexit1。成功の意味は子assertと報告内容を読む必要あり | WARNING。exit1だけから新欠陥とも、内部passedから全greenとも判定しない |
| 証拠文書 | 元の停止/未回答記録が残る | INFO。最新I1第4回答と03 SUMMARY末尾を優先、歴史の書換えなし |
| 旧reverse traceability | FileNotFoundErrorが残る | 既知範囲外、I1で未修復。WR-01の将来必須param欠落検出不足も未修復 |

反証仮説は、(1)word-firstが選択/分母まで変える、(2)JSONへkeyword/表現変更が漏れる、(3)help/引数不正が入力を読む、の3件。実コードの責務分離と固定期待・identity/kwargs/read spy・子変異証拠で反証した。

不完全な要求側はREQ-32の旧総合監査/T17と3.14/T5として明記する。誤解しやすい試験は「新旧一致だけ」だが独立literalを併用して循環を避けている。未網羅の失敗経路としてstdout書込み失敗・性能/大容量は今回の非目標であり、追加保証せず既存Deferredへ残す。後続phaseへ新gapを黙って送らない。`roadmap.analyze`で15より後のphaseはなく、今回のdeferred移管0。

## Human Verification Required — 未解除項目を全て保持

Phase15の全3 PLANを検索し **`<human-check>` blockは0件**。収集漏れではなく該当ブロックなし。H1〜H11は実際のユーザー向けCLI明瞭性、edge/prohibitionの不確定、継承受入から抽出した。インフラだけのphaseとして人確認をN/Aにしてはならない。frontmatterに各Test/Expected/Why humanを記載した。H8/H9は既に進行指示済みであり、同じ質問を再提示する要求ではない。

### H10の先行未解除項目の内訳（統合しても元項目は消さない）

| 元phase/原本 | 引き継ぐ全項目群 |
|---|---|
| 01 `01-VERIFICATION.md:24-27` | 割合helpの値なし/既定無効・top前分母・half-up・textとJSONの読み方の理解。 |
| 02 `02-VERIFICATION.md:49-55` | count/word・既定count/10・上位選択と表示整列・Unicode非localeの理解。P-02-01の技術成功を利用者成果と誤称しない禁止。 |
| 04 `04-VERIFICATION.md:19-25` | min-count包含下限/既定1/helpとエラー修正の理解。descriptorなしtransparency禁止、成果未検証。 |
| 06 `06-VERIFICATION.md:27-36` | min-length casefold後符号位置長と非書記素保証の理解。0/abc/欠落/短縮通知の理解。技術成功・人受入・成果の区別、禁止2件未検証。 |
| 07 `07-VERIFICATION.md:50-71` | 除外helpの反復・受理と一致・非trim/非分割/Unicode比較の理解。値欠落/空白-値/不正topの通知。REQ-14/15/16未分類。恒久除外/意味判定/入力改変へ拡張しない禁止、helpでcasefold/一致を誤解させない禁止、受入/成果へ変換しない禁止。先行01/02/04/06受入待ち。 |
| 08 `08-VERIFICATION.md:27-39` | REQ-17/18未分類flags。Phase06の人確認3項目/禁止2、Phase07の人確認7項目/禁止3、先行01/02/04を未確認のまま保持。 |
| 09 `09-VERIFICATION.md:53-81` | max-count包含上限/整数1以上/省略上限なしの理解。0/負/非整数/欠落/桁数超過通知の理解。REQ-19/20/21各未分類。受入・成果偽称禁止。先行01/02/04/06/07/08とlow OPEN2の継承。 |
| 12 `12-VERIFICATION.md:33-61` | max-length包含上限/完全名/符号位置長の理解、引数と入力失敗通知の区別。REQ-22/23/24各未分類。transparency禁止。全先行人確認/low OPEN2の保持。 |
| 13 `13-VERIFICATION.md:39-66` | 13-01/02/03各human-checkの期末help/通知・理解・受入境界の原期待。旧最終監査manual-only、不足母集団、3.14未検証。REQ-25/26/27未分類。禁止2件、WR-01 open。 |

上記は既存人確認の実施済み宣言ではない。先行の機械statusがpassedでも本文human_needed/未検証と直接承認なしを優先する。今回の禁止2件も元status unresolved/verification nullから下流unverified/flaggedへfail-closed保持。人が未確認である限りauthoritative passは与えない。

## Gaps Summary / 判定根拠

1. FAILED truth・欠落/stub・実際のNOT_WIRED・新BLOCKERはないため、decision treeの第1則は該当しない。
2. T5/T17はUNCERTAIN、H1〜H11と禁止2件が未解除のため第2則により **human_needed**。`passed`は不正確。
3. 既知失敗1件、3.14未検証、旧監査未完了は今回I1の明示処遇のまま記録する。既知1件だけをphase新gapとせず、旧監査を修復・受容・成功化しない。03はpartial/skipであって3計画すべての成功ではない。
4. 本報告は技術検証結果と未確定の受入を分離する。利用者成果測定は範囲外・未検証、承認PRD/仕様/設計・REQUIREMENTS/STATE/ROADMAP・Kanbanの変更、commit、UAT作成、phase.complete/次phase/milestone操作はしていない。

## 検証メタデータ

- 方法：独立goal-backward、実コード・実試験・実XML・正本Scenarioの反証照合。
- 今回作成：本報告、`.planning/tmp/phase15-verifier-evidence.py`、`.planning/tmp/phase15-verifier-spotchecks.json`。一時pytestデータはTMPDIRだけ。
- fingerprint：公式 `query verification.fingerprint <phase_dir> <implementation/evidence...>` の `covered_files` と `covered_digest` をそのまま転記。PLAN/SUMMARYは自動追加。手計算hashなし。
- 書込後の公式 `query verification.status <phase_dir>` は **exit0、status:human_needed、route:verify-work** を返した。`stale`/`missing`/不正statusは返っていない。語彙とfingerprint鮮度の自己確認を通過した。`git diff --check`もexit0。返された次操作の案内は実行せず、UAT/phase進行は親へ残した。

_検証担当: Hermes / gpt-6.1-sol 独立gsd-verifier。人の承認は未実施。_
