# Phase 12: 最大単語長 — Research

**調査日:** 2026-12-08（実行環境 `date -Iseconds`: `2026-12-08T17:29:36+09:00`）
**Domain:** ローカルPython CLI / argparse境界 / 純粋Counter選別 / 版別回帰
**Confidence:** MEDIUM（seam判定を尊重。以下で一次コードの直接観測と設計提案を区別する）

<user_constraints>
## User Constraints (from CONTEXT.md)

出典: `12-CONTEXT.md:13-49,78-80`。以下は原文転記。

<!-- DATA_1b2fc32a_START -->
## Implementation Decisions

### D-01 正規化後の包含上限
`--max-length N` は現行字句抽出・casefold後のUnicodeコードポイント数で `len(word) <= N` を残す。境界一致を残し、元回数と抽出・正規化を維持する。NFC・書記素・バイト判定を加えない。

### D-02 省略互換と純粋API
省略時はNoneで上限なし。`filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` はNoneでも空でも独立した新Counterを返し入力を変えない。既存filter_by_length、count_words、top_wordsのAPIを変更しない。

### D-03 完全名と既存文法
完全名 `--max-length N` / `--max-length=N` のみ。`--max-l`、`--max-len=2`、`--max` を拒否。既存の完全名限定min-count/max-count/min-length、その他の省略形 `--t --f --p --s --e`、未知引数・実オプション・`--` の分類を維持する。allow_abbrev全体無効化・負数判定一括緩和は禁止。

### D-04 整数変換・反復
Python十進int規則（Unicode十進数字、前後空白、符号、数字間の単一下線）。小数・指数・十六進・桁数超過・欠落は入力前の終了2、stdout空。全反復値を変換し最後だけ下限検査。途中のabcは救済しないが0の後の2は成功。`--max-length -1_0` と `--max-length=-1_0` はPython3.12/3.14とも整数-10として受理し、途中なら後続2を採用、最後なら下限診断。局所的な最大長値境界の分類だけを追加する。独自上限・変換桁数制限解除は禁止。

### D-05 検査・helpの優先順
解析失敗は範囲検査前。解析後はtop→min-count→min-length→指定時max-count→指定時max-length。最大長1未満は `--max-length must be >= 1` をstderr、stdout空、終了2で入力前に通知。0と-1を両Python版で必須試験し、-1_0や値欠落で代用しない。help処理時は後続変換・必須ファイル・全下限・入力前に終了0、先行変換失敗/欠落は終了2でhelpを出さない。両順序を両版で試験する。

### D-06 共通pipeline
計数→指定語除外→percent指定時のみ除外後総数取得→最小回数→最大回数→最小長→最大長→頻度top→表示sort→共通formatterを各一度接続。各条件はAND。最大長省略もNoneで同経路。最大長が最小長未満でも引数エラー・補正・早期空終了にせず入力を取得/復号する。topの既定10・頻度降順/同頻度Unicode語順を維持し、条件外で補充しない。sortは選択済みの表示だけ。

### D-07 割合と出力
分母は指定語除外後、全回数/長さ選別とtop前の総回数。half-up小数2桁、textの%列、JSONの%なし文字列、構造・順序を維持。formatterへ最大長引数/独自選別を追加しない。空textは0バイト、JSONは `[]\n`、stderr空、終了0。NaN・仮行・ゼロ除算なし。有効引数で入力/UTF-8失敗はstdout空、stderr通知、終了1、上下限逆転でも隠さない。

### D-08 help
ファイル名なしのhelpはstdout、stderr空、終了0。`--max-length N` の用途、整数1以上、casefold後Unicodeコードポイント数、境界一致を残す、省略時上限なし、完全名限定を説明し既存help契約を維持。

### D-09 全シナリオ・独立照合
PRD同梱の変更仕様の全Scenarioを具体的な語・回数・順序・割合・改行・stdout/stderr・終了コードへ対応付ける。境界、ßのcasefold、éと結合文字、整数表記/桁数上限、反復、完全名/省略形/終端、複合エラー、上下限、除外/回数AND、top/sort、割合、空、入力失敗、helpを落とさない。追加前コードと最大長省略時の両形式・既存引数の一致を比較しhelp/usage追加以外の差を許さない。Python3.12/3.14で0/-1、-1_0単独/反復/両指定形式、helpと下限/変換/欠落の両順序を実行する。

### D-10 既存試験と故障検出
既存配線identity・呼出し順試験を最大長込みへ移し、旧配線文字列依存の変異試験の注入点を更新し同じ試験の故障検出/復元成功を維持。削除・skip・期待値弱化は禁止。既存全試験を実行。境界一致除外、casefold前判定、top後除外、sort選択集合変更、最大長後分母、ゼロ正常扱い、省略時有限上限、help欠落の8故障を検出する具体期待値を置く。

### D-11 既存契約と受入境界
親AD-1〜11とfeature AD-301〜304を継承。CLIが副作用/配線、aggregatorが非破壊選別を所有し葉同士/葉からCLIの依存禁止。標準ライブラリ・ローカル同期単一プロセス・呼出し単位状態・入力読取りのみ。新依存、DB、ネットワーク、provider、保存、認証、監視を加えない。先行human_needed・未分類仮定・禁止flag・未確認事項を保持し、試験成功を人承認/利用成果にしない。歴史的仕様の省略形/sort/percent未導入記述へ戻さない。

### Claude's Discretion
AD-303の局所parser hook、内部変数、試験配置・小さなtask分割は実装詳細。ただし上記固定契約を再選択しない。標準のtracer-first、reversibility gatesを有効とする。

## Deferred Ideas
書記素・追加正規化・語分割変更、入力経路/出力形式/他フィルタ追加、大容量/性能目標、配布/リリース/全OS・Python保証、CI基盤、stdout失敗追加保証・公開API防御は範囲外。親PRDの最大長Non-goalの更新は後続製品文書工程へ。先行人確認は解除しない。
<!-- DATA_1b2fc32a_END -->
</user_constraints>

## Summary

[VERIFIED: `wordfreq/__main__.py:38-73,124-153`; feature architecture:50-96] 追加箇所はCLIとaggregator、およびその試験。現行は `length_filtered_counts = filter_by_length(maximum_filtered_counts, args.min_length)` の直後に `pairs = top_words(length_filtered_counts, args.top)` がある。ここへ常時接続の最大長段階を入れ、parserでは既存除外値hookと独立した「最大長の次の値」状態だけを追加する。`filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` は確定APIであり、現時点の製品には未実装。

[VERIFIED: 本調査の両版実行] 本体・tracked試験を変更せず、既存全suiteはPython `3.12.15` / pytest `9.0.3`で `4265 passed, 10 subtests passed in 250.16s`、Python `3.14.9` / pytest `9.2.0`で `4265 passed, 10 subtests passed in 341.53s`。これは追加前baselineであり、新機能合格ではない。小さい既存関連試験は両版とも30秒以内、全回帰は30秒を超える。Nyquist待時間の問題を試験削減で隠さない。

**Primary recommendation（設計提案）:** 包含上限の両形式tracerから始め、同じ変更で既存identity/旧mutation anchorを移行する。その後にparserの版差、help/併用、固定baseline比較と8故障検出を拡張する。公開API追加は戻せるコード変更だが、保存・配布・承認変更へ拡張しない。

## Architectural Responsibility Map

[VERIFIED: feature architecture:28,36-46,54-60,90-96; 親architecture:78-118] 原文の責務は「CLI配線、葉同士・葉からCLIへの依存禁止」「入力読取りのみ」「共通pairs」「top後だけCLIで表示整列」。Web tierを架空に追加しない。

| Capability | Primary Tier | Secondary Tier | 根拠と実装接点 |
|---|---|---|---|
| 最大長の値分類・型変換・下限・help | ローカルCLI shell | argparse | CLIが解析と終了を所有。既存 `WordfreqParser` / `build_parser` / `main` を拡張 |
| 正規化後の包含上限・独立コピー | functional core / aggregator | — | `filter_max_length` を追加。入出力・終了・再casefoldを持たない |
| 字句抽出・casefold | tokenizer（既存維持） | — | `return (token.casefold() for token in tokenizer(text))` (`wordfreq/tokenizer.py:19-23`) |
| 読取り・UTF-8失敗 | sources（既存維持） | CLI | `open(self._path, "r", encoding="utf-8")`、`except (OSError, UnicodeDecodeError)` (`wordfreq/sources.py:17-22`) |
| 除外後分母・各選別・top後sort | CLI配線 | aggregator | formatterへ最大長を渡さない |
| text/JSON/half-up | formatters（既存維持） | CLI | `total_count: int | None = None`、`json.dumps(items, ensure_ascii=True) + "\n"` (`wordfreq/formatters.py:5-29`) |
| 機能・互換性・故障検出証拠 | tests | 同版subprocess / Git固定object | `sys.executable` と隔離コピー、同selectorのRED/復元GREEN |

<phase_requirements>
## Phase Requirements

[VERIFIED: `.planning/REQUIREMENTS.md:33-35,62-64`; 統合PRD:57-67] 割当は `REQ-22 | Phase 12 | Pending`、`REQ-23 | Phase 12 | Pending`、`REQ-24 | Phase 12 | Pending`。説明は以下の原文能力に対応する。

| ID | Description | Research Support |
|---|---|---|
| REQ-22 | `r-637e51ee/FR-301` — 「CLI利用者は `--max-length N` で結果に残す単語の最大長を指定できる」 | 純粋API・局所parser hook・共通pipeline、S01〜25/27〜30 |
| REQ-23 | `r-637e51ee/FR-302` — 「CLI利用者は `--help` で最大単語長の指定方法を確認できる」 | help意味要素・幅・先行解析順、S26〜29 |
| REQ-24 | `r-637e51ee/FR-303` — 「開発担当者は最大単語長と既存機能の互換性を確認する自動試験を実行できる」 | 全31 Scenario台帳、両版の独立固定oracle、既存試験移行、8故障と全回帰 |
</phase_requirements>

## Project Constraints (from HERMES.md)

[VERIFIED: read_fileによる存在照会 / 本調査] ルート `HERMES.md` とconfigが指す `./.hermes/HERMES.md` はともに `File not found`。`.hermes/skills/` と `.agents/skills/` はdirectory存在検査で両方なし。`query agent-skills gsd-phase-researcher --skills-only` は空出力、追加のproject skill指示は得られなかった。未読規則を推測して追加しない。

[VERIFIED: `.planning/config.json:3,21-55`; `.planning/ROADMAP.md:123-131`; `.planning/STATE.md:55-78`] 設定値は `"commit_docs": true`、`"nyquist_validation": true`、`"auto_advance": false`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。Phase12は `Depends on: Phase 9` / `Plans: 0 plans`。STATEの `current_phase: 09` / `All phases complete` は先行時点の記録でありPhase12受入ではない。本調査でSTATE/requirements/boardを更新しない。

## Standard Stack

| Library / tool | 観測Version | 用途 | 根拠 |
|---|---|---|---|
| Python標準ライブラリ | `3.12.15` / `3.14.9` | argparse、re、Counter、JSON | 両指定runnerの実行結果。版別保証は観測したこの環境に限定 |
| wordfreq | `0.1.0` | 既存CLI製品 | [VERIFIED: `pyproject.toml:5-8`] `name = "wordfreq"`, `version = "0.1.0"`, `dependencies = []` |
| pytest（既存devのみ） | `9.0.3` / `9.2.0` | pytest + unittest + subtests、実CLI、隔離変異 | 両版 `-m pytest --version` とfull実行。宣言 [VERIFIED: `pyproject.toml:10-11`] `dev = ["pytest"]` |
| setuptools（既存buildのみ） | 宣言 `setuptools>=61` | 現行build backend | [VERIFIED: `pyproject.toml:1-3`] `requires = ["setuptools>=61"]`, `build-backend = "setuptools.build_meta"`。本調査はbuild版を測定していない |

**Installation:** 不要。新依存・版固定・build変更を行わない。最新packageの導入調査ではないためregistry最新版/公開日は非適用。依存宣言の欠落からPython対応範囲を推定せず、両版の実行結果のみを採用する。

## Package Legitimacy Audit

[VERIFIED: feature architecture:100-112] 「新依存・版固定を追加しない」「依存宣言・ビルド方式・既存入力/出力形式は変更しない」。インストール対象なし、package gateは非適用。未確認packageを推奨しない。後続でinstallが必要になった場合はこの範囲から外れるため停止・再確認する。

## Research Protocol / Confidence

[VERIFIED: 本調査seam出力] `query init.phase-op 12` は `"phase_found": true`, `"has_research": false`, `"has_context": true`, `"commit_docs": true`。`graphify status` は `"disabled": true`。graphを有効化して設定を書き換えない。

[VERIFIED: 本調査seam出力] `.planning/tmp/phase12-research-plan-input.json` でPython公式argparse/intのscrape質問を作成し `query research-plan --input ...` を実行。返却providerは `"jina"`、keyは `ebd3a7a88da680e2b1fc5e24e0418ee442109f9e8b7230a23c39e9f9ec8ef0a2` と `d0a13e77a81297d57517c7b8953b384752743194ecd352b80f624732e33dd019`。このsubagentのtool catalogにはjina/Context7がなく、`command -v ctx7` も出力なし。新installせず、標準のweb_search + web_extractで公式URLを照合した。検索が返した `/3` 文書は追従版なので、機能判断は取得した `/3.12` / `/3.14` とインストール実体を優先。

[VERIFIED: `research-provider.cjs:20-36,46-67` とseam実行] `query classify-confidence --provider websearch --verified` の返却は `"confidence": "MEDIUM"`。`--provider webfetch --verified` は `"LOW"`、context7も本環境では `"MEDIUM"`。不使用providerを使用済みと呼んだり、package legitimacy `OK` を捏造してHIGHに昇格しない。公式ページ＋実機照合をMEDIUMで記載し、repoの直接観測を `[VERIFIED: path:lines]` として区別。2 digestは `research-store put ... --source web --provider websearch --confidence MEDIUM --kind docs` でcacheへ保存済み（commit対象外）。

## Architecture Patterns

### 共通データフロー（確定契約の図示）

[VERIFIED: feature architecture:54-60,70-90] API原文は `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]`、条件原文は `len(word) <= maximum`。`None` も新Counter。

```text
argv → parser ── help処理 → stdout / exit0
           ├─ 解析失敗 → stderr / exit2
           └─ 全解析成功 → top/min-count/min-length/max-count/max-length下限
                              ├─ 不正 → stderr / exit2
                              └─ UTF-8読取 ── 失敗 → stderr / exit1
                                   ↓
                       抽出・casefold → 計数 → 指定語除外
                                                ├─ percent時だけ全件総数 ───┐
                                                ↓                         │
                              最小回数 → 最大回数 → 最小長 → 最大長         │
                                                ↓                         │
                                         頻度top → 表示sort → 共通formatter ←┘
                                                                ↓
                                                         stdout / exit0
```

### parserの正確な既存接点

- [VERIFIED: `wordfreq/__main__.py:13-27,95-107`] 最小/最大回数は `r"[0-9]+|-[0-9]+"` の全体一致、最大回数だけ桁数原因を `"integer conversion digit limit exceeded"` で包む。最小長は `"--min-length", type=int, default=1, metavar="N"`。最大長は **type=int** の系統を使い、回数用converterを再利用しない。
- [VERIFIED: 同:41-69] 既存 `_pending_exclusion` はparse開始で `False`、finallyで元値復元。`_parse_optional` は先に親分類を取得し、除外actionの「explicit is None」のときだけ次の値を局所制限する。既存mutation anchor `if pending and arg_string.startswith("-") and (` を保存する実装が移行コストを抑える。
- [VERIFIED: 同:71-73] 完全名限定集合は `{"--min-count", "--min-length", "--max-count"}`。ここへ `"--max-length"` を追加する。完全名は親 `_parse_optional` の直接lookupで解決されるため、その後のprefix候補除去だけで他の省略形を保てる。
- [VERIFIED: 同:124-140] `args = parser.parse_args(argv)` の後に `--top must be >= 1` → `--min-count must be >= 1` → `--min-length must be >= 1` → `--max-count must be >= 1` の順。この後に指定時だけ `--max-length must be >= 1`。この順序と必須filenameの検査をargv事前検査に移さない。

### Python3.12/3.14の負数差と局所hook

[VERIFIED: `/usr/lib64/python3.12/argparse.py:1412-1417,2320-2364`; `/home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/lib/python3.14/argparse.py:1464-1469,2434-2478`] matcher原文は3.12が `_re.compile(r'^-\d+$|^-\d*\.\d+$')`、3.14が `_re.compile(r'-\.?\d')`。両実体とも候補は `[(action, arg_string, None, None)]` / `[(action, option_string, sep, explicit_arg)]`、未知は `[(None, arg_string, None, None)]`。一般的な「3.12は3要素tuple」という想定をこの環境へ持ち込まない。

[VERIFIED: `.planning/tmp/phase12_probe.py:27-75` の両版実行] 製品を変更せず `build_parser()` に `--max-length` を `type=int,default=None` だけ追加したunhooked試行は、3.12で `wordfreq: error: argument --max-length: expected one argument` / exit2、3.14で `max_length: 2` / parse成功。原因はintではなく、その前のtoken分類。

**推奨設計（scratchで実行したparser-only prototype、製品実装ではない）:**

1. 既存除外状態を残し、別のpending状態をparse単位でreset/restoreする。
2. 親 `_parse_optional` の分類は必ず先に呼ぶ。最大長action identityかつ等号なしの場合だけ「次の1 token」をpendingにする。
3. pending値が先頭 `-`、かつ実action/曖昧候補ではない場合に限り、十進負整数候補を `None`（値）へ分類する。scratchでは `re.fullmatch(r'-\d(?:_?\d)*\s*', token)` を使用。これは分類補助であり、最終の整数変換・桁数判定はintに任せる。
4. 未知 `--unknown`、実option `--top`、`--help`、終端 `--` を値化しない。等号指定の次tokenへpendingを漏らさない。全体matcherの置換やargv全体の等号連結は行わない。
5. helpはargparseのactionに任せ、全argvを先にintへ変換しない。型変換成功後の下限だけmainに置く。

実測（同じparserを反復再利用、両版同じ結果。あくまでparse結果）:

| 入力抜粋 | 実測結果 |
|---|---|
| `--max-length -1_0 --max-length 2` / `--max-length=-1_0 --max-length 2` | `max_length: 2` |
| `--max-length -1_0` / `--max-length=-1_0` | `max_length: -10`（下限通知はmain未接続なので未実証） |
| `--max-length ２` / `' 2 '` / `+2` / `0_2` | `max_length: 2` |
| `--max-length 0 --help` / `--help --max-length 0` | help stdout、stderr空、exit0 |
| `--help --max-length abc` / `--help --max-length` | help stdout、stderr空、exit0 |
| `--max-length abc --help` | `argument --max-length: invalid int value: 'abc'`、stdout空、exit2 |
| `--max-length --help` | `argument --max-length: expected one argument`、stdout空、exit2 |
| `--max-length --unknown` / `--max-length --top 2` | 最大長の値欠落、exit2 |
| `--max-l 2` / `--max-len=2` / `--max 2` | `unrecognized arguments`、exit2 |
| `--max-length 4 -- -filename` | `filename: -filename`, `max_length: 4` |
| `--exclude -５` | 除外値欠落exit2を保持 |
| `--top -５` | `top: -5` を保持（mainならtop下限） |
| `--max-length=-1_0 -1_0` | 余分な `-1_0` は `unrecognized arguments` |

[VERIFIED: 同probe:67-69の実行] `--min-length -1_0` は3.12で値欠落、3.14で `min_length: -10` のまま。この既存版差まで統一するのは範囲外。`--max-length 2` が前置されても同じ版別挙動だった。

**限界:** このprototypeはparser境界の実現可能性検証であり、本番クラスの全面回帰・桁数超過・最大長下限・入出力pipelineの新機能試験ではない。後続でproduction hookへ適用し、両版の本番CLI/direct main試験を必ず作る。private APIの将来互換性は保証しない。

## Test / Mutation Migration Points

[VERIFIED: `tests/test_cli.py:320-419,649-739,2621-2736`] 次の既存試験は値が同じでもCounter identityが変わるため、最大長省略時にも移行が必要。

| 既存試験（原文識別子） | 移行内容（設計提案） |
|---|---|
| `test_max_count_pipeline` | expected/originals/predecessors/call listへ最大長を追加。`"top_words": "filter_by_length"` を新段階へ。Noneでも新Counter、各段一回、percent時だけ除外後total、formatter一種を維持 |
| `test_exclude_pipeline` | 同じidentity/call順への段追加。除外後分母と出力oracleは変えない |
| `test_min_length_full_pipeline` | `assert counts is values["by-length"]` のtop入力を新Counterに接続。top内部と末尾の2つのcalls assertion両方を更新。Noneでも入力不変を検査 |

[VERIFIED: `tests/test_cli.py:145-179,742-753`] 旧注入原文 `pairs = top_words(length_filtered_counts, args.top)` が複数のmutation定義にある。製品を新変数へ配線したときの要更新箇所は以下。

| 変異 | 現在のanchor / 意図 | 維持する検出先 |
|---|---|---|
| `test_max_count_mutations` の `M2` | 最大回数→最小長→topの3行blockをtop後最大回数へ動かす | `test_max_count_composition`, `S24-filter-before-top` |
| 同 `M4` | 旧top行を全候補word順選択へ置換 | `test_max_count_composition`, `S25-top-before-word` |
| `test_exclude_integration_mutations` の `word-first` | 同じ旧top行 | `test_exclude_integration` |

[VERIFIED: `tests/test_cli.py:89-142,756-784,1215-1258`] 変異は `assert old != new and original.count(old) == 1`、AST正常、子終了1、JUnit failureあり/errorなし/skipなし、対象AssertionError、復元同selectorの終了0を維持する。旧anchor未発見で失敗しただけを「故障検出」と数えない。既存parser mutationは `runtime-exclusion` → `test_exclude_parser`、`global-negative` → `test_exclude_legacy_parser_boundaries`、`help-hyphens` → `test_exclude_help` のまま。局所hook追加でそのanchorを壊さない。

[VERIFIED: `tests/test_cli.py:14-29,56-86`] 既存最大回数baselineは `d1dca5c0a6d6c62fd1157b0b00c3993666a080e1` 固定、許可sourceは `("__init__.py", "__main__.py", "aggregator.py", "formatters.py", "sources.py", "tokenizer.py")`。これは最大回数追加前なので、最大長省略互換の比較にはそのまま転用しない。

**設計提案:** 今回の追加前固定baselineには調査時HEAD `01868c4398b998b50a87d174fffe99bd16ca996e` をpinする（`git rev-parse HEAD` / `git cat-file -t` は `commit` を返した）。同じ6sourceだけを `git show <固定hash>:wordfreq/...` でscratchへ復元し、新しいtest専用fixtureを作る。既存fixtureのhashを置換して過去検証を壊さない。最大回数指定を含む既存選択肢・両形式・Unicode/空・診断まで比較し、usage/help以外の差を許さない。巨大な直積をquickに入れずwave-terminalへ置く。直積件数と行数は計画時にprogrammatically数える。

## 全Scenario → 検証台帳

[VERIFIED: `openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md:14-187`] `.planning/tmp/phase12_audit.py` の実行結果は `SCENARIOS 31`。以下のS番号は**本調査が付与した台帳ID（仕様に既存のIDではない）**。すべて後続試験へ対応付け、存在だけで合格としない。表の終了・改行に加えて全正常例はstderr空/exit0、不正引数はstdout空/exit2を明示assertする。

| 台帳 | 仕様行 | 固定oracle / 検証内容 |
|---|---|---|
| S01 | 14-16 | `a bb ccc bb`, max2 → `2\tbb\n1\ta\n`。両形式 |
| S02 | 18-20 | `ß s SS`, max1 → `1\ts\n`。ss2を残さない |
| S03 | 22-24 | `é e\u0301`, max1 → e1,é1の順。JSON ASCII escapeも確認 |
| S04 | 31-33 | `longword longword a`, 省略 → `2\tlongword\n1\ta\n` / 指定JSON＋改行 |
| S05 | 35-37 | 最大長なしの既存全選択肢を固定追加前コードと両形式比較 |
| S06 | 44-46 | `--max-l 2`, `--max-len=2`, `--max 2` を入力前拒否 |
| S07 | 48-50 | `a a b`、既存 `--t 1 --f json --p --s word --e absent` + max1 → `[{"word": "a", "count": 2, "percent": "66.67"}]\n` |
| S08 | 52-54 | min-c/max-c/min-l拒否と `--max-length 4 -- -filename` / pear → `1\tpear\n` |
| S09 | 61-63 | `２`, `' 2 '`, `+2`, `0_2` → `1\ta\n1\tbb\n` |
| S10 | 65-67 | 0→2反復は上限2成功 |
| S11 | 69-71 | abc→2の救済禁止、2.5/2e0/0x2/欠落をread前拒否 |
| S12 | 73-75 | 両版/両形式指定の-1_0→2 → `1\ta\n1\tbb\n` |
| S13 | 77-79 | 両版/両指定形式の最後-1_0 → `--max-length must be >= 1`、read0 |
| S14 | 81-84 | 実 `sys.get_int_max_str_digits()` が有限なら上限超過数字列で変換エラー、Tracebackなし、設定不変 |
| S15 | 91-93 | 有効/不存在file × 0/-1、正常空ではなく下限診断 |
| S16 | 95-97 | 2→0反復は下限診断 |
| S17 | 99-101 | max-count0+max-length0は最大回数診断、top0+max-length abcは最大長解析診断だけ |
| S18 | 108-110 | 全AND例でcc2,ddd2だけ、この順。exclude BB、min/max count2、min length2/max3 |
| S19 | 112-114 | min3/max2の有効入力 → text0バイト / `[]\n` |
| S20 | 121-123 | `long long long z z b b a`, max1/top2 → b2,z2。long/aで補充しない |
| S21 | 125-127 | `long long long long z z z b b a`, max1/top2/word → b2,z3。aなし |
| S22 | 134-136 | 除外THE後の分母6 → `2\tbb\t33.33%\n` / `[{"word": "bb", "count": 2, "percent": "33.33"}]\n` |
| S23 | 143-145 | `a bb bb ccc`, max2 → `2\tbb\n1\ta\n` / 固定JSON＋改行 |
| S24 | 147-149 | 空/記号/全語上限超過/全除外/逆転 × 両形式 × percent有無。text空、`[]\n`、NaN/仮行なし |
| S25 | 151-153 | min3/max2でも不存在/不正UTF-8を隠さずstdout空/通知/exit1、入力不変 |
| S26 | 160-162 | filenameなしhelp、6説明要素＋既存help保持、read0。幅20/40/80も継承 |
| S27 | 164-166 | 両版、helpとmax0の両順序はhelp/exit0 |
| S28 | 168-170 | 両版、help→abcはhelp0、abc→helpは解析2 |
| S29 | 172-174 | 両版、help→欠落はhelp0、欠落→helpは値欠落2 |
| S30 | 181-183 | 両版の0/-1を明示下限試験。-1_0で代用しない |
| S31 | 185-187 | 以下の8故障検出・形式/語/回数/順/割合/改行/stderr/exit照合 |

追加の配線oracleとして、最大長未指定/明示、percent有無、両形式をspyで確認する。大きい有効整数に製品独自上限を付けないこと、既定top10、No-refillも要求本文（同spec:58,118）から試験へ展開する。

### 指定8故障の検出根拠（計画へ必須）

[VERIFIED: 同spec:185-187; feature architecture:96] 原文の故障群は「境界一致除外、casefold前判定、top後除外、選択集合変更、最大長後分母、ゼロ正常扱い、省略時有限上限、help欠落」。以下は実装時の故障注入案で、研究時に新機能へ注入済みではない。

| 故障 | 検出oracle |
|---|---|
| `<=` を `<` | S01のbb2が必要 |
| casefold前に長さ判定 | S02はs1のみ。ß由来ssを残すと不一致 |
| top後に最大長 | S20のb2,z2両方が必要 |
| 全候補word順からtop | S21のa不在・b2,z3が必要 |
| 最大長後に分母計算 | S22は33.33であり100.00ではない |
| 0を正常空扱い | S15/S30の下限文字列、exit2、read0 |
| 省略を有限上限 | S04のlongword2と固定baseline比較。注入した有限値より長い語を用意 |
| helpから追加説明を除去 | S26の最大長option説明部分だけを取り出して6意味を照合。usageにtokenがあるだけでは通さない |

## Don't Hand-Roll

| 問題 | 作らないもの | 採用する既存方式 / 根拠 |
|---|---|---|
| 整数変換 | 独自数値parser、base0変換、制限解除 | `type=int`。[CITED: https://docs.python.org/3.12/library/functions.html#int] Unicode十進数字/空白/単一下線、桁数超過ValueError |
| 完全名限定 | `allow_abbrev=False` の全体設定 | 現行 `_get_option_tuples` の対象集合だけ拡張 [VERIFIED: `wordfreq/__main__.py:71-73`] |
| 負数の版差 | 全argv書換え、全体 `_negative_number_matcher` 変更 | action限定hook。既存除外のASCII負数境界を保存 |
| Unicode長 | grapheme/NFC/UTF-8 byte数 | 正規化済みキーの `len(word)` [VERIFIED: feature architecture:54] |
| 割合丸め・JSON | 新formatter/float丸め/形式別最大長 | 既存 `divmod(count * 10000, total_count)` / 共通serializer [VERIFIED: `wordfreq/formatters.py:5-29`] |
| 回帰・変異証拠 | 生成した製品出力を期待値に使う、起動エラーを検出扱い | 固定仕様rows/追加前Git object / 同版子pytestとJUnit failure [VERIFIED: `tests/test_cli.py:56-142,2456-2473`] |

## Common Pitfalls

1. **type=intだけで済ませる:** 3.12は空白区切り-1_0をintへ渡さない。上のunhooked失敗を再現してから局所hookを適用する。
2. **parse時に全下限を調べる:** 0→2反復や0→helpを壊す。int変換とparse完了後の最終値検査を分離する。[VERIFIED: 変更spec:58,88,157-174]
3. **最大長の等号後にもpendingを立てる:** 次の未知token/他optionへ作用が漏れる。explicitなし・action identityだけを対象にする。[VERIFIED: probe:45-70]
4. **`super()`を飛ばす:** 実option/help/曖昧候補を値として誤消費する。既存 `_parse_optional` の除外制約も通す。[VERIFIED: 現CLI:49-69]
5. **Noneは入力をそのまま返す:** 値は等しくてもidentity契約違反。省略時にも新Counterを返し既存spyを新経路へ移す。[VERIFIED: feature architecture:54,96]
6. **逆転条件で入力を省く:** 不存在/不正UTF-8を正常空に隠す。read→選別で空を作る。[VERIFIED: 変更spec:112-114,151-153]
7. **既存mutationだけanchor不一致になる:** 固定文字列の一致数assertを更新し、意図したAssertionError/復元を同nodeで実証する。parser mutationの3 targetも維持する。[VERIFIED: `tests/test_cli.py:104-140,1236-1258`]
8. **quick名で全回帰を実行:** 実測250/341秒。quickで局所 feedback、waveで全回帰を分離し30秒超を明示する。[VERIFIED: 本調査実行]
9. **古い仕様を現在の方針として復活:** minimum-word-lengthの旧prefix受理やsort/percent未導入は戻さない。[VERIFIED: 親architecture:235-241; 統合PRD:95]

## Code Examples

以下は**後続実装の設計例**。実コードの実装済み宣言ではない。確定署名・条件・Noneは [VERIFIED: feature architecture:54] の原文 `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` / `len(word) <= maximum` に基づく。

```python
def filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]:
    return Counter({word: count for word, count in counts.items()
                    if maximum is None or len(word) <= maximum})
```

最大長は既存最小長結果を受ける新変数へ接続し、topにはその新Counterを渡す。既存 `count_words` / `filter_by_length` / `top_words` の署名、formatterの `total_count` 以外の引数を変えない。[VERIFIED: feature architecture:54-60; `wordfreq/__main__.py:141-151`]

parser分類補助の実測例は上記probeの `re.fullmatch(r'-\d(?:_?\d)*\s*', token)`。最終converterはintのままにする。これは製品へコピーする完成patchではなく、既存 `_pending_exclusion` と合成して試験する局所設計の証拠である。新たな内部変数名は契約ではない。

## Runtime State Inventory

本機能は永続状態移行ではないが、既存試験配線・mutation anchorの移行を含むため5区分を明示する。[VERIFIED: 親architecture:96-100; feature architecture:112; `sources.py:17-22`; `pyproject.toml:1-14`]

| Category | Items Found | Action Required |
|---|---|---|
| Stored data | 製品は「集計状態の寿命は一回の呼出し」「永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない」 | データ移行なし。入力ファイルは読取りのみ |
| Live service config | 同契約により外部サービス追加なし | サービス設定移行なし。ホスト全サービスを監査したという主張ではない |
| OS-registered state | 配備はローカルpackage / `python3 -m wordfreq`、OS登録を変更する要求なし | 登録変更なし。OS全登録の不存在を主張しない |
| Secrets/env vars | 新secretなし。試験runnerの既存 `PYTHONPATH` / scratchの `TMPDIR` を引き継ぐ | env名変更なし、3.12のpytest pathを消さない |
| Build artifacts | 既存 `setuptools.build_meta` とpackages `['wordfreq']`（宣言は `packages = ["wordfreq"]`）を維持 | 再install/build変更なし。固定baseline/変異コピーだけscratchへ |

## Environment Availability

[VERIFIED: 本調査のrunner実行 / probe:13-18] 以下はユーザー指定pathを実際に起動した観測値。シェルの裸 `python3` を代替にしない。

| Dependency | Required By | Available | Version / exact condition | Fallback |
|---|---|---|---|---|
| `/usr/bin/python3` | 指定3.12検証 | ✓ | `Python 3.12.15`、`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages` でpytest `9.0.3` | 不要 |
| `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3` | 指定3.14検証 | ✓ | `Python 3.14.9`、pytest `9.2.0` | 不要 |
| Git | 固定追加前source | ✓ | `git cat-file -t 01868c4398b998b50a87d174fffe99bd16ca996e` → `commit` | object不在ならfail、HEADへフォールバックしない |
| 十進整数変換上限 | 桁数超過試験 | ✓ | 両版 `sys.get_int_max_str_digits()` → `4300` | 制限無効環境は前提差として記録し、制限解除しない |
| Node/GSD seam | research-plan/confidence/commit | ✓ | `query init.phase-op 12` / research-plan実行成功。Node版は未測定 | 不要 |
| Context7 / ctx7 / jina | docs取得 | このtool surfaceに無し / ctx7コマンド無し | 公式web_extract＋web_searchを使用済み | 新installしない |

**Missing blocking dependencies:** 本フェーズ実装・試験用には観測なし。外部DB/network providerは要求しない。

## Validation Architecture

### Test Framework / 実測baseline

[VERIFIED: `pyproject.toml:10-11`; `tests/test_cli.py:1-11,109-119`; 本調査実行] 既存pytest / unittestで十分。新framework/config依存は不要。`tmp_path` / `tmp_path_factory` の出力先は必ず `TMPDIR` 内のbasetempへ固定する。変異子processも既存の `sys.executable` を保持する。

以下は**このworkspaceをcwd**とした実行可能command。共通設定は例示値でなく上記実測runnerをそのまま指定する。

```bash
P312=/usr/bin/python3
P314=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3
```

**Quick Q1（既存純粋core＋配線＋parser/help、今回実行済み）:**

```bash
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-quick-312" tests/test_aggregator.py tests/test_cli.py::test_max_count_pipeline tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_min_length_help_error_order tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_count_help_contract
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-quick-314" tests/test_aggregator.py tests/test_cli.py::test_max_count_pipeline tests/test_cli.py::test_exclude_pipeline tests/test_cli.py::test_min_length_full_pipeline tests/test_cli.py::test_min_length_help_error_order tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_count_help_contract
```

実測は順に `35 passed, 4 subtests passed in 1.38s` / `35 passed, 4 subtests passed in 1.48s`、両exit0。新最大長test未追加のためREQ-22〜24全体をカバー済みとは言わない。

**Quick Q2（旧注入点・parser mutation維持、今回実行済み）:**

```bash
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-mut-312" tests/test_cli.py::test_max_count_mutations tests/test_cli.py::test_exclude_integration_mutations tests/test_cli.py::test_exclude_parser_mutations
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-mut-314" tests/test_cli.py::test_max_count_mutations tests/test_cli.py::test_exclude_integration_mutations tests/test_cli.py::test_exclude_parser_mutations
```

実測は `13 passed in 27.87s` / `13 passed in 27.14s`、両exit0。30秒には近い。後続変更で超えたら3 selectorを別commandへ分けて各測定し、期待値・故障件数は削らない。Q1+Q2をまとめて「30秒以内」とは主張しない。

**Full regression（今回も両版実行済み、wave/phase gateで再実行）:**

```bash
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 "$P312" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-baseline-312"
PYTHONDONTWRITEBYTECODE=1 "$P314" -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase12-baseline-314"
```

実測 `4265 passed, 10 subtests passed in 250.16s (0:04:10)` / `4265 passed, 10 subtests passed in 341.53s (0:05:41)`、両exit0。両suiteは並列測定であり性能SLOではない。quick30秒をfullへ適用できない点はplannerへ明示的warningとして渡す。Phase09の過去warningに対する許可をPhase12の新たな承認と解釈しない。

### Phase Requirements → Test Map

次の最大長selector名は**計画上の新設案**、まだ存在/実行を主張しない。既存selectorは上記Q1/Q2で実行確認済み。新設後は時間を測り各command30秒未満へ分割する。

| Req ID | Behavior | Test Type | Automated command（共通runner引数に続ける案） | Exists? |
|---|---|---|---|---|
| REQ-22 / REQ-24 | 包含境界/None/不変/Unicode | unit + CLI tracer | `tests/test_aggregator.py tests/test_cli.py -k 'max_length_contract or max_length_tracer'` | 最大長部分はWave0新設 |
| REQ-22 / REQ-24 | -1_0、整数/反復、0/-1、優先順/未読 | direct main + 実subprocess | `tests/test_cli.py -k 'max_length_parser or max_length_validation'` | Wave0新設、両版必須 |
| REQ-23 / REQ-24 | help6意味・既存説明・両順序 | CLI + no-read spy | `tests/test_cli.py -k 'max_length_help'` | Wave0新設、両版必須 |
| REQ-22 / REQ-24 | AND/逆転/top/sort/分母/空/入力失敗 | integration | `tests/test_cli.py -k 'max_length_composition or max_length_empty or max_length_input_errors'` | Wave0新設 |
| REQ-24 | 既存identityとmutation | integration / fault isolation | Q1とQ2（上記exact commands） | 既存、移行要 |
| REQ-24 | 固定追加前比較/全31 Scenario/8故障 | regression | 両版full commands | 既存基盤有、最大長test/fixture新設 |

**Sampling:** task毎はQ1と該当する新最大長selector、anchor変更taskはQ2を追加。wave毎・phase gateは両版full。全31 Scenarioのnode対応・新設node件数・既存4265 node保持を収集結果の差集合で確認する。人が読むhelp明瞭性・先行flag受入は自動化完了と分離する。

### Wave 0 Gaps / 推奨計画順

- 新 `filter_max_length` のunit/tracer、両版parser/no-read/help tests、全31 Scenario追跡表が必要。framework installや共有conftestの新設は不要。
- tracerは両形式で `a bb ccc bb` / max2をまずREDにし、純粋APIと本番配線・parser登録を最小接続してGREENへ。既存identity/旧注入point移行を後回しにしない。
- 続くtaskで局所負整数分類、繰返し・help順・既存文法の保存を広げる。scratch prototypeの成功を本番試験へ置換する。
- 最後に固定追加前baseline比較、8故障/同一node復元、全回帰。変更はコードと試験としてreversible。依存/配布/保存のone-way決定は要求されていない。仮に追加が必要になったら既定reversibility gateへ戻す。

## Security Domain

[VERIFIED: `.planning/config.json:50-52`] 原文設定 `"security_enforcement": true`, `"security_asvs_level": 1`, `"security_block_on": "high"` を適用する。これはローカルCLIの計画時脅威選別でありASVS認証・全項目準拠の宣言ではない。

[CITED: https://owasp.org/www-project-application-security-verification-standard/ ; https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x13-V5-Validation-Sanitization-Encoding.md] ASVSはWeb向け基準で、版によりIDが変わる。下表はroleテンプレートの**ASVS v4.0.3分類**による適用性整理であり、5.xのV番号へ無言で読み替えない。公式V5章の入力型/範囲検査、出力文脈に応じたencodingをこのCLI境界へ限定して当てる。認証/HTTPの架空要求は追加しない。

### Applicable ASVS Categories

| Category（v4.0.3） | Applies | Standard Control / 根拠 |
|---|---|---|
| V2 Authentication | 対象機能には非適用 | ローカル実行ユーザーのOS権限、認証新設禁止 [VERIFIED: 親architecture:96-100] |
| V3 Session Management | 非適用 | 単一呼出し単位状態、session基盤なし（同根拠） |
| V4 Access Control | OS権限境界のみ継承 | `open(...,"r",encoding="utf-8")`、独自認可を作らない [VERIFIED: `sources.py:17-22`] |
| V5 Input Validation / Encoding | 適用 | 最大長局所分類→int→最終下限→read、stdout/stderr分離、既存json.dumpsを保持 [VERIFIED: CLI:124-153; formatters:23-29; feature architecture:90] |
| V6 Cryptography | 非適用 | crypto/secret/通信の追加要求なし [VERIFIED: feature architecture:112] |

### Known Threat Patterns / 計画へ載せる候補

| Pattern | STRIDE | severity案 / mitigation・検証 |
|---|---|---|
| 巨大十進数入力による制限回避/未処理例外 | Denial of Service | high候補。runtime桁数制限を維持、intの例外をargparseで終了2へ。S14と設定不変 |
| 全体負数緩和で除外/未知optionを誤受理 | Tampering | medium候補。最大長action限定、既存global/runtime mutationを両版で維持 |
| 下限/逆転の早期空終了がread失敗を隠す | Tampering | medium候補。全解析・下限がread前、有効逆転でもread、S15/S25 |
| 分母/選択集合/Counter破壊 | Tampering | medium候補。独立Counter・identity spy・固定oracle・S18〜24 |
| 変異注入のanchor/子起動障害を検出成功と誤称 | Repudiation | high候補。AST、一意anchor、子exit1、JUnit failure/error0、同node復元0、実製品bytes不変 |
| 新依存/ネットワーク/保存の混入 | Tampering | high候補。install不要、pyproject無変更、製品diffのscope確認 |

severityはここでの**計画候補**であり既成の新脅威registerを作った/閉じた宣言ではない。後続plannerがparseable threat_modelへ明記しhigh以上の未対策をgateする。

[VERIFIED: `09-SECURITY.md:53-62`; `.planning/STATE.md:57-62`] 継承 `T-06-04` / `T-06-07` は `open — below high threshold (non-blocking)`、`No accepted risks.`。人の明瞭性未確認・全読込/全件sortのlowを独断受容しない。英語help自動成功も人受入ではない。

## State of the Art / Scope Boundary

[VERIFIED: 両版stdlib sourceとprobe; 親architecture:235-241] 現行標準のargparseを維持しつつ、既存長さ指定は版固有の負数分類をそのまま残す。今回の最大長だけは確定仕様によって両版-1_0の受理が必要。古い最小長の負数testをまた-1_0へ戻したり、global matcher統一で「改善」しない。最新runtimeへの更新、CLI framework置換、全OS保証を行わない。

## Assumptions Log

- 新しい製品方針の未確認仮定は置いていない。固定契約を再選択しない。
- 設計提案（内部pending名、上記regex、selector名、task分割、severity候補）はlocked契約ではない。scratchで確認した範囲を超えるprivate API互換性は未保証。
- 新最大長testの実行時間は未測定。既存Q1/Q2の時間を追加testへ外挿しない。
- build用setuptoolsの実installed版は未測定。今回install/build不要のため実装blockerではない。

## Open Questions / Human Carry-forward

[VERIFIED: feature architecture:132-134; 製品PRD:119-127] 新規の製品設計未決はない。先行の `human_needed`、`unclassified/unresolved/null/flagged`、`unverified/flagged`、low OPEN2を維持する。これは今回の調査で解消したという意味ではなく、マージ時の受入への引継ぎ。研究だけでrequirements完了・phase.complete・board完了・実装公開を行わない。

## Sources / Metadata

**一次コード・仕様（このsessionでread_file済み）**
- `12-CONTEXT.md:13-80`、`.planning/argonauts/r-637e51ee-prd.md:1-429`（統合PRD/全Scenario/feature architecture）
- feature PRD:49-93、feature architecture:28-134、変更spec:1-187
- `.planning/REQUIREMENTS.md:33-35,62-64`、ROADMAP:123-131、STATE:55-78、config:21-55
- `wordfreq/__main__.py:1-157`, `aggregator.py:1-39`, `tokenizer.py:1-23`, `sources.py:1-22`, `formatters.py:1-29`, `pyproject.toml:1-14`
- `tests/test_aggregator.py:10-154`; `tests/test_cli.py:14-419,649-784,1215-1309,2360-2736`
- 親PRD:77-127、親architecture:78-142,231-262、既存7 OpenSpec（CONTEXT canonical refs）の全文を照合
- 指定両版のstdlib argparse実体（上記正確なpath/行範囲）、09-SECURITY:28-62

**公式資料（MEDIUM、web取得/ローカル実体照合）**
- https://docs.python.org/3.14/library/argparse.html — prefix、type、help/エラー。取得本文＋実stdlibを優先
- https://docs.python.org/3.12/library/functions.html#int — base10/Unicode/空白/下線、桁数制限
- OWASP公式ASVS pageとv4.0.3 V5章（Security DomainのURL）— Web向け分類と版識別

**実験・再利用記録（commit対象外）**
- `.planning/tmp/phase12_probe.py` — 同じparser再利用で両版の局所hook、help順、既存除外/top/min-length境界を観測。製品main未接続
- `.planning/tmp/phase12_audit.py` — Scenario台帳31件を機械列挙
- `.planning/tmp/phase12-research-plan-input.json` — research-plan seam入力
- 本研究に記載したQ1/Q2/fullの実tool出力。製品/試験/依存diffは調査終了前に空と確認

**Confidence breakdown:** stack/architecture/pitfalls はseamに合わせMEDIUM、repo直接観測は具体的source/値/実行結果付き。未知をHIGHへ昇格しない。**有効範囲:** 調査時HEADと指定runner。製品/parser/runtime変更後は再測定する。
