# 逆順表示 — Reviewer Gate lens 1 現実照合

## 判定

**PASS（このlensにおける修正要求なし）。** 確定判断を、学習済み知識だけで根拠なく採用した技術選択として記した箇所は確認されなかった。既存brownfield実装の採録と新規採用、環境の観測値と最新版・対応環境の保証は区別されている。

対象：`_bmad-output/product/architecture-product/architecture-product.md` 全文。指定lens「Verify every committed decision was web-researched or reality-checked rather than asserted from training data: current library/framework versions, that each named technology still exists and fits, and — greenfield — live starter defaults」のみを独立実施した。製品の全受入、全試験成功、監査完了の判定ではない。

## 1. 確定判断と実体の対応

行番号は対象の今回読取り時点。

| 判断 | 今回照合した根拠 | 判定 |
|---|---|---|
| Design Paradigm、AD-1・AD-4：既存責務境界、CLI配線、ローカル同期処理、外部基盤なし | `wordfreq/__main__.py:7–10,152–186`、sources/tokenizer/aggregator/formatters全実装を読取り。実行依存は`pyproject.toml:8`で空 | 架空のフレームワークやサービスの採用ではない。pipes-and-filters / functional core・imperative shellは現コードの責務を説明する名称として適合 |
| AD-2・AD-7：casefoldキー、頻度降順と語順tie-break、top後のword表示整列 | `tokenizer.py:19–23`、`aggregator.py:43–45`、`__main__.py:178–180` | 実コードに根拠あり。locale照合やNFCの追加を実施したとの誤記なし |
| AD-3：UTF-8入力、失敗のInputError化とCLI通知・終了 | `sources.py:17–22`と`__main__.py:166–170` | 実装に存在。出力書込み失敗や他入力方式の保証に拡張していない |
| AD-5・AD-6：除外後・全選別前の分母、整数half-up、共通formatter | `__main__.py:171–184`と`formatters.py:5–29` | 分母取得位置・divmodの整数演算・JSON文字列化が実在し、reverseで再計算する構造ではない |
| AD-8〜AD-12：非破壊Counter選別、正規化後の長さ、Noneは上限なし | `aggregator.py:11–40`。公式Counter文書にmappingからの構築が存在 | 新Counter生成と比較条件に直接根拠あり。新しいライブラリの選定ではない |
| AD-10：除外値全体casefold、frozenset、完全一致 | `tokenizer.py:9–11`、`aggregator.py:11–13` | 実装を採録。値分割・trim・追加正規化があるとはしていない |
| AD-13：選別/top/sort後・形式分岐前の新list反転 | `__main__.py:178–184`に`pairs = list(reversed(pairs))`。両formatterにreverse引数・独自反転なし | 最終列だけを反転する既存実装と一致。頻度昇順への置換や上位再選択ではない |
| reverseの値なし・既定False | `__main__.py:143–148`に`action="store_true", default=False`。公式argparse本文のstore_true説明を独立取得・検索照合 | APIは現存し、用途が一致 |
| 完全名限定、既存省略形維持、値分類・検査順 | `__main__.py:38–89,152–164`の局所override・検査順を読取り | argparse標準defaultsだけで達成したとの誤称なし。私有hookは現実の実装依存であり、恒久互換性の保証にはしない |
| 標準ライブラリのみ、wordfreq 0.1.0、pytestは開発用 | 全製品モジュールのimport、`pyproject.toml:5–11` | コードと宣言に一致。PyPI上の同名パッケージの最新版を採用したとの誤読なし |
| setuptools>=61 / setuptools.build_metaを維持 | `pyproject.toml:1–3`、setuptools公式Build System Supportのbackend例 | 既存ビルド宣言の採録として正しい。下限61でPython3.14のビルドが保証されたとは書かれていない |
| StackのPython/pytest版 | 今回`python3 --version`はPython 3.14.9。3.12系・過去pytest版はPhase13記録および過去レビュー記録と照合 | 対象173・185・196行は観測seedと明示。pytest9.2.0を現在の3.14環境に存在するとしていない |
| 逆順の検証範囲と残件 | Phase13 VERIFICATION:49–54,74,82–84,104–108,166,194、入力照合reviewを読取り | 対象305–307行は3.14全試験未検証、過去3.12全成功、現在の局所失敗、WR-01、最終監査を分離。学習済み知識による対応保証へ飛躍していない |

本文の配布・他OS・将来版・大容量等の留保は、今回その技術が適合すると決めたものではないため、新規採用の調査不足として扱わない。greenfieldではないのでlive starterの作成・デフォルト調査は非該当。既存`setuptools>=61`を現行starterの推奨値として扱う記述もない。

## 2. 今回のweb照合

以下は今回独立取得した公式資料。親から提供された2026-12-10のargparse/reversed調査情報と、独立取得で確認できた範囲を区別する。

- [Python 3.14 argparse](https://docs.python.org/3.14/library/argparse.html#action)：初回抽出の表示タイトルは3.14.11。アンカー付き抽出ではstore_true本文が省略されたため、[ページ全体](https://docs.python.org/3.14/library/argparse.html)を再取得。保存された全文556行付近でstore_trueがTrueを保存し、既定Falseである説明を確認した。全体allow_abbrevは既定Trueであることも掲載されており、完全名限定は製品固有overrideとの照合が必要である。
- [Python 3.14 reversedを含む組込み関数](https://docs.python.org/3.14/library/functions.html#reversed)：初回表示タイトルは3.14.7。reversedの一覧掲載は確認できたが、抽出は対象節の定義を返さなかった。[builtins側](https://docs.python.org/3.14/builtins/functions.html#reversed)も再取得したが、抽出の上限により対象節本文は確認できなかった。追加検索も対象定義の有効な結果を返さず、独立取得だけで定義全文を再確認したとはしない。親の公式本文照合済みという提供コンテキスト、現コードの反転式、下記実CLI出力を併せて根拠とした。
- [Python 3.14 Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)：表示3.14.10。hashableなキーを計数するdict派生型で、mappingを受け取る構築形を確認した。
- [setuptools Build System Support](https://setuptools.pypa.io/en/latest/build_meta.html)：表示84.2.1。`setuptools.build_meta`がbuild backendとして存在し、pyprojectで使用する公式例を確認した。この表示版を導入版・採用版とは扱わない。
- [pytest Managing output](https://docs.pytest.org/en/stable/how-to/output.html)：出力管理・JUnitXML資料の存在を確認。現在のローカルpytest導入版を示す根拠にはしない。

対象196行の3.14.10/3.14.11は親の当時取得記録として扱う。今回の別取得で3.14.7という表示が返ったことを、過去記録の虚偽やローカル版の変更とは判定しない。文書追従先・取得結果の表示差・実行版を単一の「最新版」として一括しない。

## 3. 今回の実行証拠と阻害事項

指定checkoutで実行した。

```text
python3 --version
Python 3.14.9
```

製品実行には`PYTHONDONTWRITEBYTECODE=1`を付与した。

```text
python3 -m wordfreq --help
```

実helpに値なし`--reverse`、既定無効、完全名限定、全選別/top/sort後、両形式、割合値・分母不変の説明を確認した。

```text
python3 -m wordfreq README.md --top 2 --sort word --percent --reverse
2\targonauts\t22.22%
1\t10\t11.11%
```

上記の`\t`は実出力のタブを可視化した表記。実ツール出力はタブ区切りであり、command終了値は0だった。README実体も読取り、これは既存入力を用いた局所CLI起動・接続確認であり、全ケース試験や固定oracleの独立検証ではない。

当初の`python3 -c`によるparser・反転・JSONのassert probeは承認ゲートで拒否され、実行されていない。予定していたassert成功や出力は一切証拠に数えず、承認設定の変更もせず、上記の通常のモジュールCLI実行を代替にした。uv・pytest・install・ビルドは実行していない。現在のpytest存在・版も本レビューでは再確認していない。

## 4. 修正要求と残る境界

このlensによるcanonical findings：

```json
[]
```

以下は既に対象が明示的に留保しており、修正要求の追加ではない。

- Python3.14全試験は未検証。今回のPython3.14局所CLI実行で解除しない。
- Phase13のPython3.12全7906成功は当時の記録で、今回の全suite成功ではない。archive前仕様参照に起因する現局所試験失敗は別途記載済みであり、本レビューで再実行・修正していない。
- WR-01、最終証拠監査manual-only/incomplete/unverified、human_needed、人確認9項目、未分類・禁止flags、OPEN1/OPEN2は未解除。
- argparseの私有hook、将来Python/OSへの適合、setuptools下限61でのビルド、インストール後実行は未検証。対象の対応保証外という扱いを維持する。
- すべての過去決定時に実際にweb調査されたという履歴全体までは今回証明できない。現在の公式資料・実コード・宣言・記録との現実照合により、根拠のない確定技術選択は見つからなかった、という判定である。

## 5. 範囲遵守

作成した成果物は本ファイルのみ。製品骨格、コード、試験、pyproject、Phase記録は変更していない。bmad-reviewの設定解決用uvは依頼の禁止に従い未実行とし、スキル既定customize.tomlとproject-local `_bmad/custom/` の読取りで補った。team/userのreview overrideは同ディレクトリに存在しなかった。lensと出力先・最終応答形は依頼の明示指定を優先した。
