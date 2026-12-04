# 更新 spine 入力照合 — コード・試験・依存宣言

## 判定

**適合。現行実装と更新 spine の間に、修正を要する差分は検出しなかった。**

対象: `../architecture-product.md`。入力: `wordfreq/` の実装、`tests/` の全6試験ファイル、`pyproject.toml`。追加契約の参照先として feature spine AD-101・AD-102 と `openspec/specs/word-frequency-percentage/spec.md` も照合した。製品 spine・実装・試験・依存宣言は変更していない。

## 照合結果

| 対象契約 | 現行の根拠 | 結果 |
| --- | --- | --- |
| AD-1 配線・責務・依存方向 | `wordfreq/__main__.py:5-8,25-41` が取得・抽出・計数・総数・順位・整形・出力を配線。各葉は標準ライブラリのみに依存し、aggregator / formatters にストリーム操作・終了処理なし | 一致 |
| AD-2 casefold・共通ペア・順位 | `tokenizer.py:6-18` は `\w+` 抽出と casefold のみ。`aggregator.py:6-18` は Counter と `(-count, word)` の全件ソート。`formatters.py:13-29` は渡されたペアを同順で文字列化 | 一致。`tests/test_tokenizer.py`、`tests/test_aggregator.py:29-64`、`tests/test_formatters.py:42-115` が正規化・順位・非破壊・再ソートしない動作を確認する構成 |
| AD-3 UTF-8入力・失敗分離・BOM | `sources.py:17-22` は UTF-8 読取り、OSError / UnicodeDecodeError を InputError に変換。`__main__.py:30-34` は計数前に stderr と終了1へ分離。UTF-8 は BOM を保持し、既定の `\w+` は BOM を語に含めない | 一致。入力失敗は `tests/test_sources.py:21-52` と `tests/test_cli.py:179-193,265-271,320-336` に対応。BOM の専用試験はないため、その点はコード照合での確認 |
| AD-4 ローカル・状態寿命・入力読取りのみ | `__main__.py:25-41` の呼出しローカルな counts と出力。入力は `open(..., "r", encoding="utf-8")`。DB・キャッシュ・ネットワーク・外部 provider・標準入力・複数ファイル処理なし | 一致。`tests/test_cli.py:313-318,354-386` に複数ファイル拒否と入力・git作業ツリー非変更の試験あり。Python の通常の bytecode キャッシュ生成まで禁止する契約とは解釈していない |
| AD-5 全件総数・keyword-only入口・未指定互換・空 | `aggregator.py:11-18` は全件 counts の総和と上位選択を非破壊で分離。`__main__.py:35-39` は同じ counts を使用し割合指定時のみ総数を渡す。両 formatter に `*, total_count: int \| None = None` | 一致。`tests/test_aggregator.py:7-26`、`tests/test_cli.py:38-51,140-176`、`tests/test_formatters.py:70-90` に全件分母・空・未指定の厳密な期待値あり |
| AD-6 単一helper・整数half-up・書式・合計非補正 | `formatters.py:5-10` の divmod と余り判定を両形式が共有。text は%付き第3列、JSONは文字列percent。float不使用、合計補正なし。未指定時の分岐は従来の書式 | 一致。`tests/test_formatters.py:9-115` と `tests/test_cli.py:22-66,140-176` に1/32・201/20000・1/3・巨大整数・末尾ゼロ・型・エスケープ・改行・非補正の期待値あり |
| ヘルプ・選択方法・引数失敗 | `__main__.py:11-29` の store_true / 既定False と説明文。`tests/test_cli.py:69-137,196-220` が重複、省略形、等号値拒否、ヘルプ優先順、入力取得前の既存引数検証を確認する構成 | 一致。spine は具体的外部動作を採用済み OpenSpec に委ねており、既存動作を未決へ戻していない |
| Stack・依存宣言・実行入口 | `pyproject.toml:1-14` は製品0.1.0、実行依存空、devは版未固定pytest、buildはsetuptools>=61 / setuptools.build_meta。console script 宣言なし | 一致。`python3 -m wordfreq` が実装入口。今回実行した版確認は Python 3.14.9 / pytest 9.2.0 で上表と一致 |
| 資源特性・保証範囲 | `sources.py:20` は全入力読込み、`tokenizer.py:11` は抽出リスト、`aggregator.py:18` は全件ソート。formatter は不整合な総数の検証を追加していない | 一致。大容量保証・ストリーミング・出力書込み失敗の保証・不正な内部値への防御を Deferred とする記述は実装を過大に保証しない |

## 指摘

修正要求なし。

- feature spine の「設計のみ」は来歴であり、現行コードには割合処理が実在する。更新 spine の「現行状態はコードを正とする」と整合する。
- formatter が負数や不整合な総数を拒否しないことは、CLI の事前条件と内部防御の Deferred が明示されているため不一致ではない。
- 英語helpの説明要素の自動試験と、人による明瞭性の受入は別物である。コード・試験を根拠に人の受入済みとは判定していない。

## 検証の境界

親からの「127試験成功済み」は提供された実行結果として扱う。本照合では試験本体を再実行しておらず、独立した127件成功を主張しない。試験コードと実装の対応を全6ファイルで確認し、実行環境の版のみ `PYTHONDONTWRITEBYTECODE=1 python3 --version` と `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version` で実測した（終了0）。最初の `python3 -c` による版確認は承認機構で阻止されたため、上記の版表示オプションへ切り替えた。書込みは本報告ファイルのみ。
