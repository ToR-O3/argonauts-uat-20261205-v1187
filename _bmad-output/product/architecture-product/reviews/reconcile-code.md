# 入力照合 — 実コード・テストと Architecture Spine

## 結論

`wordfreq/` の全 Python ソース、`tests/` の全テストファイルと `architecture-product.md` を照合した。**現行 CLI の実行経路と spine の AD-1〜AD-4 に、修正を要する直接の不整合は確認できなかった。** 下位へ明示的に延期された詳細は欠落と区別する。一方、spine が固定した契約のうち、既存テストだけでは退行を直接検出できない箇所がある。

コード、テスト、spine は変更していない。本報告のみを追加した。利用者の成果、対応 OS 全体、将来の配布・性能要件は判定対象外。

## 対象と確認方法

- spine: `_bmad-output/product/architecture-product/architecture-product.md`（以下の spine 行番号はこのファイル）。
- ソース: `wordfreq/__init__.py`、`__main__.py`、`sources.py`、`tokenizer.py`、`aggregator.py`、`formatters.py`。
- テスト: `tests/test_cli.py`、`test_sources.py`、`test_sources_boundary.py`、`test_tokenizer.py`、`test_aggregator.py`、`test_formatters.py`。
- Stack 宣言の照合に限り `pyproject.toml` も確認した。
- 静的な依存・処理順・例外分岐の追跡と既存テストの実行を行った。一般的な文章校正や新機能提案は対象外。

## 契約別の照合

| 契約 | 実コードの根拠 | テストの根拠と判定 |
| --- | --- | --- |
| AD-1: CLI の配線と葉の責務分離（spine:27–43） | `wordfreq/__main__.py:5–8,24–31` が sources → tokenizer → aggregator → formatters → stdout を配線する。葉は他の葉・CLI を import せず、aggregator/formatters に入出力や終了処理はない。 | `tests/test_sources_boundary.py:7–42`、各部品の単体テスト、`tests/test_cli.py:22–60` が現在の構成を裏付ける。依存禁止そのものを検出する構造テストはないが、現コードは整合。 |
| AD-2: casefold、追加正規化なし（spine:45–49） | `wordfreq/tokenizer.py:6–18` は Unicode `\w+` の抽出結果を casefold するだけ。`aggregator.py:6–8` は渡された文字列をそのまま計数する。 | `tests/test_tokenizer.py:6–60` は Straße/STRASSE、日本語、数字・下線、注入 tokenizer を確認。追加 Unicode 正規化をしない契約の直接テストはない。実装との不整合はない。 |
| AD-2: 頻度降順・文字列昇順、共通ペア（spine:49） | `wordfreq/aggregator.py:11–13` は `(-wc[1], wc[0])` で全件ソートし `[:n]`。`__main__.py:29–30` は同じ pairs を出力形式の分岐に渡す。 | `tests/test_aggregator.py:17–42` と `tests/test_cli.py:22–60,72–83` が順位・上限を確認。Unicode の非 ASCII 同頻度比較は直接検証していない。 |
| AD-2: formatter は語・回数・順序を保存（spine:49） | `wordfreq/formatters.py:5–13` は入力順で文字列化するだけで、再正規化・再集計・再選別・再ソートしない。 | `tests/test_formatters.py:7–46` が書式、整数、空配列、Unicode の round-trip を確認。ただし入力順と順位規則が一致しない例による「再ソート禁止」の検証はない。 |
| AD-3: 入力失敗と正常出力の分離（spine:51–55） | `wordfreq/sources.py:17–22` は UTF-8 で読取り、`OSError`/`UnicodeDecodeError` を `InputError` にする。`__main__.py:24–31` は失敗時 stderr と exit 1 で止まり、集計・整形へ進まない。 | `tests/test_sources.py:21–52` と `tests/test_cli.py:63–69,119–134` が欠損・復号失敗・ディレクトリの失敗と空 stdout を確認。入力失敗時に後続部品を呼ばないことは制御フローで確認できるが、spy による直接検証はない。 |
| AD-4: ローカル・呼出し内状態・読取りのみ（spine:57–61） | 状態は `count_words` 内で生成され、永続 DB、共有キャッシュ、ネットワークや外部 provider はない。`sources.py:19` は読取りモード。CLI は filename を一つだけ受け付ける。 | `tests/test_cli.py:103–116,152–180` と `tests/test_sources.py:7–18` が引数数、入力不変、Git 作業木不変を確認。インメモリでの複数回呼出しの状態分離は静的確認であり専用テストはない。 |
| Stack / 実行単位（spine:63–89） | `pyproject.toml:1–14` は version 0.1.0、実行時依存なし、dev pytest、setuptools backend。`__main__.py:35–36` がモジュール入口。 | 実環境は Python 3.14.9 / pytest 9.2.0。`tests/test_cli.py:183–196` が依存宣言とインストール不要の実行を確認。観測値としての spine の記載と整合。 |

## 検証の落ち（実装不整合ではない）

### 追加 Unicode 正規化を禁止する回帰テストがない

- **場所:** spine:49、`wordfreq/tokenizer.py:18`、`tests/test_tokenizer.py:6–60`。
- **条件:** casefold の前後に NFC/NFKC を追加する変更。
- **影響:** 現在のテストの多くを保ったまま、集計キーの契約が変わり得る。casefold 自体による変換と、禁止された追加正規化を区別する必要がある。
- **下位で採録する検証案:** 合成済み／分解済み表記と互換文字を含む入力で、現行の抽出→casefold の結果を固定する。字句抽出が先なので、抽出前の入力文字列全体が保持されると誤解しない。

### Unicode 同頻度順位と formatter の順序保存が十分に識別されていない

- **場所:** spine:49、`tests/test_aggregator.py:17–42`、`tests/test_formatters.py:7–28`。
- **条件:** aggregator にロケール順を導入する変更、または formatter に再ソートを追加する変更。
- **影響:** 既存の順位例は ASCII 中心で、formatter の例も頻度降順・語順と矛盾しないため、この種の変更を見逃し得る。
- **下位で採録する検証案:** 非 ASCII を含む同頻度のコードポイント順、および意図的に順位規則から外した pairs の両形式での順序保存を確認する。

### 副作用・配線・状態寿命の禁止事項は一部が静的確認に依存する

- **場所:** spine:27–43,55,61、`tests/test_sources_boundary.py:7–42`、`tests/test_cli.py:63–69,119–134,152–180`。
- **条件:** 入力失敗後に副作用を伴う後続処理を追加する、葉の禁止依存を追加する、プロセス内共有状態を追加する変更。
- **影響:** 空 stdout や subprocess 単位の成功だけでは、後続処理の未実行や同一プロセスの状態分離を保証できない。現在の境界テストも CLI が入力を一回だけ取得することを直接検証するものではない。
- **下位で採録する検証案:** InputError 時の tokenizer/aggregator/両 formatter の未呼出し、CLI の入力取得回数、複数回の部品呼出しの独立性を直接確認する。依存方向については静的検査かレビュー規約で守る対象を明示する。

## 意図的に延期されている詳細と注意点

以下は spine:105 が明示的に下位へ委ねており、spine の欠落や未決事項として扱わない。

- **CLI:** `--top` は既定 10、1 以上、`--format` は text/json で既定 text。使用方法エラーは argparse の exit 2、入力取得失敗は exit 1、成功は exit 0（`wordfreq/__main__.py:11–32`、`tests/test_cli.py:22–149`）。
- **字句境界:** `\w+` は数字・下線と連続する日本語も含む。「語」は形態素解析の単語を意味しない（`wordfreq/tokenizer.py:6–11`、`tests/test_tokenizer.py:15–38`）。BOM や結合文字境界の直接テストはない。
- **読取り:** `open(..., encoding="utf-8")` のテキストモードであり、元のバイト列や改行の完全保持を保証しない。例えば universal newline 処理がある。`tests/test_sources.py:7–18` の「without modification」はそこで使った LF 入力と入力ファイル不変の確認であり、任意改行の無変換の保証ではない。spine は無変換を要求していない。
- **書式:** text は回数・タブ・語・改行、空なら空文字列。JSON は順序付き word/count オブジェクト配列、ASCII escape、有末尾改行、空なら `[]\n`（`wordfreq/formatters.py:5–13`、`tests/test_formatters.py:7–46`）。
- **部品 API の前提:** 正の回数と上位数の制約は現行 CLI の正常経路で成立する。`top_words` は任意に構築した Counter の非正値や非正の n を検証しない（`wordfreq/aggregator.py:11–13`）。spine の共通値の契約を、部品単体が任意の不正入力を拒否する保証へ拡張しない。
- **出力失敗:** stdout の書込み失敗は未捕捉だが、spine:55,106 の明示的な保証範囲外なので不整合ではない。

## 実行証跡と限界

実行コマンド:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp "$TMPDIR/reconcile-code-pytest"
```

結果:

```text
...........................................                              [100%]
43 passed in 0.83s
```

`python3 --version` は `Python 3.14.9`、`python3 -m pytest --version` は `pytest 9.2.0` を返した。

Unicode 境界・formatter 順序保存・InputError 後の未呼出しについて、追加のインメモリ確認コマンドも試みたが、`python3 -c` が承認ポリシーで拒否された。この追加確認は実行済みと扱っていない。上記の落ちに関する判断はソースと既存テストの静的照合に基づく。既存テストの実行成功と、未実装の追加検証を区別する。

既存の Git 作業木には文書等の未追跡ファイルがあるため、作業木全体が clean とは主張しない。spine と実コードの直接矛盾は未検出であり、次工程に残るのは明示的な下位詳細の採録と、契約を直接識別する検証の補強である。
