# Reviewer Gate — Reality / Technology Fit

## 判定

**PASS（本レンズにおける修正要求なし）。**

対象は `../architecture-r-6b75f5a5.md` の設計文書。指定されたレンズ1「確定した決定が学習由来の断定ではなく、Web調査または現実照合に基づくこと」だけを適用した。既存コード、親の契約、採用差分仕様、公式文書、実行環境と試験結果に照合した範囲で、技術選択の不適合、観測版の誤記、未実装機能を実装済みとする主張は認めない。

これは設計の現実適合の判定であり、最大回数機能の実装完了・全シナリオ合格・人の受入・利用者成果の実証ではない。spine本文は変更していない。

## 対象と照合根拠

- 対象spine：`_bmad-output/initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md`、特にAD-201〜AD-204、Stack、Structural Seed、Deferred。
- 継承元：`_bmad-output/product/architecture-product/architecture-product.md` のAD-1〜AD-10と受入留保。
- 今回の動作要件：`openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md`。
- 現実照合：`pyproject.toml`、`wordfreq/__main__.py`、`aggregator.py`、`formatters.py`、`sources.py`、`tokenizer.py`、`tests/test_aggregator.py`、`tests/test_cli.py`。既存試験スイートも実行した。
- 指定レンズは依頼文の定義を採用した。`bmad-review` のcustomization解決は成功したが、標準レンズ全体を追加実行するレビューではない。

## 現行版・技術適合

### 公式一次資料

以下はレビュー中に `web_extract` で実際に取得した。

1. [Python 3.14 argparse公式文書](https://docs.python.org/3.14/library/argparse.html)
   - 取得タイトルは **Python 3.14.10 documentation**。
   - 引数定義、`type` による変換、既定値、help/usage生成という用途を確認できる。`allow_abbrev=True` が既定であり、既存短縮形を残しながら一部の完全名だけを要求する今回の契約は、全体の `allow_abbrev=False` だけで置き換えるものではない。
   - 同文書は3.14で負数の認識が拡大されたことも記載する。製品固有のASCII文法を標準 `int` とparser既定動作だけで満たすとは断言できない。対象spine AD-203はCLIの表記検査を明記しており、現コードにもその前例がある。
2. [Python 3.14 collections.Counter公式文書](https://docs.python.org/3.14/library/collections.html#collections.Counter)
   - 取得タイトルは **Python 3.14.10 documentation**。
   - Counterはキーと回数を保持するdictサブクラスであり、mappingから生成できる。正規化済みキーと元の回数を新Counterに保持するAD-201の用途と整合する。
   - Counter自体はゼロ・負数も表現し得るため、「正の回数」はCounter一般の保証ではなく、今回の入力事前条件である。対象文書はこの点を区別している。

公式文書3.14.10と実行環境3.14.9は別の事実である。対象spine 100〜108行は「観測seed」「最新版採用・対応版宣言ではない」と明記しており適切。Pythonやpytestの全系列における最新リリース番号は今回の決定に不要であり、調査済み・採用済みとも扱わない。

### ローカル観測

実行コマンド：

```text
python3 --version
python3 -m pytest --version
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider
```

実出力：

```text
Python 3.14.9
pytest 9.2.0
3437 passed, 10 subtests passed in 178.47s (0:02:58)
```

`pyproject.toml` は製品名 `wordfreq`、版 `0.1.0`、`dependencies = []`、ビルド `setuptools>=61` / `setuptools.build_meta`、開発依存 `pytest`（版未固定）であり、Stack記載と一致する。今回の設計は依存追加を要求していない。インストール済みsetuptools版や他OSでの対応を確認したとはしない。

## 決定別の照合結果

| 決定 | 根拠・現実との照合 | 結果 |
| --- | --- | --- |
| Design Paradigm／継承AD-1〜AD-10 | `__main__.py` のみが入力、正規化、計数、除外、各選別、top、表示順、整形、出力を接続する。葉の実装はCLIへ逆依存せず、計算・整形と入出力が分離されている。親の責務分担とも一致する。 | 適合 |
| AD-201：`filter_max_count`、包含上限、None、新Counter | `aggregator.py:11–28` に既存の非破壊除外・最小回数・最小長のmapping→新Counterという実装前例がある。Counter公式資料とも整合する。上限・Noneの意味は差分仕様と今回の設計上の追加であり、既存APIに存在すると記載していない。 | 適合 |
| AD-202：計数一回、選別前分母、top前の上限、top後sort | `__main__.py:124–134` は除外後Counterから総数を取り、下限・長さ・top・sort・共通formatterへ進む。既存経路に最大回数段階を挿入する設計で、分母を変更する必要がない。上下限逆転時の空結果は差分仕様124〜135行で明示され、技術由来の推測ではない。 | 適合 |
| AD-202：両形式、空、入力失敗 | `formatters.py:13–29` は共通pairsと別渡し総数を使い、空textと空JSONを生成する。`sources.py:17–22` は取得・復号失敗をInputErrorへ変換し、CLIがstderrと終了1を所有する。上限追加でformatterや入力境界を再設計しない判断に実装根拠がある。 | 適合 |
| AD-203：表記・重複・下限・短縮形 | `__main__.py:13–17` のASCII整数検査、61〜63行の選択的な短縮形除外、109〜117行の解析後の下限検査が既存の前例。`tests/test_cli.py:1643–1709` は先頭ゼロ、最後の値、途中不正、既存短縮形・既存引数との優先順を検査する。新上限の追加順と詳細な通知内容は差分仕様に直接対応する。 | 適合 |
| AD-203：桁数超過の原因が分かる通知 | 現行 `ascii_integer` は単に `int(value)` を返すため、新しい原因明示要求をそのまま既存helperの無変更利用で実現できるとみなしてはいけない。spineは必要な公開動作を固定し、内部hook配置を実装へ委ねている。これは追加実装・試験を要する契約であり、実現済みの断定ではない。 | 設計として適合、実装時に要検証 |
| AD-204：単体＋CLI subprocess、具体値と回帰 | 既存aggregator試験は新オブジェクト、元Counter不変、包含境界、大きな整数を照合する。既存CLI試験は具体的stdout/stderr/終了コードと入力非読込みを検査する。スイートが実環境で動作することも今回の実行で確認した。最大回数の新規シナリオが既に存在・合格するという意味ではない。 | 適合 |
| Stack／Structural Seed／Deferred | 既存モジュール構造、標準ライブラリ依存、ローカル同期処理、全入力読込み・全件ソートと一致する。配布・性能・他環境保証や外部基盤を新たに採用した断定はない。 | 適合 |

## Findings

**修正要求なし。** 本レンズのfinding配列は以下のとおり。

```json
[]
```

## 留保と検証の限界

- `filter_max_count` と `--max-count` は読取り時点の既存実装にはまだない。本レビューは設計前提の妥当性を検査しており、未実装を設計欠陥として数えない。今回の既存試験成功を最大回数機能の合格へ読み替えない。
- 整数変換桁数上限の実値取得と新上限の正負両方の原因明示、完全名限定と既存除外値処理の非干渉は、AD-204の後続試験で確認する。今回、その新規公開動作を実行したとはしない。
- 調査補助の `python3 -c` を含む複合コマンドは承認制御により実行前にブロックされた。版確認と既存試験は別コマンドで実行し成功したが、桁数上限の実値は取得していない。補助取得したstdtypes/sysページの抽出は必要節を十分に返さなかったため、その内容を桁数制限の確認済み根拠として採用しない。
- 人確認待ち、先行の `unverified` / `flagged`、利用者成果未検証は親と対象文書どおり維持する。技術適合のPASSで解除しない。

## 変更範囲

作成した成果物はこの `reviews/review-reality.md` のみ。spine、親文書、実装、試験、依存宣言は変更していない。
