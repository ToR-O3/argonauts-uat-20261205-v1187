# 現行コード・試験との入力照合（再確認）

## 判定

**整合。製品骨格を修正しなければならないコード／試験との契約矛盾は確認しなかった。**

対象は `_bmad-output/product/architecture-product/architecture-product.md` の現行本文。`wordfreq/*.py` 全ファイルと `tests/` の全試験ファイルを全文読了し、AD-1〜AD-6 の責務・データ・失敗・割合・互換性の契約を静的に照合した。コード・試験・骨格は変更していない。コマンド、試験、`uv run` は実行していないため、本報告は今回の実行成功や人の受入完了を宣言しない。

## 読み取った入力

- 製品コード：`wordfreq/__init__.py`、`__main__.py`、`sources.py`、`tokenizer.py`、`aggregator.py`、`formatters.py`。
- 関連試験：`tests/test_sources.py`、`test_sources_boundary.py`、`test_tokenizer.py`、`test_aggregator.py`、`test_formatters.py`、`test_cli.py`。
- 補助照合：`pyproject.toml`、`openspec/specs/word-frequency-percentage/spec.md`、`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`、`.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md`。

## 契約ごとの照合

| 製品骨格 | 現行コードの根拠 | 試験の根拠と判定 |
| --- | --- | --- |
| AD-1：CLI が配線、葉が各責務を所有 | `__main__.py:5-8,25-41` が入力・抽出・集計・整形・出力・終了を配線する。葉から CLI／他の葉への依存はない。`__init__.py` は説明のみ | `test_sources_boundary.py:7-42` は集計が入力取得しないこと、差替え可能な入力境界、明示的な一回の読取りを扱う。CLI の実経路は `test_cli.py:15-19` の subprocess 呼出しを介して検査する。矛盾なし |
| AD-2：casefold キー、頻度降順／語昇順、共通 pairs、不変の整形 | `tokenizer.py:6-18` は Unicode `\w+` 抽出後の casefold のみ。`aggregator.py:6-18` は Counter と `(-count, word)` の sort。`formatters.py:13-29` は受け取った順序を維持 | `test_tokenizer.py:6-60` は大小文字・Straße・句読点・数字／下線・日本語・差替えを確認する。`test_aggregator.py:29-64` は計数・順位・件数境界。`test_formatters.py:42-67,93-115` は意図的な非順位順の pairs を渡し再ソートを検出する。矛盾なし |
| AD-3：UTF-8／BOM、入力失敗の変換、stderr と失敗終了、正常出力なし | `sources.py:17-22` は UTF-8 の read-only 読取り、OSError／UnicodeDecodeError を InputError へ変換。`__main__.py:30-35` は捕捉後に stderr と終了1へ進み、集計以降に到達しない。BOM を除去する codec ではなく、既定正規表現も BOM を語に含めない | `test_sources.py:7-61` は実ファイル・不正 UTF-8・不在・ディレクトリ・空を検査。`test_cli.py:179-193,265-271,321-336` は失敗時 stdout 空・stderr・終了1を確認する。BOM の専用試験は後述。静的な矛盾なし |
| AD-4：ローカル同期、一呼出しの状態、入力読取りのみ、基盤追加なし | counts は `__main__.py:35` の局所値。コードに DB・共有キャッシュ・ネットワーク・外部 provider・認証基盤なし。`sources.py:19` は読取りモード。標準入力や複数ファイルへの分岐なし | `test_cli.py:305-318` は入力なし／複数入力を拒否。`:354-386` は入力内容・入力ディレクトリ・隔離 git worktree の不変性を検査する。これは包括的な全 OS 書込み禁止の証明ではないが、骨格もその保証を要求していない。矛盾なし |
| AD-5：全件総数と上位 pairs を分離、同一 counts、keyword-only、旧一引数、空0 | `aggregator.py:11-18` は総和と上位選択を非破壊で返す。`__main__.py:35-39` は一度の計数結果から割合指定時だけ総数を取得し、同じ counts から pairs を選ぶ。両 formatter の総数は keyword-only／既定 None | `test_aggregator.py:7-26` は全件総和・空・巨大整数・非破壊。`test_cli.py:38-51` は top1／top3／形式省略でも全件分母。`test_formatters.py:48-90` は旧一引数／None／空0と百分率計算の非実行。矛盾なし |
| AD-6：単一整数 helper、half-up 2桁、形式間共通、非補正、未指定互換 | `formatters.py:5-10` の divmod と余り比較で丸める。両形式が同じ helper を使用し、text は `%` 列、JSON は文字列 percent。None 経路は既存項目のみ | `test_formatters.py:9-39` は中間値・非中間値・末尾ゼロ・巨大整数・合計非補正。`:42-115` は raw 文字列・型・キー順・escape・改行・非破壊。`test_cli.py:22-66,140-176` は両形式の固定期待値と未指定互換を検査。矛盾なし |

## 割合選択・ヘルプ・下位契約

- `__main__.py:11-22` の `--percent` は値なし `store_true`／既定無効。`test_cli.py:69-137` は繰返し・一意な省略形・等号値拒否・ヘルプとの左右順序・読取り前終了を固定している。製品骨格 AD-6 が正とする採用済み OpenSpec と一致する。
- 既存 `--top` の下限、形式選択、入力より先の引数検証は `__main__.py:13-15,27-31` と `test_cli.py:196-220,242-247,288-318` で一致する。これらを下位詳細として保持する Deferred の記述に矛盾しない。
- `pyproject.toml:1-14` の製品版、標準ライブラリのみの runtime、pytest の開発依存、setuptools のビルド宣言は骨格の記載と一致する。検証環境の Python／pytest の実バージョンは今回観測しておらず、現行環境で再確認したとは扱わない。
- feature spine AD-101／AD-102 の公開入口・分母・丸めは製品骨格 AD-5／AD-6 と一致する。feature spine の「設計のみ」は製品骨格が来歴として明示しており、現行コードに割合実装があることとの未解消矛盾にはしない。

## 保留事項と証拠の境界

1. **BOM 保持／既定抽出での除外、追加 NFC 正規化なしは静的照合の根拠。** 読了した全試験には BOM／U+FEFF の専用入力や、合成済み・分解済み Unicode の差を固定する専用 assertion はない。現行コードは骨格と一致するため、これを実装違反や今回の文書確定を止める問題とは判定しない。将来これらの不変条件を試験で直接固定する場合は、sources の BOM 保持と tokenizer の正規化非追加を別々に観測する。既存の Straße の試験だけで NFC 非追加まで実証済みと拡張しない。
2. **不整合な内部値の防御は範囲外。** 非空 pairs と総数0、負の Counter、無効な内部 top 値を直接渡す場合の防御は、通常 CLI の事前条件では生じない。骨格 AD-5 と Deferred が明示的に除外するため、未実装の公開 API 要求として創作しない。stdout 書込み失敗、大容量保証も同様に範囲外を維持する。
3. **英語 help の明瞭性は人の受入待ち。** `test_percent_help_contract` は説明要素を確認するが、利用者の理解度を証明しない。既存 VERIFICATION は frontmatter が `passed` でも本文34行・180-192行が `human_needed` と明示している。製品骨格125行・138行はこの本文を参照し、人の受入待ちを保持しているため、本照合では自動受入へ読み替えない。
4. **今回の試験実行結果はない。** 保存済み VERIFICATION の過去の成功記録は来歴であり、今回自ら再現した証拠ではない。親の実行確認と人の受入を代替しない。

## 親への結論

製品骨格と現行コード・試験の入力照合は**整合**。修正要求なし。BOM／NFC の専用回帰試験の有無と、ヘルプ明瞭性の人の受入待ちを証拠境界として保持する。書込みは本レビュー文書のみ。
