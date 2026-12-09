# Reviewer Gate — adversarial

## 判定

**設計上の整合衝突は検出せず。** 対象の共有データ形・責務・状態変異・parser/help優先順・JSON互換について、親AD-1〜AD-12と子AD-401〜AD-403、および明示的に参照された差分仕様をすべて守りながら、同一の有効入力で契約上の結果が食い違う2実装の具体例は成立しなかった。

これは設計レビューの判定であり、未実装機能の動作合格、全suite合格、人の受入、対応Python全体の保証ではない。検討した攻撃候補を以下に残す。件数を満たすため、明示的な禁止違反や委譲済みの範囲外動作を設計欠陥として計上しない。

## 適用と証拠範囲

- `_bmad/scripts/resolve_customization.py --skill <active-profile>/skills/bmad-review --project-root . --key workflow` を `uv run` で実行し、configured lensの `adversarial` と `references/lens-adversarial.md` を使用。ユーザー指定により他lensは実行しない。
- 主対象: `_bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md`（以下、子設計）。
- 継承元: `_bmad-output/product/architecture-product/architecture-product.md`（以下、親設計）。
- 照合: `openspec/changes/r-4fa701dc/specs/` 配下の `word-first-output`、`result-ordering`、`word-frequency-percentage`、`cli-parser-test-compatibility` の4つの `spec.md`。
- 実装境界の根拠: `wordfreq/__main__.py`、`wordfreq/formatters.py`、`wordfreq/aggregator.py`、`tests/test_formatters.py`、`tests/test_cli.py` の関連部分。コードと試験は変更していない。
- `python3 --version` は `Python 3.14.9`。既存parserに限定的な変更をメモリ内で加える検証を試みたが、`python3 -c` がheadless実行の承認ポリシーで**実行前に拒否**された。したがって実行結果はなく、以下の期待値は仕様・コード読解に基づく反例評価である。承認設定の変更や別経路での回避は行っていない。pytestも実行していない。

## 攻撃候補の評価

各項目のA/Bは意図的に競合する実装候補であり、両方がAD適合という意味ではない。反例が成立しない理由を明記する。

### A01 — text都合で共通pairsを反転できるか

- **location:** 子AD-401（66〜70行）、親AD-2（92〜96行）。
- **trigger_condition:** Aは `[("apple", 2)]` を保持して `apple\t2\n` を整形する。Bはpairsを `[(2, "apple")]` に変換して従来formatterに流す。
- **guard_snippet:** 既に `list[tuple[str, int]]` と「pairsの組順交換」禁止、直接整形が明記されている。
- **potential_consequence:** BならJSONの型や共有契約が崩れるが、BはAD-401と親AD-2違反。全AD適合の2実装にはならない。

### A02 — formatterとCLIのどちらでも列交換できるか

- **location:** 子AD-401、Structural Seed（95〜99行）、親AD-1。
- **trigger_condition:** Aは `format_text(..., word_first=True)` 内で整形する。BはCLIで既存textを改行・タブ分割して交換し、再結合する。例えばformatterに改行を含む語を直接渡すとBの後加工は語を壊せる。
- **guard_snippet:** 文字列化はformattersが所有し、「出力済み文字列の分割・再結合では交換しない」と固定済み。`tests/test_formatters.py:42〜67` は改行・引用符・バックスラッシュを含む語も既存の直接整形契約として扱う。
- **potential_consequence:** Bの出力破損はあり得るが、Bは禁止された実装。責務の二重所有を許す穴ではない。

### A03 — `word_first` をJSONにも渡せるか

- **location:** 子AD-401（70行）。
- **trigger_condition:** AはJSONに従来どおり `format_json(pairs)` または `total_count` だけを渡す。Bは両形式に共通kwargsとして `word_first=False/True` を渡す。
- **guard_snippet:** 引数追加は `format_text` だけ。`format_json` の署名・実装への新フラグ追加は禁止。未指定text・全JSONの既存呼出し形も指定済み。
- **potential_consequence:** 現行JSON署名ではBはTypeError、受入れのための署名変更もAD違反。同じ意味なら何を渡してもよいという曖昧さはない。

### A04 — formatterはpairsを一時変更して戻してよいか

- **location:** 子AD-401、親AD-5・AD-7、子Structural Seed。
- **trigger_condition:** Aは受け取った非頻度順 `[("z", 1), ("a", 2)]` をそのまま読む。Bはリストを破壊的にソートしてから出力し、後で復元する。または前回の列順をモジュール変数で保持する。
- **guard_snippet:** 「それらを変更しない」、formatter再ソート禁止、集計状態の寿命は一回の呼出し、新共有状態なし。単なる最終値復元では変更禁止を満たさない。
- **potential_consequence:** Bは行順違反または呼出し間干渉を起こせるが、非破壊・純粋責務・寿命のいずれかに違反する。子AD-403は意図的非頻度順pairsと非破壊の確認も要求する。

### A05 — topと表示ソートを入れ替えられるか

- **location:** 子AD-401・AD-403、親AD-1・AD-2・AD-7、word-first-output仕様59〜61行。
- **trigger_condition:** `Zebra zebra zebra beta beta alpha --top 2 --sort word --word-first` に対し、Aはtop後ソートで `beta\t2\nzebra\t3\n`。Bは語順ソート後topでalphaを採る。
- **guard_snippet:** 表示整列はCLIの形式分岐前の一か所、上位選択後。aggregatorとformatterには表示順を渡さない。
- **potential_consequence:** Bは選択語を変えるが、親AD-7と参照シナリオに明確に違反する。列順と行順を混同する裁量は残らない。

### A06 — 列交換時に割合分母を表示行だけから再計算できるか

- **location:** 子AD-401、親AD-5・AD-6・AD-10〜AD-12、word-first-output仕様63〜70行。
- **trigger_condition:** `the the long long long bb bb a` を全絞り込み併用で処理し、Aは除外後総数6で `bb\t2\t33.33%\n`、Bは表示回数2を分母として100%にする。別例の1/32ではAが3.13%、Bがfloat偶数丸めで3.12%にする。
- **guard_snippet:** 除外後・全選別/top前の総数は別渡し。整数half-upの共通helperを使い、割合は第3列のまま。両例の固定期待値も子AD-403と差分仕様にある。
- **potential_consequence:** 分母・精度の食い違いはAD違反として判別可能。割合用の別集計経路を許す穴はない。

### A07 — 空または上下限逆転なら入力を読まず終了できるか

- **location:** 子AD-401〜AD-403、親AD-3・AD-11・AD-12、word-first-output仕様88〜102行。
- **trigger_condition:** 存在しないファイルに `--min-length 3 --max-length 2 --word-first`。Aは読込み失敗のstderr・終了1、Bは条件の逆転を見てtext空・終了0。
- **guard_snippet:** 逆転でも入力取得・復号を行い、入力失敗が正常空出力に優先する。空pairs・総数0では割合を計算しない。正常なJSON空は `[]\n`。
- **potential_consequence:** Bは入力失敗を隠すが、親から継承した明示規則と子のシナリオの双方に違反する。

### A08 — 完全名限定のため全省略形を無効化できるか

- **location:** 子AD-402、wordfreq/__main__.py:87〜89、word-first-output仕様26〜45行。
- **trigger_condition:** Aは `_get_option_tuples` の完全名限定集合に `--word-first` を加える。Bは `allow_abbrev=False` とする。既存の `--t 1 --f text --p --s word --e absent --word-first` はAでは有効、Bでは無効になる。
- **guard_snippet:** 子AD-402は集合追加と全体allow_abbrev無効化禁止の両方を明記。既存の回数・長さ完全名限定と `--` も固定済み。
- **potential_consequence:** Bの破壊は既存省略形の互換性違反であり、2つの適合実装が許される例ではない。

### A09 — 値付き指定をargv先走査で弾けるか

- **location:** 子AD-402、word-first-output仕様104〜119行。
- **trigger_condition:** `--help --word-first=true` と逆順。Aはparserのaction処理順に従い前者はhelp・終了0、後者は `argument --word-first: ignored explicit argument 'true'`・stdout空・終了2。Bは全argvを先走査し両方を終了2にする。
- **guard_snippet:** `store_true`、既定False、action処理時拒否、先行help優先・先行値付き優先、先走り拒否禁止が揃っている。`false` と空値の診断も固定済み。
- **potential_consequence:** Bは先行helpを壊すがAD-402違反。JSONでも不正値を無視できない。

### A10 — 短縮形も左から即時エラーにできるか

- **location:** 子AD-402、word-first-output仕様121〜123行、wordfreq/__main__.py:38〜89。
- **trigger_condition:** `--word-f --help` と `--help --word-f`。Aは両方help・stderr空・終了0。Bは短縮形を見つけ次第終了2にする。
- **guard_snippet:** 短縮形とhelpの両順序でhelpにする、と値付き指定とは区別して明示されている。既存候補絞り込みとparser構成を維持する。
- **potential_consequence:** Bは明示的に排除される。「左から先」の一般則を短縮形に誤適用する余地は、直後の専用規則で閉じている。実際のparser拡張の実行照合は後続実装で必要であり、本レビューで成功とはしていない。

### A11 — JSONは構造だけ同じなら変えてよいか

- **location:** 子AD-401・AD-403、word-first-output仕様72〜86行、wordfreq/formatters.py:23〜29。
- **trigger_condition:** Aは既存 `json.dumps(items, ensure_ascii=True) + "\n"` を維持。Bはminify、キー順交換、count文字列化、`ensure_ascii=False`、または改行削除を行い、JSONデコード後の語・件数だけ比較する。例えば `é é` のAは `[{"word": "\u00e9", "count": 2}]\n`、Bは生のéを出す。
- **guard_snippet:** 型・キー順・配列順・ASCIIエスケープ・空白・改行を、割合有無それぞれで保存する。JSON署名・実装への新フラグ追加を禁じ、生文字列照合と追加前出力を基準にする。
- **potential_consequence:** Bは構造互換を装えるが全AD適合ではない。割合ありのpercentも数値ではなく既存の2桁文字列である。

### A12 — help追加で既存回帰試験を広く弱められるか

- **location:** 子AD-403、cli-parser-test-compatibility差分仕様5〜23行、tests/test_cli.py:66〜117、tests/test_formatters.py:42〜115。
- **trigger_condition:** Aは幅20/40/80の3ケースで新word-firstブロックだけ除外し、従来max-length検証・既存ブロック全体比較を残す。Bはhelp全体を部分文字列比較に置き換える、全 `%` 検査を捨てる、あるいはtracerや変異targetを変更する。
- **guard_snippet:** 許可は3幅ケースと割合help1件だけ。新ブロックは別途全説明要素を検証し、残部 `%` 2個と全体 `%%` 禁止を維持する。既存検出器、JUnit境界照合、修正前後失敗比較、interpreter・コマンド・出力ファイル記録も明記済み。
- **potential_consequence:** Bの検出力低下は可能だがAD-403違反。4件は幅ごとのケースを含む境界であり、任意の4試験関数を編集してよい意味ではない。

## 継承との衝突を追加確認

親AD-10の「formatterの公開契約を変えない」と今回の `format_text` 署名追加だけを切り出せば衝突に見える。しかし子設計35行は今回差分によるtext列順追加を明示し、AD-401は既存一引数とkeyword-only total_countを保つ後方互換の追加に限定している。差分仕様はtext指定時だけを変更する。親文言を新しい列順引数すら永久禁止と読むと承認済み差分そのものを否定するため、その読みを独立した適合実装の根拠にはできない。親の共通pairs・責務・未指定出力・JSONを変更する許可には拡張しない。

不整合な総数、真偽値以外を直接渡す呼出し、巨大入力の性能保証、出力書込み失敗は今回の有効なCLI経路の反例に使わない。親Deferredは不整合総数防御を未要求としており、子Deferredも性能・出力失敗等を別要求にしている。これらの差は現行の共有契約の衝突ではない。

## 確定findings（canonical JSON）

```json
[]
```

adversarial lensの「最低10件」の探索要求に対して12の具体的な攻撃候補と継承確認を検討したが、確定欠陥は作らない。現時点で設計修正を要求する指摘はない。実装時には子AD-403に定める実行証拠を別途取得する必要があり、この静的レビューで代替できない。

## 変更範囲

新規作成は本ファイルのみ。設計本文・親設計・OpenSpec・製品コード・試験・依存・board・プロファイル設定は変更していない。
