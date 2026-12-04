# pyproject.toml と Architecture Spine の照合

## 結論

明示された設定と spine の間に不整合は認めない。取りこぼしは、setuptools の明示的なパッケージ一覧 `packages = ["wordfreq"]` が spine に採録されていない点のみ。これは既存ビルド設定の記録上の不足であり、機能間の設計契約と矛盾するものではない。入力および既存文書は変更していない。

## 対象・方法

- 入力: `pyproject.toml`（リポジトリルート、全14行）。
- 照合先: `_bmad-output/product/architecture-product/architecture-product.md`（全113行）。
- 両ファイルを直接読み、宣言された全項目と、宣言がない事項に関する spine の主張を照合した。
- Python 3.14.9、pytest 9.2.0、43 tests passed は依頼時に提供された観測情報。今回の照合では再実行していない。これらを依存の固定版やサポート範囲として扱わない。

## 項目別照合

| 入力の根拠 | 宣言 | spine の根拠 | 判定 |
| --- | --- | --- | --- |
| pyproject.toml:2 | `build-system.requires = ["setuptools>=61"]` | Stack:73 に同じ宣言と、変更・再固定しない方針 | 一致。ビルド依存の下限であり、検証済み setuptools 版の宣言ではない。 |
| pyproject.toml:3 | `build-system.build-backend = "setuptools.build_meta"` | Stack:73 | 一致。 |
| pyproject.toml:6 | `project.name = "wordfreq"` | frontmatter:2、表題:21、Stack:70 | 一致。 |
| pyproject.toml:7 | `project.version = "0.1.0"` | Stack:70 | 一致。 |
| pyproject.toml:8 | `project.dependencies = []` | Stack:73「実行時は標準ライブラリのみ」 | 宣言上整合。空の依存一覧は第三者ランタイム依存を宣言しないことの根拠であり、コード中の import まで単独で証明するものではない。 |
| pyproject.toml:11 | `project.optional-dependencies.dev = ["pytest"]` | Stack:71、73 | 一致。開発用・版未固定の宣言と、検証環境の 9.2.0 を区別している。 |
| pyproject.toml:14 | `tool.setuptools.packages = ["wordfreq"]` | Structural Seed:77、89 は実行入口と配備単位のみ記載 | 取りこぼし。パッケージ名は整合するが、ビルド対象を明示的に `wordfreq` だけに指定している事実は未採録。 |

## 取りこぼしの扱い

### R-1 — 明示的なビルド対象パッケージの未採録

- **入力根拠:** `pyproject.toml:13–14`。
- **文書側の状態:** Stack:73 はビルド要件と backend を記録しているが、`[tool.setuptools]` の `packages` は記録していない。Structural Seed:89 の「ローカルの Python パッケージ」は、この明示的設定まで表してはいない。
- **影響:** 将来の下位要求や配布検討で、対象パッケージが明示列挙されているという現状を読み落とす可能性がある。ただし今回の AD-1〜AD-4 の意味や既存機能を変える不整合ではない。
- **採録候補:** Stack の既存ビルド宣言の説明へ「既存の setuptools 設定は `packages = ["wordfreq"]` を明示する」と追記する。今回の依頼では既存文書を変更しないため、提案の記録に留める。配布物の内容やビルド成功までは、この宣言から推定しない。

## 不整合としない事項・証拠の限界

- **Python 対応下限:** `requires-python` の宣言はない。Stack:65 は観測 seed を対応下限と区別し、Deferred:107 も対応 Python / OS の決定を将来へ送っているため矛盾しない。Python 3.14.9 専用とも、それ以前すべてに対応するとも読まない。
- **console script:** `[project.scripts]` の宣言はない。Structural Seed:77 の「インストール済みの console script を前提にしない」と整合する。ただし `python3 -m wordfreq` の実行可能性は pyproject.toml だけでは検証できず、今回コードや CLI は検査していない。
- **pytest の版:** 宣言に版制約はない。観測値 9.2.0 を再現可能な固定依存とする記述は spine にない。43 件のテスト成功も pyproject.toml では裏付けられず、依頼時の観測情報としてのみ扱う。
- **設計契約:** AD-1〜AD-4 の責務分割、casefold、順位、入出力、状態寿命は pyproject.toml の守備範囲外。依存一覧が空であることだけをもって、それらを実装済み・検証済みとは判定しない。

## 検証状況

両ファイルの全行を読んで上表を作成した。追加の TOML 構文解析を試みたが、`python3 -c` が実行承認ポリシーで拒否されたため、機械的な解析成功は主張しない。ビルド、インストール、テストは本照合では実施していない。作成物は本レポートのみ。
