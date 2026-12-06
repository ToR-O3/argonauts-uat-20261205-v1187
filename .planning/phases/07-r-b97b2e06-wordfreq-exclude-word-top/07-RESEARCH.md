# Phase 07: wordfreq 除外語指定 — Research

**Researched:** 2026-12-07（JST、依頼で指定された観測日）
**Domain:** ローカル Python CLI／Unicode 完全一致除外／既存パイプライン接合
**Confidence:** MEDIUM（公式資料の seam 分類。現行コード・試験の観測は直接検証済み。公開契約の衝突は未解消）

<user_constraints>
## User Constraints (from CONTEXT.md)

以下は `07-CONTEXT.md:16-42,73-75` の原文。調査によって上書きしない。

<!-- DATA_48484b76_START -->
### 繰り返し・比較と純粋処理
- D-01: --exclude WORD は一値 append・既定 []・metavar WORD。双方を Unicode casefold 後に完全一致する全出現を除外する。部分一致・正規表現・意味除外・既定除外語・除外ファイルを追加しない。
- D-02: 指定値を語分割・trim・NFC/NFD追加正規化しない。本文の既存 iter_tokens と \\w+ 抽出を変えない。don't、apple pear、空文字、前後空白は値全体で比較する。NFD cafe + U+0301 は既存分割の cafe のままで NFC café 指定に一致しない。
- D-03: tokenizer が normalize_exclusions(values: Iterable[str]) -> frozenset[str] を所有し、各値全体を casefold する。CLI は解析後に一度呼び、aggregator へ渡す。CLI／集計で別の正規化を持たない。
- D-04: aggregator が exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str] を所有する。元 Counter を変更せず、新 Counter に非一致キーと元の回数を移す。CLI 共通経路は iter_tokens → count_words → exclude_counts → top_words → formatter。除外は計数後・上位選択前に一度。葉同士や葉からCLIへの依存を追加しない。
- D-05: 重複（The/the含む）・不一致値は無通知、stderr 空・終了0、重複は結果不変、不一致のみなら指定なしと同じ。ただし別の引数／入力エラー契約を優先する。除外なしも空集合で同一経路。

### 上位・空結果・既存契約
- D-06: 除外で空いた上位枠を残る語で満たし、頻度降順・同数はcasefold文字列のUnicode符号位置昇順を維持。a a a b b c c d から a を除外し top2 なら b:2,c:2。両形式共通 list[tuple[str,int]] を維持し formatter で再選別しない。
- D-07: 全語除外は text stdout 0バイト、JSON [] と改行、stderr 空・終了0。指定なしの --top/--format、入力取得・復号エラー、既存省略形を維持する。既存 sources/tokenizer/aggregator/formatters の責務、ローカル単一同期呼出し、入力読取りのみを維持。
- D-08: 引数解析と --top >= 1 の検証を入力取得より先に行う。不正top（0,-1）は '--top must be >= 1' を含むstderr・終了2・空stdout。入力取得／UTF-8復号失敗は既存stderr・終了1・空stdout。--exclude の有無双方を検証する。

### 引数境界とhelp
- D-09: 既存 argparse 一経路で --e/--ex の一意前方一致を受理し、曖昧な省略はstderr・終了2。--t 1 --f json の従来動作を除外あり／なしで維持する。独立 argv 書換え経路を作らない。
- D-10: 先頭ハイフン値は --exclude=VALUE で受理するが語への一致とは別。空白区切りで先頭 '-' の値を受理するのは ASCII 全体一致 -(?:[0-9]+|[0-9]*\.[0-9]+) のみ。CLI parser所有の明示判定でPython版差を吸収する。-5,-0,-12,-.5,-0.5は受理、-word,-1e3,-1_000,-0x5,-inf,-1.,-５は空白区切りで引数エラー。等号形式は受理し非一致なら無変更。--exclude単独は値欠落・空stdout・stderr・終了2。--exclude in.txt は値を消費した後のfilename欠落として区別する。
- D-11: help はファイル不要・stderr空・終了0。--exclude WORD、繰り返し、casefold完全一致、非分割値、NFC/NFD非同一視と結合文字の語境界、等号形式と受理／一致の違い、負数形のASCII範囲、-wordと-5の違い、一意省略受理と将来曖昧化のため完全形推奨を説明する。
- D-12: --exclude説明欄に '--exclude the --exclude a' の例を1つと '--exclude=-word' を載せる。空白位置の折返し・字下げは許可、トークン内はハイフン位置も分割禁止。CLI所有formatterが保証する。subprocess envは呼出元を継承しCOLUMNSだけ20,40,80で上書き。説明欄の空白・改行・字下げを単一空白に正規化して両例と2語例1つ、stderr空・終了0を確認する。

### 条件付き要求とスコープ
- D-13: REQ-16/FR-103 は条件付き接合契約として記録する。--percentを今回追加しない。別途導入時、分母は除外後かつtop前の総出現回数、a a a b b cでa除外top1なら b の割合は2/3*100。全語除外・空入力・語なし入力の分母0は理由によらず空結果（text0バイト、JSON[]改行、stderr空、終了0）、0除算／NaN禁止。丸め・書式・受渡しは導入時に定める。今回の整数ペアとformatterは変更しない。
- D-14: --sortを今回追加せず実行受入にしない。別途導入時は頻度上位集合を確定した後に表示順だけ変更する。親AD-2の固定順序を上書きせず、導入工程で親契約の変更・承認を得る。
- D-15: 実行時は既存標準ライブラリのみ、pyproject.tomlは変更しない。DB・共有キャッシュ・ネットワーク・provider・設定ファイル・秘密・常駐サービス・監視を追加しない。試験合格は利用者成果の実証や未指定の対応OS/Python・性能・stdout失敗保証ではない。
- D-16: 規範シナリオの全文は openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md の全Scenarioを保持する。単体試験と実CLI subprocessを実装前に追加し、繰り返し・Unicode/NFD・非分割値・引数境界・上位補充・両形式・空結果・指定なし・入力失敗・helpを覆う。先行フェーズの未確認UAT・prohibitionsを承認済み扱いにしない。

### Claude's Discretion
- 新規単体試験のファイル名、fixture、試験分割、内部helperの命名と実装細部。上記規範・API責務と既存契約に反しない範囲に限る。
- 現在の実装と入力文書に差があれば調査結果として明示し、承認なしに公開契約や承認済み仕様を訂正しない。

## Deferred Ideas

--sort/--percent本体・併用実行試験・受入は別導入工程。除外ファイル・部分一致・regex・語分割変更は対象外。配布・更新・OS/Python追加保証・大容量／streaming・stdout書込失敗保証は親Deferred再開条件に従う。実利用者成果の計測は今回の受入範囲外。
<!-- DATA_48484b76_END -->
</user_constraints>

## Summary

[VERIFIED: wordfreq/__main__.py:19-79; wordfreq/tokenizer.py:6-18; wordfreq/aggregator.py:6-28] 現行実装には `--sort`、`--percent`、`--min-count`、`--min-length` が存在する一方、除外用 API と CLI オプションは未実装。実 CLI の除外呼出しは `wordfreq: error: unrecognized arguments: --exclude a`、終了2だった。Phase07 は新たな除外の縦切りを追加する段階であり、前段階の機能を消して簡略パイプラインへ置換してはならない。

[VERIFIED: _bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md:34-36,63-73; _bmad-output/product/architecture-product/architecture-product.md:78-106; 07-CONTEXT.md:35-42] **計画上の最重要点は仕様の時点差である。** 追加 PRD／AD-104／CONTEXT は割合と表示順を「未導入・条件付き」としているが、親契約・実コードには導入済み。とりわけ親 AD-5 の元全件分母と除外仕様の除外後分母は、除外を指定した割合呼出しに対して同じ意味ではない。調査者はどちらにも訂正・承認を与えない。計画は FR-101/102 の独立作業と、接合の判断 checkpoint を分離し、REQ-16 を実装済み／受入済みにしない。

**Primary recommendation:** D-01〜12 の試験先行 tracer を既存責務内に計画する。既存機能の削除・再導入、割合分母の無断変更、条件付き Scenario の無断昇格を禁止する。公開契約が交差する配線変更前に、下記 C-1〜C-3 の人の範囲判断を置く。

## Architectural Responsibility Map

[VERIFIED: _bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md:25-46,50-76; wordfreq/__main__.py:57-80] 本製品の tier は Web ではなく、単一同期 CLI shell と純粋 core。

| Capability | Primary Tier | Secondary Tier | Rationale |
|---|---|---|---|
| 引数解析・失敗優先順・help | CLI shell | 標準 argparse/textwrap | AD-101。入力取得より先に判断 |
| 指定値全体の casefold | tokenizer core | CLI は一回呼ぶだけ | AD-102。既存の本文抽出と混同しない |
| 非破壊の除外・回数保持 | aggregator core | CLI が順序を配線 | AD-103。両形式共通の候補に一度適用 |
| 頻度上位選択 | aggregator core | CLI | 現行 `top_words` を維持 |
| 表示整列・割合分母の接合 | CLI shell | aggregator/formatter | 現行機能あり。変更範囲は C-1〜C-3 の解決が先 |
| UTF-8 ファイル取得 | sources boundary | OS 権限 | `open(self._path, "r", encoding="utf-8")` を維持 |
| text/JSON 直列化 | formatter core | CLI stdout | 再選別を追加しない |

[VERIFIED: gsd-tools graphify status 実行結果] graphify は `"disabled": true`、`"graphify is not enabled"`。有効な graph はこの入口では得られず、semantic query と freshness 判定は適用不能。設定は変更せず、上表は開いた一次ファイルから導いた。

<phase_requirements>
## Phase Requirements

[VERIFIED: .planning/REQUIREMENTS.md:22-24,43-45; _bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md:63-67] 対応 ID は次のとおり。現在の追跡値はすべて `Pending`。

| ID | Description | Research Support |
|---|---|---|
| REQ-14 = r-b97b2e06/FR-101 | `--exclude WORD` の繰り返し指定による複数語除外 | tokenizer 正規化 API、aggregator 非破壊変換、計数後 top 前の適用、引数境界と回帰試験 |
| REQ-15 = r-b97b2e06/FR-102 | `--help` に指定方法・繰り返し・比較規則・2語例を表示 | CLI 所有 formatter、幅別 subprocess、説明欄だけの空白正規化 |
| REQ-16 = r-b97b2e06/FR-103 | `--percent` 導入後、除外後の総出現回数を分母とする割合 | 条件付き接合契約として保持。現時点の仕様衝突と checkpoint を明示し、今回の実行受入へ自動昇格しない |
</phase_requirements>

## Project Constraints (from HERMES.md)

[VERIFIED: 本セッションの read_file による存在確認; .planning/config.json:3,21-26,50-52,65-66] `./HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills/`、`.agents/skills/` はいずれも not_found。`"agent_skills": {}`、agent-skills query の出力も空。追加の project skill 指示は得られなかった。設定は `"commit_docs": true`、`"research": true`、`"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。

この調査は実装・branch 切替・push・PR・Kanban 遷移を行わない。既存 dirty ファイルを触らず、研究文書だけを commit 対象にする（依頼の制約）。

## Standard Stack

| Library / Tool | Version | Purpose | Provenance |
|---|---|---|---|
| Python | 実測 `3.14.9` | 実行・標準ライブラリ | [VERIFIED: python3 --version と scratch probe 実行結果] |
| wordfreq | `version = "0.1.0"` | 現行ローカルパッケージ | [VERIFIED: pyproject.toml:5-8] |
| argparse / re / collections / textwrap | 実測 Python に同梱、独立版なし | 既存 parser、ASCII 境界判定、Counter、help 折返し | [VERIFIED: wordfreq/__main__.py:2-4,19-54; wordfreq/aggregator.py:2-3] [CITED: https://docs.python.org/3.14/library/textwrap.html] |
| pytest | 実測 `9.2.0` | 既存開発試験 | [VERIFIED: python3 -m pytest --version 実行結果; tests/test_cli.py:38-47] |
| setuptools | 宣言 `"setuptools>=61"`、installed version 未調査 | 既存 build backend のみ | [VERIFIED: pyproject.toml:1-3] |

[VERIFIED: pyproject.toml:8-11; 07-CONTEXT.md:37] 実行依存の宣言は `dependencies = []`、開発用は `dev = ["pytest"]`。追加 install・pyproject 編集は不要かつ禁止。外部パッケージを推薦していないため package-legitimacy／registry lookup は非該当。既存開発依存を再固定しない。

[CITED: https://docs.python.org/3.14/library/argparse.html] [VERIFIED: python3 --version 実行結果] 取得した 3.14 文書の検索結果は `3.14.10 documentation`、実行環境は `3.14.9`。文書追従版を実測パッチ版・全対応環境保証と同一視しない。最新版採用の計画ではない。

## Architecture Patterns

### Data-flow diagram

以下は設計上の配置図。`EXCLUDE` は **planned**、分母接合は **要判断**。前段の既存選別を省略してはならない。[VERIFIED: wordfreq/__main__.py:57-79; feature architecture:62-76]

```text
argv -> existing parser -> validation -> normalized exclusion set (planned)
                 | errors/help -> stderr/exit2 or stdout/help/exit0
local UTF-8 file -> read -> extract + casefold -> count once
                                                  |
                           exclude matching keys (planned)
                                                  |
                         existing count / length selection
                                                  |
                       frequency top -> existing display order
                                                  |
                       same pairs -> text / JSON -> stdout

percent branch: current full-count total -> formatter
               future excluded-count total -> [C-1/C-3 checkpoint first]
read/decode failure -> InputError -> CLI stderr / exit1 / no stdout
```

### Component Responsibilities

| Component | Current observation | Planned addition / constraint |
|---|---|---|
| `wordfreq/__main__.py` | `WordfreqParser`、`build_parser`、`main`、選別・総数・sort を配線 | 除外引数と一回の正規化・除外を同じ経路へ追加。接合位置は既存契約を保存する承認済み計画が必要 |
| `wordfreq/tokenizer.py` | `_WORD_RE = re.compile(r"\w+", re.UNICODE)`、`token.casefold()` | planned `normalize_exclusions(values: Iterable[str]) -> frozenset[str]`。本文抽出は不変 |
| `wordfreq/aggregator.py` | Counter の非破壊選別と `sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]` | planned `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]` |
| `wordfreq/formatters.py` | `total_count: int | None = None`、JSON `word`/`count`/条件付き `percent` | 整数ペアを維持。ここへ除外・再ソートを入れない |
| `wordfreq/sources.py` | UTF-8 読取り、`InputError` | 変更不要 |

[VERIFIED: wordfreq/__main__.py:19-24,57-79; wordfreq/tokenizer.py:6-18; wordfreq/aggregator.py:16-28; wordfreq/formatters.py:13-29; wordfreq/sources.py:17-22; feature architecture:62-68] 上表の新規2関数は設計契約として確認したもので、現実装に存在すると主張していない。

### 接合衝突と計画 gate

| ID | 食い違いと証拠 | 計画での扱い |
|---|---|---|
| C-1 | 追加 PRD:36,67,73 は `--sort`・`--percent` を未実装扱い。現 CLI:41-53,72-79 と実 subprocess は両者を実行する | D-13/14 を独断で取り消さず、既存機能を削除・再追加しない。除外との組合せの今回範囲は人の checkpoint にする |
| C-2 | feature architecture:44,76 は親の固定表示順と将来親変更を前提。一方 product architecture:60-64,90-94 は既に `word` 表示を承認済みとして記録 | 親 AD-7 を未実装と扱わない。文書の時点差をそのまま提示し、今回はどの接合受入まで行うか承認を得る |
| C-3 | feature architecture:68 の簡略経路には既存の回数・長さ選別がない。同:76 の除外後分母と product architecture:82,100,106 の元 counts 分母が交差する | 下限選別は温存。除外後／下限前の分母へ変えるか、今回 defer するかを自動選択しない。parent AD-5 等の解釈・改訂が必要なら明示承認を先行 |

[VERIFIED: 上記各一次資料の引用箇所; 07-CONTEXT.md:40-42] この相違は PRD が仕様へ委譲した詳細の確定とは異なる。D-02／D-10 等を採用することと、最新の親公開契約を書き換えることを混同しない。

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| 繰り返し・省略・引数欠落 | argv の独立再走査／書換え／別 parser | 既存 `WordfreqParser` に append を追加 | [VERIFIED: feature architecture:54-56] AD-101 が一経路を固定 |
| 大文字小文字の一致 | lower／独自 Unicode 対応表／NFC | 指定値全体の `str.casefold()` | [CITED: https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold] ß の casefold は lower と異なる |
| 順位・形式別除外 | formatter 内フィルター・再計数 | 非破壊 Counter 変換 + 既存 top | [VERIFIED: feature architecture:68-70; aggregator.py:26-28] |
| help の非分割 | 文字数で手動スライス | CLI 所有 HelpFormatter と textwrap の非分割設定 | [CITED: https://docs.python.org/3.14/library/textwrap.html] 両 break 設定を明示する |
| 保存・ネットワーク | 除外語 DB、provider、設定ファイル | 呼出し内 frozenset | [VERIFIED: feature architecture:106; 07-CONTEXT.md:37] |

## Common Pitfalls

1. **Python 版差をデフォルト parser に任せる。** [CITED: https://docs.python.org/3.14/library/argparse.html] 3.14 の負数認識拡大は公式に記載される。[VERIFIED: scratch/07-probe.py 実行] 実測の既存 parser へ一時的に append だけ追加すると、禁止側の `-1e3`、`-1_000`、`-0x5`、`-1.`、`-５` をすべて受理した。実際の不適合出力の抜粋：`parser default '-1e3' OK ['-1e3']`、`parser default '-５' OK ['-５']`。メタデータの欠落から互換性を推測したのではなく、仕様を反証する実行結果である。
2. **全 parser の負数 matcher を ASCII 化する。** [VERIFIED: scratch/07-legacy-probe.py 実行] 一時的な `_negative_number_matcher` 変更は除外の行列を通すが、既存 `--top -５`、`--min-length -1_0` も変える。例：変更前 `--top -５` は `top: -5` として解析、変更後は `wordfreq: error: argument --top: expected one argument`。既存 lower-bound 診断への到達を変えるため、そのまま採用しない。parser 内の除外 action に局所化した境界処理を計画し、等号／省略形／既存負数表記を一緒に試験する。private extension の詳細は未検証で、局所 spike と回帰確認を実装前タスクにする。
3. **狭幅で help のハイフンが分断される。** [VERIFIED: scratch/07-probe.py 実行] `COLUMNS=20` では既定整形が `and --exclude=\n    -word` を生成した。[CITED: https://docs.python.org/3.14/library/textwrap.html] `break_long_words=False` と `break_on_hyphens=False` の双方が必要。片方だけでは保証しない。usage 全体ではなく除外の説明欄を検査する。
4. **除外値を本文 tokenizer に通す。** [VERIFIED: tokenizer.py:6-18; exclusion spec:31-37] 指定値の `don't` や `apple pear` は値全体。NFD 結合文字で本文が区切られる事実を、NFC 同一視で「改善」しない。実測 tokens は `['strasse', 'strasse', 'cafe', 'café']`。
5. **top 後に除外して枠を失う／元 Counter を破壊する。** [VERIFIED: exclusion spec:39-47; feature architecture:68] 新 Counter の独立性と元回数・順位の維持を単体試験し、top 補充を両形式の subprocess で確認する。
6. **既存 pipeline identity 試験が新規 Counter を拒む。** [VERIFIED: tests/test_cli.py:800-856,1329-1413] 既存試験は `self.assertIs(counts, values["counts"])`、呼出し順 `['count', 'total', 'min-count', 'min-length', 'top', 'sort', 'formatter']` を固定する。新しい非破壊段階を挿入すれば更新対象になり得るが、結果 oracle・非破壊・既存分母保証まで都合よく弱めない。接合の承認後、必要な差分だけを計画する。
7. **試験 pass を人の受入へ転記する。** [VERIFIED: .planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-UAT.md:17-27,38-40; product architecture:189] `result: pass` と本文の「人の明瞭性・受入・成果の判断は未実施」が併存する。既存 `human_needed` と `unverified` / `flagged` を維持する。

## Code Examples

完成実装ではなく、計画に利用する既存／規範の小さな形だけを示す。

### 既存非破壊選別の形

[VERIFIED: wordfreq/aggregator.py:16-18] 現行関数は `filter_min_count`、処理式は以下の原文。新規 `exclude_counts` は AD-103 の別契約であり、この既存関数を改名・流用して置換しない。

```python
return Counter({word: count for word, count in counts.items() if count >= minimum})
```

### 既存 subprocess 境界

[VERIFIED: tests/test_cli.py:43-47] 原文の実 CLI helper。新規試験でも同じ `sys.executable`・別ストリーム・timeout の形を使い、help 幅試験は D-12 に従い `os.environ.copy()` の `COLUMNS` だけ上書きする。

```python
return subprocess.run(
    [sys.executable, "-m", "wordfreq", *map(str, args)],
    cwd=ROOT, capture_output=True, text=True, timeout=10,
)
```

### 新規 API は設計契約（planned）

[VERIFIED: feature architecture:62,68] 宣言されている契約は `normalize_exclusions(values: Iterable[str]) -> frozenset[str]` と `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]`。前者は値全体の casefold、後者は正規化済みキーとの集合照合を所有する。現時点で import できると仮定しない。

## State of the Art

[CITED: https://docs.python.org/3.14/library/argparse.html] argparse の現行負数認識は古い整数／小数だけの想定より広い。Phase07 は言語ランタイムの判定範囲ではなく、承認済み ASCII 文法を固定する必要がある。CLI ライブラリの入替えは行わない。

[VERIFIED: product architecture:39-42,176-180; wordfreq/__main__.py:41-79] 先行 feature 文書の「未導入」は現在の機能不在の証拠ではない。本フェーズでも実コード、現在の親、追加仕様のすべてを区別して扱う。

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| A1 | [ASSUMED] 既存の負数文法を変えずに、除外 action だけへ局所化した argparse 拡張を実現できる | Common Pitfalls / Validation | 詳細方式の互換性を未実証。実装前 spike と既存／除外の構文行列を必須にし、未解決なら checkpoint に戻す |

その他の観測は開いた一次資料・実行結果・公式引用に限定した。公開契約の時点差は仮定で埋めず Open Questions に残した。

## Open Questions

**G-01 — 既存機能との接合範囲の承認が必要。** 次の判断事項は調査者が選択しない（OQ-101 の分母そのものを再質問するものではない）。

- 「現コードでは --sort と --percent が導入済みです。D-13/14 の条件付き契約・今回受入除外を維持する範囲と、既存機能との除外併用を今回検証する範囲を明示してください。」
- 「除外後分母を既存 --percent に接続する場合、親 AD-5 と既存 min-count/min-length の分母契約への適用関係を承認してください。追加仕様・親契約を無断訂正せず、どの文書と受入範囲を変更するか指定してください。」

[VERIFIED: 07-CONTEXT.md:35-42; feature architecture:76; product architecture:82,100,106] 計画作成は可能だが、これらを実装者の裁量へ隠さない。FR-101/102 の独立部分を先行しても、未承認の併用挙動を完了・互換保証に数えない。OQ-101 は回答済みのまま保持する。

## Environment Availability

[VERIFIED: 実行コマンド出力] Python `3.14.9` と pytest `9.2.0` は利用可能。`ctx7` は `command -v ctx7` で見つからず、可視ツール一覧にも Context7 MCP はなかった。seam は docs の fetch provider に `context7` を返したため、許可された web_search／web_extract で公式資料へ fallback した。追加 install はしていない。外部サービスはこの製品に不要。

Runtime State Inventory は省略：これは名称変更／データ移行ではなく、呼出し内の除外機能追加である。[VERIFIED: 07-CONTEXT.md:10,37; sources.py:17-22] 永続状態や OS 登録の不存在を全ホストについて証明したという意味ではない。

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | pytest `9.2.0`、既存 unittest.TestCase も pytest が収集 |
| Config file | `pyproject.toml` は build/project 宣言のみ、開いた全文に pytest 専用 section なし。既存 tests を既定収集 |
| Quick unit command | `python3 -m pytest -q -p no:cacheprovider tests/test_tokenizer.py tests/test_aggregator.py` |
| Quick shell command | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k 'help_contract or existing_grammar or argument_diagnostics'` |
| Planned exclusion quick | 同じ対象に `-k exclude` を追加できるよう新規試験名を統一（planned。現時点で coverage があるという意味ではない） |
| Full suite command | `python3 -m pytest -q -p no:cacheprovider --basetemp "$TMPDIR/07-pytest-full"` |

[VERIFIED: tests/test_cli.py:10-47; tests/test_aggregator.py:5-22; pyproject.toml:1-14; 本セッション実行結果] baseline は quick unit **15 passed, 4 subtests passed in 0.05s**、quick shell **10 passed, 1492 deselected in 0.54s**、full **1551 passed, 10 subtests passed in 67.32s**。全体は30秒を超えるため各 task で全直積を回さず、quick を30秒以内の feedback に用い、wave/phase gate で full を実行する。既存 green は未実装の除外を検証したことにはならない。

### Phase Requirements → Test Map

[VERIFIED: exclusion spec:9-173; tests/test_tokenizer.py:1-60; tests/test_aggregator.py:1-138; tests/test_cli.py:1-1472] 既存3ファイルはあるが除外固有試験は追加が必要。以下の test 名は **planned**。

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| REQ-14 | 値全体 casefold・重複・空文字・NFD 非同一視、Iterable 入力 | unit `test_normalize_exclusions_*` | quick unit + `-k exclusions` | 既存 tokenizer 試験ファイル、ケースは Wave0 |
| REQ-14 | 新 Counter・元不変・空集合／不一致／全除外・回数保持 | unit `test_exclude_counts_*` | quick unit + `-k exclude` | 既存 aggregator 試験ファイル、ケースは Wave0 |
| REQ-14 | 両形式の繰返し・非分割値・上位補充・空結果・指定なし | real subprocess `test_exclude_outputs_*` | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_outputs` | 既存 CLI ファイル、ケースは Wave0 |
| REQ-14 | 等号／空白・負数全境界・e/ex/t/f・欠落とfilename消費・曖昧省略 | parser + subprocess `test_exclude_parser_*` | 同 CLI に `-k exclude_parser` | Wave0 |
| REQ-14 | 入力／復号失敗、top 0/-1 の先行検証、読み取り未実行 | subprocess + monkeypatch `test_exclude_errors_*` | 同 CLI に `-k exclude_errors` | Wave0 |
| REQ-15 | help 意味要素・2語例1個・等号例・全幅・入力不要 | subprocess + no-read guard `test_exclude_help_*` | 同 CLI に `-k exclude_help` | Wave0 |
| REQ-16 | 条件付き分母・分母0の契約保持、G-01 未解決の明記 | document/plan review | 当面は人の scope checkpoint。実行組合せは自動昇格しない | 条件付き spec:154-173。実行試験は承認まで deferred |

### Normative Scenario Coverage Ledger

以下は spec の全 Scenario を取りこぼさないための列挙。計画は元の WHEN/THEN 全文を併読し、名前だけで期待値を再発明しない。[VERIFIED: openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md:15-173]

| Source lines | Scenario | Planned group / disposition |
|---|---|---|
| 15-17 | 複数語と重複指定 | outputs |
| 19-21 | Unicode casefold による一致 | unit + outputs |
| 23-25 | 正規化後の重複と不一致語は無通知 | outputs、両形式のstderr/exitも確認 |
| 27-29 | 不一致語だけの指定は結果を変えない | outputs |
| 31-33 | 指定値を語分割しない | unit + outputs |
| 35-37 | NFD 入力と NFC 指定を同一視しない | unit + outputs |
| 45-47 | 除外で空いた順位を残る語で満たす | outputs |
| 55-57 | 全語を除外する | outputs、text byte lengthも確認 |
| 59-61 | 除外指定なし | baseline compatibility |
| 69-71 | 入力取得と復号の失敗 | errors、除外有無 |
| 73-75 | 不正な上位件数は入力取得より先に失敗する | errors、除外有無 |
| 83-85 | help の確認 | help + no-read guard |
| 87-89 | 先頭がハイフンの値 | parser + outputs |
| 91-93 | 除外語の欠落 | parser |
| 95-97 | 空白区切りの先頭ハイフン値 | parser |
| 99-101 | 空白区切りの負数形の値 | parser + outputs |
| 103-105 | ファイル名を除外語として消費する | parser、診断の区別 |
| 107-109 | 空白区切りで受理する負数形の境界 | parser、列挙値すべて |
| 111-113 | 負数形の範囲外は等号形式で指定する | parser、列挙値×両構文 |
| 121-123 | 幅によらず両方の除外例を確認する | help、COLUMNSのみ20/40/80 |
| 131-133 | 一意な省略形の受理 | parser + outputs |
| 135-137 | help で完全形を推奨する | help |
| 139-141 | 既存オプションの省略形を維持する | parser、除外有無 |
| 149-152 | 表示順で上位の集合を変えない | 条件付き保持。G-01前は実行受入へ追加しない |
| 160-163 | 除外後の分母を上位選択で減らさない | 条件付き保持。同上 |
| 165-168 | 割合の分母が0になる | 条件付き保持。同上 |
| 170-173 | 空入力と語のない入力の割合 | 条件付き保持。同上 |

### Sampling Rate

- Per task commit: 変更層の quick unit + exclusion targeted subprocess（新規ケースを先に RED 確認）。
- Per wave merge: full suite。既存 min-count/min-length/sort/percent の除外指定なし互換を落とさない。
- Phase gate: full green と全 Scenario の実装対象／条件付き disposition を照合。G-01 の判断前に条件付き契約を完了印へ変えない。既存人確認待ちは解除しない。

### Wave 0 Gaps

- [ ] G-01 scope checkpoint を計画へ置く。接合仕様を silent reconcile しない。
- [ ] 既存 tokenizer/aggregator 試験ファイルへ上記 planned API の試験を追加し、未実装で RED を記録。
- [ ] CLI exclusion tracer・引数境界・両形式・help 幅 fixture を追加。全 Scenario ledger を各 test に対応付ける。
- [ ] parser 局所化の spike。全体 matcher 変更案が既存の負数構文を変える反例を regression に追加。
- [ ] 呼出し identity の既存試験更新範囲を明示。元全件不変・既存機能の assertion を消さない。
- [ ] 曖昧省略の試験は production へ偽の option を追加せず、一時 parser fixture のみで作る。
- [ ] 入力不変・ローカル副作用境界を除外ありで検証。framework install・新規 conftest は現時点で必須ではない。

## Security Domain

[VERIFIED: .planning/config.json:50-52] ASVS level は `1`、blocking threshold は `"high"`。以下はローカル CLI の脅威分類であり ASVS 適合認証ではない。

### Applicable ASVS Categories

[CITED: https://cheatsheetseries.owasp.org/IndexASVS.html] 取得した公式 index は **5.0.x** を明示するため旧版の V2=Authentication 等と混在させない。config は ASVS の版を固定していないので、この対応表の版を明記する。

| ASVS 5.0.x Category | Applies | Local control / boundary |
|---|---|---|
| V1 Encoding and Sanitization | 部分適用 | 指定語をコードや regex として評価しない。JSON は既存 serializer |
| V2 Validation and Business Logic | 適用 | argparse、一値 append、ASCII 境界、検証先行、Unicode 全体一致 |
| V5 File Handling | 部分適用 | 単一 UTF-8 ファイルを読取りのみ。upload/download 機能なし |
| V6 Authentication / V7 Session Management | 非該当 | ローカル単一呼出し。認証／session を新設しない |
| V8 Authorization | OS 境界のみ | ファイルアクセスは実行ユーザー OS 権限。任意に sandbox や path allowlist を追加しない |
| V11 Cryptography / V12 Secure Communication | 非該当 | 暗号・通信を追加しない |
| V13 Configuration / V14 Data Protection | 部分適用 | 秘密・保存・telemetry を追加せず入力内容を診断へ追記しない |
| V15 Secure Coding and Architecture | 適用 | 標準ライブラリ、非破壊 core、葉依存の禁止、実行ごとの状態 |
| V16 Security Logging and Error Handling | 部分適用 | 入力／引数エラーを stderr と exit に分離。新規 logging service 不要 |

[VERIFIED: wordfreq/sources.py:17-22; wordfreq/__main__.py:57-81; wordfreq/formatters.py:23-29; product architecture:72-76; feature architecture:106] 適用判断の根拠はこれらの実コードとローカル境界。架空の Web 認証・JWT・CSRF 対策は計画へ持ち込まない。

### Known Threat Patterns

| Pattern | STRIDE | Mitigation / verification |
|---|---|---|
| 除外値を shell/regex として扱うことによる注入 | Tampering / Elevation | 値は casefold した集合の完全一致のみ。subprocess は引数配列、shell を使わない |
| 破壊的 Counter 編集による集計・分母の誤り | Tampering | 新 Counter、元不変、非一致回数保持を単体試験 |
| 不正引数からファイルを読む | Information disclosure / Tampering | 解析・top下限を先行し、FileSource no-read guard を実証 |
| 不正 UTF-8・不存在入力で正常結果を返す | Integrity | InputError を維持、stdout空・stderr・終了1 |
| 巨大入力／巨大除外リストによる資源消費 | Denial of service | 入力全読込みという既存限界を記録。上限や streaming を無断追加しない。性能保証にしない |
| 入力への書込み・外部送信 | Tampering / Information disclosure | read-only を維持、除外ありの入力不変試験、依存・ネットワーク追加なし |

[VERIFIED: 上記実装・設計箇所; tests/test_cli.py:404-445,1416-1449] high finding を得た場合は設定どおり実行 gate を停止する。今回の調査範囲で新たな high 脆弱性を実証してはいないが、包括的侵入試験を行ったという主張もしない。既存の path を含む診断や stdout 書込み失敗保証を勝手に拡張しない。

## Sources

### Primary — repository and executed observations

本書の `feature architecture` は `_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md`、`product architecture` は `_bmad-output/product/architecture-product/architecture-product.md`、`exclusion spec` は `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md`、`07-CONTEXT.md` はこの phase directory のファイルを指す。いずれも本セッションで全文を開いた。

- `.planning/argonauts/r-b97b2e06-prd.md:30-121,128-300,324-434` — express 入力の要求・仕様・設計全文。
- 追加 PRD:34-36,63-73,81-107 — 条件付き scope と FR。
- feature architecture:50-76 — AD-101〜104 と planned API。
- product PRD:61-82,106-116 — 現行機能・人確認待ち。
- product architecture:54-106,174-193 — 親 AD-1〜9、未確認事項。
- exclusion spec:9-173 — 規範全文。
- `wordfreq/` と `tests/` の本書各引用箇所、`pyproject.toml:1-14` — 現行実装・試験。
- `.planning/ROADMAP.md:74-82` — `REQ-14, REQ-15, REQ-16`、`Depends on: Phase 6`、`0 plans`。
- scratch `07-probe.py`、`07-legacy-probe.py` の実行結果 — runtime、parser/help の反証、既存 options。
- pytest コマンドの本セッション出力 — baseline と実測時間。

### Official documentation — MEDIUM via seam

- https://docs.python.org/3.14/library/argparse.html — append、prefix、negative arguments、formatter_class。
- https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold — lower と casefold の差。初回 extract の window に対象節が入らなかったため公式限定 search で対象説明を追加確認。
- https://docs.python.org/3.14/library/textwrap.html — `break_long_words` / `break_on_hyphens`。
- https://cheatsheetseries.owasp.org/IndexASVS.html — ASVS 5.0.x カテゴリ名。

公式検索で casefold 文書は Last updated `Dec 01, 2026` と表示。その他は取得時の現行公式本文として扱い、未表示の公開日を捏造しない。argparse の変更点は実ランタイム反証と cross-check、help は既定出力と textwrap docs を cross-check した。

### Research seam / confidence provenance

[VERIFIED: 本セッション gsd-tools 実行結果; research-provider.cjs:20-35,46-67] 質問 JSON は scratch に新規作成、ecosystem は `pypi`。research-plan は3件とも fetch を返し、既存 digest は再利用していない。Context7 不可につき公式 web fallback。`classify-confidence --provider webfetch --verified` は `LOW`（provider が未分類）、`--provider websearch --verified` は `MEDIUM`。この後者を公式確認済み fallback の digest 格納に用いた。provider を Context7 と偽記せず、HIGH へ任意昇格しない。

3 digest は `research-store put` で `source=web`、`provider=websearch`、`confidence=MEDIUM` として正常格納した。seam が生成した untracked cache は一時物の配置制約に合わせ `$TMPDIR/07-research-cache/` へ退避したため、既定 repository cache に残存しているとは主張しない。commit は canonical research のみ。

## Metadata

**Confidence breakdown:**
- Standard stack: MEDIUM（外部資料 seam）。版・依存宣言・試験実行値は VERIFIED。
- Architecture: MEDIUM。責務は一次資料確認済みだが、C-1〜C-3 の公開契約接合は人の判断待ち。
- Pitfalls: MEDIUM。parser の規範違反と global matcher の回帰を実行で反証。局所対策の完成方式だけ A1 として未検証。
- Security: MEDIUM。公式カテゴリとローカル境界に限定。ASVS 認証・全面監査ではない。

**What might have been missed:** 他 OS／別 Python patch、対話端末色付けの全組合せ、巨大データ性能、stdout 書込み失敗は試験していない。locked deferred を勝手に再開しない。既存 baseline の全件成功と除外実装の成功は区別する。

**Research date:** 2026-12-07 JST。
**Valid until:** 2027-01-06 を目安とする提案。ただし親仕様・CONTEXT・CLI が変われば即再調査。新たな対応版保証ではない。
**Ready for planning:** 調査完了。planner は FR-101/102 の試験先行計画と G-01 checkpoint を作成できる。接合範囲の判断を代行して実装・受入へ進めてはならない。
