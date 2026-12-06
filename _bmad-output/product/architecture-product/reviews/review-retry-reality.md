# Reviewer Gate — retry reality lens

## Verdict

**PASS（configured reality lens の範囲）。重大指摘なし、必須修正なし。**

現行の骨格全文を、現行コード・依存宣言・採用仕様・試験ソースおよび今回取得した公式資料から独立照合した。AD-1〜AD-6 と図中の決定に、架空の技術、用途不適合、既存実装との衝突、訓練データの知識だけによる採用断定は見つからない。観測 seed を最新版採用宣言と取り違えず、既存環境の更新・再固定は要求しない。

この PASS は技術の実在性・現実適合性に限る。工程全体の合格、line check の合格、英語 help の人による受入、今回の試験再実行成功を意味しない。

## レンズと実施境界

- `bmad-architecture/references/reviewer-gate.md` と同スキル `customize.toml:96-99` を直接読んだ。configured reality 指示は「every committed decision」の web / 既存プロジェクトによる検証、技術の存在・適合、版、greenfield starter の現行既定値の確認である。
- `_bmad/custom/bmad-architecture.toml`、同 `.user.toml`、`bmad-review.toml`、同 `.user.toml` は指定位置に存在しなかったため、読み取れた標準設定と依頼の reality 指定を適用した。
- `uv run` は一切呼び出していない。terminal、シェルコマンド、ビルド、環境同期、依存更新、lint、テスト実行も行っていない。設定は直接読取りで確認した。
- 書込み対象はこのレビュー文書のみ。骨格、memlog、コード、試験、依存宣言、既存レビューを変更しない。
- 既存レビューの PASS や過去の成功件数は今回の独立判定の代用にしていない。今回の根拠は以下の現行ソース読取りと公式資料の取得である。

## 一次根拠

全文を読んだもの：

- `_bmad-output/product/architecture-product/architecture-product.md`（138行）と同階層 `.memlog.md`。
- `pyproject.toml`、`wordfreq/__init__.py`、`__main__.py`、`sources.py`、`tokenizer.py`、`aggregator.py`、`formatters.py`。
- `tests/test_cli.py`、`test_formatters.py`、`test_aggregator.py`、`test_sources.py`、`test_sources_boundary.py`、`test_tokenizer.py`。
- `openspec/specs/word-frequency-percentage/spec.md`。
- `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`。

人の受入境界は `.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md:24-34,50-58,94-97` を読んで照合した。frontmatter の `status: passed` のみで判断せず、本文の `human_needed` と説明の明瞭性の留保を確認した。

## 決定を一件ずつ現実に照合

| 決定・対象箇所 | 今回確認した根拠 | 判定 |
| --- | --- | --- |
| Design Paradigm、AD-1、依存方向図（骨格:25-45） | `__main__.py:5-8,30-40` の composition が四つの葉を配線する。葉には CLI または他の葉への import がない。sources が取得、tokenizer が抽出と casefold、aggregator が計数と順位、formatters が文字列化を所有する。 | pipes-and-filters / functional core・imperative shell は実態に適合する分類。新規フレームワークの実在性を仮定する構成ではない。 |
| AD-2：共通キー、pairs、順位（:47-51） | `tokenizer.py:6-18` は `\w+` 抽出後の `casefold()`。NFC 等の追加正規化はない。`aggregator.py:6-8,16-18` は Counter と `(-count, word)` による全件ソート後の選択。`formatters.py:13-29` は受け取った pairs を同順に使う。`test_formatters.py:48-67,99-115` は意図的に非順位順の pairs を与えて不変を検査する。 | Python の casefold、Counter、文字列比較の仕様と整合。Counter の `most_common()` の同頻度順を Unicode 順と誤認していない。共通値と所有者を既存実装から確認できる。 |
| AD-3：取得失敗、BOM、終了の所有（:53-57） | `sources.py:17-22` は読取り専用 UTF-8、OSError / UnicodeDecodeError の InputError 化。`__main__.py:30-40` は catch 後 stderr と終了1、成功後だけ集計と stdout 出力。UTF-8 と UTF-8-SIG の違い、既定 `\w` の範囲を公式資料で照合した。`test_sources.py` と `test_cli.py:179-220,265-271,321-336` に失敗境界の試験がある。 | 先頭 BOM を読込みで保持し字句に含めない契約は実装と整合。部品は終了を決めない。stdout 書込み失敗は明示的に保証対象外であり過大な保証はない。BOM の動的 probe は今回は未実施。 |
| AD-4：単一ローカル同期プロセス、状態と権限（:59-63） | 全製品コードはファイル読取り、呼出し内 Counter、ローカル整形、stdout/stderr に閉じる。DB、通信、provider、共有集計状態、独自認証のコードはない。`FileSource` の `open(..., "r", encoding="utf-8")` が通常の OS 権限に従う。引数は単一 filename。`test_cli.py:358-386` は入力と隔離 Git 作業木の不変性を検査する。 | 既存の小規模ローカル CLI に適合。製品の共有キャッシュ不導入を Python の bytecode cache まで無生成という保証には拡張しない。 |
| AD-5：全件分母と上位 pairs の分離（:65-69） | `aggregator.py:11-13` の `sum(counts.values())` と `__main__.py:35-39` により一度の計数から同一 counts の総数と top を取得。formatter 両入口は keyword-only `total_count: int | None = None`。空の反復は helper を呼ばない。`test_aggregator.py:7-26`、`test_formatters.py:74-90`、`test_cli.py:38-51` に総数不変・空・top 別の固定期待値がある。OpenSpec:29-48,71-85 と feature AD-101 に一致。 | 実在する入口・共通データ形状・通常経路の事前条件を確認。不正な外部値への検証を既存実装が持つとは主張しない。骨格はその防御を公開 API 要求発生時へ延期しており整合する。 |
| AD-6：共通の整数 half-up、型、互換性（:71-75） | `formatters.py:5-10` は単一 helper の整数 divmod と剰余比較。`:13-29` は text に `%`、JSON に `%` なしの文字列を付ける。None 枝は追加項目なし。`test_formatters.py:9-115` と `test_cli.py:54-66,140-176` に中間値・巨大整数・合計非補正・未指定・文字列・型・順序・escape の固定期待値がある。OpenSpec:29-81 と feature AD-102 に一致。 | divmod と JSON の公式仕様に適合。標準 `round()` が half-up だという誤主張や float への依存はない。独自 helper の丸め規則はコードと試験定義から照合し、公式 API の存在だけで正しさを断定していない。 |

### AD 以外の committed decision

- **入口と配備、データフロー（骨格:91-108）**：`__main__.py:44-45` が `-m` 入口であり、pyproject に console script 宣言はない。入力全体を `read()`、既定 tokenizer は `findall()`、全件 Counter と sorted を持つ。大容量・ストリーミング・メモリ上限を保証しない記述は現実に即している。サービス・クラウド・遠隔ストレージ・秘密管理の導入を前提としない。
- **既存機能保持と割合追加の履歴（:27,110-125）**：現行 CLI の `--percent`、total_words、共通 helper が実在し、採用 OpenSpec に対応する。feature spine の「設計のみ」や旧参照先を、現行未実装の証拠と取り違えていない。AD-101/102 を製品側で改番しない方針とも衝突しない。
- **help と試験による確認（:122-125,136-138）**：`__main__.py:16-21` と `test_cli.py:81-137` に説明要素・help/error 順序の検査がある。英語の明瞭性は既存検証本文が人の判断へ留保しており、骨格も受入待ちを維持する。今回の読取りは試験の存在・検査内容の確認であり、再実行による成功確認ではない。
- **Deferred（:127-134）**：局所実装、公開 API の防御、出力失敗、配布・対応 OS/Python、追加基盤、利用者の成果測定を今は保証しない。この範囲限定は現行コードの機能と矛盾しない。既に採用済みの書式・分母・丸めを未決へ戻していない。利用者の成果を機械試験の成功だけから実証したとの断定もない。

## 技術の存在・用途と版の観測

| 技術・版の記述 | 確認できたこと | 誤って推論しないこと |
| --- | --- | --- |
| Python 3.14.9 | 骨格:79-89 は検証環境の観測 seed と明記。memlog:14,22 に過去の環境観測記録がある。今回取得した `/3.14` の functions / json ページは `Python 3.14.10 documentation` と表示した。 | 今回 Python 実行版を再測定したとは述べない。系列文書の表示版をローカル実行版や採用すべき最新版と同一視しない。 |
| wordfreq 0.1.0 | `pyproject.toml:6-8` のローカル製品名・版・空の実行時依存を直接確認。製品全モジュールの import は標準ライブラリと内部参照のみ。 | 同名の外部配布物を導入したとの意味にはしない。 |
| pytest 9.2.0 | `pyproject.toml:10-11` は開発用の版未固定 pytest。試験に pytest の parametrize、raises、monkeypatch 等の実使用がある。公式サイトでテスト基盤の存在と用途を再確認。9.2.0 は memlog:14,22 に環境観測として記録されている。 | 今回インストール版を再測定したとは述べない。9.2.0 が依存固定値・最低対応版・現在最新だとは扱わない。 |
| setuptools>=61 / setuptools.build_meta | `pyproject.toml:1-3,13-14` が既存宣言。公式 build_meta / pyproject 設定文書に同 backend と明示 packages 設定が実在し、pyproject メタデータ対応開始は 61.0.0 と案内される。 | インストール済み setuptools の版、全許容版でのビルド成功、今回のビルド成功は未観測。公式サイトの表示版への更新を要求しない。 |
| casefold / Counter / divmod / json | 今回の公式取得・検索と現行実装で、名前、用途、呼出し方が一致する。 | `/3` の移動先を `/3.14` またはローカル版と同じとしない。公式サイトへの到達だけで製品全体の動作を実証したとしない。 |

新規技術の採用・greenfield starter はない。したがって starter の live defaults の調査は非該当。既存 build 宣言の下限と全環境への対応保証は別であり、配布保証を Deferred とする現状に対し、版の引上げをこのレンズから要求する理由はない。

## 今回取得した web 根拠

公式ページの直接取得に加え、長いページの対象箇所が抽出先頭に含まれない場合は公式ドメインへの絞込み検索で該当仕様を確認した。検索索引のタイトルと直接取得の表示版が異なる場合は、検索索引を最新バージョンの根拠にはしていない。

1. [Python 3.14 divmod](https://docs.python.org/3.14/library/functions.html#divmod)：直接取得で API と系列文書の存在を確認。公式ページの検索結果で整数時は `(a // b, a % b)` と同じであることを確認。
2. [Python 3.14 json](https://docs.python.org/3.14/library/json.html#json.dumps)、[追従版 json](https://docs.python.org/3/library/json.html)：直接取得と公式検索により JSON 形式の str、ensure_ascii、既定の入出力順保持を確認。末尾改行は製品コードが付加するもので、json.dumps の保証とはしていない。
3. [casefold を含む型の公式文書](https://docs.python.org/3/library/stdtypes.html#str.casefold)、[公式検索で得た型のページ](https://docs.python.org/3/builtins/stdtypes.html)：直接取得と公式検索。casefold が lower より強いケース除去であり、straße → strasse の例を確認。
4. [Counter](https://docs.python.org/3/library/collections.html#collections.Counter)：直接取得の一覧に hashable objects を数える dict subclass とあり、文字列計数用途に適合する。
5. [文字列比較](https://docs.python.org/3.12/reference/expressions.html)：公式検索結果の Unicode code point による辞書式比較を参照。これは比較規則の補助根拠であり、3.12 を実行環境の版と主張するものではない。順位そのものは現行 sorted キーと試験でも照合した。
6. [re](https://docs.python.org/3/library/re.html)：公式検索結果で Unicode パターンの `\w` は Unicode alphanumeric と underscore、`re.UNICODE` は現行 Python 3 では冗長な互換フラグと確認。既存フラグを架空・用途不適合とは判定しない。
7. [codecs](https://docs.python.org/3/library/codecs.html)：公式検索結果で UTF-8 の U+FEFF と、先頭 BOM を除去する utf-8-sig の違いを確認。
8. [setuptools build_meta](https://setuptools.pypa.io/en/latest/build_meta.html)、[pyproject 設定](https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html)：直接取得・公式検索で backend と構成の実在・適合を確認。後者の直接取得は `setuptools 84.2.1 documentation` と表示したが、これは採用版の宣言ではない。
9. [pytest 公式](https://docs.pytest.org/en/stable/)：直接取得でテスト・fixture・パラメータ化・mock/monkeypatch 等の公開機能を確認。用途の確認であり、環境のインストール版の観測ではない。

`/3` の stdtypes / collections は今回 `Python 3.15.2 documentation` と表示された。骨格の「追従先と実行版は同一とみなさない」という留保は必要かつ適切である。

## 指摘・留保・変更

- **重大指摘：なし。必須修正：なし。** findings は空。
- 現行コードと pyproject を独立に読んだうえでの判定であり、訓練データだけによる技術・版の断定は行っていない。
- 実行版の再観測、試験再実行、lint、Git 差分確認、line check は今回未実施。過去の環境観測・成功記録は履歴として区別した。この制限から新たな実行成功や工程合格は導かない。
- スキル全体への補助探索は読取範囲制約で拒否されたため、許可された二つのスキルの直接読取りへ切り替えた。標準設定と正式 Reviewer Gate の指示は直接取得できており、レンズの未確認は残していない。
- 新規作成：`_bmad-output/product/architecture-product/reviews/review-retry-reality.md`。その他のファイルは変更していない。

```json
[]
```
