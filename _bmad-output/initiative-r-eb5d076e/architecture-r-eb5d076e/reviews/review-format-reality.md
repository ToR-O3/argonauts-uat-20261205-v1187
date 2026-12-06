# Reality-check review — format revision

## 判定

**PASS（reality-check lens、新規指摘なし）。** 既存実装を前提とする判断は `wordfreq/` の実読で裏付けられている。未実装の `--sort` と選択後の並べ替えは設計案として記述され、既存機能の実在と取り違えていない。これは spine の final 化または実装着手の承認ではない。親 AD-2 との既知衝突は承認待ち draft のまま残る。

## 適用した公式 lens

`bmad-architecture` の解決済み `workflow.finalize_reviewers` 第1項：決定が web、既存プロジェクト、現行 starter の実読で確認されているか、学習知識のみの断定や未確認の古い技術前提がないかを検査した。新技術・starter の採用判断は今回存在しない。レビュー対象は `architecture-r-eb5d076e.md`。他レビューの結論を入力にせず独立に照合した。コード・spine・親文書は変更していない。

## 実読による照合

| 対象の判断 | 実在する根拠 | 結論 |
| --- | --- | --- |
| AD-101: 頻度上位を選択した後、CLI の形式分岐前に表示順を所有させる | `wordfreq/__main__.py:5-8,29-31` は CLI から各葉を呼び、共通 `pairs` を両 formatter へ渡す。`wordfreq/aggregator.py:11-13` は `(-count, word)` で全件ソート後に `[:n]` で選択する | 既存の責務と選択 API を保つ局所拡張として実装可能。選択と表示を分離する接続点が実在する |
| casefold 済み文字列を使い、再正規化・再集計しない | `wordfreq/tokenizer.py:6-18` は Unicode `\\w+` 抽出と `casefold()`。`wordfreq/aggregator.py:6-13` は渡された語を Counter のキーにする | 既存キー契約に適合。ロケール照合や追加 Unicode 正規化の仕組みはない |
| formatter は選択済み列の順序と書式を維持する | `wordfreq/formatters.py:5-13` は順次走査のみ。text は回数・タブ・語・改行、JSON は `word`/`count` 配列・ASCII-safe 表現・末尾改行 | formatter 非ソートの判断を実読で確認。空列は text が空文字列、JSON が `[]\n` |
| AD-102: argparse を拡張し、parse→top 範囲検査→入力取得を維持する | `wordfreq/__main__.py:11-25` は標準 `ArgumentParser`、既定 top=10、format choices、`parse_args` 後の `top < 1` 検査 | 設計の拡張先は実在する。`--sort` の追加と help 文は未実装だが、その追加を既存実装だとは述べていない |
| 入力失敗の stdout 空・stderr 通知・終了1を維持する | `wordfreq/sources.py:17-22` は UTF-8 読取り、OSError/UnicodeDecodeError の InputError 化。`wordfreq/__main__.py:24-32` は集計前に捕捉し stderr 通知と終了1 | 正常結果と入力失敗の分離に一致 |
| ローカル同期実行、呼出し内集計、葉間依存を追加しない | `wordfreq/__main__.py` の配線、`sources.py` の読取り、`aggregator.py` の関数内 Counter、`formatters.py` の純粋な文字列生成 | 既存の構成を追認しており、未実在の外部基盤を前提としていない |
| wordfreq 0.1.0、既存依存・ビルド宣言を維持 | `pyproject.toml:1-14` は version=0.1.0、runtime dependencies=[]、setuptools.build_meta、開発依存 pytest | 新規採用・新規バージョン保証なし。対応 Python の保証を公式文書の追従版から推測していない |
| 既存試験を土台にする | `tests/test_cli.py:22-60,63-142,183-196` は既定10件、頻度と語による順位、JSON、引数失敗、入力失敗、空結果、依存宣言を検査する | 既存回帰の根拠は実在。sort 固有ケースは今後追加するものとして区別されている |

## 公式文書の確認

レビュー時に https://docs.python.org/3/library/argparse.html を取得し、標準ライブラリ argparse の存在、引数定義・ヘルプ生成・不正引数のエラー処理という用途を確認した。取得文書の追従先は Python 3.15.2 だったが、これをローカル実行版または対応版とは扱っていない。標準 argparse の既存利用を継続する判断であり、新技術の現行版選定はない。

## 新規指摘

なし。親 AD-2 の頻度順入力契約との衝突は本文が明示的にゲート化した既知事項であり、重複して新規指摘にしない。質問 ID の `Q-1` への統一予定も今回の reality-check 指摘には含めない。

## 検証限界

本判定はコード・既存試験の実読と公式文書取得による設計前提の検証であり、未実装機能の受入試験合格を意味しない。補助的な in-memory parser プローブは実行承認ポリシーでブロックされたため、実行結果は得ておらず、その成功を根拠にしていない。コード変更は行っていない。
