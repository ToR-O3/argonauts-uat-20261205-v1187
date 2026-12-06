# Reality / version review — product spine 更新

## 判定

**PASS：本レンズによる確定阻害事項・修正要求なし。** 採用判断 AD-1〜AD-6 は現行実装に裏付けられ、版・技術適合性を未確認の記憶だけで断定した箇所は検出しなかった。

- 対象：`_bmad-output/product/architecture-product/architecture-product.md` 全138行、`wordfreq/` 全6ソース、`pyproject.toml`、`tests/` 全6ソース。
- レンズ：`bmad-architecture` の customization resolver を実行して得た `workflow.finalize_reviewers[0]`（全採用判断について Web・既存プロジェクト・current starter の実在・適合性を検査）。公式 `references/reviewer-gate.md` を参照した独立レビュー。全ゲートの判定ではなく、この configured lens の判定のみ。
- 実装・spine・依存宣言・ボードは変更せず、subagent は起動していない。

## 上位確認事項

### 1. 観測版と最新推奨版・対応環境を混同していない

対象：Stack L77–89、Deferred L132。

今回の実測は `python3 --version` → `Python 3.14.9`、`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version` → `pytest 9.2.0`。`pyproject.toml:5–11` の製品版は `0.1.0`、実行依存は `[]`、開発依存は版未固定の `pytest`。表と一致する。

「観測 seed」「最新版を採用する宣言ではない」「対応環境全体の保証にしない」と明記しており、最新公開版との一致や、全 Python / OS への適合性を主張していない。同名の外部 wordfreq パッケージを採用する判断でもない。最新リリース照合を欠いた推奨版宣言という指摘は該当しない。

公式 3.14 文書の取得時表題は builtins / json とも **Python 3.14.10 documentation**。実測 3.14.9 と同一パッチ版の資料ではない。文書自体も `/3` 追従先と実行環境を同一視しておらず、この取得結果から更新推奨やパッチ版間の完全互換を認定しない。

### 2. AD-5 / AD-6 の割合設計はコード・試験・公式 API の意味が整合する

対象：AD-5 L65–69、AD-6 L71–75。

- `aggregator.py:11–18` は全件 `sum(counts.values())` と非破壊の上位ソートを分離する。`__main__.py:35–39` は一度だけ計数した同一 counts から、割合選択時のみ全件総数を取得し、その後 top を選び、両 formatter の共通 keyword に渡す。
- `formatters.py:5–10` の唯一の helper は `divmod(count * 10000, total_count)` と余りの2倍による繰上げで整数 half-up を実装し、ASCII の2桁固定文字列を作る。float は使わない。`formatters.py:13–29` で text の `%` 列と JSON の文字列 `percent` が同じ helper を使う。
- 公式 divmod 文書は整数の場合 `(a // b, a % b)` と同等と説明する。公式 JSON 文書は `dumps` の文字列化と Python `str` → JSON `string` の対応を示す。API 名の存在だけでなく実際の使用方法まで照合した。
- `tests/test_aggregator.py:7–26` は全件分母・非破壊・空・巨大整数、`tests/test_formatters.py:9–115` は両形式の half-up 境界・固定桁・合計補正なし・空で計算しないこと・旧一引数/None経路・順序・Unicode・エスケープを具体的 assertion で検査する。
- `tests/test_cli.py:22–66,140–193` は全件分母と top の独立性、丸め、未指定互換、空正常、入力失敗を実 CLI で検査する実装になっている。今回のレビューでは同ファイルの試験を再実行していない。

内部の不整合 total_count の防御を保証しない点は L130 の明示的延期と一致する。通常 CLI 経路の適合性と、任意の外部呼出しに対する API 防御を混同していない。

### 3. AD-1〜AD-4 とローカル実行形も現行コードに裏付けられる

対象：Design Paradigm、AD-1〜AD-4、Structural Seed。

- `__main__.py:5–8,25–41` が唯一の配線・stdout・stderr・終了の所有者。入力取得、抽出、計数、文字列化の葉間 import はない。
- `tokenizer.py:6–18` は Unicode `\\w+` 抽出後の casefold。NFC 等の追加正規化はない。`aggregator.py:18` は頻度降順・語昇順を明示的にソートし、Counter の初出順に依存しない。
- `sources.py:17–22` は UTF-8 読取専用の全件取得、OSError / UnicodeDecodeError の InputError 化。CLI は入力失敗の時点で stderr と終了1へ進み、集計・整形・正常出力へ進まない。BOM 保持・既定抽出からの除外は UTF-8 読込みと正規表現実装の静的確認によるもので、今回独自の BOM 実測を成功したとは扱わない。
- 全ソースの import と処理を読み、実行時依存なし、単一同期ローカル処理、入力非変更、呼出し内の集計状態を確認した。DB・外部 provider・ネットワーク・GUI の導入はない。全入力読込み・全語計数・全件ソートという L108 の限界記述も一致する。
- `tests/test_sources.py`、`test_sources_boundary.py`、`test_tokenizer.py` の責務分離・取得失敗・casefold等の assertion も照合した。

### 4. ビルド宣言・試験成功・人の受入の境界が明示されている

対象：Stack L87、Capability map 後 L125、Deferred L132–134。

`pyproject.toml:1–3,13–14` の `setuptools>=61` / `setuptools.build_meta` / packages 宣言は実在する既存設定。setuptools 公式 Build System Support で PEP 517 backend の用途を確認した。下限61を最新推奨版や Python 3.14 全般への互換性保証とはしていない。配布・導入方針を延期しているため、wheel/sdist の未実行を本更新の不備に数えない。brownfield の現行形を採録する仕事で、starter 採用判断はない。

英語 help の明瞭性は `.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md:24–34,94–97` の人による受入待ちと一致する。既存報告の frontmatter `passed` だけで受入済みとはせず、本文の `human_needed` を維持する対象文書の記述は適切。

## 今回の実行・証拠区分

| 確認 | 結果 |
| --- | --- |
| bmad-architecture customization resolver | 成功。configured finalize_reviewers 第1レンズを確認 |
| Python / pytest 版 | Python 3.14.9 / pytest 9.2.0 |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_aggregator.py tests/test_formatters.py tests/test_tokenizer.py` | **38 passed in 0.04s** |
| 全127件 | 親から与えられた実測コンテキスト。既存 VERIFICATION L127 にも127 passed の記録あり。今回の独立再実行結果とは表示しない |
| 独自 read-only Python `-c` プローブ | 実行承認ポリシーにより実行前にブロック。成功件数・oracle一致を捏造せず、通常の既存 pure pytest を実行する代替に切り替えた |

書込み制約を守るため、新規試験・一時入力ファイル・pytest cache・bytecode を作成する試験経路は実行していない。今回の38件は既存の計算・整形・字句抽出試験であり、ファイル fixture を必要としない範囲。入力失敗と CLI E2E はコード/試験の静的照合および提供済み実測との区別を維持した。

## 今回取得した公式 Web 根拠

1. https://docs.python.org/3.14/library/functions.html#divmod — 取得後 builtins/functions に転送。保存済み取得本文の divmod 節で整数の商・余りを確認。
2. https://docs.python.org/3.14/library/json.html#json.dumps — dumps 節、Python-to-JSON 対応表を取得本文から追加検索し確認。
3. https://docs.python.org/3.14/library/stdtypes.html#str.casefold — 公式型資料を取得。ただし今回返却された抽出本文は長さ制限があり、casefold 節まで全文確認したとはしない。適合性は現行呼出しと今回成功した tokenizer 試験にも依拠する。
4. https://docs.python.org/3.14/library/collections.html#collections.Counter — Counter が hashable オブジェクト計数用 dict subclass である説明を確認。
5. https://setuptools.pypa.io/en/latest/build_meta.html — PEP 517 のビルド backend と pyproject.toml による指定を確認。資料の最新版表示を採用版宣言に転用していない。

## 修正要求

なし。本レンズは構造・文章の好みや、未承認の配布対応範囲を増やす要求を加えていない。
