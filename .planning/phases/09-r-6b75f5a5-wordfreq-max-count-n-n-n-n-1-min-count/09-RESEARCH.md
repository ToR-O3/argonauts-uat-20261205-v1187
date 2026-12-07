# Phase 09: wordfreq --max-count N - Research

**Researched:** 2026-12-08（JST、実行時刻を確認）
**Domain:** Python ローカルCLI、包含上限、引数解析と回帰試験
**Confidence:** MEDIUM（`query classify-confidence --provider websearch --verified` の実出力。コード・実行結果を一次根拠とし、Web由来の主張は公式文書と照合）

<user_constraints>
## User Constraints (from CONTEXT.md)

以下は `09-CONTEXT.md:14-41,66-68` の逐語転記。[VERIFIED: .planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-CONTEXT.md:14-41,66-68]

<!-- DATA_bdff299a_START -->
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

### Claude's Discretion
- helper内部の変数、parser内部のhook配置、試験名と配置、局所的な実装/試験分割は既存構造から選べる。固定済みのAPI・None・非破壊性・文法・検査順序・分母・両形式の契約は変えられない。

## Deferred Ideas

最大長・新sort・除外照合変更・出力形式追加・抽出/Unicode正規化変更・GUI/ネットワーク入力・外部基盤/DB/キャッシュ/新認証は範囲外。依存追加、既存API/親文書/既存仕様の再設計、配布・対応環境・大容量性能保証、出力書込み失敗や不正helper入力の新保証も追加しない。既存の人確認待ち・未検証事項は維持し、実利用成果は未検証とする。
<!-- DATA_bdff299a_END -->
</user_constraints>

<phase_requirements>
## Phase Requirements

<!-- DATA_7093d83b_START -->
| ID | Description（要求記録の逐語値／featureの意味） | Research Support |
|---|---|---|
| REQ-19 | `r-6b75f5a5/FR-201` — 「CLI 利用者が `--max-count N` で最大出現回数を指定できる」 | 純粋helper、解析と範囲の分離、top前上限・選別前分母、全差分シナリオの試験対応 |
| REQ-20 | `r-6b75f5a5/FR-202` — 「CLI 利用者が `--help` で最大出現回数の指定方法を確認できる」 | 入力なしhelp、上限一致、超過除外、整数条件、上限なしの明示 |
| REQ-21 | `r-6b75f5a5/FR-203` — 「開発担当者が追加した自動試験で上限指定の動作を検証できる」 | helper単体＋実CLI、固定期待値、入力未読、正負桁数、故障検出、両版回帰 |
<!-- DATA_7093d83b_END -->
[VERIFIED: .planning/REQUIREMENTS.md:29-31; .planning/argonauts/r-6b75f5a5-prd.md:55-59] 上表のID対応・引用が要求の正本。記録上の未完了チェックは変更していない。
</phase_requirements>

## Summary

既存の純粋な回数下限選別と同じ形の非破壊上限helperを追加し、CLIの下限選別と長さ選別の間に接続するのが最小の変更である。分母取得・頻度上位選択・表示整列・両formatterの責務を動かさない。新しいWeb層や永続化、依存導入は不要という固定境界に従う。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:373-405,415-427; wordfreq/aggregator.py:21-33; wordfreq/__main__.py:124-134] API等の逐語値は User Constraints D-07/D-11/D-12 と Code Examples に記載。

最も注意すべき点は**桁数超過の通知**と**既存spyのidentity契約**。現在の整数変換器をそのまま新引数の型へ流用すると桁数超過の原因が失われることを両Python実機で再現した。また上限省略でも新Counterを返す固定契約のため、旧試験の下限→長さの直接identity断言は新段階を認識させる必要がある。これを機能後退や試験削除で避けてはならない。[VERIFIED: scratch/phase09-probe.py 実行結果（下記再現出力）; tests/test_cli.py:158-175,1582-1588,2143-2149; .planning/argonauts/r-6b75f5a5-prd.md:377-411]

**Primary recommendation:** 上限専用の型変換境界で文法と桁数原因を保持し、既存のオプション別短縮候補フィルタを拡張する。範囲検査は解析完了後に追加し、純粋helper・実CLI・identityを含む配線試験を一緒に計画する。これは固定契約の局所実装上の推奨であり、新製品方針の決定ではない。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:405,411,444; wordfreq/__main__.py:13-17,61-63,109-128]

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale / 根拠 |
|---|---|---|---|
| 引数文法・完全名・重複・help・検査順・終了 | Local CLI imperative shell | 実CLI試験 | User Constraints D-02〜05/D-10/D-12 に固定。[VERIFIED: 09-CONTEXT.md:18-21,26,30] |
| 正規化済み回数への包含上限・独立コピー | Pure aggregate core | CLIによる接続 | User Constraints D-11 のAPIを守る。[VERIFIED: 09-CONTEXT.md:29] |
| 分母分岐と選別→上位選択→表示整列 | Local CLI composition | Pure aggregate core | User Constraints D-07/D-08/D-12 に固定。[VERIFIED: 09-CONTEXT.md:23-24,30] |
| 文字列化と既存割合丸め | Pure formatters（変更不要） | CLI出力 | 既存の `total_count` と同じpairsを受ける。逐語APIは下の例参照。[VERIFIED: wordfreq/formatters.py:5-29] |
| 境界・組合せ・故障検出・互換性 | Unit / subprocess test harness | 両ローカルPython | User Constraints D-13/D-14 に固定。[VERIFIED: 09-CONTEXT.md:31-32] |

ブラウザ/APIサーバ/DB層へ能力を割り当てない。親の禁止境界は「永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない」。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:87-91]

## Standard Stack

<!-- DATA_206ca491_START -->
| 要素 | 観測版・宣言 | 用途・扱い |
|---|---|---|
| CPython 既存3.12環境 | 3.12.15（`/usr/bin/python3 --version`） | 既存互換検証。新たな対応環境保証ではない |
| CPython 実際のHermes venv | 3.14.9（`python3 --version` と実行パスを確認） | 主調査・追加契約の検証 |
| pytest 既存3.12環境 | 9.0.3（指定PYTHONPATHで `-m pytest --version`） | 既存suiteをそのまま実行 |
| pytest Hermes環境 | 9.2.0（実venvで `-m pytest --version`） | 同上 |
| 既存製品 | `name = "wordfreq"`, `version = "0.1.0"`, `dependencies = []` | ローカル製品を使用。名前の同じ外部配布物を取得しない |
| 既存ビルド・開発宣言 | `requires = ["setuptools>=61"]`, `build-backend = "setuptools.build_meta"`, `dev = ["pytest"]` | 宣言・版固定を変更しない |
<!-- DATA_206ca491_END -->
[VERIFIED: pyproject.toml:1-14; terminalの両Python/pytest版確認出力] ここにあるのは実環境の観測であり、最新版・全Python互換性の主張ではない。公式Python文書の表示は3.14.10であり、実環境とは区別する。[CITED: https://docs.python.org/3.14/library/argparse.html]

標準ライブラリのCLI parser、正規表現、Counter、既存formatterを維持する。第三者パッケージの追加インストールは計画しないため、package-legitimacy/registry検査やインストールコマンドは該当なし。既存依存の存在を新規パッケージの正当性検証済みとは称さない。[VERIFIED: wordfreq/__main__.py:2-10; wordfreq/aggregator.py:2-3; .planning/argonauts/r-6b75f5a5-prd.md:415-427]

## Architecture Patterns

### Conceptual flow

```text
argv → 各出現の文法・整数変換 → 全解析成功？
          └ 失敗 → 入力を読まず引数通知
     → 既存順の範囲検査 → 指定上限の範囲検査
          └ 失敗 → 入力を読まず範囲通知
     → ローカルUTF-8読取 → 抽出・casefold → 一度計数 → 指定語除外
          └ 入力失敗 → 入力通知のみ
                                         ├ 割合あり → 選別前総回数 ─┐
                                         └ 回数下限 → 回数上限      │
                                              → 長さ下限 → 頻度top │
                                              → 表示整列 → formatter ←┘
                                                           → stdout
```
これはファイル依存図ではなく固定された処理順・分岐の表現。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:383-405; wordfreq/__main__.py:109-135] 終了の具体値はUser Constraints D-05/D-09/D-10の逐語契約に従う。

### 既存構造で選ぶ局所パターン

1. **型変換と範囲検査を分離する。** 各出現の型変換をparserに任せ、最後の採用値の下限だけを解析後に検査する。全出現をappendして後で解析する方式は、途中の解析失敗を後回しにしやすいため不要。既存の下限引数も型変換と範囲検査が分離されている。[VERIFIED: wordfreq/__main__.py:85-91,109-117] parserの既定store actionと型callableは公式文書で確認。[CITED: https://docs.python.org/3.14/library/argparse.html#action; https://docs.python.org/3.14/library/argparse.html#type]
2. **既存の短縮候補フィルタへ上限を加える。** `_get_option_tuples` が既存完全名限定を所有する。次値の除外専用分類hookを再実装しない。全体の短縮禁止は他引数の互換性を壊す。[VERIFIED: wordfreq/__main__.py:28-63; tests/test_cli.py:423-435,533-563] 具体的な既存短縮の逐語例は `result = run_cli(path, "--t", "1", "--f", "json", *exclusion)`。[VERIFIED: tests/test_cli.py:539-541]
3. **新Counterを段階ごとに渡す。** 省略でも上限helperを通しコピーを返す。元の計数と除外後計数は割合の正本として保持する。上限が下限未満でも入力取得は通常どおり行う。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:377-383]
4. **同じ結果列を整形する。** formatterへ上限を渡したり、形式ごとに上位選択したりしない。既存シリアライズを再利用する。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:383; wordfreq/__main__.py:129-134]

## Don't Hand-Roll

| 問題 | 新設しないもの | 再利用・推奨 | 根拠 |
|---|---|---|---|
| 重複と欠落の解析 | argvの全走査・独自parser | 既存parser＋上限用型変換 | 既存解析/除外hookを維持。[VERIFIED: wordfreq/__main__.py:28-63,109-111] |
| 巨大整数 | 文字数から独自上限判定、独自bignum、実行時制限解除 | 文法を先に確認し既存整数変換、原因を型エラーへ変換 | 先頭ゼロ許容と環境制限を両立。[VERIFIED: 09-CONTEXT.md:19-21] [CITED: https://docs.python.org/3.14/library/stdtypes.html#integer-string-conversion-length-limitation] |
| 上位選択 | Counterの頻度順APIへの置換 | 既存の符号位置tie-break付き選択 | 公式Counterの同頻度は初出順なので契約と異なる。[VERIFIED: wordfreq/aggregator.py:31-33] [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter.most_common] |
| 割合・JSON・空結果 | 新丸め・上限対応formatter | 現formatterをそのまま使う | 整数half-upと空の遅延計算が既にある。[VERIFIED: wordfreq/formatters.py:5-29] |
| 試験基盤 | 新テストframeworkや共有fixture基盤 | 現在のpytest fixturesとsubprocess helper | 既存helperの具体値は下のCode Examples参照。[VERIFIED: tests/test_cli.py:43-47,1666-1686,1922-1939] |

## Common Pitfalls

### 1. 整数変換器の単純な流用で原因が消える

現在のASCII整数変換器は文法確認後、整数変換の例外をそのまま出す。parserは通常の値エラーを内部型名を含む一般文へ置き換える。両環境の実プローブで次を得た。[VERIFIED: wordfreq/__main__.py:13-17; scratch/phase09-probe.py の両版実行出力] 引用は出力の明記したprefixであり、巨大引数全体は再掲しない。

<!-- DATA_ff5307f2_START -->
```text
Python 3.14.9 digit_limit 4300
Python 3.12.15 digit_limit 4300
INT_LIMIT positive Exceeds the limit (4300 digits) for integer string conversion: value has 4301 digits; use sys.set_int_max_str_digits() to increase the limit
INT_LIMIT negative Exceeds the limit (4300 digits) for integer string conversion: value has 4301 digits; use sys.set_int_max_str_digits() to increase the limit
EXISTING_MIN positive exit 2 diagnostic-prefix wordfreq: error: argument --min-count: invalid ascii_integer value: '999999999999999999999999999999999999999999999999999999999999999999999999999999999
```
<!-- DATA_ff5307f2_END -->

**回避:** 新上限用の型変換で文法不正と整数変換失敗を区別し、後者を原因の分かる型エラーへ変換する。既存下限の診断や文法は変更しない。runtime例外本文の制限解除の案内をそのまま新helpの推奨にしない。正負両方・途中重複・範囲との複合で原因が残るか試験する。[VERIFIED: 09-CONTEXT.md:19-21,31-32] 型エラー本文が維持されることは実機parserソースでも照合した。[CITED: https://docs.python.org/3.14/library/argparse.html#type]

### 2. 省略時コピーが旧identity試験を壊す

<!-- DATA_1fb0eb42_START -->
- 旧除外pipelineの前段指定は `"filter_by_length": "filter_min_count"`、かつ `assert args[0] is values[predecessors[name]]`。[VERIFIED: tests/test_cli.py:158-165]
- 旧min-count pipelineは `self.assertIs(counts, values["filtered"])`。[VERIFIED: tests/test_cli.py:1582-1588]
- 旧min-length full pipelineは `assert counts is values["by-count"] and minimum == 3`。[VERIFIED: tests/test_cli.py:2143-2149]
<!-- DATA_1fb0eb42_END -->

**帰結・推奨:** 上限省略も新Counterという固定契約を守ると、これらの直接参照は成立しなくなる。既存spyへ新段階を加え、下限→上限→長さのidentity、内容同値、入力不変、一度だけの呼出し、割合分岐を検査するよう更新対象に含める。コピーを省略したりidentity検査を削ったりして逃げない。これは契約と旧試験の比較による帰結であり、未実装の新配線を実行して失敗したという報告ではない。[VERIFIED: 09-CONTEXT.md:23,29-32; tests/test_cli.py:129-217,1540-1614,2087-2190]

### 3. top後上限／表示順での候補選択／選別後分母

この三つは見かけ上もっともらしい出力になり得るため、固定入力と固定出力で別々に検出する。User Constraints D-17/D-18の例を両形式で使い、製品helperを期待値の生成に使わない。[VERIFIED: 09-CONTEXT.md:37-38; .planning/argonauts/r-6b75f5a5-prd.md:254-277,310-312; tests/test_cli.py:1922-1939] 空結果でformatterの割合計算を先行させる変更も避ける。[VERIFIED: wordfreq/formatters.py:17-20,25-29]

### 4. 桁数試験の固定値・無効化・起動失敗を合格扱い

実際の有限上限を取得して超過列を作る。両環境で今回観測した値を恒久定数にしない。上限が無効な将来環境を現在の証拠と同じ扱いにしない。fixtureは正負それぞれの十進変換失敗を確認し、子プロセスも同じPythonを使う。[VERIFIED: 09-CONTEXT.md:31; tests/test_cli.py:43-47; 両版probe出力] 符号は桁数に含まれず、環境APIで現在値を取得できる。[CITED: https://docs.python.org/3.14/library/stdtypes.html#integer-string-conversion-length-limitation]

### 5. 全suiteを「30秒以内のquick」と呼ぶ

実測全suiteは両環境とも30秒を超えた。quickは代表ノード/狭いキーワード集合、全suiteはwave/phase gateへ分ける。追加試験の直積を無制限に増やさず、固定シナリオの追跡と必要な交差を区別する。[VERIFIED: 下記Validation Architectureの実行結果; .planning/STATE.md:62]

## Code Examples

新機能の実装コードは作成していない。以下は**このセッションで読んだ既存ソースの逐語抜粋**であり、改変案の実装済み表示ではない。

### 純粋な選別・順位の既存パターン

[VERIFIED: wordfreq/aggregator.py:21-23,31-33]
<!-- DATA_1c476a73_START -->
```python
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})
```
```python
def top_words(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Return up to n pairs by descending count, then ascending word."""
    return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```
<!-- DATA_1c476a73_END -->
上限のAPI・包含方向・省略値は、上記既存関数を変更して定義するのではなく、User Constraints D-11の新helper契約へ従わせる。[VERIFIED: 09-CONTEXT.md:29]

### 対象限定の短縮候補hookと範囲検査の現状

[VERIFIED: wordfreq/__main__.py:61-63,109-117]
<!-- DATA_2a2d3d30_START -->
```python
    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] not in {"--min-count", "--min-length"}]
```
```python
def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be >= 1")
    if args.min_count < 1:
        parser.error("--min-count must be >= 1")
    if args.min_length < 1:
        parser.error("--min-length must be >= 1")
```
<!-- DATA_2a2d3d30_END -->
新上限の範囲検査を型callable中に置かない。上限の完全名を候補除去対象へ追加する場合も、除外の次値分類hookはそのまま保持して回帰する。[VERIFIED: 09-CONTEXT.md:18-21; wordfreq/__main__.py:31-59]

### 両形式の既存APIと同版subprocess

[VERIFIED: wordfreq/formatters.py:13,23; tests/test_cli.py:43-47]
<!-- DATA_6e2a9436_START -->
```python
def format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
```
```python
def format_json(pairs: list[tuple[str, int]], *, total_count: int | None = None) -> str:
```
```python
def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "wordfreq", *map(str, args)],
        cwd=ROOT, capture_output=True, text=True, timeout=10,
    )
```
<!-- DATA_6e2a9436_END -->

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|

新しい製品方針を仮定していない。未実装の挙動は検証済みとせず、固定契約と実装推奨を区別した。人の確認が必要な新規選択肢は発見していない。既存の受入待ちは維持する。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:444-452; _bmad-output/product/prd/prd-product.md:117-125]

## Open Questions

- **新しい製品方針の質問:** なし。User Constraintsに必要契約が固定されている。新たな未決を作って既存受入待ちを再質問しない。[VERIFIED: 09-CONTEXT.md:17-41; .planning/argonauts/r-6b75f5a5-prd.md:450-452]
- **引継ぐ人の受入:** 親文書は `human_needed`、`unclassified/unresolved/null/flagged`、`unverified/flagged`、`low security OPEN2` を保持すると明記する。これらを今回の既存suite成功で閉じない。[VERIFIED: _bmad-output/product/prd/prd-product.md:117-125（引用した逐語値）]
- **状態表示の注意:** STATEの `current_phase: 08` / `status: completed` とロードマップのPhase09未開始は別の記録である。本研究は依頼された09を対象とし、STATEやKanbanを修正しない。[VERIFIED: .planning/STATE.md:2-5; .planning/ROADMAP.md:105-113（逐語値 `**Requirements**: REQ-19, REQ-20, REQ-21`, `**Depends on:** Phase 8`, `**Plans:** 0 plans`）]

## Environment Availability

外部サービス依存の監査は **Step 2.6: SKIPPED (no external dependencies identified)**。ローカルコード追加のみという固定境界に基づく。検証に必要な既存runtime/test toolは別途実際に確認し、下表へ記録した。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:415-427]

| Dependency | Available / observed | Fallback / 注意 |
|---|---|---|
| 指定Python3.12＋既存pytest | `/usr/bin/python3`、3.12.15 / pytest 9.0.3、全suite成功 | 指定PYTHONPATHが必要。勝手にinstallしない |
| 実Hermes Python＋既存pytest | `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`、3.14.9 / pytest 9.2.0、全suite成功 | `python3`の曖昧性を避け、計画にはこの実パスか検証済み変数を記す |
| Context7 CLI | `command -v ctx7` は未検出 | 新installせず、seamのwebsearch→公式web_extract→対象節urllibで補った |
| graphify | `graphify status` は `"disabled": true` | 有効化・グラフ作成なし。グラフに依存する主張なし |
| HERMES/project skills | 指定したroot HERMESと `.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` はreadでnot_found | Project Constraintsとして転記すべき指示ファイルは検出されず。agent-skillsのskills-only出力も空 |

[VERIFIED: terminalのavailability/init/graphify/agent-skills出力、該当read_file not_found結果] 未検出はその指定対象の観測であり、他場所にも絶対存在しないという主張ではない。新規install、環境更新、ブランチ操作は行っていない。

Runtime State Inventoryは機能追加であってrename/refactor/migration要求ではないため省略する。永続状態の移行を提案しない。[VERIFIED: 09-CONTEXT.md:10,68; .planning/argonauts/r-6b75f5a5-prd.md:427]

## Validation Architecture

### Test Framework

<!-- DATA_c034c8e0_START -->
| Property | Value |
|---|---|
| Framework | 指定3.12: pytest 9.0.3、Hermes3.14: pytest 9.2.0（実行観測） |
| Config file | `pyproject.toml` は `dev = ["pytest"]` 宣言のみ。pytest用設定節はない。pytest名ファイル検索も0件。新設定導入は不要 |
| Test locations | 既存テストを再利用。`shutil.copy2(ROOT / "tests/test_cli.py", repo / "tests/test_cli.py")` が隔離故障検査を支える。[VERIFIED: tests/test_cli.py:238-247] |
| Quick run | 下のQ。両版で実測30秒未満 |
| Full suite | 下のF。全suiteは実測30秒超、quick扱い禁止 |

[VERIFIED: pyproject.toml:1-14; tests/test_cli.py:238-247; terminalのpytest実行結果]

以下は今回実行したコマンド。`TMPDIR` はHermesが指定したscratchディレクトリを使用する。Q/Fは説明用ラベルであり、新しいscriptやタスクの作成ではない。

```bash
# Q312（実行済み）
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# Q314（実行済み）
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# F312（実行済み）
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-full"
# F314（実行済み）
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-full"
```

| Run | 実出力（終了0） |
|---|---|
| Q312 | `95 passed, 3288 deselected, 7 subtests passed in 3.02s` |
| Q314 | `95 passed, 3288 deselected, 7 subtests passed in 3.48s` |
| F312 | `3437 passed, 10 subtests passed in 142.81s (0:02:22)` |
| F314 | `3437 passed, 10 subtests passed in 173.72s (0:02:53)` |
<!-- DATA_c034c8e0_END -->
[VERIFIED: 本セッションの上記terminal出力] これは**追加前の回帰baseline**であり、新上限の実装・試験や人受入の成功を意味しない。

### Phase Requirements → Test Map

下記は**追加対象の試験群**と既存実行基盤の対応。新test名は研究で固定しない。既存ファイルは存在するが上限ケースはまだない（現CLI全体とaggregator全体をRead済み）。将来のquickコマンドはこの既存ファイルに対して上限用キーワードを付け、追加後に選択件数と30秒未満を再計測すること。存在しないnodeを実行済みとは書かない。[VERIFIED: wordfreq/__main__.py:1-139; wordfreq/aggregator.py:1-33; tests/test_aggregator.py:1-138; tests/test_cli.py:1-2249]

| Req ID | Behavior | Test Type | Automated Command / 既存の基準 | File Exists? |
|---|---|---|---|---|
| REQ-19 | helper包含境界・合算キー・上限なし独立コピー・空・入力不変 | unit | Q312/Q314のaggregator選択、追加後は上限unitだけを対象化 | 既存ファイルあり、上限ケースはWave0 gap |
| REQ-19 | CLI正常出力・全引数境界・選別順・分母・空・入力失敗 | subprocess＋配線spy | Q312/Q314、追加後はCLI上限ケースを明示選択 | 既存ファイルあり、上限ケースはWave0 gap |
| REQ-20 | 入力なしhelpの説明全要素・未読 | subprocess＋read mock | Q312/Q314のhelp契約、追加後に上限helpを対象化 | 同上 |
| REQ-21 | 全Scenario追跡・固定期待値・要求された誤実装検出 | unit/integration/isolated mutation | 各新テスト群を30秒以内に分割。F312/F314をwave/phase gate | 既存隔離故障検査あり、新上限targetはgap |

### 差分仕様Scenario → 試験設計索引（省略しない）

以下の名称はcanonical PRDのScenario見出しの逐語転記。行番号は**結合PRD**に対するもの。各行はREQ-19/REQ-21、helpはREQ-20/REQ-21に対応する。出力ケースは両形式の固定語・回数・順序・割合・改行とstderr/終了を照合し、引数エラーは入力未読も確認する。[VERIFIED: .planning/argonauts/r-6b75f5a5-prd.md:117-312]

<!-- DATA_432cb63d_START -->
| PRD行 | Scenario（逐語） | 必要なテスト観点 |
|---|---|---|
| 122-124 | 上限一致と上限超過 | 包含境界と実回数保持 |
| 126-128 | 綴り別でなく合算後に判定する | casefold合算後選別 |
| 135-137 | 省略時に頻出語を落とさない | 指定なしの固定文字列とJSON改行 |
| 139-142 | 既存オプションの省略時互換性 | 追加前後の同条件出力/通知/終了比較、help/usage追加だけ除外 |
| 149-151 | 一意でも短縮形を拒否する | 短縮と等号短縮、既存短縮は維持 |
| 153-156 | 製品固有の上限値で拒否しない | 変換可能で全回数より大きい値、既定と同じ結果 |
| 158-160 | 非整数と値欠落 | 文字列・小数・末尾欠落、未読 |
| 162-164 | ASCII数字と先頭ゼロ | 分離/等号の完全名、先頭ゼロ |
| 166-168 | 非対応の整数表記 | 下線・plus・全角・前後空白、単一argv値 |
| 175-177 | 重複時は最後の上限 | 全解析後の最後値 |
| 179-181 | 範囲検査は最後の値のみ | 先行範囲不正が後続有効値で置換 |
| 183-185 | 最後の上限が不正 | 最後値だけ下限検査 |
| 187-190 | 途中の解析失敗は救済しない | 不正表記/桁数超過/後続値、末尾欠落 |
| 197-199 | ゼロと負数は入力失敗より先に通知 | 存在しない入力と範囲不正 |
| 201-204 | 実行環境の整数変換桁数上限を超える | 有限上限を取得、正の超過、原因と対象名 |
| 206-209 | 負数でも桁数超過を先に通知する | 負の超過を範囲エラーにしない |
| 216-218 | 既存の範囲エラーを優先する | 全範囲不正でtopのみ |
| 220-222 | 最小回数と最小長を最大回数より先に検査する | 下限→長さ→上限の順、1件だけ |
| 224-226 | 最大回数の解析失敗は既存の範囲エラーより先 | argv左右順・欠落とtop範囲不正 |
| 228-230 | 既存引数の解析失敗も最大回数の範囲エラーより先 | 旧引数の表記不正が新範囲不正に優先 |
| 237-239 | 回数の上下限を含む閉区間 | 上下限の一致を残す |
| 241-243 | 上限が下限より小さい | 有効入力を読み正常な空、両形式 |
| 245-247 | 指定語と短い語も候補に戻さない | 除外/長さ/上下限のAND |
| 254-256 | 高頻度語が上位枠を消費しない | 上限→頻度top、同頻度符号位置順 |
| 258-260 | 表示順で選択集合を変えない | 頻度top後だけ単語順 |
| 262-264 | 件数不足を上限超過語で補わない | 既定topと条件外語の補充禁止 |
| 271-273 | 上限で外れた語も分母に含める | 分母と割合の固定文字列 |
| 275-277 | 指定語だけは分母から除く | 除外・上下限・長さ・top・sort・percent同時 |
| 284-286 | 上限指定での両形式 | 具体的構造・回数・末尾改行 |
| 288-290 | 空になる各理由と割合 | 空/記号/上限全除外/指定語全除外×割合有無×両形式 |
| 292-294 | 有効な上限でも入力エラーを隠さない | 不存在と不正UTF-8、両形式、終了1 |
| 301-303 | 入力なしのヘルプ | 全説明要素、上限なし、stdoutのみ終了0 |
| 310-312 | 誤実装を検出できる試験 | 包含逆転・top後・分母・word選択・有限既定・原因不明・help欠落をそれぞれ落とす |
<!-- DATA_432cb63d_END -->

### Sampling Rate

- **Per task commit:** Q312/Q314＋その作業で追加した上限ケース。quick選択に新caseが含まれることを確認し、既存Q成功だけで追加契約を合格にしない。（計画推奨）
- **Per wave:** F312/F314、必要な前後互換比較と隔離故障検出。（計画推奨）
- **Phase gate:** 両版全suite、全Scenarioの対応、指定誤実装の検出・復元を確認して親へ返す。人受入の未検証flagは別管理。[VERIFIED: 09-CONTEXT.md:31-32; _bmad-output/product/prd/prd-product.md:117-125]

### Wave 0 Gaps

- [ ] 上限helper用単体ケース：包含境界、合算済みキー、上限なしコピーのidentityと入力不変、空の新Counter。既存単体は下限・長さ・計数・topのみ。[VERIFIED: tests/test_aggregator.py:10-138; 09-CONTEXT.md:29,31]
- [ ] CLI上限ケース：上表すべて、固定期待値、help、正負桁数の実値fixture、分離/等号、入力未読。[VERIFIED: 09-CONTEXT.md:18-32; tests/test_cli.py:43-47,1666-1686]
- [ ] 旧identity spyに上限段階を追加する試験更新。内容・一度の計数・分母のidentityは維持する。[VERIFIED: tests/test_cli.py:158-175,1582-1588,2143-2149]
- [ ] 新上限の故障検出targetと省略前後比較。既存隔離コピーの仕組みは利用できるが、新上限の検出は未実施。[VERIFIED: tests/test_cli.py:234-264; 09-CONTEXT.md:32]
- Framework install/新fixtureファイル/新configは不要という推奨。既存fixtureとhelperを使い、ここでは試験コードを作成していない。[VERIFIED: tests/test_cli.py:38-47,1666-1686,1922-1939; 上記baseline成功]

## Security Domain

設定は `"security_enforcement": true`, `"security_asvs_level": 1`, `"security_block_on": "high"`。この研究で解除しない。[VERIFIED: .planning/config.json:50-52（逐語値）] ASVS公式はWebアプリ/サービスを対象にしているため、本CLIで適用可能な入力境界・処理順だけを参照する。ASVS認証・全項目準拠は主張しない。[CITED: https://owasp.org/www-project-application-security-verification-standard/]

### Applicable ASVS Categories

| Category / control | 適用 | 根拠・標準対策 |
|---|---|---|
| ASVS 5.0 V2 Validation and Business Logic、2.1.1 / 2.2.1（L1） | 適用可能 | 公式の構造・allowlist/pattern/range検証を参照。上限は正規表現＋整数変換＋解析後下限検査をCLI境界に置く。現下限の文法検査は確認済み、新上限は未実装。[CITED: https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md] [VERIFIED: wordfreq/__main__.py:13-17,109-117] |
| 同2.3.1（L1）の順序制御原則 | 局所適用 | 引数検査後だけ入力取得、計数後に選別。CLI固定経路をspyで照合する。Web取引管理は追加しない。[CITED: 上記V2公式URL] [VERIFIED: wordfreq/__main__.py:109-134] |
| Authentication / sessions | 新設対象外 | 親は「独自の認証・認可基盤を追加しない」。ローカル一回実行の固定境界。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:87-91] |
| Access control / cryptography | 新設対象外 | 親は「ファイルアクセスは実行ユーザーの OS 権限に従い」。新暗号・認証・遠隔サービスを推奨しない。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:91,175] |

ASVS旧版の章番号を現行版へ混用しない。本表の入力検証章は公式5.0.0のV2を参照した。[CITED: https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md]

### Threat / mitigation

| Threat / STRIDE観点 | 確認済み・必要対策 | 状態 |
|---|---|---|
| 巨大十進文字列によるCPU負荷（DoS） | CPythonの整数変換桁数制限を保持し、原因明示の引数失敗へ変換。正負実機プローブで制限動作を確認。[CITED: https://docs.python.org/3.14/library/stdtypes.html#integer-string-conversion-length-limitation] [VERIFIED: 両版probe出力; 09-CONTEXT.md:19-21] | runtime制限は現存、上限診断は未実装 |
| 不正引数での不要な入力取得（順序迂回） | 全解析→範囲→入力を維持しread mockで未読を検査。[VERIFIED: wordfreq/__main__.py:109-120; tests/test_cli.py:1666-1686] | 既存は確認、新引数は追加試験必要 |
| 入力破壊・別パスへの書込み（Tampering） | 現入力境界は `with open(self._path, "r", encoding="utf-8") as source:`。新上限は純粋処理だけとする。[VERIFIED: wordfreq/sources.py:17-22（逐語引用）; 09-CONTEXT.md:29-30] | 現存境界を保持 |
| 正常結果に見せかけた入力失敗・分母改変（Integrity） | 入力例外を結果出力前に処理、分母は除外後の未選別計数に固定。[VERIFIED: wordfreq/__main__.py:119-134; 09-CONTEXT.md:24-25] | 現存経路を維持し上限試験で照合 |

既存low課題を独断で受容・解消しない。今回の調査だけで全体セキュリティ合格とはしない。[VERIFIED: .planning/STATE.md:54-58; _bmad-output/product/prd/prd-product.md:123-125]

## Sources

### Primary（コード・契約・実行の一次資料）

- `09-CONTEXT.md:14-41,66-68` — 上記逐語User Constraints。[VERIFIED: 当セッションRead]
- `.planning/argonauts/r-6b75f5a5-prd.md:55-72,117-312,373-427,442-452` — FR/RULE、差分全Scenario、ADと変更境界。[VERIFIED: 当セッションRead]
- `.planning/REQUIREMENTS.md:29-31,55-57`、`.planning/ROADMAP.md:105-113`、`.planning/STATE.md:52-66` — 対象ID・依存・継承課題。[VERIFIED: 当セッションRead]
- 親PRD `117-125`、親architecture `69-127,208-235` — 責務と人受入待ちの維持。[VERIFIED: 当セッションRead]
- `wordfreq/__main__.py:1-139`、`aggregator.py:1-33`、`formatters.py:1-29`、`sources.py:1-22`、`tokenizer.py:1-23` — 全現行ソースをRead。[VERIFIED: 当セッションRead]
- `tests/test_cli.py:1-2249`、`tests/test_aggregator.py:1-138`、`pyproject.toml:1-14` — 試験・設定をRead、両版実行。[VERIFIED: 当セッションRead/terminal]
- scratchの `phase09-probe.py` — 実runtime、有限桁数、実機parserソース、公式対象節の追加取得。成果物本体ではなく再現用調査probe。[VERIFIED: write_file確認と両版terminal実行]

### Secondary（公式Web、seam分類MEDIUM）

- https://docs.python.org/3.14/library/argparse.html — type/action/allow_abbrev。web_extract冒頭だけでは必要節が不足したため、同公式HTMLの対象節をurllibで実取得して照合。[CITED: 同URL]
- https://docs.python.org/3.14/library/stdtypes.html#integer-string-conversion-length-limitation — 桁数、符号、現在値取得、DoS対策。公式HTML対象節を実取得。[CITED: 同URL]
- https://docs.python.org/3.14/library/collections.html#collections.Counter — mapping初期化、同頻度初出順。公式HTML対象節を実取得。[CITED: 同URL]
- https://owasp.org/www-project-application-security-verification-standard/ — 対象と公開版。[CITED: 同URL]
- https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md — 入力検証L1と順序原則を実取得。[CITED: 同URL]

### Tertiary

採用なし。検索のみの結果やtraining memoryを契約の根拠にしていない。

## Metadata

- **Confidence breakdown:** stack / architecture / pitfalls / validationともMEDIUMを採用。一次コードと両版実機の証拠は強いが、分類seamのWeb公式照合結果を越えてHIGHと手指定しない。[VERIFIED: `query classify-confidence --provider websearch --verified` → `"confidence": "MEDIUM"`]
- **Provider/cache:** research-plan JSONをHermes scratchへ作成しseam実行。WebSearch指定に従い検索、古いcacheは再取得した。公式文書digestはproject cacheへ `--source web --provider websearch --confidence MEDIUM` で保存し、該当JSONをReadで照合した。`webfetch`を直接分類するとLOWになることも確認し、その値を公式照合済みWebSearchのMEDIUMと混同していない。[VERIFIED: research-plan/classify-confidence/research-storeの実出力とcache Read]
- **Scope:** researchのみ。製品・テストの実装編集、planner作業、Kanban遷移、branch操作、push/PRは行わない。baseline成功を機能実装完了としない。[VERIFIED: 本セッションの操作・上記検証結果]
- **Research date:** 2026-12-08 JST。[VERIFIED: `date -Iseconds`]
- **Validity:** 計画開始時まで。対象source、固定CONTEXT、runtime/桁数設定に変更があれば再照合する（運用上の推奨であり、将来互換性の保証ではない）。
