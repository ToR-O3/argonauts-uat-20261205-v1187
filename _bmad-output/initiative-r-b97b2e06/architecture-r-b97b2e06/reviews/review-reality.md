# 現実性・現行技術レビュー

## 判定

**合格。このレンズで修正を要する所見なし。**

対象：`_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md`。

対象文書の各決定を、現物コード、既存試験、依存宣言、親 spine、確定 PRD、差分仕様、公式文書の取得結果および独立した実行確認に照合した。未実装 API を実装済みとして扱う記述、存在しない現行オプションへの依存、新規ライブラリの未確認な採用、実測版と文書の追従版の混同は認めなかった。

## 検証根拠

### 現物と要求の照合

- `wordfreq/__main__.py`：`build_parser()` は標準ライブラリ argparse を使用する。現行の公開引数は `filename`、`--top`、`--format`。引数解析と `--top >= 1` の検証は入力取得より前である。`--sort`・`--percent` は存在しない。
- `wordfreq/tokenizer.py`：本文の抽出は `re.compile(r"\w+", re.UNICODE)`、抽出後に `casefold()` を適用する。追加 Unicode 正規化は実装されていない。
- `wordfreq/aggregator.py`：`Counter` による計数と、頻度降順・語昇順の上位選択が既存の責務である。
- `wordfreq/formatters.py`：共通の整数ペア列を受け取り、空列は text で空文字、JSON で `[]\n` になる。
- `wordfreq/sources.py`：入力は UTF-8 の読取りで、取得・復号失敗を `InputError` に変換する。
- `tests/test_cli.py`：既存の正規化・順位・両出力形式・空入力・引数エラー・取得／復号失敗・読取り専用性・依存宣言を確認する試験が存在する。今回は試験ファイルを読んで照合しており、全試験の再実行結果とは扱わない。
- `pyproject.toml`：既存製品名は `wordfreq`、版は `0.1.0`、実行時依存は空。ビルドは `setuptools>=61` / `setuptools.build_meta`、開発依存は版未固定の `pytest`。文書はこれらを変更する判断を追加していない。
- 親 `_bmad-output/product/architecture-product/architecture-product.md`、確定 PRD `_bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md`、差分仕様 `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` を照合した。責務分離、正規化、上位選択前の除外、空結果、エラー優先順、条件付き将来機能の境界は整合する。

### 独立した実行確認

実行環境から得た版は **Python 3.14.9**（`sys.version`）であり、対象文書の観測 seed と一致した。リポジトリの実装を書き換えず、現物の `build_parser()` が返した parser にメモリ上で次の指定だけを追加して確認した。

`add_argument("--exclude", action="append", default=[], metavar="WORD")`

| 確認対象 | 実際の結果 |
| --- | --- |
| `in.txt --e APPLE --exclude APPLE` | 解析成功、指定列は `['APPLE', 'APPLE']`、両出力ストリームは空 |
| `in.txt --ex APPLE` | 解析成功、指定値は `APPLE` |
| `in.txt --exclude=-word` | 解析成功、指定値は `-word` |
| `in.txt --exclude -5` | 解析成功、指定値は `-5` |
| `in.txt --exclude -word` | 終了2、空 stdout、stderr に `expected one argument` |
| `--exclude in.txt` | 終了2、空 stdout、stderr に必須 `filename` の欠落 |
| `in.txt --exclude` | 終了2、空 stdout、stderr に値の欠落 |
| `--help` | ファイルなしで終了0、help は stdout、stderr は空 |
| `iter_tokens('Straße cafe\u0301 café')` | `['strasse', 'cafe', 'café']` |

さらに、提案契約と同じ集合化・新規 Counter 構築をメモリ上の試作で確認した。`Straße` と `STRASSE` の除外値は同じ集合要素になり、NFD の `cafe\u0301` と NFC の `café` は同一化されない。`a a a b b c c d` から `A`・`a` を除外して上位2語を選ぶと `[("b", 2), ("c", 2)]` となり、元 Counter の `a` の回数は3のまま保持された。既存 formatter の空結果についてもアサーションが成功した。

これらは設計の成立性確認であり、未実装の `normalize_exclusions`・`exclude_counts` や完成 CLI の受入試験合格を意味しない。とくに help の説明全文は後続実装の契約であり、単純な parser 拡張だけで実装済みになったとは判断していない。

### 公式情報と版の扱い

独立に取得した公式ページ：

- https://docs.python.org/3/library/argparse.html
- https://docs.python.org/3/library/stdtypes.html#str.casefold

両 URL は取得でき、返却されたページの表題は **Python 3.15.2 documentation** だった。したがって `/3` は今回実測した Python 3.14.9 の版固定資料ではない。対象文書83行の「追従版を実測版と同一視しない」という留保は適切である。

argparse の取得内容は基本 CLI 用途、`ArgumentParser`、`add_argument()`、`parse_args()`、標準の help・エラー生成、`allow_abbrev=True` を確認できた。組込み型ページの取得はページ全体の先頭部分であり、取得抜粋だけで `casefold` 節の全文を読めたとは扱わない。今回重要な casefold・NFD・語境界の結論は、現物ソースと実測によって別途裏付けた。最新公開版の番号、全 Python 版の互換性、対応 OS の保証は結論に含めない。

## 決定別の評価

| 決定 | 根拠と評価 |
| --- | --- |
| AD-101 | 既存 parser の一時拡張で、繰り返し・一意省略・先頭ハイフン・値欠落・filename 消費を再現。既存の解析／入力取得順とも一致する。独自 parser や別依存を要求しない。 |
| AD-102 | 本文の現行 `\w+ → casefold` と、除外値全体の casefold の区別が明示されている。Unicode 境界を実測し、指定値を本文 tokenizer に通さない契約は差分仕様に一致する。 |
| AD-103 | 既存 Counter と上位選択・formatter に接続できる。非破壊な新規 Counter と除外後の上位補充を試作で確認した。両形式の空結果は現物 formatter の契約で実現できる。 |
| AD-104 | 現物に存在しない `--sort`・`--percent` を実装済み扱いせず、今回の追加・受入から除外している。割合の分母は確定 PRD・差分仕様からの要求であり、未確認の技術的事実として断定したものではない。 |
| 親 AD-1〜AD-4・Stack・Structural Seed | 実在する既存モジュールと標準ライブラリだけで構成され、既存依存宣言・ローカル実行・入力読取り専用の境界を維持する。環境全体の保証や新規基盤の採用に拡張していない。 |

## 所見

修正を要求する所見はない。後続の単体・CLI 試験、help 全文、将来の割合表示の書式・丸め・受け渡しは文書で明示された後続工程であり、今回の現実性レビューで完了扱いしない。

## 実行上の制約

初回の `python3 -c` による確認は実行ポリシーに遮断された。設定変更や権限拡大はせず、同じ確認を標準入力からの Python 実行に切り替えて成功した。ライフサイクルツールは呼んでいない。対象設計文書・コード・依存宣言は変更せず、本レビューだけを保存した。
