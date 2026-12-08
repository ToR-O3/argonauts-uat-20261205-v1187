# 技術検証レビュー — reality lens

## Verdict: PASS

対象: `../architecture-r-637e51ee.md`。全新規AD（AD-301〜304）および継承AD-1〜11の技術名・版・用途を、公式web文書と現実コード・依存宣言で照合した。技術の不存在、依存の取り違え、観測版と採用版の混同に当たる阻害指摘はない。本判定は設計の技術的根拠に限定し、最大長機能の実装完了・両版の動作合格・人の受入を意味しない。

## 重要所見

1. **AD-301：Counterと長さ選別の用途は実コードで裏付けられている。** `wordfreq/aggregator.py:2,26-34`に標準ライブラリCounter、新Counterによる非破壊上限選別、`len(word)`による長さ選別が存在する。`wordfreq/tokenizer.py:19-23`は抽出後casefoldを行う。したがって最大長を同型の純粋関数として追加する設計に技術上の飛躍はない。新しい`filter_max_length`がまだない点は、spineが明記する実装前契約と整合する。

2. **AD-302と継承AD：既存の責務境界・配線・出力技術に一致する。** `wordfreq/__main__.py:135-153`は読取り、計数、除外、分母取得、回数・長さ選別、top、表示整列、共通formatterを所有する。`sources.py:17-22`はUTF-8読取りと入力例外変換、`formatters.py:5-29`は整数half-upとJSON/text整形を実装している。親spineのAD-1〜11も照合し、新しいDB、外部サービス、認証、永続状態の導入を必要とする記述はない。

3. **AD-303：argparseの存在・用途は確認済みだが、局所拡張の互換性は後続の実装検証事項である。** Python 3.14公式argparse文書を取得でき、現コード`__main__.py:38-73,76-126`には既に局所分類・完全名制御・型変換の接点がある。Python 3.12の組込み関数公式ページも取得できた。ただし文書の存在や既存hookは、`--max-length -1_0`・反復・help順の両版成功を証明しない。spineはこれを成功済みと主張せず、AD-304で試験を要求しているため本gateの阻害ではない。特に非公開parserメソッドの版差は実装時の重点確認対象として維持する。

4. **AD-304・Stack：観測版と依存宣言が一致し、最新版採用には読み替えられていない。** 本レビューで`date -I`は`2026-12-08`、`python3 --version`は`Python 3.14.9`、`python3 -m pytest --version`は`pytest 9.2.0`を返した。`pyproject.toml:5-11`はwordfreq `0.1.0`、実行依存`[]`、開発依存`pytest`（版未固定）である。既存ビルド宣言は`setuptools>=61` / `setuptools.build_meta`で、今回変更不要との設計と一致する。公式web表示はPython 3.14.10 / 3.12.16であり、実環境の版とは別物である。AD-304のPython 3.12・3.14は将来の指定試験対象であり、このレビューでは両版試験や全試験を実行していない。

## 取得した公式資料

- https://docs.python.org/3.14/library/argparse.html — CLI解析・help・引数エラー用途。
- https://docs.python.org/3.12/library/functions.html#int — 組込み関数の公式ページの取得を確認。抽出結果はページ前半に制限されるため、intの全細則を今回の取得だけで再証明したとは扱わない。作者の提示済み確認と現実の`type=int`利用を補助根拠とした。
- https://docs.python.org/3.14/library/collections.html#collections.Counter — hashableな対象の計数用dictサブクラスであることを確認。

## 実行上の制限

任意のPython `-c`プローブは実行ポリシーにより拒否されたため、成功した証拠には含めていない。版確認は別コマンドで成功した。spineと製品コードは変更していない。
