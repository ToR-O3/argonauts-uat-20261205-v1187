---
phase: 09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count
verified: 2026-12-07T22:57:33Z
status: human_needed
score: 15/15 must-haves verified
verified_truths: 15
total_truths: 15
behavior_unverified: 0
overrides_applied: 0
covered_files: [
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-01-PLAN.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-01-SUMMARY.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-02-PLAN.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-02-SUMMARY.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-03-PLAN.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-03-SUMMARY.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-CONTEXT.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-REVIEW.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-SECURITY.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-UI-REVIEW.md",
    ".planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-VALIDATION.md",
    "_bmad-output/initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md",
    "_bmad-output/initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md",
    "_bmad-output/product/architecture-product/architecture-product.md",
    "_bmad-output/product/prd/prd-product.md",
    "openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md",
    "pyproject.toml",
    "tests/test_aggregator.py",
    "tests/test_cli.py",
    "wordfreq/__main__.py",
    "wordfreq/aggregator.py",
    "wordfreq/formatters.py",
    "wordfreq/sources.py",
    "wordfreq/tokenizer.py"
  ]
covered_digest: "v4:sha256:2436f250bc4270c6251d0ca091d88d0b69f933e26958a096617ea2ae6bc9b05f"
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
  skipped: true
  reason: workflow.context_coverage_gate is false
flagged_assumptions:
  - {requirement_id: REQ-19, category: unclassified, status: unresolved, verification: null, resolution: null, reason: null, flagged: true}
  - {requirement_id: REQ-20, category: unclassified, status: unresolved, verification: null, resolution: null, reason: null, flagged: true}
  - {requirement_id: REQ-21, category: unclassified, status: unresolved, verification: null, resolution: null, reason: null, flagged: true}
flagged_prohibitions:
  - statement: "機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。"
    source_status: unresolved
    status: unverified
    verification: null
    flagged: true
human_verification:
  - test: "入力ファイルなしで python3 -m wordfreq --help を読み、--max-countの説明を本人が理解できるか確認する。"
    description: "包含上限・超過除外・整数条件・省略時上限なしの英語helpの明瞭性を確認する。"
    expected: "N以下を残しN超過を外すこと、整数1以上、省略時上限なし（default: none）が区別できる。文字列試験の成功だけで理解済みにしない。"
    why_human: "S32と幅別試験は説明要素を証明するが、読み手の理解・受入は未確認。"
  - test: "不存在の入力に --max-count 0、--max-count -1、非整数、値欠落、実環境の桁数制限を超える正負値を指定した通知を人が読む。"
    description: "対象名と原因から、範囲・表記・欠落・整数変換桁数超過の区別と修正方法が理解できるか確認する。"
    expected: "1以上へ修正する場合と表記・値欠落を直す場合、桁数超過を避ける場合を理解できる。入力取得失敗や未処理例外と誤認しない。"
    why_human: "stdout空・stderr単一通知・終了2・入力未読は自動検証済みだが、通知の分かりやすさは人の判断。"
  - test: "REQ-19の分類不能FLAGGEDを元の状態のまま人が確認する。"
    description: "FR-201の機能証拠とedge分類の解消を分けて扱う。"
    expected: "unclassified/unresolved、verification/resolution/reason=null、probe=unclassified — review manuallyを自動試験成功だけでresolved/dismissedや受入済みにしない。"
    why_human: "09-01-PLAN:74の未分類flagについて権威的な解除証拠がない。"
  - test: "REQ-20の分類不能FLAGGEDを元の状態のまま人が確認する。"
    description: "FR-202のhelp意味検査と人の理解・分類解消を分けて扱う。"
    expected: "unclassified/unresolved、verification/resolution/reason=null、probe=unclassified — review manuallyを保持し、明示判断なしに解除しない。"
    why_human: "09-02-PLAN:67のflagはS32の技術成功とは別。"
  - test: "REQ-21の分類不能FLAGGEDを元の状態のまま人が確認する。"
    description: "全33Scenario・7故障の技術証拠と分類の解消を分けて扱う。"
    expected: "unclassified/unresolved、verification/resolution/reason=null、probe=unclassified — review manuallyを保持する。試験GREENを要件完了・人受入・成果実証へ変換しない。"
    why_human: "09-03-PLAN:65の未分類flagをverifierが独断で解消できない。"
  - test: "09-03の禁止条件について、各SUMMARY・本報告・helpの技術成功と受入の区別を人が確認する。"
    description: "descriptor-less transparency禁止条件の人判断。"
    expected: "機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。"
    why_human: "enforcement descriptorなし。LLMの読取り所見は非権威的であり、unverified-prohibition — human review recommendedを維持する。"
  - test: "09-03-PLAN末尾のhuman-checkを引き継ぎ、先行Phase01/02/04/06/07/08の未解除受入をマージ時の人確認へ持ち越す。"
    description: "Phase06の人3項目/禁止2件、Phase07の人7項目/禁止3件、Phase08の人4項目（REQ-17/18の未分類を含む）、さらに先行01/02/04を元記録のまま引き継ぐ。"
    expected: "phase末尾でhelp/エラーの理解と技術成功・人の受入・利用者成果の区別を依頼者確認へ引継ぐ。REQ-19/20/21のunclassified/unresolved/null/flagged、先行Phase01/02/04/06/07/08のhuman_needed、未確認prohibitionsとPhase06 low security OPEN2は未確認のまま。新たな製品方針の承認質問には変換しない。"
    why_human: "09-03-PLAN:148原文をexpectedへ保持。先行VERIFICATIONの機械passedと本文human_neededの不整合やUAT pass/completeは人の承認証拠ではない。"
---

# Phase 09: 最大出現回数 — 独立Goal検証

**Status:** human_needed（技術検証成功、人確認待ち）  
**Score:** 15/15 truths VERIFIED、behavior_unverified=0、FAILED=0、override=0。人判断・分類不能flag・未確認prohibitionはこの技術得点に含めない。15番は未承認事項を区別して記録する文書上のtruthであり、受入済みという意味ではない。  
**Re-verification:** No — 開始時に09-VERIFICATION.mdなし。  
**Checkout:** `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-6b75f5a5/work`、branch `argonauts/line/r-6b75f5a5`、HEAD `a56efd0d37bac41d682aff05fc9d5b8c2e0d64fe`。

## Phase Goal / 正本と範囲

公式 `node <active-install>/gsd-core/bin/gsd-tools.cjs query roadmap.get-phase 09` のgoal原文：

> wordfreq に --max-count N の選択肢を足す。出現回数が N 回より多い単語を結果から外す（ちょうど N 回の単語は残す）。指定しない時の結果は今と同じ。N が 1 より小さい時は、--min-count と同じく分かる

公式結果は `found=true / mode=null / success_criteria=[]`。原文末尾の切れを補修せず、REQ-19/20/21→FR-201/202/203、RULE-201〜206、OpenSpec全33 Scenario、AD-201〜204、CONTEXT D-01〜19、3PLAN全15truthsで具体化した。ROADMAPの包含上限はT1/T2、省略互換はT2/T11、1未満通知はT3/T4と人確認H2に対応する。PLANによりgoalを縮小していない。

最初のreadは09-01-PLAN全文。残り2PLAN、3SUMMARY、REQUIREMENTS、CONTEXT、OpenSpec、feature/親PRD・architecture、独立REVIEW・VALIDATION・SECURITY・UI適用判定、先行6VERIFICATIONの未確認記録を照合。実sourceと実行原本を独立検査し、SUMMARYのcompleteを証明として採用していない。

## Goal Achievement

### Observable Truths

以下のtruthは3PLAN frontmatterの順序・文言を保持する。証拠のA/Eは後述の絶対path。

| # | Truth | Status | Evidence |
|---|---|---|---|
| T1 / 01-1 | 利用者は --max-count 2 で apple3を除きbanana2,cherry1をtext/JSONで得る。 | ✓ VERIFIED | `aggregator.py:26-29`包含比較、`__main__.py:145-152`実配線。`test_max_count_tracer`の完全stdout/stderr/exit固定値。独立A/tracer.xml 2件GREEN、A/full.xmlでも実行。 |
| T2 / 01-2 | 大文字小文字を合算した後の実回数で包含上限を判定し、指定しない場合は有限上限がない。 | ✓ VERIFIED | tokenizer:19-23→count_words→maxの順。tracer内Apple/apple合算、unitのNone/巨大整数・別Counter、既定None（CLI:99）。A/tracer.xmlとA/full.xml、旧新実比較。 |
| T3 / 01-3 | 完全名と等号形式だけを受理し、不正引数を入力読込前にstdout空・stderr通知・終了2で返す。 | ✓ VERIFIED | CLI:71-73,98-102,124-137。usage_errors全非完全prefix・ASCII不正・欠落、syntax等号/先頭ゼロ。no-read helper（tests:422-438）はsubprocessとdirect mainの通知一致・Mock未読を要求。全node A/full.xmlでGREEN。 |
| T4 / 01-4 | 全出現の解析を完了した後だけ最後の採用値を検査し、範囲はtop、min-count、min-length、max-countの順となる。 | ✓ VERIFIED | CLI:126で全parse、127-134で範囲を明示的に順序付け。syntaxの0→2/2→5、usage途中abc/欠落・最後0、priority全10param。A/full.xmlと正負重複を含むA/digits.xml。 |
| T5 / 01-5 | 正負の整数変換桁数超過では対象名と原因を通知し、環境の制限を解除しない。 | ✓ VERIFIED | CLI:20-27、tests:441-474。有限実上限+1の正負が実intでValueErrorとなる前提と制限不変をassert。独立A/digits.xml 16 GREEN。製品にset_int_max_str_digitsなし。 |
| T6 / 02-1 | 入力ファイルなしのhelpに --max-count N、整数1以上、超過除外・一致保持、上限なしとdefault: noneが表示される。 | ✓ VERIFIED | CLI:98-102、tests:201-225。当該help説明欄だけの意味assert・COLUMNS20/40/80・read0・stdoutのみ/exit0。独立A/help.xml 3 GREEN。人の明瞭性はH1。 |
| T7 / 02-2 | 上下限・除外・長さを全て満たす候補を頻度でtop選択し、その後だけword表示順を適用できる。 | ✓ VERIFIED | CLI:142-151、S21/S23〜26固定rows、pipelineの順序/identity。独立A/pipeline.xml 8 GREEN、A/full.xmlのcompositionおよびM2/M4もGREEN。 |
| T8 / 02-3 | 上限が下限未満でも入力を読み、textは0バイト、JSONは[]と改行、終了0となる。 | ✓ VERIFIED | CLIは大小関係による早期returnを持たず必ずread。tests:267-274は逆転時read1を監視、S22両形式・割合有無を固定。A/full.xml全該当GREEN。 |
| T9 / 02-4 | 割合は指定語除外後かつ全選別前の総回数を分母にし、33.33と28.57の既存書式を保つ。 | ✓ VERIFIED | CLI:142-145で分母分離、formatters:5-10の整数half-upは追加前と同一bytes。S27/S28の固定33.33/28.57、pipeline除外後identity/7。A/pipeline.xml/A/full.xml、両版M3検出原本。 |
| T10 / 02-5 | 空・全除外は割合ありでも正常な空結果、取得/UTF-8失敗はstdout空・stderr通知・終了1となる。 | ✓ VERIFIED | sources:17-22→CLI:136-140、formatterの空反復。empty16組とinput_errors16組は逆転時も失敗を隠さず、入力bytes不変。A/full.xml、E/wave3両版XMLがGREEN。 |
| T11 / 03-1 | 上限を省略すると、除外・両下限・top・表示順・割合・両形式の同条件のstdout/stderr/終了は追加前と一致する。 | ✓ VERIFIED | tests:14-86が固定tracked `d1dca5c0a6d6c62fd1157b0b00c3993666a080e1` の許可6sourceを取得。648有効tuple×空/Unicode合算・tie入力、12既存失敗、4独立固定oracle。旧新同argv/同Python、入力不変。A/full.xmlとE/wave3両版原本。 |
| T12 / 03-2 | 追加試験は正本の全33 Scenarioを追跡し、出力の存在だけでは成功にしない。 | ✓ VERIFIED | A/audit.pyが正本33見出しを数え、実JUnit nameへ対応（A/audit.json scenario_nodes）。tests:2456-2473は固定rowsだけから期待文字列を描画し、構造/型/改行/exit/stderrまで比較。D-19は別の単独JSON1件、独立A/D19.xml GREEN。 |
| T13 / 03-3 | 一致境界逆転・top後除外・上限後分母・word順選択・有限既定・桁数原因不明・help上限なし欠落の7故障をそれぞれ検出する。 | ✓ VERIFIED | tests:145-179のM1〜M7、89-142のharness。E/wave3両版各7 fault.xmlを直接解析し指定target AssertionError/exit1/error0/skip0を確認。A/full.xmlでも全7param再実行成功。 |
| T14 / 03-4 | 故障検出は隔離コピーでassertion失敗を示し、復元後は同一試験が成功し入力/実作業treeを変更しない。 | ✓ VERIFIED | tests:94-142のscratchコピー・一意anchor・ast.parse・同command/node集合・finally実source bytes比較。両版各7 runs.jsonのexit1→0とXMLを独立照合。A/full.xmlも同harnessを実行。 |
| T15 / 03-5 | 技術試験の成功は人の受入・help/通知の理解・利用者成果の実証を意味しない。 | ✓ VERIFIED | 各SUMMARYのUnresolved/Human Judgments、親PRD Success metrics/Change boundary、現報告が区別を記録している事実を確認。H1〜H7を未確認として残す。これは人が説明を承認したというVERIFIEDではなく、禁止条件の人判断も別途unverified。 |

**Score: 15/15技術truth。** 全動作truthは実行された値/順序/未読/復元の試験を持ち、存在確認だけでVERIFIEDにしていない。具体的なcoincidental-reliance該当なし。明示的な順序・None既定・CLI事前検証が製品側にあり、テストfixtureだけが成立させる前提ではない。有限桁数・両指定環境・Git objectは宣言済み前提。

### Required Artifacts — L1存在 / L2実質 / L3結線

公式 `query verify.artifacts` は09-01=4/4、09-02=2/2、09-03=1/1すべてall_passed=true。重複除外後4artifactを手動でも検証した。

| Artifact | L1 / L2 / L3 | Details |
|---|---|---|
| wordfreq/aggregator.py | ✓ VERIFIED / EXISTS / SUBSTANTIVE / WIRED | 26-29に新公開filter_max_count、非破壊Counter内包表記・None独立コピー・包含境界。CLI:7 import→145 call。unitは直接呼ぶ。 |
| wordfreq/__main__.py | ✓ VERIFIED / EXISTS / SUBSTANTIVE / WIRED | max_count_integer、parser action、完全名限定、範囲と取得順、help、min→max→lengthの実処理。module入口156-157からmainへ到達しsys.stdout.writeする。 |
| tests/test_aggregator.py | ✓ VERIFIED / EXISTS / SUBSTANTIVE / WIRED | 10-32の独立固定値・型/別identity/空/入力不変/巨大値、pytestの実収集・A/full.xml実行あり。 |
| tests/test_cli.py | ✓ VERIFIED / EXISTS / SUBSTANTIVE / WIRED | 14-530の実CLI/直接main/固定oracle/互換/変異。run_cli:561-565はsys.executable -m wordfreqをROOTで起動。A/full.xmlに実行原本。 |

### Key Link Verification

公式 `query verify.key-links` の機械結果は09-01=1/3、09-02=1/3、09-03=2/2。未認識4項目は「Target not referenced in source」。Pythonの相対module importとsymbol呼出しをpath文字列探索が認識しないため、以下の実source・行動試験で直接判定した。結果を公式all_verified=trueに書き換えたりoverrideを捏造していない。

| PLAN/link | From → To | Status | Manual evidence |
|---|---|---|---|
| 01-1 | CLI → aggregator | ✓ WIRED | CLI:7 `from .aggregator import ... filter_max_count`、144/145/146の実順序。A/pipeline.xml。 |
| 01-2 | unit → aggregator | ✓ WIRED | tests/test_aggregator:11で実module import→12 symbol→26 call。A/full.xml。 |
| 01-3 | CLI試験 → CLI | ✓ WIRED | run_cli + no-read helperのdirect main、実stdout/stderr照合。 |
| 02-1 | help/composition → CLI | ✓ WIRED | tests:207/212/262/271で実CLIとdirect main。A/help.xml、A/D19.xml。 |
| 02-2 | CLI → formatters | ✓ WIRED | CLI:8 import、150-152同pairsと別totalから整形→stdout。A/pipeline.xmlが選択formatter一度・別formatter未呼出しを検査。 |
| 02-3 | CLI → aggregator | ✓ WIRED | remaining_counts由来total→min→max→length→top、A/pipeline.xmlの明示call sequence/identity。 |
| 03-1 | compatibility/mutation → CLI | ✓ WIRED | tests:20-28固定source→73-75両cwd実行、mutantのmain.py一意anchor。A/full.xml。 |
| 03-2 | mutation → aggregator | ✓ WIRED | tests:148のinclusive comparison置換は隔離copyのみ。指定tracerのfault/restore原本。 |

**Final wiring: 8/8を実source・実行で確認。** 自動pattern-checkの4 false negativeと実未接続を区別した。

### Data-Flow Trace (Level 4)

| Output / variable | Real source / explicit chain | Status |
|---|---|---|
| text/JSONの語・回数 | FileSourceのUTF-8読取→iter_tokensのcasefold→Counter→exclude→min→max→length→頻度top→表示sort→formatter→stdout | ✓ FLOWING。固定結果を返す実装なし。tracer・compositionは実入力で検査。 |
| percent / total_count | 同じreadから一度計数→exclude後Counter総和（CLI:143）を保持→選別されたpairsと別引数で共通formatterへ | ✓ FLOWING。33.33/28.57とidentity/順序を実試験。 |
| input/argv失敗 | parse/type→順序付き範囲→read、read失敗はInputError→stderr/exit1、引数はparser.error→exit2 | ✓ FLOWING。Mockは未読観測に限定し、subprocess出力も照合。 |

### Behavioral Spot-Checks / 独立実行

A = `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-verifier-SDKD8G`。

各spot-checkは共通prefix `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider` に `--basetemp=$A/<key>-temp --junitxml=$A/<key>.xml` と下記named nodeを追加。完全argv/cwd/exit/runner秒/未加工consoleはA/spotchecks.json、各.log/.xmlへ保存。各checkは10秒未満、timeout打切り・skipなし。

| Named node | Evidence key | Result | Status |
|---|---|---|---|
| tests/test_cli.py::test_max_count_tracer | tracer | 2 passed / 0.32s / exit0 | PASS |
| tests/test_cli.py::test_max_count_pipeline | pipeline | 8 passed / 0.20s / exit0 | PASS |
| tests/test_cli.py::test_max_count_digit_limit | digits | 16 passed / 0.63s / exit0 | PASS |
| tests/test_cli.py::test_max_count_help_contract | help | 3 passed / 0.25s / exit0 | PASS |
| tests/test_cli.py::test_max_count_composition[D-19-json] | D19 | 1 passed / 0.19s / exit0 | PASS |

独立全suiteは本verificationで1回だけ実行し、**4265 passed, 10 subtests passed in 219.74s / exit0**。選別なし、削減・skip・timeout短縮なし。command：

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-verifier-SDKD8G/full-temp --junitxml=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-verifier-SDKD8G/full.xml
```

原本A/full.xmlを独立解析し、4265 testcase、failure/error/skipped=0、E/wave3の3.12と同じnode集合を確認。終了/consoleのtool観測はprocess `proc_4b06c2ef3da5`、保存したA/full-execution.jsonは観測記録であってrunner-generated XMLの代用品ではない。

### 保存済み証拠の独立監査

E = `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN`。

A/audit.pyを実行（exit0）。自己報告だけでなく、下記のrunner-generated JUnit全件、元log、command/env/exitのJSONを直接読み、failure/error/skipped=0を照合した。A/audit.jsonに個別node・全33対応・両版全7 fault/restored原本の解析を保存。

| Saved full run | Tests / subtests | Pytest秒 | Exit |
|---|---|---:|---:|
| E/{312,314}-post-full | 各3528 / 10 | 148.01 / 187.73 | 各0 |
| E/wave2/{312,314}-post-full | 各3594 / 10 | 144.62 / 188.48 | 各0 |
| E/wave3/{312,314}-post-full | 各4265 / 10 | 218.68 / 297.73 | 各0 |
| E/parent-regression | 4262 / 10 | 222.22 | 0 |

3.14の実行ファイルはPLAN記載の `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`。3.14全suiteを本verifierが新たに再実行したとは称さず、保存原本の独立検証と区別する。

先行01/02/04/06/07/08の6VERIFICATIONから参照test pathを再抽出し、重複除外6files（test_aggregator/test_cli/test_exclusion/test_formatters/test_sources/test_tokenizer）がparent-regression.jsonのcommandと完全一致することを確認。全4265との差3件は全suiteには含まれるtest_sources_boundary.pyに対応し、回帰不足やskipで4262としたのではない。

版間の全node名の初回一致assertionは監査補助scriptで失敗した。差分は既存 `test_percent_no_sum_adjustment` のJSON param表示名だけ（3.12は期待文字列展開、3.14は`expected1`）。両版pytest版差の表示であり、既存sourceは同一、両方実行成功、max_count全node集合は一致した。差分をA/audit.jsonに残し、上限nodeと版内旧node包含で比較して監査成功。失敗を製品gapとも監査成功とも偽称しない。

**Nyquist 8b WARNING:** 全suiteは30秒を超える。既了承の長時間gateを短時間feedbackへ改称せず、旧baselineを今回実測に転用しない。

### Canonical Scenario Coverage（全33）

下記nodeは `tests/test_cli.py::test_max_count_` を前置する。A/audit.jsonに各正本見出し・実qualified paramを列挙。S01/S02はtracerの同一test内で別々の実入力・固定assertion、S33は7種を検査。

| Scenario | Active node / param |
|---|---|
| S01 / S02 | tracer[text/json]（一致/超過とcasefold合算） |
| S03 | compatibility[S03-text/S03-json] |
| S04 | compatibility[wave_terminal-S04-*]、648有効tuple×2入力、12既存失敗 |
| S05 | usage_errors[S05-*]（全非完全prefix、分離/等号） |
| S06 / S08 | syntax[S06-huge-* / S08-leading-zero-* / S08-equals-*] |
| S07 / S09 | usage_errors[S07-S09-* / S07-missing] |
| S10 / S11 | syntax[S10-last-five-* / S11-*] |
| S12 / S13 / S14 | usage_errors[S12-last-zero / S13-* / S14-*]、digit_limitの重複 |
| S15 / S16 | digit_limit[*S15-positive / *S16-negative] |
| S17 / S18 / S19 / S20 | priority[S17-* / S18-* / S19-* / S20-min-parse]、digit_limitのtop両順 |
| S21 / S22 / S23 | composition[S21-closed-interval-* / S22-inverted* / S23-all-conditions-*] |
| S24 / S25 / S26 | composition[S24-filter-before-top-* / S25-top-before-word-* / S26-no-refill* / S26-default-ten*] |
| S27 / S28 / S29 | composition[S27-total-six-* / S28-total-seven-* / S29-both-formats-*] |
| S30 / S31 / S32 | empty16 / input_errors16 / help_contract3 |
| S33 | mutations[M1〜M7] |
| D-19（33件とは別） | composition[D-19-json]、厳密な `[{"word": "y", "count": 1}]\n`、stderr空/exit0、両版full各1件 |

### Seven-fault Audit

両版のE/wave3/{312,314}-09-03-fault-final-temp/test_max_count_mutations_MN_0/{fault.xml,restored.xml,runs.json}を直接解析。故障はexit1・指定target AssertionError・error/skip0、復元は同command・同node集合・exit0・failure/error/skip0。

| Mutant | Wrong behavior | Fault failures / restored passes（各版） |
|---|---|---|
| M1 | 一致語を厳密未満で落とす | 2 / 2 |
| M2 | top後max選別 | 2 / 2 |
| M3 | 上限後分母 | 4 / 4 |
| M4 | word順候補からtop選択 | 2 / 2 |
| M5 | 省略時有限上限1 | 2 / 2 |
| M6 | 桁数原因を通常型不正へ隠す | 16 / 16 |
| M7 | helpのno upper limitだけ欠落 | 3 / 3 |

起動・構文・fixture障害を検出成功に数えていない。executor初期harness不備はSUMMARYに正直に記録されており、現harnessと最終原本を確認。A/full.xmlにも7paramすべての新規成功あり。

### Probe Execution

N/A。3PLANの「unclassified — review manually」は未分類edgeの記録であってshell probe実行命令ではない。実行対象probe-*.shの宣言なし、repository内の同名探索も0件。存在しないprobeを創作せず、実CLI/pytestを上記commandで実行した。

## Requirements Coverage

| Requirement | Source Plan | Description（REQUIREMENTS参照先の正本） | Status | Evidence |
|---|---|---|---|---|
| REQ-19 | 01/02/03 | r-6b75f5a5/FR-201：--max-count Nの上限で候補を選別する | ✓ SATISFIED（技術）/ 人判断保留 | T1〜5/T7〜11、RULE-201〜206、S01〜31、648互換。未分類flagはH3。 |
| REQ-20 | 02 | r-6b75f5a5/FR-202：helpで指定方法・超過除外・上限なしを確認できる | ✓ SATISFIED（機械契約）/ NEEDS HUMAN（明瞭性・分類） | T6/S32、A/help.xml、H1/H4。 |
| REQ-21 | 01/02/03 | r-6b75f5a5/FR-203：上限と互換の誤りを自動試験で検出できる | ✓ SATISFIED（技術）/ 人判断保留 | T12〜14、全33Scenario、7mutants、既存回帰。未分類flagはH5。 |

全PLAN requirements unionとREQUIREMENTS Phase09 mappingはREQ-19/20/21で一致、ORPHANED=0、技術BLOCKED=0。coverageは完了チェックや依頼者受入ではない。REQUIREMENTSのPending/未チェックを変更していない。

### Decision Coverage

Decision coverage gate disabled by config.

公式 `query check.decision-coverage-verify` は `skipped=true / blocking=false / total=0 / honored=0 / not_honored=[]`、reason `workflow.context_coverage_gate is false`。上記はhandler messageそのまま。0/0を決定充足の証拠にはしない。別途D-01〜19をsource/試験に手動対応：D01→T2/T11、D02〜05→T3〜5、D06/07→T7/T8、D08→T9、D09→T10、D10→T6、D11/12→artifact/flow/pipeline、D13/14→T12〜15、D15→tracer/compat固定oracle、D16〜18→composition、D19→単独JSON。裁量外のAPI/順序/分母変更なし。

## Test Quality Audit / Negative Checks

| Test File | Linked Req | Active evidence | Skipped | Circular | Assertion Level | Verdict |
|---|---|---|---:|---:|---|---|
| tests/test_aggregator.py | REQ-19/21 | max単体契約と既存unitをA/full.xmlで実行 | 0 | 0 | Value / identity / mutation independence | PASS |
| tests/test_cli.py | REQ-19/20/21 | max全33、固定oracle、実subprocess、no-read、順序spy、互換・7変異を実行 | 0 | 0 | Value + Behavioral | PASS |

期待値は正本の固定rows/文字列から描画し、製品selector/formatterの出力を正解生成に使わない。互換比較の外部oracleは固定tracked追加前製品であり現製品自身ではない。比較だけでは共通バグを見逃すため4固定oracle・仕様の固定例と7mutationを併用。ファイルwrite箇所はscratch入力/旧版copy/mutant/JUnit保存であり、製品出力から期待fixtureを生成する循環なし。disabled tests=0、circular tests=0、insufficient assertions=0（対象scope）。

Disconfirmation pass：上限一致だけの誤検証→M1と合算tracer、top/sort/分母の見かけ上成功→M2/M3/M4と実pipeline、逆転上下限の早期空returnによる入力失敗隠蔽→read1とmissing/UTF-8のexit1で反証した。部分充足に留まるのはhelp/通知の人の理解と未分類解除であり、試験はそこを証明しないためH1〜H7へ保留。保証外のstdout書込み失敗・不正helper入力・全OS/Python・大容量性能を未試験gapとして新設しない。

## Anti-Patterns / Scope / Prohibitions

変更4filesをscanしAST解析、TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER=0、skip decorator=0、空stub/固定結果/console-only/未接続=0。sourceにruntime桁数制限解除なし。CLIの空exclude既定、試験のcalls/values空初期化は後続の実データで埋まるためstubではない。**技術BLOCKER=0、未完成結線WARNING=0**。独立REVIEWもclean/critical0/warning0/info0（当時scope degradedの履歴を改変しない）。

公式evaluation-scopeを本verifierが再実行し `status=resolved / source=task-commits`、全9task commits、4変更files、missingOnDisk/outsideUnion/unreachable/unparsedSummariesすべて空。SUMMARY正規化後の現状態と当時reviewのdegradedを混同しない。製品diffはCLI/aggregatorだけ。旧3pipeline spyは新max段階を追加してidentity/順序を保ち、削除・期待弱化で通していない。formatters/sources/tokenizer/__init__/pyprojectは固定追加前commitとbytes一致（A/audit.json）。依存追加・install・外部基盤・GUIなし。

09-03 prohibitionはdescriptor-lessの原文を保持し、**unverified / flagged=true / verification=null**。3SUMMARYと現helpは受入済みや利用者成果実証を主張しない、という読取りは**非権威的LLM-judge所見**にすぎない。**unverified-prohibition — human review recommended**。H6の明示判断なしにgreenへ変換しない。test-tier enforcementを捏造していない。REQ-19/20/21の3 unclassified/unresolved/null/FLAGGEDも解除しない。

## Security / UI / Validation gates

- VALIDATION：validated、nyquist_compliant=true、wave_0_complete=true、coverage gap0。元のdraft/pending_creation記述は履歴であり現frontmatter/監査記録と区別する。
- SECURITY：Phase09宣言10/10 closed、blocking OPEN0。継承low T-06-04/07はnonblocking OPEN2、accepted risksなしを維持。ASVS全体認証や人の受容を宣言しない。
- UI：Python CLIのみでfrontend visual audit N/A。needs_human_review=trueのhelp/通知理解はH1/H2へ保持。画面/スクリーンショット/24点合格を創作しない。
- これらの独立hook成果物を読み、今回の実source/新規pytestとも整合を照合した。既実行hookを自分の新規hook実行として報告しない。

## Human Verification Required

構造化された未確認項目はfrontmatter H1〜H7の7件。各description/test/expected/why_humanを親のUATへ引き継ぐ。人の判定は未実施。H7は09-03-PLANのphase末尾human-check原文をexpectedへ保持し、H1〜H6との重複は人確認の再承認ではなく継承記録として扱う。

先行6VERIFICATIONは機械frontmatter passedでも、本文human_neededと非空human_verificationがある。01の割合help、02の表示順help/成果誤称、04の下限help/通知/禁止、06の人3/禁止2、07の人7/禁止3、08の人4/未分類2と継承を確認した。これらの不整合は本scope外で修正せず、人受入の解除根拠にしない。H7の詳細はそれぞれの元VERIFICATION frontmatterを正とし、継承low OPEN2も消さない。

## Gaps Summary / Verification Metadata

実装goalを阻むFAILED truth・欠落artifact・未接続link・技術BLOCKERは見つからない。技術機能は実証されたが、未解除の人確認・分類不能3件・prohibition1件・先行受入があるため、role Step9 rule2により **human_needed**。passedへ格上げしない。後続phaseへ延期してgapを隠す処理なし、修正PLAN提案不要。

covered_files/covered_digestは公式 `query verification.fingerprint <PHASE_DIR> <source/evidence-files...>` 出力をコピーした値。PLAN/SUMMARYはownerが自動包含し、report自身は除外される。手計算digestは使用していない。scratch証拠の寿命とsource freshnessを区別する。

永続repositoryの新規writeは本09-VERIFICATION.mdのみ。既存dirty REQUIREMENTS/config/state.json、untracked、承認要求/仕様/設計、製品/試験/PLAN、STATE/ROADMAP/UATは変更していない。commit・Kanban・phase.complete・次phase操作なし。親がhuman_neededを受けてUATへ永続化する責務を代行していない。

### Owner read-back / Freshness

生成後に公式 `query verification.status <PHASE_DIR>` を読み返し、exit0、`status=human_needed / route=verify-work`を確認。`--pick status`もexit0でhuman_needed。ownerはcovered fingerprintを現内容から再計算してからroutingするため、parse可能・fingerprint一致（not stale）を確認した。`git diff --check`はexit0、HEADはa56efd0のまま。人確認待ちをpassedへ書き換えていない。

_Independent verifier: Hermes / gsd-verifier_
