# Reality review — 公式 Reviewer Gate

## 判定

**PASS — reality lens における確定阻害事項・修正要求なし。**

対象の技術的な確定判断 AD-1〜AD-7、Stack、Structural Seed を、現行プロジェクトの全ソース、依存宣言、試験、および公式 Web 資料と照合した。訓練データの記憶だけで断定された技術・用途・バージョン主張は検出しなかった。新技術の採用審査ではなく、既存実装の採録として判定した。

- 対象: `_bmad-output/product/architecture-product/architecture-product.md`。
- レンズ根拠: インストール済み `bmad-architecture/customize.toml:96–99` の `finalize_reviewers` 第1項。「各確定判断が Web、既存プロジェクト、現行 starter のいずれかで確認されたか」を評価する。第2項の相互互換性攻撃は本レビューに含めない。
- 参照した現物: `wordfreq/` 全6ソース、`pyproject.toml`、`tests/` 全6試験ファイル。
- 更新対象は本レビューのみ。アーキテクチャ本文、コード、依存宣言、試験は編集していない。uv は使用していない。

## 上位確認事項

### 1. 表示順追加の API と実際の責務配置は一致する

対象: Design Paradigm、AD-1、AD-2、AD-7、Stack（本文 L30、44–54、80–100）。

- `wordfreq/__main__.py:16–22` は `argparse` の `choices=["count", "word"]`、`default="count"` を実際に使う。
- 同 `:42–48` は計数→総数取得（割合ありのときだけ）→頻度上位選択→word 指定時だけ `sorted(pairs, key=lambda wc: wc[0])`→形式選択の順。ソートは選択後、両形式への分岐前の単一箇所である。
- `wordfreq/aggregator.py:16–18` の選択 API は表示順引数を受けず、頻度降順・語昇順で選択する。両 formatter にも sort 引数はない。
- 公式 `sorted` 文書は新しい整列済み list と key 関数を説明する。公式 `argparse` 文書は choices の許容値検査と default の省略時値を説明する。存在する API 名を並べただけでなく、現行利用箇所と用途を照合した。
- `tests/test_cli.py:398–678` が選択後ソート、既定/count 互換、境界、Unicode、割合・形式の組合せ、空、入力失敗、help、引数の重複・省略形・失敗順序を実際に検査する。

**指摘なし。** locale 順を Python の通常文字列比較と誤認する記述や、全語を語順にしてから上位選択すると誤記する箇所はない。

### 2. 観測版と公式文書の追従版を区別している

対象: Stack（本文 L86–100）、配布・対応環境の Deferred（L148）。

今回の実行結果:

```text
python3 --version
Python 3.14.9

python3 -m pytest --version
pytest 9.2.0
```

`pyproject.toml:5–11` のローカル製品名は `wordfreq`、版は `0.1.0`、実行依存は `[]`、開発依存は版未固定の `pytest`。本文の表と一致する。同名の外部パッケージを実行依存として採用したものではない。

今回取得した built-in functions と json の公式ページは **Python 3.14.10 documentation** を表示した。これは実行版 **3.14.9** とは別である。本文は表を観測 seed とし、公式文書の追従版を実環境・対応版の保証としないことを明記している。最新版採用、全 Python 対応、全 OS 対応を断言していない。

**指摘なし。** 最新版との相違だけを欠陥にしない。実測版はこのローカル検証の根拠であり、配布互換性の認証ではない。

### 3. 割合と既存入出力の判断にも現物の裏付けがある

対象: AD-1〜AD-6（本文 L44–78）、Structural Seed（L102–120）。

- 配線と終了所有は `wordfreq/__main__.py:32–50`、抽出と casefold は `wordfreq/tokenizer.py:6–18`、計数と上位選択は `wordfreq/aggregator.py:6–18` に存在する。葉から CLI への import や葉同士の相互 import はない。
- `wordfreq/sources.py:17–22` は UTF-8 の読取りのみを行い、`OSError` / `UnicodeDecodeError` を `InputError` に変換する。CLI はそれを捕捉し stderr と終了1を所有し、正常出力処理へ進まない。
- BOM の保持は `encoding="utf-8"`（utf-8-sig ではない）と既定 tokenizer の `\w+` から静的に確認した。BOM 専用の今回の動的プローブや専用試験成功を主張しない。
- 全件総数は `sum(counts.values())`。選択結果とは分離され、同じ counts から CLI が取得する。両 formatter は keyword-only の `total_count: int | None = None` を持つ。
- `wordfreq/formatters.py:5–10` は整数の `divmod` と余り比較で half-up を行い、float や合計100への補正を使わない。両形式が同じ helper を使い、JSON の percent は文字列、text は % 付きである。
- `formatters.py:13–29` は入力順を保ち、再選択・再ソートしない。総数なしの旧経路を維持し、空 pairs では百分率 helper を呼ばない。
- `tests/test_formatters.py:9–115` は丸め境界、大整数、順序・非変更、総数なし互換、空列の helper 非呼出しを検査する。`tests/test_aggregator.py:7–26` は全件総和と非変更を検査する。追加 Unicode 正規化なしの組合せは `tests/test_cli.py:475–498` にある。

**指摘なし。** formatter 単体へ不正総数を渡す防御は本文でも公開要求まで Deferred とされており、CLI の正常経路の実証を任意の不正引数へ拡張しない。

### 4. 既存の標準ライブラリ構成とビルド宣言を正しく採録している

対象: AD-4、Stack、Structural Seed、Deferred。

- 実行ソースの import は標準ライブラリとローカルモジュールのみ。ネットワーク、永続 DB、共有キャッシュ、外部 provider、GUI の実装はない。集計用 counts は各呼出しで作られる。
- ファイル全読込み、全語計数、全件ソートという本文の制約は `sources.py:19–20`、`aggregator.py:8,18` と一致する。大容量・ストリーミング保証を捏造していない。
- `pyproject.toml:1–3,13–14` の `setuptools>=61` / `setuptools.build_meta` / `packages = ["wordfreq"]` は現実の既存宣言。setuptools 公式資料も同 backend のビルド用途を確認できる。
- console script 宣言はなく、`__main__.py:53–54` と CLI subprocess 試験により `python3 -m wordfreq` が実在する入口である。
- setuptools の下限61を Python 3.14 全般との互換保証や最新版推奨と解釈しない。wheel / sdist のビルドは未実行であり、本判定でも成功認定しない。
- greenfield starter、テンプレート生成、外部サービスの採用はないため、starter の live defaults 照合は非該当。

**指摘なし。**

## 確定判断の根拠対応表

| 判断 | 現物の根拠 | 確認した用途・結果 |
| --- | --- | --- |
| AD-1 配線と計算責務 | `__main__.py:5–8,32–50`、各葉の import と関数 | CLI が合成と効果、葉が取得・抽出・集計・整形を分担 |
| AD-2 キー・順位・共通列 | `tokenizer.py:6–18`、`aggregator.py:6–18`、`formatters.py:13–29` | casefold、頻度/語の選択順位、同一 pairs 形、formatter 非ソート |
| AD-3 入力失敗と正常出力の分離 | `sources.py:17–22`、`__main__.py:37–49`、入力境界と CLI 試験 | UTF-8 読取り、例外変換、stderr/終了の所有、失敗時正常出力なし |
| AD-4 ローカル実行・状態寿命 | 全実行ソース、`pyproject.toml:8`、入力非変更試験 | 同期・呼出し単位、外部依存なし、入力は読取り |
| AD-5 全件総数と上位 pairs の分離 | `aggregator.py:11–18`、`__main__.py:42–48`、両 formatter signature | 上位選択に依存しない全件分母、keyword-only 総数、旧一引数互換 |
| AD-6 共通の百分率意味・精度 | `formatters.py:5–29`、丸め・互換試験 | 整数 half-up、小数2桁、text/JSON の同一値と型 |
| AD-7 選択後表示順 | `__main__.py:44–48`、表示順の CLI 試験 | word 時だけ新列を作り、選択・回数・分母を保持 |
| Stack の版と依存 | 今回の版コマンド、`pyproject.toml`、公式資料 | 実測・宣言・公式文書の版を分離 |
| Structural Seed / 運用境界 | 全実行ソース、実 subprocess 試験 | ローカルモジュール入口、全読込み処理、未導入基盤と未保証範囲 |

## Web 確認資料

今回取得成功した公式資料。長大ページは抽出の初期表示だけで判断せず、必要な API 節を追加取得または抽出保存テキストの検索で確認した。全文を逐語監査したという意味ではない。

1. [sorted](https://docs.python.org/3.14/library/functions.html#sorted): 新しい list を返す整列と key。初回抽出が途中までだったため追加取得し、sorted 節そのものを確認。
2. [argparse](https://docs.python.org/3.14/library/argparse.html): CLI 引数解析、choices、default、help・エラーの用途。細かな優先順は公式 API の存在だけでなく現行コードと試験を根拠とした。
3. [型と casefold](https://docs.python.org/3.14/library/stdtypes.html#str.casefold): 公式型文書の実在確認。今回の抽出表示では casefold 節全体を読了しておらず、個別動作は現行 tokenizer と casefold 試験を根拠とする。
4. [Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter): hashable オブジェクトの計数用 dict subclass。順位を `most_common()` の挙動に誤って委ねていないことは実コードで確認。
5. [divmod](https://docs.python.org/3.14/library/functions.html#divmod): 整数では商と剰余を返す。丸め規則の正しさは共通 helper と境界試験を併用して確認。
6. [json](https://docs.python.org/3.14/library/json.html#json.dumps): Python 値の JSON 化と順序保持。型・ASCII エスケープ・改行の具体的契約はコードと試験で確認。
7. [setuptools Build System Support](https://setuptools.pypa.io/en/latest/build_meta.html): `setuptools.build_meta` のビルド backend としての実在・用途。取得時のページ表題84.2.1をプロジェクトの導入版とみなさない。

## 今回の実行検証

親から共有された357件成功とは別に、レビュー担当でも以下を実行した。

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/reality-review-pytest

357 passed in 32.39s
```

終了コード0。試験の一時生成物は profile の scratch 配下を指定し、pytest cache provider は無効化した。既存試験が自前の一時リポジトリ内で実行する Git 操作も含めて成功した。

## 制約・判定の境界

- この成功は当該実行環境の機能回帰確認であり、最新リリース採用、他 OS、配布ビルド、性能上限、利用者成果を証明しない。
- 英語 help の説明要素には自動試験があるが、人にとっての明瞭性や人の受入済みを保証しない。本文 L139、154 も人の受入待ちを維持しており、試験成功を承認に読み替えていない。参照先 UAT の独立再審査は本レンズの対象外。
- Q-1 等の依頼者判断の適否、全要求間の相互互換性、文章編集の品質は別レンズの責任。本レンズの PASS を文書全体の無条件承認とはしない。
- 新規・難解な作業手順の発見はなく、技術採用や設定変更もしていない。

## 修正要求

なし。Web または実プロジェクトで裏付けられない、確定を妨げる技術主張は検出されなかった。
