# 最小単語長追加 — Reality lens review

## Verdict

**PASS — 現実照合を欠く確定判断、存在しない技術、未確認の最新版採用、現コードと食い違う責務の指摘はない。**

対象: `_bmad-output/product/architecture-product/architecture-product.md`（193行）。日本語の製品アーキテクチャ文書として全ADとStack・構造・適用除外・検証境界を確認した。本判定は公式 Reviewer Gate の configured reality lens のみであり、他レンズ、親の総合gate、人の受入を代替しない。

## 適用したレビュー契約

- インストール済み `bmad-architecture/customize.toml` の `workflow.finalize_reviewers` 第1項を適用。「確定判断が学習知識からの断言ではなく、web・既存プロジェクト・現実に照合済みか。版・技術の存在と適合性・starter既定を検査する」。
- `references/reviewer-gate.md` に従い、本報告を reviews 配下へ作成して要約だけ親へ返す。
- プロジェクトの `bmad-architecture.toml` / `.user.toml` override は所定の `_bmad/custom/` に存在しない。ユーザーが明示指定した reality lens のみを実行した。
- uv は使用しない。実装・試験・仕様・対象spine・他者の報告は変更しない。新技術やstarterの採用はなく、greenfield starterの既定確認は非適用。

## 版・存在・用途の照合

| 対象 | 照合先と観測 | 判断 |
| --- | --- | --- |
| Python 3.14.9 | 独立実行 `python3 --version` → `Python 3.14.9` | Stack表と一致。対応下限・最新版保証への拡張なし |
| pytest 9.2.0 | 独立実行 `python3 -B -m pytest --version` → `pytest 9.2.0` | 開発用観測版として一致 |
| wordfreq 0.1.0 | `pyproject.toml:5–8` | 製品名・版・実行時依存なしが実在宣言と一致 |
| setuptools / build backend | `pyproject.toml:1–3` の `setuptools>=61` / `setuptools.build_meta` | 既存ビルド宣言の採録。実際の導入版や新規採用版とは記述していない |
| pytest開発依存 | `pyproject.toml:10–11` の版未固定 `pytest` | 固定し直していないという記述と一致 |
| argparse | Python 3.14公式ページをweb取得。表題は3.14.10。`wordfreq/__main__.py:19–65` と照合 | 引数変換・choices・default・help・エラーの用途に適合。private hookの他版互換性まで保証しない |
| Counter | Python 3.14公式 collections ページをweb取得。表題は3.14.10。`aggregator.py:2–23` と照合 | 全件計数、独立したCounterへの2段階選別が現実装に存在 |
| str / casefold / len | Python 3.14公式 stdtypes ページをweb取得。表題は3.14.10。`tokenizer.py:6–18`、`aggregator.py:21–23`、境界試験と照合 | casefold後のキーにlenを適用。NFC・書記素・バイト長の別処理は導入なし |
| divmod / sorted / json | 公式 functions・json ページをweb取得し、`formatters.py:5–29`、`aggregator.py:26–28`、CLI:75–79と照合 | 整数演算による割合、頻度選択と表示整列の分離、JSON文字列化が実在コードに一致 |

公式web参照:

- https://docs.python.org/3.14/library/argparse.html
- https://docs.python.org/3.14/library/collections.html#collections.Counter
- https://docs.python.org/3.14/library/stdtypes.html#str.casefold
- https://docs.python.org/3.14/library/functions.html#divmod
- https://docs.python.org/3.14/library/json.html#json.dumps

web取得は技術の存在と公式用途の確認に使用し、ページ先頭の抜粋だけでAPIの全挙動を証明したとはしない。具体的契約は全文読んだ現ソースと実試験を主証拠とした。functionsページの取得表題は3.14.7、他の上記ページは3.14.10だった。これは取得ページ側の観測値として分離する。spineはfunctionsページのpatch版同一性を主張せず、collections/argparse確認版3.14.10と実環境3.14.9を区別しているため、矛盾や更新要求にはしない。`/3` や `/3.14` の追従URLを実環境固定版の証拠としないという記述も妥当。

## 全確定ADの現コード照合

| 決定 | 実在する根拠 | 結果 |
| --- | --- | --- |
| AD-1 配線と計算責務 | CLI:6–9,66–81、sources全文、tokenizer全文、aggregator全文、formatters全文 | CLIが葉を合成し、葉は標準出力・終了や相互呼出しを所有しない |
| AD-2 集計キー・共通pairs・順位 | tokenizer:18、aggregator:6–8,26–28、CLI:75–79、formatters:13–29 | casefold済みstr、頻度降順・同頻度語順、共通pairs、formatter順序保存に一致 |
| AD-3 入力失敗分離 | sources:17–22、CLI:66–70,80–81 | UTF-8読込み、InputError変換、stderrと終了1。正常出力への継続なし |
| AD-4 ローカル・状態寿命 | 全製品モジュールのimportと実処理、pyproject | 同期ローカル・呼出し単位計数。DB・network・provider・共有状態を要求する経路なし。OS全体の監査を実施したという意味ではない |
| AD-5 全件分母とpairs分離 | CLI:71–79、aggregator:11–13、formatters:13,23 | 元countsから選別前にtotalを取得。keyword-only引数と一引数互換、空時の非計算がコードと一致 |
| AD-6 共通の正確な割合 | formatters:5–10,13–29 | 単一helperの整数divmodとhalf-up。text/JSONが同じ文字列を使用し、float・合計100補正なし |
| AD-7 選択後表示順 | aggregator:26–28、CLI:75–79 | top選択後、wordのみ別リストへ整列。formatterのsort引数はなく、総数・語集合・回数を変更しない |
| AD-8 非破壊の回数選別 | aggregator:16–18、CLI:62–63,71–75 | 検証済み下限、元回数を維持した新Counter、長さ選別前接続が一致 |
| AD-9 正規化後の長さ選別 | aggregator:21–23、CLI:36–40,64–65,71–79、testsの実関数wrap | 指定signature、len>=N、新Counter、全計数→総数→回数→長さ→top→sort→formatterが一致 |

構造図とCapability Mapは上記の実際の責務に対応している。標準ライブラリのみという記述に反する実行時ライブラリ導入や、starter由来の構成はない。大容量・配布・他Python版・出力書込み失敗は保証せずDeferredへ残しており、現実照合以上の保証に拡張していない。

## 適用除外・人確認の根拠

- `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md:23–31,62–64` を確認。G2方針E/I1による完全名限定と旧仕様の無訂正方針が明記されており、spine:106,164,176の例外処理は推測ではない。
- 実コードCLI:19–24のprefix除外を確認。独立実行 `python3 -B -m wordfreq missing-input --min-l 2` は `unrecognized arguments: --min-l 2`、終了2。存在しない入力への読込みエラーには到達しない。
- Phase06 `06-VERIFICATION.md` 本文の `human_needed`、human項目3件、禁止条件2件の `unverified` / `flagged` を読み、spine:189との一致を確認。frontmatter passedやtruth15/15を人の受入へ読み替えていない。
- 利用者成果・英語help/エラーの明瞭性を、本レビュー自身の試験や公式文書取得で承認済みへ変更しない。

## 独立実行と共有証拠の区別

このreviewerの実行:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD" python3 -B -m pytest \
  -p no:cacheprovider --basetemp="$TMPDIR/reality-min-length-review" \
  -q tests/test_aggregator.py tests/test_cli.py \
  -k 'filter_by_length or min_length_full_pipeline or min_length_help_contract'
```

実結果: **5 passed, 1506 deselected in 0.19s、終了0**。

対象試験は新Counter・非破壊・包含境界、両形式での実関数wrapによる全段階順序・全件分母・sort後共有列、およびhelp契約を実行した。`tests/test_cli.py:1330–1413` のwrapは実関数を呼び、countsのidentityと内容・段階順・formatter入力を検証している。存在だけの確認ではない。

親提供の公式lint指摘0、全suite1551件/10subtests成功は共有証拠であり、本reviewerが独立再実行した結果とはしない。Phase06の既存検証報告も共有記録として読んだ。

補助コマンド `python3 -B -c ...` は承認gateで拒否されたため、その試行を観測成功に数えていない。代わりに `python3 --version` と `python3 -B -m pytest --version` を実行して版の照合を完了した。設定変更・uv・依存installによる回避はしていない。

## Findings

```json
[]
```

現実照合の欠落として修正を求めるfindingはない。上記の人確認・他環境保証・性能保証の保留は既に明示された境界であり、このレンズで新規の欠陥や未決に変換しない。

## 変更範囲

作成物は本報告のみ。対象spine、製品コード、試験、既存仕様、計画、他者ファイルは変更していない。
