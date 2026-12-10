# Phase 15: wordfreq --word-first - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-4fa701dc-prd.md)

<domain>
## Phase Boundary
値なし・既定無効・完全名限定の `--word-first` を追加し、textの単語列と回数列だけを交換する。REQ-28〜REQ-32（FR-401〜FR-405）を一括で計画する。本工程は計画文書のみ。製品実装・試験変更・次工程の起動・push・PRは行わない。
</domain>

<decisions>
## Implementation Decisions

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
</decisions>

<canonical_refs>
## Canonical References
Downstream agents MUST read these before planning or implementing.
- `.planning/argonauts/r-4fa701dc-prd.md` — 下記の承認PRD・4差分仕様・architecture全文を収録した計画入力（正）。
- `.planning/REQUIREMENTS.md` — REQ-28〜REQ-32。
- `.planning/ROADMAP.md` — Phase15、Phase13への依存。
- `_bmad-output/initiative-r-4fa701dc/prd/prd-r-4fa701dc.md` — FR-401〜FR-405、RULE-401〜RULE-403。
- `_bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md` — AD-401〜AD-403。
- `_bmad-output/product/prd/prd-product.md` — 親RULE-1〜RULE-9。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親AD-1〜AD-12。
- `openspec/changes/r-4fa701dc/specs/word-first-output/spec.md` — 主機能全Scenario。
- `openspec/changes/r-4fa701dc/specs/result-ordering/spec.md` — 行順と空結果。
- `openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md` — 割合列。
- `openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md` — 既存試験保守の許可境界。
- `wordfreq/__main__.py`, `wordfreq/formatters.py`, `wordfreq/aggregator.py` — 既存配線と処理責務。
- `tests/test_cli.py`, `tests/test_formatters.py`, `pyproject.toml` — 回帰基盤。既存ファイルはgit追跡を確認し、承認文書は変更しない。
</canonical_refs>

<specifics>
## Specific Ideas
`apple apple banana` は `apple\t2\nbanana\t1\n`。`zebra zebra zebra beta beta alpha` + top2/sort word は `beta\t2\nzebra\t3\n`。主入力の全Scenarioを原文参照し、上記要約だけで境界ケースを省略しない。
</specifics>

<deferred>
## Deferred Ideas
配布・対応OS/Python・CI・リリース保証、性能/大容量/streaming/出力書込み保証、成果指標は別要求。先行工程の人確認待ちと範囲外既知失敗は維持し、本計画で承認・解決済みにしない。
</deferred>
