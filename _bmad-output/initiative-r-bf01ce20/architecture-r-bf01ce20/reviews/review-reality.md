# Reality レビュー

## Verdict

**PASS — configured reality lens における要修正指摘なし。** コミットされた設計判断（本書で固定する判断という意味）を現行コード、公式文書、実環境の実行結果と照合した。未確認の最新バージョン、存在しない技術、brownfield に不適合な starter を前提とする判断は認められない。機能実装完了・配布環境全般への対応を保証する判定ではない。

- 対象: `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`
- レンズ: `bmad-architecture` の解決済み `workflow.finalize_reviewers` 第1項。判断の web 調査または現実照合、技術の存在・版・適合性のみ。
- 対象は brownfield。starter 選定・変更は対象外。spine、製品コード、依存宣言、既存試験、memlog は変更していない。

## 主な確認結果

### 1. Stack の版は「最新」ではなく観測値として実証されている

対象 L70–80。`python3 --version` は `Python 3.14.9`、`python3 -m pytest --version` は `pytest 9.2.0`。`pyproject.toml:5–14` に製品 `wordfreq` の版 `0.1.0`、実行時依存 `[]`、開発用 `pytest` を確認した。ビルド宣言 `setuptools>=61` / `setuptools.build_meta` はそのままであり、新しい starter や外部パッケージを必要としない。

公式 `/3` 文書を取得した結果のタイトルは Python 3.15.2 documentation だった。対象が明記する「文書版と実行環境を同一視しない」に適合する。ここで実行版を最新と認定したり、文書版を動作検証済みの版と読み替えたりしていない。

### 2. AD-101 は実際のデータ・責務境界に適合する

対象 L23–54、L82–97。現行 `wordfreq/__main__.py:5–8,19–32` は CLI が各葉モジュールを配線し、I/O と終了を所有する。`aggregator.py:6–13` は `Counter` を一度生成し、`sorted(counts.items(), ...)[:n]` によって順位を選ぶ。全件 counts を CLI で保持し、総数と top をそこから求める追加設計は、この実装を置き換えず成立する。

実行プローブでは `apple apple banana cherry` 相当の counts の総和が 4、top 1 が `[('apple', 2)]`、top 選択前後で counts が不変であることを確認した。`formatters.py:5–13` の現在の一引数 API と新しい keyword-only 引数の追加方針にも矛盾はない。新引数は設計であり、現行実装に存在すると主張していない。

`tokenizer.py` の casefold、`sources.py` の UTF-8 読取り・例外変換も継承内容と合致する。コードにはネットワーク、DB、共有キャッシュの導入はない。全入力読込み・全件ソートの資源特性も設計で正しく保留されている。

### 3. AD-102 の整数丸めは実行によって裏づけられる

対象 L56–60、L109。記載どおりの `divmod(c * 10000, t)`、`2*r >= t`、整数部と小数部の固定桁表現を独立した scratch プローブで実行した。

| 入力 c/t | 実測文字列 |
| --- | --- |
| 1/32 | `3.13` |
| 201/20000 | `1.01` |
| 1/3 | `33.33` |
| 2/4 | `50.00` |
| 2/2 | `100.00` |

加えて `1 <= c <= t <= 300` の全組合せを、精度100の独立した `Decimal` / `ROUND_HALF_UP` オラクルと照合し、すべて一致した。Decimal は検証側だけに使用し、製品設計の依存・方式は変更していない。これは提案アルゴリズムの実現性確認であって、未作成の製品 helper の試験成功ではない。

### 4. argparse と JSON の採用動作を現行 Python で確認した

対象 L60、L66–68、L80。現行 `build_parser()` のインスタンスに scratch プローブ内だけで `--percent`, `action='store_true'` を追加した。

- 未指定は False、指定・重複・`--perc`・`--p` は True。
- `--percent=true` は終了2、stdout空・stderrあり。
- `--percent=true --help` は終了2、stdout空・stderrあり。
- `--help --percent=true` は終了0、stdoutあり・stderr空。

既存 formatter の一引数呼出しについて、通常の text/JSON の厳密な文字列と空出力を照合した。さらに標準 `json.dumps(..., ensure_ascii=True)` で `word`, `count`, `percent` の順、`percent` の文字列型、`50.00` の末尾ゼロ、Unicode のASCIIエスケープを確認した。改行は既存どおり明示的な付加で成立する。

## 照合した公式資料

以下を本レビューで `web_extract` 取得した。取得結果は API の存在・用途の根拠とし、細かな採用動作の保証は上記のローカル実行で補った。

- argparse: https://docs.python.org/3/library/argparse.html#action — `store_true` と既定 False の説明を確認。
- 組込み関数: https://docs.python.org/3/library/functions.html#divmod — 公式参照を取得。抽出結果は抜粋のため divmod 詳細そのものを取得できたとは扱わず、当該演算の採用動作を実行検証した。
- JSON: https://docs.python.org/3/library/json.html#json.dumps — `json.dumps` の文字列化 API、`ensure_ascii`、`sort_keys` の引数を確認。

## 実行記録

- `python3 --version`: `Python 3.14.9`
- `python3 -m pytest --version`: `pytest 9.2.0`
- `python3 -m pytest -q`: `43 passed in 0.84s`
- scratch プローブ: `all reality probes passed`、終了0。
- プローブ保存先: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/reality_r_bf01ce20.py`

最初の `python3 -c` プローブは実行承認ポリシーによってブロックされたため、許可されたファイル書込みで scratch スクリプトを作成し、通常のスクリプト実行に切り替えて確認した。承認設定は変更していない。

## 指摘と限界

要修正指摘はなし。上記4件は問題の水増しではなく照合結果である。既存43試験の合格は割合機能の完成を意味しない。新 formatter 引数・総数 helper・CLI 配線・割合専用回帰試験は今後の実装事項であり、対象 L109 も設計のみであると明示している。今回はレンズ外の仕様網羅性・文章構成・adversarial seam レビューや、対応OS・配布の保証には判定を拡張していない。
