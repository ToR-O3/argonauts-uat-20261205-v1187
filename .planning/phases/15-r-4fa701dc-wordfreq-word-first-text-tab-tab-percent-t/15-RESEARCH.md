# Phase 15: wordfreq --word-first - Research

**Researched:** 2026-12-10（`date -I` 実測）
**Domain:** Python標準ライブラリCLI・text直列化・既存互換性
**Confidence:** MEDIUM（provider/classify-confidence seamの実値。実装完了の確信度ではない）

<user_constraints>
## User Constraints (from CONTEXT.md)

以下は `15-CONTEXT.md:15-35,63` の逐語引用。DATA_7d8482aa_START

### CLI契約（REQ-28、REQ-31）
- D-01: `--word-first` は値なし・既定False、完全名だけを受理し、反復は1回と同じ。後続位置引数を値として消費しない。`--` 以降はファイル名。`--w`、`--word`、`--word-f` はhelpがなければ入力取得前の未認識引数エラー、stdout空・終了2。診断全文や完全名案内の新契約は追加しない。
- D-02: `--word-first=true`、`--word-first=false`、`--word-first=` は両形式で入力取得前に拒否し、stdout空・終了2、stderrに `argument --word-first: ignored explicit argument 'true'` / `'false'` / `''` をそれぞれ含む。`--help --word-first=true` はhelp・stderr空・終了0、逆順は値付きエラー・helpなし・終了2。短縮形とhelpは両順序でhelp・stderr空・終了0。argvの先走査で優先順を変えない。
- D-03: `WordfreqParser` の既存完全名限定集合へ追加し `action="store_true"` を使う。全体のallow_abbrevを無効化せず、`--t 1 --f text --p --s word --e absent` を含む既存一意省略形と回数・長さ上下限の完全名制約を維持する。解析→top→min-count→min-length→指定max-count→指定max-length→入力の既存順を維持する。

### 直列化と配線（REQ-28〜REQ-30）
- D-04: AD-401の `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str` にのみkeyword-only真偽値を追加する。CLIはtextかつ指定ありのときだけ `word_first=True` を渡す。未指定textと全JSONは従来呼出し形（割合なし一引数、ありtotal_count別渡し）。format_jsonの署名・実装に新フラグを追加しない。
- D-05: textはFalseで `回数\t単語\n`、Trueで `単語\t回数\n`。割合は共通helperで第3列 `\t割合%`、ASCII数字・小数2桁half-upを維持。直接ペアを整形し、出力済み文字列の分割・再結合は使わない。列名・集計行なし、タブ・改行・正規化語・実回数を維持。空textは0バイト。
- D-06: 抽出・casefold・集計・除外・回数/長さ上下限・top→sort（既存reverseを含む行順）・非破壊pairsを維持する。分母は除外後・全選別/top前。`the the long long long bb bb a` に全条件を併用した仕様例は `bb\t2\t33.33%\n`。apple1語/z31語とmax-count1で `apple\t1\t3.13%\n`。列交換以外の計算経路を増やさない。
- D-07: JSONは指定有無で生文字列一致。percent有無それぞれの型・キー順・配列順・ASCIIエスケープ・空白・末尾改行を維持。未指定textも従来の回数先頭。`apple apple banana` のtop1 JSONは `[{"word": "apple", "count": 2}]\n`、割合ありは `[{"word": "apple", "count": 2, "percent": "66.67"}]\n`。非ASCIIの `é é` も既存エスケープを維持。
- D-08: 空入力・記号のみ・全除外・全条件外・有効上下限逆転は両形式/percent有無でtext空、JSON `[]\n`、stderr空・終了0。欠落ファイル/不正UTF-8は逆転条件でも入力失敗を隠さずstdout空・終了1。既存 `--top 0` / `--format xml` は入力取得前・終了2、`--top must be >= 1` / `invalid choice: 'xml'` を維持。

### helpと証拠（REQ-31、REQ-32）
- D-09: helpへ値なし・既定無効・完全名限定・text2列順・percent3列順・json不変を追加し、既存説明を保持する。入力なしhelpはstdoutへ説明・stderr空・終了0。
- D-10: 4仕様差分の全Scenarioを固定stdout・stderr条件・終了コード・入力取得有無へ対応付ける。単語と回数が異なるapple等を用い、列未交換、割合列移動、行順/選択集合変更、JSON変更、未指定変更を検出する。formatterはTrue/False、total_count None/正整数/空総数0、非破壊、意図的非頻度順pairsを確認。CLIは指定/percent/形式/反復/値付き/短縮形/既存省略形/全絞り込み/top→sort/空/逆転/失敗/help両順序を網羅する。
- D-11: 既存help試験の変更は4件だけ。help-columnsの幅20/40/80ではmax-length追加検証を残し、新word-firstブロックだけを比較から除外し別途内容検証。既存各説明ブロック全文比較と必須キー検査を維持。`test_percent_help_contract` は新ブロックだけ除外した既存helpの `%` 2個を維持し、既存説明・`[--percent]`・値なし検査とhelp全体の `%%` 禁止を保持する。
- D-12: 先行の境界保守は対象境界値とtarget対応表runtime-exclusionの `test_exclude_parser_tracer` → `test_exclude_parser` 1行だけ。global-negativeの `test_exclude_legacy_parser_boundaries`、help-hyphensの `test_exclude_help` は維持。本機能以外の製品機能/他試験/tracer/変異注入/証拠検査/依存関係を変更しない。削除・skip・期待弱化・版別製品分岐で通さない。JUnit境界照合と修正前後失敗一覧比較は試験コード外の検証記録で、interpreter・コマンド・出力ファイルを明示。先行証拠を今回の試験結果と混同しない。
- D-13: 親AD-1〜AD-12のpipes-and-filters、CLIのみ配線、葉間依存禁止、formattersの文字列化責務を継承する。新依存/永続/ネットワーク/サービス/認証/移行なし。第三形式、追加絞り込み、別ソート/割合計算、短縮形一括変更、性能保証/配布保証/成果指標追加は対象外。先行human_needed、unclassified/unresolved/null/flagged、unverified/flagged、low security OPEN2、Nyquist/source-scope/UI hook保留を解除しない。全試験成功や利用者成果・人承認は実証前に主張しない。

### Claude's Discretion
局所変数名、追加試験ファイル名・分割、計画のtask分割。署名・データ契約・処理順・既定出力・仕様Scenarioの意味は変更不可。

### Deferred Ideas
配布・対応OS/Python・CI・リリース保証、性能/大容量/streaming/出力書込み保証、成果指標は別要求。先行工程の人確認待ちと範囲外既知失敗は維持し、本計画で承認・解決済みにしない。

DATA_7d8482aa_END
</user_constraints>

## Summary

本機能は既存parserの完全名候補制約・flag定義、text formatterのkeyword-only引数、CLIの最終形式分岐だけへ接続する。計数・選別・sort・reverse・割合helperを再実装しない。現行は `formatter = format_json if args.format == "json" else format_text` と既存引数だけの共通呼出しであり、新flagを全formatterへ一律に渡す変更は避ける。[VERIFIED: wordfreq/__main__.py:171-185; wordfreq/formatters.py:5-29]

公式argparse文書と現行の同型 `--reverse` parserを照合し、値付きactionエラーと未認識prefixのhelp優先順を両実行版で観測した。ただし `--word-first` 自体の実装・試験は一切行っていない。既存formatterと許可されたhelp比較だけの局所実行は **30 passed in 0.72s**。全suiteは実行せず、先行の範囲外既知失敗も未修正である。[CITED: https://docs.python.org/3.14/library/argparse.html#action] [VERIFIED: .planning/tmp/15-probe-312.jsonl:1-15; .planning/tmp/15-probe-314.jsonl:1-15; .planning/tmp/15-existing-smoke.xml]

**Primary recommendation:** 後続計画は「固定期待textの縦切り→formatter/配線の全境界→parser/help・既存4期待の限定更新→外部の回帰証拠照合」の順で組み、後続全回帰の既知失敗を勝手に直すtaskは追加しない。[VERIFIED: 15-CONTEXT.md:16-32]

## Architectural Responsibility Map

| Capability | Primary tier | Secondary tier | 根拠 |
|---|---|---|---|
| flag解析・完全名制約・help | ローカルCLI imperative shell | argparse | AD-402、既存parserだけ |
| ファイル取得・失敗変換 | sources | CLIが通知/終了 | read-only、UTF-8 |
| 抽出・casefold・除外正規化 | tokenizer functional core | CLI配線 | 本機能では無変更 |
| 計数・除外・分母・上下限・top | aggregator functional core | CLI配線 | 本機能では無変更 |
| top後sort、任意reverse | CLI | — | 列順交換と行順を分離 |
| text列順と割合表記 | formatters functional core | CLIが指定時のみ配線 | AD-401 |
| JSON生文字列互換 | 既存format_json | CLI | 新引数を渡さない |
| 固定oracle・入力読込監視・回帰証拠 | tests / 試験外記録 | — | AD-403 |

全行の出典：[VERIFIED: wordfreq/__main__.py:152-185; wordfreq/sources.py:13-22; wordfreq/tokenizer.py:6-23; wordfreq/aggregator.py:6-45; wordfreq/formatters.py:5-29; _bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md:66-82]。新サーバー/ブラウザー/DB tierは要求しない。

<phase_requirements>
## Phase Requirements

REQ対応は `.planning/REQUIREMENTS.md:41-45,78-82`、要求本文は追加PRD:58-62（上記正規パス）。チェック状態は原文の `- [ ]` / `Pending` のまま維持する。[VERIFIED: .planning/REQUIREMENTS.md:41-45,78-82]

| ID | Description（要求本文） | Research Support |
|---|---|---|
| REQ-28 / FR-401 | CLI利用者は、text形式で値を取らない `--word-first` を指定して単語先頭表示を選べる。 | store_true・完全名候補集合・text専用呼出し、W01〜W07/W09/W15〜W17 |
| REQ-29 / FR-402 | CLI利用者は、text形式で `--word-first` と `--percent` を併用して割合も読める。 | 既存整数helperと分母配線、W08/W10/W11、P01〜P04 |
| REQ-30 / FR-403 | CLI利用者は、json形式では `--word-first` の有無によらず従来の出力を得られる。 | JSON無変更・raw比較、W12/W14、O01〜O04 |
| REQ-31 / FR-404 | CLI利用者は、`--help` で単語先頭表示の指定方法を確認できる。 | help説明/%% escape・両順序、W18〜W21/C02/C03 |
| REQ-32 / FR-405 | 開発担当者は、追加した自動試験で単語先頭表示と既存互換性を検証できる。 | 全Scenario表・formatter単体・配線spy・試験外証拠、W22/W23/C01 |

表のDescriptionは追加PRDの逐語本文。[VERIFIED: _bmad-output/initiative-r-4fa701dc/prd/prd-r-4fa701dc.md:58-62]
</phase_requirements>

## Project Constraints (from HERMES.md)

`./HERMES.md` およびconfigの `"claude_md_path": "./.hermes/HERMES.md"` は今回のread_fileでともにnot_found。`.hermes/skills/`・`.agents/skills/`も探索先不在、`query agent-skills gsd-phase-researcher --skills-only` は空出力。存在しない規則を補わない。graphify statusは `"disabled": true`。これらはセッションでの探索観測であり、全環境で不存在という保証ではない。[VERIFIED: .planning/config.json:65-66; 本調査tool出力]

## Standard Stack

| 構成 | 版・宣言 | 方針 |
|---|---|---|
| Python実行版 | 実測 `Python 3.14.9` | stdlibによる実行/局所parser probe可、pytestなし |
| Python回帰用 | 実測 `Python 3.12.15` | `/usr/bin/python3` + 指定PYTHONPATHで既存pytest使用 |
| pytest | 実測 `pytest 9.0.3`（3.12） | 既存開発依存を使用、導入・更新なし |
| wordfreq | `version = "0.1.0"` | 現行宣言を変更しない |
| runtime依存 | `dependencies = []` | argparse/json/collections等stdlibのまま |
| 開発/ビルド宣言 | `dev = ["pytest"]`、`requires = ["setuptools>=61"]` | 新固定/新依存なし |

[VERIFIED: pyproject.toml:1-14; 本調査の版/pytestコマンド出力]。対応Pythonの全域や最新PyPI版は主張しない。新しいpackageを推奨・installするphaseではないためregistry最新版調査/legitimacy install gateはN/A。クリック系CLIやBooleanOptionalActionへの置換はlocked contract外。[VERIFIED: 15-CONTEXT.md:18,32; 追加architecture:84-99]

## Architecture Patterns

```text
argv → parser/action/help → 既存境界検査 → UTF-8読取 → 抽出/casefold → 計数 → 除外
                                │                                ├→ 割合指定時だけ全残存総数 ─┐
                                └ 入力失敗 → stderr/exit1        └→ min/max回数 → min/max長│
                                                                     → top → sort → reverse
                                                                       → 同一pairs/総数 ───┘
                                                                       ├ text: 指定時だけ列交換 → stdout
                                                                       └ JSON: 従来直列化      → stdout
```

図は現行配線＋承認済み追加位置を示す。入力失敗を空結果判定で隠さず、parser/help終了時は入力へ到達しない。[VERIFIED: wordfreq/__main__.py:152-185; 追加architecture:70-82]

### Component responsibilities / recommended change surface

- parser: 現行 `_get_option_tuples` の候補filterのみ拡張する。既存集合は `{"--min-count", "--min-length", "--max-count", "--max-length", "--reverse"}`。`_parse_optional` のpending状態処理には触れない。[VERIFIED: wordfreq/__main__.py:41-89]
- formatter: `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str` が計画署名。これはAD-401の要求であり現行署名ではない。`format_json` は元のまま。[VERIFIED: 追加architecture:70; wordfreq/formatters.py:13,23]
- CLI: textかつ指定ありの分岐のみ新keywordを渡す。他は既存一引数/total_count別渡しを保つ。`format_text` 内で各pairから直接先頭2列を作り、割合のsuffixだけ共有する。[VERIFIED: 追加architecture:70; wordfreq/__main__.py:183-185]
- 追加試験ファイルは `tests/test_word_first.py` を推奨する**将来の配置案**。既存 `tests/test_formatters.py` へ追加する分割も裁量内。既存 `tests/test_cli.py` の既存期待変更は後述4件だけ。ファイル名は新規計画案で、既存定義があるとは主張しない。[VERIFIED: 15-CONTEXT.md:29-35]

## Don't Hand-Roll

| 問題 | 禁止する独自経路 | 使用する既存機構 |
|---|---|---|
| 値なしflag・反復・値付き拒否 | argvの先走査/独自型bool | argparse `action="store_true"` |
| 完全名だけ受理 | 全体 `allow_abbrev=False` | 既存候補filterへの1名追加 |
| 割合 | float/round/Decimalへの置換・再計数 | `_format_percent` の整数divmod/half-up |
| 列交換 | 既成textのsplit/rejoin、pairsの組順反転 | 各 `(word, count)` の直列化だけ切替 |
| JSON互換 | JSON用flag・キー組直し | 現行format_jsonをそのまま呼ぶ |
| 回帰成功 | 他試験修復/skip/期待緩和 | 外部証拠で前後失敗集合を比較し範囲外は引継ぎ |

[VERIFIED: 追加architecture:70-82; wordfreq/formatters.py:5-29; wordfreq/__main__.py:87-89] [CITED: https://docs.python.org/3.14/library/argparse.html#action]

## Code Examples

### 計画に固定する署名（未実装）

AD-401の逐語署名：`format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str`。[VERIFIED: 追加architecture:70]

実装本文の先行作成は行わない。現行の再利用対象は次の式（逐語）：`q, r = divmod(count * 10000, total_count)`、`if 2 * r >= total_count:`、`return f"{q // 100}.{q % 100:02d}"`。列交換に関わらずこのhelperを使用する。[VERIFIED: wordfreq/formatters.py:7-10]

### parserの既存同型pattern

現行の逐語設定は `"--reverse", action="store_true", default=False,`。新しい完全名を同patternで定義することはD-03で固定済み。独自actionは不要。[VERIFIED: wordfreq/__main__.py:143-148; 15-CONTEXT.md:18]

公式文書は `store_true` の既定False、help actionの表示後終了、help文字列内リテラル `%` に `%%` escapeが必要なことを説明する。新helpのpercent列表記もescapeし、表示helpに `%%` が残らないよう検査する。[CITED: https://docs.python.org/3.14/library/argparse.html#action] [CITED: https://docs.python.org/3.14/library/argparse.html#help]

## Common Pitfalls

1. **helpより早いargv拒否**：短縮形は未認識のまま残りhelpで先に終了できる一方、値付き完全名はaction処理時に失敗する。両者を同じ先走査で拒否しない。既存reverseの両版probeはこの差を確認したが、word-firstの将来試験が別途必要。[VERIFIED: .planning/tmp/15-probe-312.jsonl:5-12; .planning/tmp/15-probe-314.jsonl:5-12]
2. **JSONへ新kwargs漏出**：共通formatter呼出しを一律拡張しない。mock/spyでJSONにflagが来ないこと、未指定textで明示Falseも渡さないことを固定する。[VERIFIED: 追加architecture:70]
3. **選別後の分母/formatterで再sort**：`total_count = total_words(remaining_counts) if args.percent else None` は選別前。行順はsort→reverseまでCLIが所有する。[VERIFIED: wordfreq/__main__.py:173-184]
4. **空総数0のゼロ除算**：空pairsではhelper未呼出しをunitで検査する。非空pairs/不整合総数の新防御契約は追加しない。[VERIFIED: tests/test_formatters.py:74-90; 親architecture:121,289]
5. **help比較の緩和過多**：新word-firstブロックだけを除き、既存reverse/max-length検査、全説明辞書一致、必須キーを保つ。percentの記号数を全体3個等に置換してはいけない。[VERIFIED: tests/test_cli.py:96-116,2077-2091; cli-parser-test-compatibility差分:15-23]
6. **先行修正の再実施**：runtime targetは既に `"runtime-exclusion": "test_exclude_parser"`、他は `"global-negative": "test_exclude_legacy_parser_boundaries"` / `"help-hyphens": "test_exclude_help"`。既に正しい行を再変更しない。[VERIFIED: tests/test_cli.py:1924-1926]
7. **既知失敗を新機能の修正へ紛入**：reverse traceabilityのarchive後参照切れは別件。全suite合格にするために変更できる範囲ではない。[VERIFIED: 親architecture:305-307; tests/test_reverse.py:730-737]

## Validation Architecture

### Test Framework

設定の逐語値は `"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。[VERIFIED: .planning/config.json:21-25,50-52]

| Property | Value |
|---|---|
| Framework | 既存pytest、3.12環境の実測9.0.3 |
| Config | pyproject.tomlに開発依存宣言、今回新configなし |
| Quick run command（将来・新規ファイル作成後） | `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider tests/test_word_first.py --basetemp="$TMPDIR/15-word-first-quick"` |
| Full suite command（後続用、今回未実行） | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` |
| 3.14 full command（前提未成立） | `python3 -m pytest -q`。本環境はpytestなし。勝手なinstallや3.12成功による代替不可 |

全回帰時のtmpは必ず `$TMPDIR` または `.planning/tmp` へ限定し、環境変数 `TMPDIR` とpytest basetempを記録する。指定原形とJUnit採取版は別runとして結果を混同しない。JUnit版では `-p no:cacheprovider --basetemp="$TMPDIR/15-full-pre" --junitxml=.planning/tmp/15-full-pre.xml` 等を明示する。postは別名で保存。失敗一覧・旧node保持・故障子JUnitの照合は試験コード外の検証記録へ残す。[VERIFIED: 15-CONTEXT.md:31; cli-parser-test-compatibility差分:11-13]

### Phase Requirements → Test Map（すべて計画案、実装試験結果ではない）

以下の新関数名は提案であり未作成。Automated commandのprefixを `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider` とし、各selectorの実在は実装後にcollectionで確認する。

| Req | Behavior | Type | Automated selector / command末尾 | File Exists? |
|---|---|---|---|---|
| REQ-28 | flag、反復、位置引数、terminator、列交換 | unit/CLI | `tests/test_word_first.py -k 'formatter or parser or columns'` | ❌ Wave 0 |
| REQ-29 | 第3割合列、分母、丸め | unit/CLI | `tests/test_word_first.py -k 'percent or pipeline'` | ❌ Wave 0 |
| REQ-30 | JSON raw、非ASCII、未指定text互換 | unit/CLI | `tests/test_word_first.py -k 'json or legacy'` | ❌ Wave 0 |
| REQ-31 | help本文、値付き/短縮両順序 | CLI/in-process spy | `tests/test_word_first.py -k help` | ❌ Wave 0 |
| REQ-32 | 全Scenario coverage・既存4期待・scope差分 | regression/evidence audit | 新ファイル全体＋後述4 exact selector＋外部JUnit監査 | 既存4件✅、追加❌ |

計画でquick selectorごとの所要時間を実測する。新規試験は未実装・未計測であり30秒内とは断言しない。局所taskごとquick、waveごとfull/前後失敗一覧照合、phase gateでは新機能試験成功と全回帰状態を別々に報告する。先行のNyquist待時間WARNING / PARTIALを解除しない。既知の範囲外失敗が残る場合はfull green未達として親へ返し、権限拡張なしに直さない。[VERIFIED: .planning/STATE.md:68-87; 親architecture:305-307]

### Wave 0 Gaps / テスト設計

- 新規word-first試験ファイル/collection、固定stdout・stderr・exit・read監視を追加する計画が必要。既存fixture変更や新依存は不要。[VERIFIED: 15-CONTEXT.md:29-35]
- formatter単体：word_first False/True × total_count None/正整数、空pairsのNone/0、非破壊、意図的非頻度順pairs。語にタブ/改行を含む直接pairsも既存unit patternに合わせ、split/rejoinを検出。JSONの新署名は追加しない。[VERIFIED: 追加architecture:70,82; tests/test_formatters.py:42-90]
- CLI配線spy：同じ最終pairsと分母、text指定時だけTrue、未指定textと全JSONは旧呼出し形、reverse行順も維持。入力なし/help/解析失敗は `FileSource.read_text` の未呼出しassert、有効入力は実readをwrapして回数確認。missing pathだけで未読の証明にしない。[VERIFIED: wordfreq/__main__.py:152-185; 追加architecture:76,82]

### 許可された既存help期待4件

1. `tests/test_cli.py::test_max_length_compatibility[help-columns-20]`
2. `tests/test_cli.py::test_max_length_compatibility[help-columns-40]`
3. `tests/test_cli.py::test_max_length_compatibility[help-columns-80]`
4. `tests/test_cli.py::test_percent_help_contract`

selectorの基礎定義は `id=f"help-columns-{width}"` / `for width in (20, 40, 80)` と `def test_percent_help_contract():`。[VERIFIED: tests/test_cli.py:61,66-67,2077-2091]。3幅比較では既存reverseブロック検査・max-lengthブロック検査・残余辞書完全一致・必須キーを保持し、新word-firstだけ追加除外して全意味を別途確認する。割合helpはword-firstブロック除外後だけ `%` が2個、help全体は `%%` 禁止を保持する。[VERIFIED: tests/test_cli.py:96-116,2081-2091; cli-parser-test-compatibility差分:15-23]

### 全仕様Scenario対応表（固定oracle、未実行の将来試験）

略号W=word-first-output、O=result-ordering、P=word-frequency-percentage、C=cli-parser-test-compatibility。出典の正規パスはSources参照。表の期待は仕様逐語値を使用し、実測結果ではない。[VERIFIED: W:13-135; O:9-26; P:9-23; C:11-23]

正常系は特記なければstderr空・終了0・入力取得あり。引数エラー系はstdout空・終了2・入力取得なし。help系は入力取得なし。仕様中で明記のない正常系にも既存契約を適用して検査する。[VERIFIED: W:88-89,104-123; wordfreq/__main__.py:152-185]

| ID | Scenario（原文見出し） | 固定oracle / 検査内容 |
|---|---|---|
| W01 | 完全名と反復指定 | apple apple banana、1回/2回、形式省略/text、`apple\t2\nbanana\t1\n` |
| W02 | 値付き指定を拒否する | missing、true/false/空×text/json、各 `argument --word-first: ignored explicit argument 'true'` / `'false'` / `''` をstderrに含む |
| W03 | 後続の位置引数を値として消費しない | `--word-first input.txt`、apple apple→`apple\t2\n`、実read |
| W04 | 一意な短縮形も拒否する | filename＋`--w`/`--word`/`--word-f`、該当短縮形の診断、全文/完全名案内は固定しない |
| W05 | 既存省略形を維持する | a a b、`--t 1 --f text --p --s word --e absent --word-first`→`a\t2\t66.67%\n` |
| W06 | 既存の完全名限定を維持する | `--min-c 2`/`--max-c 2`/`--min-l 2`/`--max-l 2`各別、解析エラー |
| W07 | 引数終端以降はファイル名 | `--word-first -- -filename`、pear→`pear\t1\n` |
| W08 | 割合ありとなしの正確な列順 | apple apple banana cherry、top1、`apple\t2\t50.00%\n` / `apple\t2\n` |
| W09 | 上位選択と単語順を混同しない | Zebra zebra zebra beta beta alpha、top2/sort word→`beta\t2\nzebra\t3\n`、alphaなし |
| W10 | 全条件を併用しても除外後の分母を維持する | the the long long long bb bb a、exclude THE/min-count2/max-count2/min-length2/max-length2/top1/sort word/percent→`bb\t2\t33.33%\n` |
| W11 | 丸めは列交換で変わらない | apple1語/z31語、percent/max-count1→`apple\t1\t3.13%\n` |
| W12 | JSONは割合の有無それぞれで同一 | apple apple banana、top1、flag有無をraw比較。`[{"word": "apple", "count": 2}]\n` / `[{"word": "apple", "count": 2, "percent": "66.67"}]\n` |
| W13 | 未指定textも従来どおり | `2\tapple\n1\tbanana\n` / `2\tapple\t66.67%\n1\tbanana\t33.33%\n` |
| W14 | 非ASCII語のJSON表現を維持する | é é、flag有無→`[{"word": "\u00e9", "count": 2}]\n`（ASCII escapeを文字列比較） |
| W15 | 空になる理由と割合 | 空/記号/全除外/回数条件外/長さ条件外/回数逆転/長さ逆転×両形式×percent、text空・JSON`[]\n`、NaN/仮行なし |
| W16 | 空になる条件でも入力失敗を隠さない | missing/不正UTF-8、min-length3/max-length2×両形式、stdout空・stderr入力診断・終了1、実read到達 |
| W17 | 既存の引数エラーを維持する | missing＋top0/format xml、`--top must be >= 1` / `invalid choice: 'xml'` |
| W18 | 入力なしでhelpを表示する | 値なし/既定無効/完全名/text2列/percent3列/JSON不変の全説明、stderr空・終了0 |
| W19 | helpが値付き指定より先 | `--help --word-first=true`→通常helpのraw stdoutと一致、stderr空・終了0 |
| W20 | 値付き指定がhelpより先 | `--word-first=true --help`→値付き診断、helpなし・stdout空・終了2 |
| W21 | 短縮形とhelpは両順序でhelpを表示する | `--word-f --help` / `--help --word-f`→通常help、stderr空・終了0 |
| W22 | 交換しない誤実装を検出する | apple等で列未交換/割合移動/行順・選択集合/JSON/未指定変更が固定assertで失敗する設計。既存mutation機構は変更しない |
| W23 | 引数とhelpの互換性も確認する | 各stdout/stderr/exit/readの対応、両順序と4期待更新、既存説明比較不弱化 |
| O01 | テキストと JSON で同じ語と順序を得る | zebra3 beta2 alpha1、top2/word、`2\tbeta\n3\tzebra\n`、JSON beta2→zebra3のraw配列＋改行 |
| O02 | 空結果の互換性 | 空×sort省略/count/word×両形式、text空/JSON`[]\n` |
| O03 | 単語先頭でも行順とJSONは維持する | 同入力/選択、`beta\t2\nzebra\t3\n`、`[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n` |
| O04 | 単語先頭でも空結果を維持する | 空×flag×両形式×sort省略/count/word×percent有無 |
| P01 | text の正確な表現 | apple apple banana cherry、percent/top1、形式省略/text→`2\tapple\t50.00%\n` |
| P02 | 単一語の全体割合 | apple apple、percent/text→`2\tapple\t100.00%\n` |
| P03 | 単語先頭時も割合は第3列 | 同top1、形式省略/text、`apple\t2\t50.00%\n`、100へ補正しない |
| P04 | 単語先頭の単一語 | apple apple、percent/text→`apple\t2\t100.00%\n` |
| C01 | 差分で保守範囲を確認する | 外部diff/全試験前後集合/JUnit境界照合、global/help targets・tracer/注入/証拠検査不変 |
| C02 | 3幅のhelp比較は追加ブロックだけを免除する | 幅20/40/80、max-length/reverse既存検査、残余説明全文/必須キー、新ブロックの全意味 |
| C03 | 割合helpの記号数検査を既存説明に限定する | 新ブロックだけ除外後`%`2個、既存説明/usage/値なし、全体`%%`禁止 |

## Environment Availability / 実測証拠

| Probe | 実結果 | 意味 |
|---|---|---|
| `python3 --version` | `Python 3.14.9` | 実行版の観測だけ |
| `python3 -m pytest --version` | `No module named pytest` | 3.14全試験は未検証、installしない |
| `/usr/bin/python3 --version` | `Python 3.12.15` | 指定旧実行版あり |
| `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --version` | `pytest 9.0.3` | 実際に利用可能 |
| `command -v ctx7` / Context7 tool discovery | CLI出力なし / tool一致なし | 指定provider利用不能、builtinへfallback |
| `git ls-files wordfreq tests pyproject.toml ...` | 正規source/test/pyproject追跡を確認 | 承認文書・製品・試験を本調査で変更しない |

実行したprobeは `.planning/tmp/15-parser-probe.py`。現行 `build_parser()` と `--reverse` を使った類似性調査であり、新argumentの追加・製品実装はしていない。両版の結果は `.planning/tmp/15-probe-314.jsonl` と `.planning/tmp/15-probe-312.jsonl`。実行条件：

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD" python3 .planning/tmp/15-parser-probe.py > .planning/tmp/15-probe-314.jsonl
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD:/home/Yuki/.local/lib/python3.12/site-packages" /usr/bin/python3 .planning/tmp/15-parser-probe.py > .planning/tmp/15-probe-312.jsonl
```

parse成功時の `exit: null` はparse_argsがnamespaceを返した意味でありCLI終了0の測定ではない。help/値付き/prefixはSystemExitを捕捉し、stdout有無・stderrを保存した。実入力ファイルの読込をしていないのでこのprobeを入力取得有無の機能試験証拠には使わない。[VERIFIED: .planning/tmp/15-parser-probe.py:1-31; .planning/tmp/15-probe-312.jsonl:1-15; .planning/tmp/15-probe-314.jsonl:1-15]

実行した既存試験のみ：

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider tests/test_formatters.py 'tests/test_cli.py::test_max_length_compatibility[help-columns-20]' 'tests/test_cli.py::test_max_length_compatibility[help-columns-40]' 'tests/test_cli.py::test_max_length_compatibility[help-columns-80]' tests/test_cli.py::test_percent_help_contract --basetemp="$TMPDIR/15-research-pytest" --junitxml=.planning/tmp/15-existing-smoke.xml
```

**実stdout:** `30 passed in 0.72s`、終了0。新機能のRED/GREENではなく、変更前の限定baseline。全suite、旧mutation、既知失敗の再実行はしていない。最初の版確認等をまとめたtool callは `python3 -c` を含んだため実行前にapproval制約でblocked。そのcallの結果を採用せず、`-c` を外した再実行で版確認し、乱数はopensslで生成した。[VERIFIED: 本調査terminal出力; .planning/tmp/15-existing-smoke.xml]

## Security Domain

ASVSレベル1、highでblock。L1はprimary trust boundaryと高影響部品を確認しcritical/highをmitigateする運用基準であり、本調査は認証製品への適合認証ではない。[VERIFIED: .planning/config.json:50-52] [CITED: ロール必須reference security-asvs-levels.md:5-11]

| ASVS category | Applies | 現行/計画するcontrol |
|---|---|---|
| V2 Authentication | 新設対象なし | ローカル実行ユーザー、認証基盤追加なし |
| V3 Session Management | なし | サービス/sessionなし |
| V4 Access Control | OSファイル権限境界のみ | 読取失敗をInputErrorとして通知、権限昇格なし |
| V5 Input Validation | あり | argparse action/choices＋既存数値検査、入力前に終了2 |
| V6 Cryptography | 新設対象なし | 暗号/秘密/鍵を本機能へ持込まない |
| 出力encoding境界 | あり | 既存JSON `ensure_ascii=True`、textは現行語の直列化のみ |

適用判断の根拠：[VERIFIED: wordfreq/sources.py:17-22; wordfreq/__main__.py:152-185; wordfreq/formatters.py:23-29; 追加architecture:97-99; 親architecture:111-115]。

| Threat pattern | STRIDE | 標準mitigation・確認計画 |
|---|---|---|
| 不正flag値をJSONだから無視 | Tampering | actionを形式分岐より前、両形式の値付きエラー/read未呼出し |
| help先走査で不正入力優先順を変更 | Tampering | argparse既存処理を維持、順序別のexit/stdout/stderr |
| 入力失敗を逆転空結果で隠す | Tampering | 実read/復号失敗を先行、stdout空/終了1 |
| 列交換ついでに集計・選択を変更 | Tampering | 共通pairs/総数、固定oracle、非破壊spy |
| 回帰証拠の緩和/過去passを現在へ転記 | Repudiation | exact interpreter/command/log/JUnit、前後失敗集合、範囲外失敗を未解決表示 |
| 任意の巨大入力 | Denial of service | 本機能に新しい制限/性能保証は追加しない。既存全読込経路の保証外として保持 |

上記は新しい脅威解消の実績ではなく計画時確認点。先行low OPEN2、Phase13 medium OPEN1（T-13-06）/WR-01の未受容も継承する。[VERIFIED: 親architecture:226,305-307; 15-CONTEXT.md:32]

## State of the Art / 既存状態の扱い

新ライブラリ導入や技術置換ではなく、現在のstdlib/既存parser拡張patternを使用する。公式文書の表示は **Python 3.14.11 documentation**、実行版は3.14.9。文書追従版とローカル版の差を全環境互換保証へ変換しない。[CITED: https://docs.python.org/3.14/library/argparse.html] [VERIFIED: .planning/tmp/15-probe-314.jsonl:1]

## Open Questions / 引継ぎ

- 本機能の署名・処理順・列契約の新規方針未決はない。3.14 pytest不足は環境上の未検証であり製品非対応の証拠ではない。後続の両版gateは環境前提未成立なら停止・親へ返却し、導入判断を独断で変えない。[VERIFIED: 追加architecture:124; .planning/STATE.md:87; 今回pytest probe]
- 先行既知失敗：`test_reverse_scenario_traceability` が `spec = ROOT / "openspec/changes/r-53a5f190/specs/result-ordering/spec.md"` をreadする参照不整合。親architectureの過去記録は `333 passed / 1 failed / 1159 deselected（21.07秒）`。この数値は今回の結果ではない。修正は本scope外、現在のfull成功も主張しない。[VERIFIED: tests/test_reverse.py:730-737; 親architecture:307]
- Phase13の人確認待ち、最終監査manual-only/incomplete/unverified、旧故障母集団の期待25対実在30、WR-01、3.14全suite未検証、Nyquist PARTIAL / nyquist_compliant:false / wave_0_complete:false、source-scope/UI hook保留を解除しない。STATE冒頭のcompleteやROADMAPのCompleteとこれらの未確認を混同しない。[VERIFIED: .planning/STATE.md:1-28,59-87; 親architecture:301-307]

## Research Provider / Confidence / Sources

`query init.phase-op 15` は `"commit_docs": true` と対象phase_dirを返した。research-plan入力は `.planning/tmp/15-research-plan-input.json`、返却keyは `79d300dd9755ee530554f65719af581674330d51f0020e270a17ce26aebe9f18`、fetchは `"provider": "context7"`。MCP検索/ctx7 CLIで利用できず、ロール許可のbuiltin web_search＋web_extractで公式文書を取得した。Context7を使ったとは記載しない。[VERIFIED: 本調査seam/探索出力]

confidence seamの実結果は `webfetch --verified → LOW`、`web --verified → LOW`、`local --verified → LOW`。未知providerを格上げせず、実際にweb_searchを行い公式ページと照合後、`classify-confidence --provider websearch --verified` の **MEDIUM** を採用した。キャッシュは同keyで `source=web/provider=websearch/confidence=MEDIUM/kind=docs` としてprojectの `.planning/research/.cache` に保存。curated/userキャッシュには書かない。LOWだった試行やprovider不在を隠さない。[VERIFIED: 本調査seam出力; gsd-core/bin/lib/research-provider.cjs:15-35,46-68; gsd-core/bin/lib/research-store.cjs:62-70]

出典略号の展開（本セッションで全読込）：

- **追加architecture**: `_bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md`、AD-401〜403の署名/配線/parser/試験境界。
- **親architecture**: `_bmad-output/product/architecture-product/architecture-product.md`、AD-1〜13と継承未確認・既知失敗。
- **追加PRD**: `_bmad-output/initiative-r-4fa701dc/prd/prd-r-4fa701dc.md`、FR-401〜405/RULE-401〜403。
- **親PRD**: `_bmad-output/product/prd/prd-product.md`、RULE-1〜10と先行受入境界。
- **W**: `openspec/changes/r-4fa701dc/specs/word-first-output/spec.md`。
- **O**: `openspec/changes/r-4fa701dc/specs/result-ordering/spec.md`。
- **P**: `openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md`。
- **C**: `openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md`。
- **15-CONTEXT.md**: `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-CONTEXT.md`。
- 合成計画入力 `.planning/argonauts/r-4fa701dc-prd.md:1-460` と `.planning/REQUIREMENTS.md:41-45`、`.planning/ROADMAP.md:154-162` を照合。Phase15は `**Depends on:** Phase 13`、要求はREQ-28〜32。
- 公式文書：https://docs.python.org/3.14/library/argparse.html （action/allow_abbrev/help/error）。取得時表示3.14.11、公開/更新日の表示は今回抽出から確定していない。版/契約を日付だけで推定しない。
- tracked source `wordfreq/__main__.py` / `formatters.py` / `aggregator.py` / `sources.py` / `tokenizer.py` と `tests/test_cli.py` の対象範囲、`tests/test_formatters.py` 全文、`tests/test_reverse.py:730-745`。

## Assumptions Log

| Claim | 状態 | 扱い |
|---|---|---|
| 新しいword-first試験が30秒未満に収まる | 未測定・推定としても採用しない | 実装後の局所selector時間で確認 |
| 3.14のpytest不足＝製品非対応 | 採用しない | 環境不足と互換性を分離 |
| 同型reverseのprobe成功＝word-first成功 | 採用しない | 新機能の固定試験を別途要求 |

新しい方針をtraining由来の `[ASSUMED]` で確定した項目はない。配置/試験名/タスク分割は明示の計画提案、実装・全回帰・人受入結果ではない。

## Document Verification（今回実施）

`.planning/tmp/15-validate-research.py` を `/usr/bin/python3` で実行し、CONTEXTの決定・裁量・保留の各非空行の逐語包含、4仕様の **34 Scenario見出し** の対応表包含（W23/O4/P4/C3）、REQ-28〜32、必須section、今回の局所JUnitの30 testcaseとfailure/error/skippedなしを確認した。`git diff --check` は終了0。これは見出し/文書整合と既存限定baselineの検査であり、新機能34 Scenarioの実行証拠ではない。[VERIFIED: .planning/tmp/15-validate-research.py; 本調査terminal出力]

`query research-store get` でも保存した同keyを再取得し、`hit: true` / `stale: false`、provider websearch / confidence MEDIUMを確認した。生成した調査補助ファイルとproject cacheは `.planning` 内だけ、commit対象は本RESEARCH.mdだけとする。[VERIFIED: 本調査seam出力]

## Metadata

| Area | Confidence | 理由 |
|---|---|---|
| Standard Stack | MEDIUM | seam採用tier。宣言/実測版は原出力あり、新依存なし |
| Architecture | MEDIUM | 読込済みAD/実コードで境界照合、実装は未実行 |
| Pitfalls | MEDIUM | 公式文書＋両版の既存parser probe、限定baselineのみ |

研究日2026-12-10。計画時はsource/config/環境が変更されたら再確認する。新規試験・全suite・先行人確認の検証完了を本書から推定しない。
