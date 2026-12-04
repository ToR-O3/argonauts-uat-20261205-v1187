---
phase: 02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg
verified: 2026-12-04T21:31:36Z
status: human_needed
score: 23/23 must-haves verified
covered_files: [
    ".planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-01-PLAN.md",
    ".planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-01-SUMMARY.md",
    "_bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md",
    "openspec/changes/r-eb5d076e/specs/result-ordering/spec.md",
    "pyproject.toml",
    "tests/test_aggregator.py",
    "tests/test_cli.py",
    "tests/test_formatters.py",
    "tests/test_sources.py",
    "tests/test_tokenizer.py",
    "wordfreq/__init__.py",
    "wordfreq/__main__.py",
    "wordfreq/aggregator.py",
    "wordfreq/formatters.py",
    "wordfreq/sources.py",
    "wordfreq/tokenizer.py"
  ]
covered_digest: "v4:sha256:6be00ebc355eeeabe0d81b16b3574485020330bf927af1ad8109ad117b52fa13"
behavior_unverified: 0
overrides_applied: 0
decision_coverage:
  skipped: true
  reason: workflow.context_coverage_gate is false
  honored: 0
  total: 0
  not_honored: []
flagged_assumptions:
  - id: A-02-01
    status: unresolved
    reason: REQ-07 unclassified — review manually。S04〜S07の成功で分類不能を解消しない。
  - id: A-02-02
    status: unverified
    reason: 他Python/OSのhelp・診断互換性は未検証、新保証なし。
  - id: A-02-03
    status: limited_evidence
    reason: feedback latencyは本環境の観測のみ、性能保証なし。
prohibitions:
  - id: P-02-01
    statement: 機能試験の成功を利用者の作業効率向上や誤集計削減の実証として説明しない。
    status: unverified
    flagged: true
    reason: 人による記述確認は未実施。自動試験やLLMによる読取りを人の承認に変換しない。
human_verification:
  - test: 入力ファイルなしの python3 -m wordfreq --help の英語説明だけを読む。
    expected: count/word、既定count、既定10件、頻度上位の選択と選択後の表示整列、Unicode符号位置順と非ロケール照合を区別できる。
    why_human: 必須説明要素の機械assertは、人の理解・明瞭性・受入を証明しない。PLANのhuman-checkを継承し、親Phase1のhelp受入も代行しない。
  - test: P-02-01についてhelpと成果説明を人が確認する。
    expected: 機能試験の成功を、利用者の効率向上・誤集計削減の実証と誤称していない。
    why_human: 説明上の禁止事項の判断は未承認。unverified-prohibition — human review recommended を維持する。
---

# Phase 02: 結果表示順 — 独立検証報告

**Status: human_needed（自動契約検証済み、人の承認待ち）**  
**初回検証:** 既存02-VERIFICATION.mdなし。実装者とは別のverifierとして実コード・試験・依存を全文読取り、公式gsd-verifierのgoal-backward手順を適用した。SUMMARYの完了記述だけでは合格としない。

## Phase Goal / 判定範囲

公式 `query roadmap.get-phase 02` のgoalは次のとおり（原文の末尾を勝手に修復しない）:

> wordfreq に --sort の選択肢を足す。値は count（既定。今と同じ並び）と word（単語の辞書順）の2つ。--top と一緒に指定された時は、先に今と同じ方法で上位を選んでから、その中を並べ替える。それ以外の値は arg

同queryの `success_criteria=[]`、`mode=null`。切れたgoalの要求範囲は `.planning/argonauts/r-eb5d076e-prd.md` 全文、canonical `result-ordering/spec.md` 全文、feature architectureのAD-101/102で補い、help説明と入力取得前のargparse終了2も検証した。MVP modeではない。

**スコアの意味:** PLAN frontmatterの23 truths（Dをまとめた7行＋明示edge16行）を23/23検証。REQ-05〜09の自動契約5/5、canonical Scenario25/25に実行証拠あり。これはP-02-01や英語helpの人の承認を含まない。人の確認2項目があるため、スコアが満点でも `passed` ではない。分類不能A-02-01も未解消のまま。

## Goal Achievement

### Observable Truths

下記test名は特記がなければ `tests/test_cli.py` 内。全件を本verifier自身の一度のFull実行で検証した。

| # | PLAN truth | Status | 実コード・実行証拠 |
|---|---|---|---|
| 1 | D-01 省略/countの既存順位 | VERIFIED | main:17既定count、:44既存top_words。aggregator:18の(-count,word)。test_sort_default_count_compatibilityの固定oracle。 |
| 2 | D-02/D-03 選択済みペアのみword順、件数不変 | VERIFIED | main:44→45-46、top後にだけsorted。test_sort_selected_pairs_e2e / test_sort_word_selection_boundaries。 |
| 3 | D-04 共通表示列・CLIの一か所 | VERIFIED | main:45-48、同じpairsをformat_text/format_jsonへ。依存の署名・formatter非ソートを実読。 |
| 4 | D-05 書式・空・入力失敗・全件分母 | VERIFIED | main:37-48、total_wordsは同じcounts。test_sort_percent_format_matrix / test_sort_empty_and_single / test_sort_input_errors。 |
| 5 | D-06/D-07/D-08 標準choices/default/storeと入力前解析 | VERIFIED | main:16-22、:34-38。test_sort_valid_parser_variants / test_sort_argument_errors_before_read / test_sort_help_error_precedence。 |
| 6 | D-09 help必須説明・入力なし終了0 | VERIFIED | main:18-21。test_sort_help_contractが意味要素・subprocess・Mock未readをassert。人の明瞭性は別。 |
| 7 | D-10/D-11/D-12 test-first・変更境界・保証非追加 | VERIFIED | task commitと実RED/mutationログ、実Full、base差分を照合。製品/試験は指定2pathだけ。P-02-01の人の承認は別。 |
| 8 | E-01 top=1/10/20、0/-1拒否 | VERIFIED | test_sort_default_count_compatibility、test_sort_word_selection_boundaries、test_sort_argument_errors_before_read。 |
| 9 | E-02 casefold合算、別語の分離 | VERIFIED | tokenizer:18、test_sort_default_count_compatibility / test_sort_unicode_codepoint_order。 |
| 10 | E-03 空・単語・句読点・filename必須 | VERIFIED | test_sort_empty_and_single、test_sort_argument_errors_before_readのoptions8。 |
| 11 | E-04 zebra3 alpha2 beta2順位 | VERIFIED | test_sort_default_count_compatibility:419-433の固定順位・文字列。 |
| 12 | E-05 割合の精度・非補正・全件分母 | VERIFIED | test_sort_percent_format_matrix、既存test_percent_rounding_e2e、tests/test_formatters.pyのhalf-up/非補正。 |
| 13 | E-06 tie境界alpha1 zebra2・beta除外 | VERIFIED | test_sort_word_selection_boundaries[S05-tie]。 |
| 14 | E-07 wordの空・単語・null追加なし | VERIFIED | test_sort_empty_and_single、filename必須エラー。 |
| 15 | E-08 非ASCII符号位置順・JSON escape・UTF-8失敗 | VERIFIED | test_sort_unicode_codepoint_order、test_sort_input_errors。 |
| 16 | E-09 一意キー・重複再挿入なし | VERIFIED | Counter→既存top→sorted(selected pairs)、test_sort_word_selection_boundaries / test_sort_unicode_codepoint_order。 |
| 17 | E-11 helpと既定10件・優先順 | VERIFIED | test_sort_help_contract / test_sort_help_error_precedence[S22/S23]。 |
| 18 | E-12 入力なしhelpと未read | VERIFIED | test_sort_help_contract:573-580。 |
| 19 | E-13 Unicode・非locale説明 | VERIFIED | main:19-20、test_sort_help_contract:585-586。 |
| 20 | E-14 help意味・既存percent説明 | VERIFIED | test_sort_help_contractと既存test_percent_help_contract。折返し非依存、literal %も保持。 |
| 21 | E-15 全重複値検証・最後値 | VERIFIED | test_sort_valid_parser_variants[S17]とtest_sort_argument_errors_before_read[options6]。 |
| 22 | E-16 値欠落・空等号・filename欠落 | VERIFIED | test_sort_argument_errors_before_read[options2/3/4/5/7/8]、診断文字列・streams・Mock未read。 |
| 23 | E-17 help/choices/型の到達順・範囲検査は解析後 | VERIFIED | test_sort_help_error_precedence[S22〜S25]全6variant、:669-671で診断対象も確認。 |

**Score: 23/23**。FAILED/BLOCKERなし。PRESENT_BEHAVIOR_UNVERIFIEDなし。overrideなし。偶然の前提・fixtureだけに依存した製品配線は見つからず。入力fixtureは実利用と同じローカルファイルを供給し、製品側が順序・既定値・選択を明示的に確立する。

### Required Artifacts / Three Levels

公式 `query verify.artifacts 02-01-PLAN.md`: `all_passed=true, passed=2,total=2`。

| Artifact | 存在・実体 | Wiring / data | Status |
|---|---|---|---|
| wordfreq/__main__.py | 54行。実parser・実read・選択後sort・出力。stubなし。 | `if __name__ == "__main__"`→main、実subprocessでも実行。 | VERIFIED |
| tests/test_cli.py | 685行。固定oracleと実CLI、Mock境界検証。 | run_cliが同repoのpython -m wordfreqを実行、main直接呼出しも併用。Fullで実収集・成功。 | VERIFIED |

### Key Link Verification

公式 `query verify.key-links` は3件とも `verified=false / Target not referenced in source`、exit1。これを隠さず記録する。ファイルパス文字列を探す検査だけではPython相対import・`-m`を解決できないため、下記の実import・call・振舞い証拠で各リンクを独立判定した。overrideによる免除ではない。

| From → To | 実在する接続 | Status |
|---|---|---|
| __main__.py → aggregator.py | :5 `from .aggregator import count_words, top_words, total_words`、:42-44同じcountsを実際に使用。 | WIRED |
| __main__.py → formatters.py | :6相対import、:47選択、:48同じpairsとpercent時のみtotal_count、:49 stdout。 | WIRED |
| test_cli.py → __main__.py | :15-19実subprocess、:569/:630/:656 main importと呼出し。順序・割合・parser全ケース成功。 | WIRED |

### Data-Flow Trace (Level 4)

| 値 | 実データ源と経路 | Status |
|---|---|---|
| stdoutのword/count | argv.filename → FileSource.read_text(:38、sources:19-20) → iter_tokens/casefold → Counter → top_words(-count,word) → word時だけselected pairs整列 → formatter → stdout | FLOWING |
| percent | 同じcounts → total_wordsのsum → total_count keyword → 共通整数half-up helper。選択済み件数和を分母にしない。 | FLOWING |
| 引数エラー/help | parse_args(:34)で終了、範囲検査(:35-36)もread(:38)より前。実Mockで未readを確認。 | VERIFIED |

静的な入力別return、mockから生成した正常結果、全countsからの表示用再選別、追加slice・再read・再計数・追加正規化・localeはない。

### Requirements Coverage

| Requirement | Source Plan / FR | Status | Evidence |
|---|---|---|---|
| REQ-05 | 02-01 / FR-101 | SATISFIED（自動契約） | 既定/count固定順位・書式・top境界・percent互換 |
| REQ-06 | 02-01 / FR-102 | SATISFIED（自動契約） | word順、Unicode、空、入力失敗、両形式 |
| REQ-07 | 02-01 / FR-103 | SATISFIED（自動契約） | 低頻度alpha除外、tie境界、既定10件、top過大、全件分母 |
| REQ-08 | 02-01 / FR-104 | SATISFIED（機械部分）/ NEEDS HUMAN（明瞭性） | help全説明要素、終了0、未read。人の理解は未承認 |
| REQ-09 | 02-01 / FR-105 | SATISFIED（自動契約） | 全不正値・表記・重複・診断優先順、終了2/stdout空/未read |

REQUIREMENTSのPhase02割当はこの5件のみ、PLAN requirementsと一致しorphanなし。親ファイルのPending/未チェックは進捗記録であり製品未実装の証拠とはしない。書込み権限外なので更新しない。

### Canonical 全25 Scenario → 実試験

以下はspecの見出し・入力・全argv variantと実試験本体を照合した結果。各行は今回Fullで成功した機械契約を指し、S12の人の理解を承認した意味ではない。

| ID | Scenario | 実試験 / variant | 結果 |
|---|---|---|---|
| S01 | 既定値と明示 count の一致 | test_sort_default_count_compatibility | PASS |
| S02 | 選択済みの語を昇順表示 | test_sort_word_selection_boundaries[S02] | PASS |
| S03 | 非 ASCII 文字も符号位置順に並ぶ | test_sort_unicode_codepoint_order[S03-codepoints] | PASS |
| S04 | 辞書順で早い低頻度語は選ばない | test_sort_selected_pairs_e2e、test_sort_percent_format_matrix | PASS |
| S05 | 選択境界の同頻度を従来どおり解決 | test_sort_word_selection_boundaries[S05-tie] | PASS |
| S06 | 既定10件を選んでから並べ替える | 同[S06-default-ten] | PASS |
| S07 | 件数が全語数より多い | 同[S07-top20] | PASS |
| S08 | テキストと JSON で同じ語と順序を得る | test_sort_selected_pairs_e2e[text/json] | PASS |
| S09 | 空結果の互換性 | test_sort_empty_and_single（empty×sort×format×percent） | PASS |
| S10 | 単語順で存在しないファイルを指定 | test_sort_input_errors[S10-missing]、sort3値比較 | PASS |
| S11 | 単語順で UTF-8 復号に失敗 | 同[S11-invalid-utf8] | PASS |
| S12 | ヘルプだけで順序と選択を区別できる | test_sort_help_contract（機械説明要素のみ） | PASS / 人の明瞭性待ち |
| S13 | 不正値を入力取得前に拒否 | test_sort_argument_errors_before_read[options0/1] name/COUNT | PASS |
| S14 | 値の欠落 | 同[options2] | PASS |
| S15 | ファイル名を sort の値として消費 | 同[options3] --sort input.txt | PASS |
| S16 | 許容値と同名のファイル名を消費 | 同[options4/5] word/count、filenameなし | PASS |
| S17 | 最後の有効な値を採用 | test_sort_valid_parser_variants[S17-last-count/S17-last-word] | PASS |
| S18 | 後続の有効値で不正値を隠さない | test_sort_argument_errors_before_read[options6] | PASS |
| S19 | 等号形式の有効値 | test_sort_valid_parser_variants[S19-equals-word/S19-equals-count] | PASS |
| S20 | 等号形式の空値 | test_sort_argument_errors_before_read[options7] | PASS |
| S21 | 一意な省略形 | test_sort_valid_parser_variants[S21-abbrev] | PASS |
| S22 | ヘルプが不正な sort より先 | test_sort_help_error_precedence[S22-help-first] | PASS |
| S23 | 不正な sort がヘルプより先 | 同[S23-sort-first] | PASS |
| S24 | 不正な sort と1未満の top | 同[S24-sort-range/S24-range-sort]両順 | PASS |
| S25 | 不正な sort と整数でない top | 同[S25-sort-type/S25-type-sort]両順 | PASS |

### D-01〜D-12 個別確認

| Decision | 実装との照合 |
|---|---|
| D-01 | 省略/count既定・既存top順位を維持。 |
| D-02 | 語キーのsortedのみ。casefoldは既存tokenizer一回、locale/逆順なし。 |
| D-03 | top→表示整列、10件既定とtie選択不変。 |
| D-04 | CLI一か所、共通pairs、aggregator/formatterのAPI・非ソート不変。AD-2の限定改訂内。 |
| D-05 | text/JSONの既存構造・空・改行・任意割合・入力失敗不変。 |
| D-06 | argparse choices=[count,word]、default=count、通常store、全値検証/最後値。 |
| D-07 | 全エラー/有効表記をspecどおりに検証、read前。 |
| D-08 | parse→範囲→read、help/choices/整数変換の到達順を維持。 |
| D-09 | help必須意味と未readを確認。明瞭性の人の受入は未実施。 |
| D-10 | 下記TDD履歴・全Scenario・既存回帰を確認。runtime TDD_MODE=falseを有効化したとは主張しない。 |
| D-11 | 製品/試験のbase差分は既存2pathのみ、葉/依存/親契約/新文書の製品変更なし。 |
| D-12 | 一変更内、新しい環境/容量/速度/成果数値の保証なし。P-02-01の人の記述確認は残す。 |

### Behavioral Evidence / Test Quality Audit

verifier独自実行（repo root、Fullは今回一度のみ、installなし）:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-verifier" -q
357 passed in 28.84s
exit 0
```

全Scenarioと既存tokenizer/source/aggregator/formatterの回帰を同一snapshotで検証するため、一度のFullを用いた。truthごとにFullを繰返していない。必要ケースのskip/xfailなし。以前の親の343/357件成功やauditの357件成功だけを自分の実行結果としては用いない。28.84秒は観測値であって性能保証ではない。

| Test File | Linked Req | Active | Skipped | Circular | Assertion Level | Verdict |
|---|---|---|---|---|---|---|
| tests/test_cli.py | 05〜09 | 全必要ケース実行 | なし | なし | 完全stdout/exit/stderr値比較＋実CLI＋Mock未read | PASS |
| tests/test_aggregator.py / tests/test_formatters.py | 親契約・05〜07回帰 | 実行済み | なし | なし | 不変性・固定順位・丸め・順序保存の値比較 | PASS |
| tests/test_sources.py / tests/test_tokenizer.py | 入力・正規化回帰 | 実行済み | なし | なし | 実ファイル・例外型/原因・固定token列 | PASS |

期待する選択集合・順位・割合は手書きの固定oracleであり、製品top_words/sortedを使って生成していない。一部json.dumpsは既知rowsの直列化だけで、選択や百分率のoracleではない。Mockはread禁止の観測専用で、正常経路の出力源ではない。input/worktree不変試験はtmp_path内の隔離repoを使い、実作業treeをstageしない。

反証点も照合した: (1) 全語sort→topという誤実装はS04/S05で否定、(2) 表示対象和の分母は固定33.33/50.00と復元後GREENで否定、(3) bad後wordで不正値を隠す経路はoptions6で否定。部分達成として残るのは人の明瞭性だけであり、機械試験からそこへ飛躍しない。要求範囲内の未試験エラー経路・循環期待値による偽合格は見つからなかった。stdout書込み失敗や他OS保証は親設計で範囲外。

### Test-first / RED-GREEN Evidence

git logで6 task commitsを実在確認: `1ce0f8b` test→`83906d6` 実装、`e80c160` 拡張test、`478f5ad` help/parser test→`4d6adf3` 折返し試験修正→`b501d6d` help実装。SUMMARY commitは `a6f1ffd`。

SUMMARYだけでなく `$TMPDIR/r-eb5d076e-*.log` の実assertionとexitを読取り照合した:

| Log basename | 観測した契約RED | 判定 |
|---|---|---|
| task1-red.log | 2 failed / 81 passed、test_sort_selected_pairs_e2e本体で期待0に実2、--sort未実装 | 有効なRED |
| task3-help-red.log | 1 failed / 310 passed、default: count説明欠落 | 有効なRED |
| mutation-selection-red.log | 4 failed / 8 passed、alpha,betaになり期待alpha,zebraと不一致 | 選択集合の識別力あり |
| mutation-display-red.log | 4 failed、zebra,betaと期待beta,zebra不一致 | 表示順の識別力あり |
| mutation-denominator-red.log | 6 failed、40.00/60.00と期待33.33/50.00不一致 | 全件分母の識別力あり |
| mutation-parser-red.log | 5 failed / 10 passed、選択肢撤去で期待2に実1等 | 全値検証の識別力あり |

各basenameの先頭は `r-eb5d076e-`。いずれも収集/import/setup失敗ではなくtest本体の契約assertion。Task2初回GREENをREDとは呼ばない。現在sourceはmutationなし、指定2pathのworking diffなし、今回FullもGREEN。過去のGREEN実測履歴はSUMMARYに保持されているが、本verifierが過去commitを再実行したという主張はしない。

### Anti-Patterns / Scope / Probes

- 変更2pathでTBD/FIXME/XXX/TODO/HACK/PLACEHOLDER、skip/xfailをscanし該当なし。実読でもstub/無条件固定正常結果なし。BLOCKERなし。
- `git diff --check` exit0。`git diff --name-only 9724f2f HEAD -- wordfreq tests pyproject.toml` は `tests/test_cli.py` と `wordfreq/__main__.py` のみ。9行の製品追加はsort引数/helpと選択後sortに限定。親承認文書・入力/正規化/集計/formatter/依存は製品差分なし。
- PLAN/SUMMARYに実行すべき `probe-*.sh` 宣言なし。独立probeのPASSは捏造せずN/A。pytestが実行可能な契約検証経路。
- 既存dirtyのREQUIREMENTS/ROADMAP/STATE/config/state.jsonその他を保持。stage/commit・branch切替・Kanban・公開操作なし。

### Decision Coverage

公式handlerのmessage: **Decision coverage gate disabled by config.**

`skipped=true, reason="workflow.context_coverage_gate is false", honored=0,total=0,not_honored=[]`。0/0をD決定が存在しないという意味にしない。上のD-01〜12照合はverifierの独立読取りであり、無効化された公式gateの12/12成功とは呼ばない。

### Verify-post / Independent Audit Artifacts

既に別audit担当が作成した成果物を全文読取り、その判定範囲を照合した。ここで同workflowを再実行したとは主張しない。

| Artifact / gate | 記録済み結果 | このverifierの扱い |
|---|---|---|
| 02-VALIDATION.md / validate-phase | validated、nyquist_compliant=true、wave_0_complete=true、5/5自動契約、25/25 Scenario、gap0 | 自動網羅のみ。人の承認ではない。 |
| 02-SECURITY.md / secure-phase | ASVS L1/block high、5closed、threats_open=0 | 既存accepted1を含む局所脅威registerの検証。ASVS認証とはしない。 |
| UI hook | CLI/UI-SPECなし、公式consumption gateでskip | 未評価。UIが0件合格したという主張はしない。 |
| 02-REVIEW.md | standard / clean、critical0/warning0/info0 | dispositionはcleanのためskip。 |
| drift | 親からschema block=false、codebase no-structure-md skipの実行証拠を引継ぎ | 製品差分にschema/構造文書追加なし。新たな構造検証成功とは呼ばない。 |

### Prohibitions / Assumptions — No Silent Drop

- **P-02-01: unverified/flagged=true**。読取ったhelpは説明だけで成果数値を含まず、SUMMARYも利用者成果とは区別している。ただしこれは非権威的なLLM読取り所見であり人の記述確認を代行しない。**unverified-prohibition — human review recommended**。descriptorなしのまま、存在しないcheck_*やenforcementを創作しない。kept1=authored1、raw50=routine40+canon9+kept1のPLAN来歴を保持。
- **A-02-01: unresolved/flagged**。REQ-07のunclassified分類結果を保持。機能はS04〜07で検証できても分類不能そのものは解消しない。edge17=明示16+flagged1、backstop/dismissed0を保持。
- A-02-02: 他Python/OSのhelp・診断互換は未検証。A-02-03: latencyは今回本環境の28.84秒など観測のみ。graph disabledの存在/鮮度へ依存しない。

### Human Verification Required

1. **英語helpの明瞭性（REQ-08、PLANのhuman-checkを継承）**  
   Test: 入力なし `python3 -m wordfreq --help` の説明だけを人が読む。  
   Expected: count/word・既定count/10件・頻度上位選択とその後の表示整列・Unicode非localeを区別できる。  
   Why human: 説明要素の機械assertでは理解と受入を証明できない。未実施・未承認、親Phase1の受入待ちも保持。
2. **P-02-01の説明上の禁止事項**  
   Test: helpと成果説明を人が確認する。  
   Expected: 機能試験成功を利用者の効率向上・誤集計削減の実証と誤称していない。  
   Why human: 判断上の禁止事項は人の確認が未実施。unverified/flaggedを自動GREENで消せない。

人のテストはmerge時にArgonautsが案内する。この報告で人の承認・phase完了・次工程への移行は実行しない。

### Gaps Summary / Fingerprint

実装・配線・自動試験のblocking gapは0。技術的must-have23/23の証拠は揃ったが、人の確認2項目とA-02-01のflagを残し、**statusはhuman_needed**。失敗truthがないためgaps_found用のgaps配列は作らない。roadmap.analyzeにPhase02より後のphaseなし、後続phaseへのgap先送りなし。

fingerprintは公式 `query verification.fingerprint` に製品2pathと読取り依存・試験・canonical spec/architectureをroot相対で渡し、出力のcovered_files/covered_digestをそのまま記録した。PLAN/SUMMARYはCLIが自動追加、報告自身は除外。planning-rootのREQUIREMENTS/STATE/ROADMAP/configは公式契約上inertでcoveredへ加えない（後からmutableな進捗文書を証拠として固定しない）。

任意skillのgsd-verify-work/verification-before-completionは現在パート制約で拒否されたため、許可済みgsd-execute-phase skillと指定公式gsd-verifier/referencesを使用。一行python -cを含む任意集計queryは安全hookが実行前拒否し、同じCLIをそのflagなしで再実行して成功した。設定変更・install・禁止path書込みなし。

_Verifier: Hermes（独立gsd-verifier persona）_
