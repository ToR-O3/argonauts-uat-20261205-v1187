# Phase 09: wordfreq --max-count - Context

**Gathered:** 2026-12-08
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-6b75f5a5-prd.md)

<domain>
## Phase Boundary

既存CLIに最大出現回数 --max-count N を追加する。REQ-19 / FR-201（機能）、REQ-20 / FR-202（help）、REQ-21 / FR-203（試験）を扱う。本工程では計画だけを作り、実装へ進まない。
</domain>

<decisions>
## Implementation Decisions

### 要求・境界（FR-201〜203 / RULE-201〜206）
- D-01: casefold・合算後の回数 count <= N を残す包含上限。残った回数、抽出、正規化は変更しない。省略時 None は有限上限なし、追加help/usage以外の既存stdout/stderr/終了動作を維持する。
- D-02: 完全名 --max-count（等号形式も含む）のみ受理し、--max / --max-c 等の短縮形は拒否する。全体の省略形無効化はせず既存引数・除外値解釈を保持する。
- D-03: Nの文法は ASCII `[0-9]+|-[0-9]+` の全体一致。先頭ゼロを許し、plus・前後空白・非ASCII数字・下線・非整数・欠落を拒否する。1以上、製品固有の数値上限なし。実行環境の整数変換桁数制限を解除しない。
- D-04: 重複時は全出現の表記・整数変換を検査し、全解析成功時だけ最後の整数値の1以上を検査する。途中の不正表記・欠落・正負の桁数超過は後続値で救済しない。
- D-05: 全引数解析が範囲検査に先行する。範囲は top → min-count → min-length → 指定されたmax-countの順。最初の1件だけを入力読込前にstderr、stdout空、終了2で通知。1未満は対象名と1以上、正負の桁数超過は範囲でなく対象名と整数変換桁数超過の原因を明示する。
- D-06: 指定語除外・min-count・min-lengthとの全条件を満たす候補のみを残す。max < min でもエラー・補正にせず有効入力を読んだ上で正常な空結果。top省略は10、上限外の語で不足を補わない。
- D-07: 一度計数 → 指定語除外 →（percent時のみ別渡し分母取得）→ min-count → max-count → min-length → 頻度降順/同頻度Unicode符号位置昇順のtop → sortによる表示整列 → 共通formatter。sortは選択集合を変更しない。
- D-08: percent分母は指定語除外後、全回数/長さ選別とtop前の総出現回数。上限で減らさない。既存の小数点以下2桁half-up、textの%列とJSONの%なし文字列を保持する。
- D-09: 両形式の構造・語・実回数・順序・割合・改行を維持。空はtext 0バイト、JSON []と改行、stderr空・終了0。空時のゼロ除算・NaN・仮行なし。有効引数の入力取得/UTF-8失敗はstdout空・stderr通知・終了1。
- D-10: 入力なしhelpはstdout・終了0・stderr空。--max-count N、整数1以上、N超過語を外す意味と一致語は残す意味、上限なしと `default: none` を説明する。

### API・責務（AD-201〜204、親AD-1〜10を継承）
- D-11: wordfreq/aggregator.py に `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]` を設ける。正規化・合算済み正回数Counterを入力とし、Noneでは全件コピー、整数では count <= maximum だけを新Counterへ残す。入力不変、空も新Counter、再抽出/再正規化なし。既存filter_min_count / filter_by_length / top_wordsの公開契約を変えない。
- D-12: CLIだけが引数検証・配線・副作用・終了を所有。葉同士・葉からCLIの依存なし。両formatterへ同一list[tuple[str,int]]と別のtotal_countを渡し、formatterに上限引数・再選別を追加しない。
- D-13: aggregator単体で包含境界・合算済みキー・Noneの独立コピー・入力不変・空を検査。CLI subprocessで差分仕様の全シナリオを追跡し、両形式の具体的期待値とstderr/終了コードを照合する。整数桁数試験は実際の有限上限から構成する。完全名/等号/非対応表記/先頭ゼロ/大きな整数/重複/途中失敗/複合優先順/helpも含める。
- D-14: 誤実装（包含境界逆転、top後除外、上限後分母、word順top、省略有限上限、桁数原因不明、help上限なし欠落）を試験が検出する。既存試験も併走し、追加help/usage以外の互換性を検証する。試験成功を人の受入・利用者成果の証明としない。

### 具体的な受入例（全シナリオはcanonical PRD内差分仕様が正）
- D-15: `apple apple apple banana banana cherry` / max2 → banana2,cherry1。`Apple apple BANANA` / max1 → banana1。`b a a` 上限省略textは `2\ta\n1\tb\n`、JSONは a2,b1 と改行。
- D-16: `a a a bb bb ccc` / min2,max2 → bb2。`a a bb bb ccc ccc dddd` / exclude BB,length2,min1,max2 → ccc2,dddd1。
- D-17: `a a a z z b b c` / max2,top2 → b2,z2。`x x x x z z z b b a` / max3,top2,sort word → b2,z3、aは選ばない。
- D-18: 上記apple/banana/cherry / max2,top1,percent → `2\tbanana\t33.33%\n`、JSON percentは文字列33.33。`the the apple apple apple banana banana c dddd` / exclude THE,max2,min2,length2,top1,sort word,percent → banana2、28.57、分母7。

### 依頼者の追加受入例（2026-12-08）
- D-19: 入力 `x x y` に `--max-count 1 --format json` を指定し、stdoutが `[{"word": "y", "count": 1}]\n` の1行、stderr空・終了0となる自動試験を1つ追加する。それ以外の計画内容・契約は変えない。

### Claude's Discretion
- helper内部の変数、parser内部のhook配置、試験名と配置、局所的な実装/試験分割は既存構造から選べる。固定済みのAPI・None・非破壊性・文法・検査順序・分母・両形式の契約は変えられない。
</decisions>

<canonical_refs>
## Canonical References

Downstream agents MUST read these before planning or implementing.
- `.planning/argonauts/r-6b75f5a5-prd.md` — 本工程の正本。feature PRD、`openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md`全差分仕様、feature architecture本文を結合している。全シナリオを省略せず扱う。
- `_bmad-output/initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md` — feature PRD FR-201〜203、RULE-201〜206。
- `openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md` — 個々の受入シナリオ。
- `_bmad-output/initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md` — AD-201〜204。
- `_bmad-output/product/prd/prd-product.md` — 親FR-3〜8、RULE-1〜7、変更境界、既存の人受入待ち。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親AD-1〜10、依存・割合・表示順・既存選別。
- `.planning/ROADMAP.md` — Phase9、Phase8依存、REQ-19〜21。
- `.planning/REQUIREMENTS.md` — REQ-19〜21と既存要求。
- `wordfreq/aggregator.py`, `wordfreq/__main__.py`, `tests/test_aggregator.py`, `tests/test_cli.py`, `pyproject.toml` — 現行実装・試験・環境。
</canonical_refs>

<specifics>
## Specific Ideas

差分仕様の各Scenarioに実行可能な試験を対応させる。既存文書の短縮形受理・sort/percent未導入という歴史的記述を新機能に持ち込まない。
</specifics>

<deferred>
## Deferred Ideas

最大長・新sort・除外照合変更・出力形式追加・抽出/Unicode正規化変更・GUI/ネットワーク入力・外部基盤/DB/キャッシュ/新認証は範囲外。依存追加、既存API/親文書/既存仕様の再設計、配布・対応環境・大容量性能保証、出力書込み失敗や不正helper入力の新保証も追加しない。既存の人確認待ち・未検証事項は維持し、実利用成果は未検証とする。
</deferred>
