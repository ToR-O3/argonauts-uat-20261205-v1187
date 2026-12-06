# Reality レンズ独立レビュー

## 判定

**合格。未確認の技術・版・starter 既定に依存する committed decision は見つからず、findings は 0 件。**

対象は `../architecture-r-eb5d076e.md`（status: final）。公式 `bmad-architecture/customize.toml` の `finalize_reviewers` 第1レンズに従い、全確定決定について、既存プロジェクトまたは公式文書で確認できるかを独立点検した。実装完了や機能受入を認定するレビューではない。

以前の本ファイルにあった承認待ち判定は今回の再レビューで置き換える。`.argonauts-line/answers.json:2–5` の Q-1=1 と注記を直接確認した。選択済みペアの word 時の語順化だけを子で確定する承認であり、親の変更・一般的な順位契約の緩和の承認とは解釈していない。

## 根拠と検査方法

- 子 spine 全文、親 `_bmad-output/product/architecture-product/architecture-product.md` 全文、回答 JSON 全文を読取り。
- 実装 `wordfreq/__main__.py`、`aggregator.py`、`formatters.py`、`tokenizer.py`、`sources.py` と `pyproject.toml` を全文照合。
- `tests/test_cli.py` と `openspec/changes/r-eb5d076e/specs/result-ordering/spec.md` を全文照合。
- 公式 https://docs.python.org/3/library/argparse.html を今回独立 fetch して成功。ArgumentParser、add_argument、parse_args、自動 help/error、choices、default、allow_abbrev、help 記述の用途を確認した。取得文書には 3.15 の変更記述が含まれるため、追従 URL `/3` を実行環境や対応 Python の版保証に転用していない。
- 既存の scratch プローブを内容確認後に再実行。既存 parser にメモリ上だけで提案の `--sort` 宣言を追加する実験で、製品コードは変更しない。
- `python3 -m pytest -q` を実行し、既存テスト全体の実結果を取得。

## 全確定決定の reality-check

| 対象 | 確認できた根拠 | 結論 |
| --- | --- | --- |
| Design Paradigm、親 AD-1 の継承 | `__main__.py:5–8,19–32` が各葉を import して配線する。aggregator と formatters にファイル・ストリーム操作や終了判定はない。選択後・形式分岐前の一か所へ表示順処理を追加できる既存経路である。 | 実体に即した責務分割 |
| 親 AD-2 の限定改訂 | 親 `architecture-product.md:45–49` は頻度順の formatter 入力を要求する。回答 JSON:5 は word 時のみ、選んだ上位を語順にして formatter へ渡すことを明示承認。子:29,38,48,102 はこの限定差分と親 readonly を記録している。 | 未承認の契約上書きではない |
| AD-101: 頻度上位選択の維持 | `aggregator.py:11–13` は `sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]`。既存 CLI:29 の呼出しと子:48 が一致。高頻度選択・同頻度境界の提案プローブも成功。 | 既存 API に根拠あり |
| AD-101: 正規化・語順・共通ペア | `tokenizer.py:14–18` は casefold で追加正規化をしない。`top_words` の返却型は `list[tuple[str, int]]`。提案プローブで非 ASCII 語の符号位置順と選択後ソートを確認。 | 実体と実験で確認 |
| AD-101: 両 formatter の非ソートと順序保存 | `formatters.py:5–13` は入力ペアをそのまま走査し、text 行と JSON 配列要素を生成。提案の語順ペアと空リストを両関数に渡す実験も成功。sort 引数や新しい共通型は不要。 | 実体と実験で確認 |
| AD-102: argparse の実在・用途・既定・重複 | `__main__.py:2,11–21` は既に argparse を使用。公式文書で API を確認。メモリ内追加による実行で、省略時 count、等号形式、有効重複の最後採用、先行不正値の拒否を確認。 | 公式文書と実行版で確認 |
| AD-102: 値欠落・省略形・優先順 | 提案プローブで値欠落、空値、filename の値消費、必須 filename 欠落、一意な `--so`、help と不正 sort の前後、sort と top 型エラーの前後を確認。`top < 1` 検査が parse 成功後なのは既存 CLI:21–25 と一致する。 | 要求された用途に実行上の根拠あり |
| AD-102: help 内容 | 公式文書に help 文字列と既定値展開の説明がある。要求する説明は既存 parser の引数 help 等で追加可能。現行ヘルプに既に記載済みとは主張していない。 | 実現手段あり、実装時に受入確認が必要 |
| 親 AD-3 と入力失敗経路 | `sources.py:17–22` は UTF-8 読取りと OSError/UnicodeDecodeError の InputError 化。CLI:22–32 は引数検査を先行し、入力失敗で stderr/1、成功のみ正常出力。既存 CLI 試験に不正 top、missing、不正 UTF-8、空結果の検査がある。 | 既存実体と回帰試験で確認 |
| 親 AD-4、運用・環境境界 | ソースは単一ローカルファイルの読取り、同期の呼出し内計数、文字列化。ネットワーク・DB・外部 provider の導入はない。既存試験に入力と git worktree の非変更確認がある。新しい性能・対応環境保証を約束していない。 | 採用していない基盤の確認を要求する必要なし |
| Structural Seed、依存・版 | `pyproject.toml:1–14` はローカル製品 wordfreq 0.1.0、実行時依存なし、開発依存 pytest、既存ビルド setuptools>=61 / setuptools.build_meta。子は変更も版採用も行わない。外部の同名製品を採用したものではない。 | 観測された既存宣言に一致 |
| Capability Map、Deferred、Open Questions | 対応先は現存の CLI / aggregator / formatter。受入範囲は spec の既定・word・上位境界・両形式・空・失敗・引数境界と対応。関数内命名や試験分割を未確認技術の採用判断にしていない。Q-1 は回答で解消済み。 | 未確認技術を確定した箇所なし |
| starter | 既存小規模 CLI の局所拡張であり、starter の採用・生成物・live defaults を前提としていない。 | 適用対象外 |

## 実行で得た結果

既存スイート:

```text
python3 -m pytest -q
...........................................                              [100%]
43 passed in 1.00s
```

読み取り済みの既存 scratch スクリプトを、作業ルートで `PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1 python3 <scratch>/r-eb5d076e-reality-probe.py` として実行:

```text
runtime 3.14.9 (main, Oct 21 2026, 17:48:02) [Clang 23.1.3 ]
parser proposal checks 18 passed; production unchanged
selection/order/formatter proposal checks 4 passed
```

`git diff --exit-code -- wordfreq tests pyproject.toml _bmad-output/product/architecture-product/architecture-product.md` も終了0。製品コード・試験・依存宣言・親 spine に tracked 差分はない。

## Findings

```json
[]
```

全確定決定について、既存実体・承認記録・公式文書・限定実験のいずれかの根拠を確認できた。学習知識のみの技術採用、未確認の版選定、starter 既定への推測は検出していない。

## 限界と実行上の問題

- 製品の現行 `build_parser` にはまだ `--sort` がない。既存43テストの成功とメモリ内プローブは、新機能の実装済み・E2E 受入済みを意味しない。両形式、既定10件、非 ASCII、入力失敗、help 説明と優先順等の新仕様試験は実装工程で必要。
- Python 3.14.9 での観測を全 Python/OS の保証にはしない。公式 `/3` の追従先を採用版にもしていない。
- `.venv/bin/python -m pytest -q` は pytest 未導入で失敗した。依存を追加せず `python3 -m pytest -q` に切り替えて実行成功。
- `python3 -c` の追加プローブは実行ポリシーで遮断された。既存 scratch スクリプトを実読・再利用し、上記の実結果を得た。遮断された呼出しを成功実績には数えていない。
- 専用 `references/review-reality.md` は存在しなかったため、公式 customize の第1 finalize reviewer 本文と `references/reviewer-gate.md` をレビュー規約として直接確認した。
- 更新した永続成果物は本レビューのみ。子 spine、親 spine、コード、試験、依存宣言は変更していない。
