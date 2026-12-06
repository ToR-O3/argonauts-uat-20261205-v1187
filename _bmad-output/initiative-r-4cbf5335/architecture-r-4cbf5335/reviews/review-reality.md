# Reality / Web 独立監査

## Verdict

**PASS（技術・実在性の阻害所見なし）**。

対象は同階層の `architecture-r-4cbf5335.md`。親骨格、`pyproject.toml`、`wordfreq/` 全ファイル、`tests/test_cli.py`、差分仕様を照合した。製品・骨格の編集および新機能の実装は行っていない。

## 所見

修正を要する技術的な不適合、非実在の既存APIへの依存、未確認版の対応保証は見つからなかった。下記の未実装・文書版・検証範囲の区別を維持すること。

## 確認できたこと

| 項目 | 独立確認と判断 |
| --- | --- |
| Python 実行版 | `python3 --version` の実出力は `Python 3.14.9`。骨格74行と一致。対応下限・将来版保証とは書かれていない。 |
| 製品・依存 | `pyproject.toml` は `wordfreq` 0.1.0、実行時 dependencies は空、開発用は版未固定 `pytest`、ビルドは `setuptools>=61` / `setuptools.build_meta`。骨格の既存宣言を変更しない方針と一致。 |
| argparse の実在性 | `ArgumentParser` / `add_argument` / `type=int` / `default` / `metavar` / 通常 store / `parser.error` は公式API。現行 CLI は argparse を使用し、一意な長名省略を無効化していない。 |
| 整数・重複の提案適合性 | 製品を変更せず、scratch上の検査から現行 `build_parser()` に提案どおりの引数だけを追加して parse を実行。全角数字、空白付き `+1_0`、負数を先に置いた重複、`-１`、`-1_0`、`--min-l` を確認。重複は最後の値2となり、途中の `bad` は終了2。下限検査は製品に未実装なのでこの検査の対象外。 |
| 正規化と長さ | tokenizer は `re` の単語抽出後に `str.casefold()`。`ß İ e\u0301 é` の実際の token は `['ss', 'i̇', 'e', 'é']`。公式の casefold の説明および str がUnicode符号位置列であることと整合し、`len` による判定は書記素数・UTF-8バイト数ではない。 |
| 集計・整形契約 | `count_words` は Counter を生成し、`top_words` は `(-count, word)` でソート。formatters はペアから整形するだけで空 text は空文字、空 JSON は `[]\n`。新しい Counter で選別し top より前に配線する設計は、この公開契約を変更せず実現できる。 |
| 未実装APIの扱い | `filter_by_length` は現行 aggregator に存在しない（実検査 `filter_exists False`）。骨格60行は追加APIの規則、92行は追加予定と明示しており、既存APIや標準ライブラリAPIの実在を装っていない。`--min-length` 自体も現行 CLI に未登録。 |
| sort / percent | 現行 CLI に両引数はない。骨格66行は追加も先行導入の前提化もせず、別環境への条件付き設計として区別している。実在しない現行機能への依存ではない。 |
| 親との適合 | CLI が配線・副作用、葉はそれぞれの計算を所有。全計数の保持、新しい Counter での選別、共通ペア形の維持は親 AD-1〜AD-4 と矛盾しない。永続状態や外部依存の追加もない。 |

## Web の根拠と版の境界

本 reviewer が公式サイトを独立取得し、本文の該当説明を確認した。

- https://docs.python.org/3.14/library/argparse.html — 長名省略、引数登録・型変換・store とエラーの公式参照。
- https://docs.python.org/3.14/library/stdtypes.html#str.casefold — 取得先は builtins 側に転送されたが、本文の casefold とUnicode符号位置列の説明を確認。
- https://docs.python.org/3.14/library/functions.html#int — 取得先は builtins 側に転送されたが、本文の十進既定・Unicode十進数字・符号・空白・数字間underscoreの説明を確認。

今回取得した `/3.14` のページ表題は **Python 3.14.10 documentation**。これはローカル実行版 **3.14.9** とも、親担当が取得済みの `/3` の **3.15.2** 文書とも区別する。骨格77行は `/3` を実行版と同一視しないと明記しており、未確認版の採用宣言はない。文書のpatch版一致を仮定せず、上記の限定した argparse 挙動は実行版でも確認した。

## 実行確認と未確認範囲

- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider` は **43 passed in 1.60s**。
- これは既存機能の試験であり、新しい選別関数・配線・ヘルプ・新引数のエンドツーエンド適合を証明しない。骨格116行の区別は適切。
- scratch probe は提案された argparse 登録方法だけの実行確認であり、最小単語長機能を実装・合格させたものではない。
- 他のPython/OS、配布、性能上限、および将来のsort/percent統合は保証していない。骨格がDeferredにした範囲と一致する。
- 最初の `python3 -c` probe は承認ポリシーで遮断されたため実行結果として採用せず、scratchの独立スクリプトを直接実行する方法で確認を完了した。
