# 最大単語長 — 現実照合レビュー

## 判定

**修正を要求する所見なし。最大長の確定判断に、学習済み知識だけで断定された技術選択は確認されなかった。**

対象：`_bmad-output/product/architecture-product/architecture-product.md`。依頼で指定された公式設定 lens「Verify every committed decision was web-researched or reality-checked rather than asserted from training data; current versions and fit」だけを独立実施した。設計の全再審査、配布環境の認定、人の受入の代行ではない。

親から渡されたweb確認・実測を結論の唯一の根拠にせず、公式資料の取得、コード・宣言・Phase12記録の読取り、現在のPythonでの限定試験を実施した。既存の別lensレポートは判断根拠に使用していない。

## 1. 確定判断と根拠の対応

| 対象の判断 | 独立に照合した実体 | 判定 |
|---|---|---|
| AD-1、AD-4：CLIが配線し、葉は計算・取得・整形を分担する。ローカル同期処理、外部サービスなし | `wordfreq/__main__.py:7–10,159–177`、他5モジュールの実装・import。`pyproject.toml:8`の実行依存は空。入力取得・計算・整形が別モジュールにある | 現コードの採録として妥当。新しい基盤を選んだとする根拠不要の断定ではない |
| AD-2、AD-9、AD-12：casefold後の文字列にlenを適用し、Unicode符号位置数で包含上限を判定 | 公式str文書は文字列をUnicode code pointsの列と定義。公式len文書は列の項目数。`tokenizer.py:19–23`→`aggregator.py:37–40`の順序を確認。最大長tracerのUnicode/casefold事例も今回成功 | 書記素数・バイト数との混同なし。追加NFCを実装したとの誤記なし |
| AD-12：Counterを新規生成し、None・空も独立コピー、実回数と元入力を保持 | 公式Counter文書にmappingからの構築が存在。`aggregator.py:37–40`は辞書内包表記を新Counterへ渡す。`tests/test_aggregator.py:10–32`は包含・ss・é/e・巨大整数・None・空・identity・変更後の原本を検査し、今回成功 | 公式APIの用途と実コード・実試験が一致 |
| AD-5〜7、AD-8〜12：分母は除外後・全選別前、最大長は最小長の後/topの前、表示順は選択後 | `__main__.py:165–176`に記載どおりの直列呼出し。`formatters.py`に最大長の再選別なし。Phase12 VERIFICATION:93–98,117–125に既存の独立配線・分母・逆転試験の証拠あり | 現状採録として裏付けあり。本レビューで全配線試験を再実行したという意味ではない |
| 最大長のtype=int、完全名、既定None、反復値と最後の下限検査 | 公式argparse文書のtype/default/action、公式int文書の符号・空白・下線を照合。`__main__.py:87–89,124–129,148–158`、今回のparser/validation試験が成功 | 公開APIの存在確認だけで実現済みとする断定ではない |
| 最大長の空白区切り負数`-1_0`、help優先順、整数変換桁数制限 | `__main__.py:41–85`の最大長専用pending判定と状態復元、mainの検査順を確認。今回のparser/validation/digit_limit/help_order試験が成功。Phase12の両版実行記録と区別 | argparseの標準機能だけで全契約を保証したとの誤読をしない。私有hookは実装上の依存だが、現行版では実試験の根拠がある |
| Stack：実行時は標準ライブラリのみ、pytestは開発用、製品0.1.0 | 全製品モジュールのimportと`pyproject.toml:5–11`を照合 | 宣言・コードと一致 |
| `setuptools>=61` / `setuptools.build_meta`を維持 | `pyproject.toml:1–3`とsetuptools公式build system文書に同backendの用途を確認 | 既存宣言の採録は正しい。ただし下限61を含む全解決版のPython3.14ビルド適合を実証したわけではない。対象文書は配布・対応環境を明示的に別要求へ留保しているため欠陥として計上しない |
| Python/pytestの版と適用範囲 | 今回の実測Python3.14.9 / pytest9.2.0、Phase12 SUMMARY:116–117の指定runner記録、対象160–181・270行 | 観測seedとサポート保証、公式文書の表示版が明確に区別されている。最新版へ更新する決定ではない |

## 2. 今回取得した公式資料

- [Python 3.14 collections / Counter](https://docs.python.org/3.14/library/collections.html)：Counterはhashableなキーを計数するdict派生型で、mappingを受け取るコンストラクタがある。取得表示は3.14.10。
- [Python 3.14 argparse](https://docs.python.org/3.14/library/argparse.html)：`add_argument`のtype/default/choices、`parse_args`、helpの用途を確認。取得表示は3.14.10。私有hookの恒久安定性を保証する資料とは扱わない。
- [Python 3.14 built-in functions](https://docs.python.org/3.14/library/functions.html)：lenの列長という用途を確認。同URLの初回抽出タイトルは3.14.7だった。一方、`#int`付き再取得では`/3.14/builtins/functions.html#divmod`へ移動した内容が返り、表示は3.14.10だった。アンカーが意図どおりでないため、取得全文のint節も検索照合し、符号・周囲空白・数字間の単一下線の記述を確認した。URLだけからlen/intの意味や表示パッチ版を推測していない。
- [Python 3.14 str / casefold](https://docs.python.org/3.14/library/stdtypes.html#str.casefold)：取得先は`/3.14/builtins/stdtypes.html#str.casefold`、表示3.14.10。文字列がUnicode符号位置の列である定義を取得全文から照合。
- [setuptools Build System Support](https://setuptools.pypa.io/en/latest/build_meta.html)：`setuptools.build_meta`のPEP517 backend用途を確認。取得表示は84.2.1。これをローカル導入版や採用版の実測とは呼ばない。

取得ページの表示版には差があり、単一の「公式現行パッチ版」をすべてのページに一括適用できない。対象181行は最大長について公式表示パッチ版を断定せず、実測3.14.9と区別しているため、今回の取得差と衝突しない。過去の確認時表示を今回の取得差だけで虚偽とは判定しない。

## 3. 今回の実行証拠

cwdは依頼指定のcheckout。全実行で`PYTHONDONTWRITEBYTECODE=1`を付与し、pytestは`-p no:cacheprovider`を使用した。

```text
python3 --version
Python 3.14.9

python3 -m pytest --version
pytest 9.2.0

python3 -m pytest -q -p no:cacheprovider tests/test_aggregator.py -k max_length
1 passed, 10 deselected in 0.02s

python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k 'max_length and (parser or validation or digit_limit or help_order or tracer) and not mutations and not compatibility'
106 passed, 6242 deselected in 7.29s
```

両試験commandの終了値は0。限定実行は最大長の純粋契約、実CLIの包含/casefold/既存字句境界、引数分類、反復指定、下限・桁数・help順を対象にした。全suite・互換性直積・変異harnessの再実行ではない。

最初に計画した`python3 -c`による直接プローブは承認ゲートで拒否され、未実行。設定や権限を変更せず、既存の限定pytestを代替に用いた。拒否されたプローブの予定出力を証拠に数えていない。

## 4. 残る未確認と適用限界

- Python3.12.15 / pytest9.0.3はPhase12の過去の指定環境記録として照合した。本レビューでは3.12を再実行していない。
- Phase12の各6413 passed・10 subtestsは既存SUMMARY/VERIFICATIONに帰属する。本レビューが同じ全suiteを再検証したという主張はしない。元XML一式の再監査もしていない。
- argparse私有メソッド・返却形への依存は将来版での再照合を要する。対象は他Python/OS・恒久互換性を保証しておらず、未検証の将来保証を採用していない。
- setuptoolsの実導入版、下限61でのビルド、wheel/sdist、インストール後の実行は未確認。現行の`python3 -m wordfreq`と新依存なしの判断を否定する根拠にはしない。
- 人のhelp理解、未分類仮定、禁止条件、先行human_needed、low OPEN2、性能・他環境・利用者成果は未確認のまま。対象280行とPhase12本文68・229–247行はそれを保持している。
- 過去に本当にweb調査を実施した全履歴までは今回の再取得で証明できない。確認できたのは、現在取得できる公式資料・現コード・実試験と確定判断の整合である。

## 5. 所見（canonical findings）

```json
[]
```

修正要求を水増ししない。上記の未確認事項は対象が既に保証外として区別している範囲であり、未確認の技術を確認済みと装った所見には該当しない。

## 6. 変更範囲

作成ファイルは本レビューのみ。製品spine、コード、試験、依存宣言、Phase12記録は編集していない。uv・install・全suiteは実行していない。bmad-reviewのuvによる設定解決は依頼の禁止に従い実行せず、既定設定ファイルを直接読取り、project-localのteam/user overrideは不在であることを確認した。lensの範囲は依頼文の指定に従った。
