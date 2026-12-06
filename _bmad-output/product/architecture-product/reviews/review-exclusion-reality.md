# Reviewer Gate — 除外語更新の reality / current-tech review

## 判定

**PASS — このレンズで修正必須の指摘はない。** AD-1〜AD-10 はいずれも現行コードによる reality check が可能で、採用技術の実在・用途も公式資料と整合する。Python / pytest の観測版、依存宣言、実行責務に不一致は認めなかった。これは本レンズの技術確認に限った判定であり、他レンズの合格、製品全体の受入、人確認済み、他環境への対応を意味しない。

## 対象・手順・制約

- 対象: `_bmad-output/product/architecture-product/architecture-product.md`（全218行）。
- レンズ: `bmad-architecture/customize.toml` の `finalize_reviewers` にある「各採用決定の web / reality check、現行版、技術の実在と適合性」の設定。実ファイルの設定文を読んだ。チーム用 `_bmad/custom/` に本レンズを上書きするファイルはなかった。
- 現物: `wordfreq/__main__.py`、`tokenizer.py`、`aggregator.py`、`formatters.py`、`sources.py` と `pyproject.toml` を全読し、除外の純粋契約試験も照合した。
- 既存コードを採録する brownfield 更新として評価した。greenfield starter の選択や live defaults の確認は該当しない。
- `uv`、`hermes`、board は実行していない。設定解決用 uv コマンドも実行せず、設定を直接読んだ。対象文書・コード・依存宣言・別レビューは変更していない。

## 独立実行の結果

```text
python3 --version
Python 3.14.9

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version
pytest 9.2.0

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_exclusion.py tests/test_cli.py -k 'exclu'
1890 passed, 1498 deselected in 163.69s (0:02:43)

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_aggregator.py tests/test_formatters.py tests/test_tokenizer.py tests/test_sources.py
46 passed, 4 subtests passed in 0.40s
```

親から渡された focused tests の `27 passed / 0.95s` は独立結果として再利用せず、上記を今回の実測とする。除外名で選択したCLI試験はパラメータ化により広く展開された。全試験を実行したという主張ではない。バイトコード作成と pytest cacheprovider を無効にして実行した。

最初に試みた `python3 -c` による版取得は承認ポリシーで実行を拒否された。回避のため設定を変更せず、通常の `--version` と `python3 -m pytest` に切り替えて確認を完了した。

## AD ごとの現実照合

| 決定 | 確認した現物 | 判定・適合性 |
| --- | --- | --- |
| AD-1 配線と計算責務 | `__main__.py:7-10,109-135`、各葉の import と関数 | CLI に入出力・終了・配線が集中し、葉からCLIへの依存や葉同士の相互依存はない。計数→除外→回数→長さ→top→表示整列→整形の順は現物と一致する。 |
| AD-2 キー・順位・共通ペア | `tokenizer.py:6-23`、`aggregator.py:6-8,31-33`、`__main__.py:129-133`、`formatters.py:13-29` | 本文抽出後の casefold、頻度降順と語順タイブレーク、ペア列とformatterの順序保存が一致する。Counter の同頻度順に依存せず明示 sorted している点も契約に適合する。NFC追加や初出表記への復元はない。 |
| AD-3 入力失敗・正常出力分離 | `sources.py:17-22`、`__main__.py:119-134`、本文抽出正規表現 | UTF-8で読取り、OSError / UnicodeDecodeError を InputError に変換。CLIがstderrと終了1を所有し、その失敗経路は集計・正常stdoutへ進まない。utf-8-sigではなく、BOMを読込み時に除去しないという記述とも整合する。 |
| AD-4 ローカル実行・状態寿命 | `__main__.py:109-135`、`sources.py:19`、全葉、`pyproject.toml:8` | ローカルファイルを読取り、一回の関数呼出しに紐づく状態を使う。DB・ネットワーク・外部provider・永続集計状態を導入していない。追加認証基盤を必要としない現物に合う。 |
| AD-5 除外後全件総数の別渡し | `aggregator.py:11-18`、`__main__.py:124-133`、formatter signatures | 除外後Counterから、割合指定時だけ両下限/topより前に総数を取る。pairsを拡張せずkeyword-onlyの総数を別渡しする。入力Counterを変更せず、新Counterを後段へ渡している。 |
| AD-6 整数half-up・形式互換 | `formatters.py:5-29` と独立実行したformatter試験 | divmod と整数比較で丸め、textとJSONは同じhelperを利用する。floatを挟まず、JSONのpercentは文字列。未指定時の既存経路と空pairsで計算しない構造も一致する。 |
| AD-7 top後の表示順 | `aggregator.py:31-33`、`__main__.py:129-133` | 頻度topを先に確定し、word指定時のみCLIで新しいsorted列を生成する。formatterへsort引数を追加せず、上位選択APIも変更していない。 |
| AD-8 非破壊回数選別 | `aggregator.py:21-23`、`__main__.py:112-128` | 下限検査はCLI、選別は包含比較を使う新Counter。元の回数を保持する。除外後の入力・分母と長さ/topへの接続も一致する。 |
| AD-9 正規化後の長さ選別 | `aggregator.py:26-28`、`__main__.py:116-131`、`tokenizer.py:23` | casefold済みキーにlenを適用し、新Counterに保持する。再トークン化・NFC・書記素処理はない。完全名限定の既存パーサ処理も `__main__.py:61-63` に存在する。 |
| AD-10 値全体casefoldと完全一致除外 | `tokenizer.py:9-11`、`aggregator.py:11-13`、`__main__.py:71-83,118-134`、`tests/test_exclusion.py` | 値全体をcasefoldするfrozenset、辞書内包表記による非一致キーの新Counter、append/既定空、除外後分母・両下限/top前除外がすべて実在する。trim・分割・NFC・部分一致・正規表現による除外はない。独立試験でUnicode、非破壊、空、併用、引数・helpを含む除外関連経路が通った。 |

**結論:** 現実未照合のまま採用されたADは認めない。責務分割・不変条件・整数丸めのようなローカル設計決定に、外部技術の流行や最新版採用を根拠として要求する必要はない。これらは既存実装と実行で裏付けられている。

## 技術の実在・version・fit

| 技術・宣言 | 今回の根拠 | 評価 |
| --- | --- | --- |
| Python 3.14.9 | 独立 `python3 --version` | Stackの「検証環境」値と一致する。対応下限や最新版の宣言ではないという限定が適切。 |
| wordfreq 0.1.0 | `pyproject.toml:5-8` とローカル `wordfreq/` | 既存製品自身の宣言版と一致する。同名の外部パッケージの版と取り違えていない。 |
| pytest 9.2.0 | 独立 `python3 -m pytest --version` と実試験 | 観測値と一致する。`dev = ["pytest"]` の未固定宣言とは区別されている。開発用であって実行依存ではない。 |
| `str.casefold` / `frozenset` / `Counter` | Python 3.14公式資料、実装、純粋契約試験 | Unicodeの大小文字を無視する完全一致キーと非破壊除外に適合する。casefoldをtrimやNFC同一視と同義にしていない。 |
| `argparse` | Python 3.14公式API資料と現パーサ、除外CLI試験 | append、既定空、choices、引数診断の用途は実在する。細かな負数・省略形の契約は標準機能だけでなく現行サブクラスで実現されている。 |
| `sorted` / `divmod` / `json.dumps` | Python 3.14公式資料の取得、現物、集計・formatter試験 | 順序選択、整数丸め、文字列JSON出力に過剰な依存を追加せず対応できている。 |
| `setuptools>=61` / `setuptools.build_meta` | `pyproject.toml:1-3` とsetuptools公式Build System Support | 宣言は文書と一致し、backendは現存する。`>=61` はインストール済み版やPython3.14での最小動作保証を意味しない。ビルド・配布成功は今回未検証で、文書も保証していない。 |
| 新しい実行依存なし | `dependencies = []` と製品モジュールの全import | 全て標準ライブラリまたはローカルモジュール。実行時のみ標準ライブラリという記述と、ビルド・開発時の依存宣言は矛盾しない。 |

### 公式資料と取得限界

今回のweb取得先:

- [Python 3.14: str.casefold](https://docs.python.org/3.14/library/stdtypes.html#str.casefold)
- [Python 3.14: collections.Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)
- [Python 3.14: argparse](https://docs.python.org/3.14/library/argparse.html)
- [Python 3.14: divmod / sorted 等の組込み関数](https://docs.python.org/3.14/library/functions.html#divmod)
- [Python 3.14: json.dumps](https://docs.python.org/3.14/library/json.html#json.dumps)
- [setuptools: Build System Support](https://setuptools.pypa.io/en/latest/build_meta.html)
- [pytest: 公式ドキュメント](https://docs.pytest.org/en/stable/)

型・collections・argparseの取得は成功したが、抽出された長大ページは予算で切られ、一部のanchor本文を今回の抽出窓だけで読めなかった。そのためcasefoldの実際の説明は取得済み公式ページのローカルキャッシュでも読み、`ß`→`ss` とcaseless matchingを確認した。Counterについても、公式の「hashable objectsを数えるdict subclass」という確認に加え、実コードと非破壊試験を根拠にした。URLが取得できたことだけを全契約の証明にはしていない。

公式ページの追従版は固定ではない。今回jsonページの取得タイトルは **3.14.10**、組込み関数ページの取得タイトルは **3.14.7** だった。親から渡されたcasefold / Counter / argparseの3.14.10取得実績とは区別する。取得経路やページ単位で版表示が揃わないことがあるため、今回も「公式3.14文書は常に同一patch版」とは認定しない。対象文書の3.14.10は確認時点の観測記録として読め、実環境3.14.9と同一視しない注意もあるため、この差を技術選択の誤りとはしない。

setuptools公式ページの取得タイトルは84.2.1だったが、それを製品のビルド環境の実測版へ置き換えていない。pytestも最新版ランキングではなく、実際に試験を実行した9.2.0の存在と適合性を確認した。

## 非阻害の留意点

### O-1: argparseの互換性は公開APIだけでは説明し切れない

- 場所: 対象文書「Stack」「Deferred／除外語の下位契約」、現物 `__main__.py:20-63`。
- 現実: `_parse_known_args`、`_parse_optional`、`_get_option_tuples`、`_option_string_actions`、HelpFormatterの `_whitespace_matcher` を使う。公式argparse資料自体も、厳密な挙動要件では制御が不足することがあると注意している。
- 今回の評価: Python3.14.9の実試験が通り、対応版・更新方針は明示的に後送りされているため、現契約との不一致ではない。
- 将来の扱い: Python更新・配布対応を始める時点で、通常のappend/choices確認だけでなく、ハイフン値・負数・省略形・検査順・狭幅helpの回帰試験を再実行する。今の成功をprivate APIの将来安定保証へ変換しない。

### O-2: ローカル動作と配布・人の受入を混同しない

- 場所: 対象文書123行、163行、191〜218行。
- 現実: 現行環境での版と機能挙動は確認できた。一方、ビルド、全対応OS/Python、容量保証、人のhelp理解・成果計測は今回確認していない。
- 今回の評価: 対象文書はその区別を既に明記しており、scope内の欠落ではない。Phase07等の `human_needed`、未分類仮定、禁止条件のflagを本レンズのPASSで解除しない。

## 正式 findings

```json
[]
```

技術の不存在、誤った観測版、依存追加の見落とし、ADの現実未照合、現在の実装と矛盾する技術適合性の主張は見つからなかった。上記O-1/O-2は現行の明示境界を守るための記録であり、修正要求ではない。
