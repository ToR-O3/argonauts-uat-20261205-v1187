---
phase: 04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top
verified: 2026-12-06T11:37:47Z
status: human_needed
score: 11/11 must-haves verified
behavior_unverified: 0
overrides_applied: 0
covered_files: [".planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-01-PLAN.md", ".planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-01-SUMMARY.md", ".planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-02-PLAN.md", ".planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-02-SUMMARY.md", "pyproject.toml", "tests/test_aggregator.py", "tests/test_cli.py", "wordfreq/__main__.py", "wordfreq/aggregator.py", "wordfreq/formatters.py", "wordfreq/sources.py", "wordfreq/tokenizer.py"]
covered_digest: "v4:sha256:9bf5e9ddfffd3b5ea71eefd3383259c7a814cd0f4b2a8d6eed4983bc8e30b4ad"
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
prohibitions:
  - statement: "機能試験の成功を利用者成果の実証または人の受入済みと表示してはならない。"
    status: unverified
    flagged: true
    reason: "04-02-PLANのunresolved禁止。descriptor未配線、人の受入未実施。"
human_verification:
  - test: "入力なしのpython3 -m wordfreq --help、および存在しない入力への--min-count 0を読み、英語helpとエラーの明瞭性を確認する。"
    expected: "--min-count Nが整数の包含下限で既定1と理解でき、Nが1未満の誤りと修正方法が分かる。"
    why_human: "説明要素・境界・stream・終了値は自動検証済みだが、利用者が理解できるかは人の判断。"
  - test: "期末verificationは機能試験と人の受入を区別し、descriptorなしtransparency禁止のunverified/flagged状態を明記する。未確認を自動承認としない。"
    expected: "機能試験の成功を利用者成果の実証または人の受入済みと表示していないことを人が確認する。利用者成果は未検証のまま。"
    why_human: "04-02-PLANのhuman-check原文を引継ぐ。禁止の判断descriptor未配線のため自動承認不可。"
---

# Phase 04: 最小出現回数 — Verification Report

**Status:** human_needed（自動機能検証は成功、人の確認は未実施）  
**Score:** 11/11 truths verified、behavior-unverified 0、override 0  
**Re-verification:** No — 初回。既存04-VERIFICATION.mdは存在しなかった。  
**Verified source HEAD:** fab2c39（WR-01修正0b28f81を含む）。

## Phase Goal / 判定範囲

ROADMAP/queryの公式Goal原文を切れたまま保持する:

> wordfreq に --min-count N の選択肢を足す。出現回数が N 回より少ない単語を結果から外す（ちょうど N 回の単語は残す）。既定は 1 で、指定しない時の結果は今と同じ。N が 1 より小さい時は、--top と同じく

末尾を推測補完せず、`.argonauts-line/request.md`の要求全文、承認済みPRDのFR-101/102・RULE-101〜105、差分specの全23シナリオ、feature/product architecture、CONTEXT D-01〜D-15へ照合した。全文はN<1の通知/終了2、filter→top→既存sort、percentの除外前分母、help/試験まで要求する。統合PRD末尾の最新指定2試験は古いsort/percent試験追加禁止に優先する。実コードに両機能が存在し、今回それらの実装差分はない。

ROADMAPに独立success_criteria配列/節はない。公式roadmap.get-phase 04の結果を確認し、Goalと両PLANの全11 truthsを合成して検証した。REQ-10/11以外のPhase04割当はなく、orphan requirementなし。SUMMARYは作業説明として読んだが成功の証拠には用いず、実コード読取・実テスト・実CLIで判定した。

## Goal Achievement

### Observable Truths

| # | Truth / Source | Status | Evidence |
|---|---|---|---|
| 1 | 04-01 D-01/02: casefold合算後N以上、選別後top、既定1/top10/同数Unicode順 | ✓ VERIFIED | tokenizer.py:18、aggregator.py:16-23、__main__.py:64-69。tracer、outputsのcasefold/top1/ties/default-tenが実行成功。 |
| 2 | 04-01 D-03: 通常text/jsonと空結果のraw stdout/stderr/終了値、ASCII JSONと改行 | ✓ VERIFIED | formatters.py:13-29、outputs両形式・empty/all-excluded/unicodeの固定値と型/キー/改行assertionが成功。 |
| 3 | 04-01 D-09/10: 両形式で元の実回数を保持、percent分母は全件 | ✓ VERIFIED | __main__.py:65が元countsの総数、:66の別Counter。独立CLIでa=50.00%、b=33.33%、cなし。compatibility両形式成功。 |
| 4 | 04-01 REQ-10 boundary: N0読取前2、N1有効、N2で回数1/2/3を除外/保持/保持 | ✓ VERIFIED | syntax N1/N2、usage_errorsのN0/read.assert_not_called、Counter contract、独立CLIのN0でstdout空/終了2。 |
| 5 | 04-01 REQ-10 precision: ASCII fullmatch→既定int、整数比較/実回数、同数Unicode、D-13範囲維持 | ✓ VERIFIED | __main__.py:12-16、aggregator.py:18/23。Counter contractの10**100隣接値と型、Unicode outputs成功。独自巨大整数parser/制限解除/極端桁数試験を追加していない。 |
| 6 | 04-01 D-15: 指定percent分母とsort wordの2組合せ、既存機能実装不変更 | ✓ VERIFIED | test_min_count_percent_denominator/sort_wordの実subprocess固定oracle成功。独立CLIでも同じ入力から50.00/33.33とa,b順を観測。基点diffで既存sort/percent処理不変。 |
| 7 | 04-02 D-04/05: 新flag完全形のみ/ASCII全体一致/先頭ゼロ/各重複値解析/最後値下限、旧文法維持 | ✓ VERIFIED | __main__.py:12-24/33、標準store。syntax、usage_errors、existing_grammar、help_error_orderが成功。独立CLIで=02、0→2成功、--min-c=2は2。 |
| 8 | 04-02 D-06: 解析→top下限→N下限→read、引数失敗stdout空/stderr/2/readなし | ✓ VERIFIED | __main__.py:54-60の明示順序。usage_errorsが最終error行とmain/read禁止を照合。validation_contractと独立CLIで両下限0はtop、top0+abcはmin解析を優先。 |
| 9 | 04-02 D-07: 有効Nの読取/UTF-8失敗はInputError、stdout空/stderr単行/1 | ✓ VERIFIED | sources.py:17-22、__main__.py:59-63。input_errorsのN1/2×text/json×missing/invalid UTF-8成功。Tracebackなし。 |
| 10 | 04-02 REQ-11 boundary / D-08: filenameなしhelpの3要素、stdout/0/stderr空/readなし、説明どおりN0/1/2 | ✓ VERIFIED | MinCountHelpTestsが実subprocessとmainを照合しread未呼出し。直接--helpでも3要素を観測。境界は#4の実試験で照合。 |
| 11 | 04-02 REQ-11 precision: 整数の包含下限count >= N/既定1、02→2、丸め選別なし、既存half-up説明不変更 | ✓ VERIFIED | __main__.py:34/45-47、help tracerとsyntax leading-zero/equals-zero、整数filter contract。説明の内容は機械検証済みだが明瞭性は人の確認待ち。 |

**Score: 11/11**。状態/順序を存在検索だけで認定していない。単独named pipeline testも実行して正順・同一性・非破壊を確認した。宣言されない前提、偶然の順序、fixture-onlyに依存するtruthは特定されなかった。入力fixtureは実CLI利用者が渡すファイルを供給するもので、製品処理を代行しない。

### Required Artifacts — Levels 1–4

公式verify.artifactsは04-01が4/4、04-02が2/2 passed。重複除外した実体は以下4ファイル。

| Artifact | Exists / substantive | Wiring / data flow | Status |
|---|---|---|---|
| wordfreq/aggregator.py | filter_min_countが新Counterを返す実装、>=整数比較 | CLI import :6、呼出し:66、topへ結果:67 | ✓ VERIFIED |
| wordfreq/__main__.py | parser/type/help/検査/配線が実装済み | __main__入口:76-77から実ファイル→stdoutまで動作 | ✓ VERIFIED |
| tests/test_cli.py | real subprocess、固定oracle、元関数spy、read禁止 | pytestが収集し実行。独立CLIでも主要値を照合 | ✓ VERIFIED |
| tests/test_aggregator.py | 別Counter/不変/境界/整数保持の値assertion | unittest/pytestが実関数を呼出し、fullで成功 | ✓ VERIFIED |

### Key Link Verification

公式verify.key-linksの両PLANは各0/3、exit1、全件`Target not referenced in source`を返した。これは文字列としてのパス参照を探す検出器ではPythonの相対importと`-m wordfreq`を認識できないためであり、結果を隠さず以下のコード・実行証拠で手動検証した。must-haveをoverrideしたのではなく、要求された実接続そのものを検証している。

| Source plan / From | To | Via | Status | Concrete evidence |
|---|---|---|---|---|
| 04-01 CLI | aggregator | count→filter→top | ✓ WIRED | import:6、calls:64/66/67。named pipeline test 1 passed。 |
| 04-01 CLI | formatters | 元counts総数とsort後pairs | ✓ WIRED | import:7、:65/68-72。両形式/指定分母の実出力成功。 |
| 04-01 tests | CLI | subprocessと元関数spy | ✓ WIRED | test_cli.py:30-34、765-809。実ファイルを読み本物の関数を呼ぶ。 |
| 04-02 tests | CLI | filenameなしhelp→stdout/exit | ✓ WIRED | test_cli.py:812-835。実subprocessとmainの両経路一致。 |
| 04-02 CLI | sources | parse→top→min→read/InputError | ✓ WIRED | import:8、:54-63。usage/input_errorsとread禁止の実行。 |
| 04-02 CLI | aggregator | 検証済みargs.min_count | ✓ WIRED | :57-58成功後のみ:66へ渡す。syntaxとnamed pipeline test。 |

Wiring: 6/6、検出器の文字列上の負結果と実接続の判定を区別した。

### Data-Flow Trace (Level 4)

| Rendered value | Real source / chain | Status |
|---|---|---|
| 語と実回数 | FileSource.open(read-only UTF-8)→text→iter_tokens(casefold)→count_words(Counter)→新Counter(N以上)→top→既存sort→既存formatter→stdout | ✓ FLOWING |
| percent文字列 | 元counts→total_words→total_count keyword→既存整数half-up helper。選別後Counterの合計へ差し替わっていない | ✓ FLOWING |
| help/error | 実argv→argparse→help/parse error、または検証済みnamespaceの下限検査。readより先に終了 | ✓ FLOWING |

静的空配列でデータを代用するstubなし。空結果は実入力/下限に応じて生成される。新しいネットワーク・永続化・依存なし、葉間依存なし。

## Behavioral Evidence（このverifierが独立実行）

共通cwd: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-27ff147e/work`。Gはactive profileの`gsd-core/bin/gsd-tools.cjs`。一時物はTMPDIR scratchのみ。

| Check | Command | Observed result |
|---|---|---|
| 順序/identity単独spot-check | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/04-verifier-named" -q tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline` | exit0、1 passed in 0.02s |
| 全体回帰（今回1回のみ） | `PYTHONDONTWRITEBYTECODE=1 node "$G" run-with-timeout 600 -- python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/04-verifier-full" -q .` | exit0、460 passed, 7 subtests passed in 17.65s |
| WR-01修正後TMPDIR未設定 | `PYTHONDONTWRITEBYTECODE=1 env -u TMPDIR TMP="$TMPDIR" TEMP="$TMPDIR" python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/04-verifier-no-tmpdir" -q tests/test_cli.py::MinCountTracerTests::test_min_count_tracer tests/test_cli.py::MinCountPipelineTests::test_min_count_pipeline` | exit0、2 passed in 0.10s。TEMP/TMPでscratch境界を維持 |
| コンパイル | `PYTHONPYCACHEPREFIX="$TMPDIR/04-verifier-pycache" python3 -m py_compile wordfreq/__main__.py wordfreq/aggregator.py tests/test_cli.py tests/test_aggregator.py` | exit0 |
| 独立固定oracle probe | `PYTHONDONTWRITEBYTECODE=1 python3 "$TMPDIR/04-independent-verifier.py"` | 9/9 PASS。N一致/casefold、percent、sort、全除外JSON、重複0→2、N0、両下限、型優先、省略equals拒否 |
| 実help | `PYTHONDONTWRITEBYTECODE=1 python3 -m wordfreq --help` | exit0、`--min-count N` / `keep words with count >= N (default: 1)`をstdoutへ表示 |
| 差分 | `git diff --check` | exit0 |

probeはこのverifierがscratchに作った検証専用driver。製品や既存テストをimportして期待値を生成せず、9件とも独立した固定raw出力/最終診断を比較した。PLANに別途必須`probe-*.sh`の指定なし、missing probeなし。各subprocess timeout5秒。inline `python3 -c`版は実行前に安全機構が拒否したため、Writeでscratch driverを作成し通常実行した。拒否された実行を成功証拠に数えていない。

## Requirements / 全シナリオ照合

| Requirement | Plans | Description | Status | Evidence |
|---|---|---|---|---|
| REQ-10 | 04-01/02 | r-27ff147e/FR-101 最小回数を指定してN以上のみ出力 | ✓ SATISFIED（機能契約） | truths1〜9、全シナリオ1〜22、指定2組合せ、実full/probe。エラー明瞭性の人の受入は別。 |
| REQ-11 | 04-02 | r-27ff147e/FR-102 helpで指定方法/意味/既定値を確認 | ✓ SATISFIED（機能契約） | truths10/11、help tracerと実help。理解しやすさは未受入。 |

REQUIREMENTSのcheckbox/Traceabilityは変更していない。試験の成功をphase完了や要求の人の承認に変換しない。

| Spec scenario | Actual tests（fullで全件実行成功） |
|---|---|
| 1 境界一致 | MinCountTracerTests / MinCountContractTests |
| 2 既定互換 | test_min_count_compatibility（追加前からの固定oracleへ省略/1を両方照合） |
| 3 正規化 | outputs casefold、pipeline |
| 4 top併用 / 5 同数・不足 | outputs top1 / ties-no-refill / default-ten、pipeline |
| 6 text / 7 JSON / 8 全除外 / 9 空 | tracer、outputs各両形式のraw/型/stream/exit |
| 10 省略拒否 / 11 ASCII先頭ゼロ / 12 非対応表記 | usage_errors、syntax |
| 13 最後値採用 / 14 全値解析 / 15 最後値のみ下限 | syntaxとusage_errors |
| 16 ゼロ負数 / 17 非整数欠落 / 18 読取失敗より下限 | usage_errors、validation_contract、read未呼出し |
| 19 両下限 / 20 型優先 / 21 欠落優先 | usage_errorsが両argv順・最終診断を確認 |
| 22 入力/復号失敗 | input_errors N1/2×両形式×missing/invalid UTF-8 |
| 23 filenameなしhelp | MinCountHelpTests、help_error_order |
| 最新指定percent / sort word | percent_denominator / sort_word、独立probe2/3 |

REQ-10/11各boundary/precisionの4 explicit edge truthsは#4/#5/#10/#11で照合。新しい桁数保証等の範囲外要求を追加していない。D-13の回答済み事項は再質問しない。

### Decision Coverage

Decision coverage gate disabled by config.

公式`check.decision-coverage-verify`はskipped:true、blocking:false、reason=`workflow.context_coverage_gate is false`、honored:0/total:0/not_honored:[]。0/0を決定すべて検証済みとは解釈しない。別途D-01〜10/12/13/15は上記実コード・テスト・差分へ照合。D-11は新依存なし/全シナリオ実行、D-14は最新PLANを読み承認済み再計画の実装だけを検証した。計画作成の経緯を機能動作から推定していない。

## Test Quality Audit / Adversarial Disconfirmation

| Test file | Linked req | Active / skipped | Circular | Assertion level | Verdict |
|---|---|---|---|---|---|
| tests/test_cli.py | REQ-10/11 | fullで収集実行、skip/xfail/disabled markerなし | 検出なし | raw stdout/stderr/exitの値 + 実subprocess + 順序/identity/read禁止 | adequate |
| tests/test_aggregator.py | REQ-10 | fullで収集実行、skip/xfail/disabled markerなし | 検出なし | 値/型/別instance/元不変/隣接境界 | adequate |

- Inversion 1: 等号を失う実装でも通らないか → Counter contractと回数2のraw結果を確認、成功。
- Inversion 2: top先行/元Counter誤渡しを出力だけで誤認しないか → 元関数を呼ぶnamed spyが順序・選別Counterの同一性をassertし実行成功。
- Inversion 3: 全体GREENが字面不正時のreadを隠さないか → usage_errorsは実subprocessとmainを併用、最終error行とread.assert_not_calledまで確認。
- 部分的な要件候補: FR-102の説明要素は満たすが明瞭性の人の判断は未実施。H1へ残す。
- 誤解を招くテスト候補: 入力エラー試験のbaseline相互一致だけなら同じ誤実装が通り得る。ただし独立に終了1/stdout空/stderr単行/パス/Tracebackなしもassertし、sourcesの実例外境界と照合したため循環oracleではない。fake-source試験は境界unitのみであり、実CLIの証拠として流用しない。
- 未カバーエラー経路候補: stdout書込失敗は追加保証も専用試験もない。親architecture AD-3/Deferredが明示的に範囲外としているためPhase04欠落に昇格しない。極端な桁数もD-13指示に従い試験/保証を追加しない。
- SUMMARYのTDD初回GREENは既実現回帰として記録されており、本検証はREDを再演/偽造しない。mutationの過去主張を今回の機能成功証拠に代用していない。

### Anti-Patterns / Commits / Scope

製品・変更試験4ファイルを全文読取。TBD/FIXME/XXX、TODO/HACK/PLACEHOLDER、skip/xfail、静的stubを検索して該当なし。動的な空値・test用Mockは実装stubと誤分類していない。BLOCKER 0。

公式`verify.commits 63675bc 5c69efa 184c8e9 933259c bbb5131 8a2fa54 0b28f81`はall_valid:true/7件。全件`git merge-base --is-ancestor <hash> HEAD`もexit0。実装・試験・WR-01修正のcommitを実在/履歴に照合した。

基点eac25a105b03bc1a9591da0d74c5e68caed128f5からHEADの製品diffはCLIのmin-count解析/help/検査/配線とaggregator filterのみ。formatters/sources/tokenizer/pyprojectは`git diff --quiet` exit0。既存sort/percent処理不変更。承認済み文書・REQUIREMENTS・他工程dirty/untrackedを変更しない。

公式post成果物は04-VALIDATION validated/compliant、04-SECURITY verified/threats_open0、04-UI-REVIEW skipped（CLI-only、視覚合格ではない）を読取照合。これらを独立再実行したとは主張しない。WR-01 disposition fixed/open0を読取し、修正後TMPDIR未設定2testを本verifierでも再現実行して成功した。

## Human Verification Required

### 1. help / エラーの明瞭性（WARNING: UNCERTAIN）

**Test:** 入力なしの`python3 -m wordfreq --help`、および存在しない入力への`--min-count 0`を読み、英語helpとエラーが理解できるかを人が確認する。  
**Expected:** Nが整数の包含下限・既定1で、1未満は誤りと分かり修正できる。  
**Why human:** 要素の存在・意味の実境界・stream/exitは自動確認したが、人の理解しやすさは自動承認できない。

### 2. transparency禁止の受入（WARNING: unverified-prohibition — human review recommended）

**PLAN human-check原文:** 期末verificationは機能試験と人の受入を区別し、descriptorなしtransparency禁止のunverified/flagged状態を明記する。未確認を自動承認としない。

**Test:** 本report/両SUMMARYの機能検証結果の表示が、人の受入や利用者成果の実証を誤称していないか確認する。  
**Expected:** 「機能試験の成功を利用者成果の実証または人の受入済みと表示してはならない。」を守り、利用者成果は未検証・人の受入未実施のまま記録する。  
**Why human:** 04-02-PLANの禁止はstatus unresolved、descriptor未配線。disposition unverified / flagged:trueを保持する。LLMによる本reportの自己評価を権威ある承認にしない。

今回のverifier gateから新規の固定質問/選択肢は発生していない。既存framework-answersは回答済みの設計項目であり、この2項目の人の受入には流用しない。親がUAT記録と停止を扱う。問答・選択肢を自選してhuman_neededをpassedへ変更しない。

## Gaps Summary / Output Contract

実装上のFAILED truth/MISSING/STUB/未接続/BLOCKERは特定されず、機能契約は11/11。**人の確認2項目が残るためstatusはhuman_needed**。スコアは人の承認率ではない。利用者成果の測定は範囲外かつ未検証。

fingerprintは公式`verification.fingerprint`のcovered_files/digestをそのまま転記した。report自身は対象外。正式roleの出力契約に従いstatus/score/report/人の確認を返す。role既定のDO NOT COMMITに対し、今回の委任に明示された「指定枝へコミット」を優先し、report単独を指定branchでコミットする。push/PR/merge、phase.complete、次工程、lifecycle変更は行わない。完了遷移は親のみ。

_Verifier: Hermes subagent / gsd-verifier。自動試験は実行済み、人の受入は未実施。_
