# 再開レビュー — Reviewer Gate adversarial / feature spine 照合

## Verdict

**PASS（本 adversarial lens の範囲）。全 AD と、それらが明示的に取り込む採用済み仕様を守りながら下位部品同士が非互換となる実装対は成立しなかった。修正必須の指摘なし。**

これは他 lens を含む Reviewer Gate 全体の承認でも、英語 help の人による受入完了でもない。

## 対象・判定方法

- 製品骨格：`_bmad-output/product/architecture-product/architecture-product.md`（以下 P）。
- 入力 feature spine：`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`（以下 F）。
- 現行の採用仕様：`openspec/specs/word-frequency-percentage/spec.md`（以下 S）。
- 実装照合：`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`wordfreq/__main__.py`、`wordfreq/tokenizer.py`。試験は既存 suite を実行した。

公式 `bmad-architecture/references/reviewer-gate.md` と、解決済み `workflow.finalize_reviewers` の adversarial 指示を使用した。後者の課題は「各 AD を文字どおり遵守する二つの下位実装が、それでも非互換になるか」である。二つの不具合を必ず作る指示とは扱わない。一般的な `bmad-review` の adversarial reference も確認したが、本件はその汎用的な件数ノルマではなく、公式 Architecture Reviewer Gate の反例成立条件で判定した。成立しない攻撃を指摘へ水増ししない。

製品骨格が OpenSpec を正とし、Deferred でも確定事項を未決へ戻さないと明記しているため、参照先に反する実装を「全 AD 遵守」とは認定しない。旧 feature OpenSpec パスは来歴として扱い、現行製品骨格が移動後の S を参照していることを前提とした。

## 最も強い二つの反例候補

### 候補 A：aggregator と formatter が共有データの形を別々に拡張する

- 下位実装 A：aggregator が `(word, count, percent)` の三要素、または割合を含む辞書を返す。
- 下位実装 B：formatter は従来の `(word, count)` 二要素を受け、keyword-only の `total_count` を別に受ける。
- 非互換の現れ：アンパック失敗、割合データの二重所有、形式別の集計経路。
- **不成立の理由**：P:51 の AD-2 が順序付き `list[tuple[str, int]]` を固定し、P:69 の AD-5 がその pairs を拡張しないことと `total_count: int | None = None` の別渡しを固定している。F:54 の AD-101 も両 formatter の具体的な入口を固定している。実装 A は AD 違反であり、遵守実装同士の衝突にはならない。
- 現実照合：`aggregator.py:16–18` は二要素ペア、`formatters.py:13,23` は共通の keyword-only 総数引数。所有は計数・順位・総数が aggregator、配線が CLI、百分率文字列が formatters で分離されている。

### 候補 B：総数取得と上位選択が異なる状態を観測する

- 下位実装 A：CLI が全件 counts から総数を得る一方、上位選択が counts を上位語だけに破壊的縮小する。逆順なら総数が表示対象合計になり得る。
- 下位実装 B：formatter は受け取った pairs と総数の整合を前提として百分率を作る。
- 非互換の現れ：同じ入力で選択件数により分母が変わる、呼出し順により割合が変わる。
- **不成立の理由**：P:69 の AD-5 は一度計数した同一 counts から全件総数と上位 pairs を得ること、その間 counts を変更しないこと、総数が上位選択に依存しない全件総和であることを固定している。F:54 の AD-101 はさらに `total_words(counts: Counter[str]) -> int` が counts を変更せず返すと指定する。上記 A が異なる出力を生むには少なくともこの制約を破る必要がある。
- 現実照合：`aggregator.py:11–18` は総和と `sorted(... )[:n]` を使用し、`__main__.py:35–39` は一回の計数から総数、上位結果、整形へ配線する。formatter に再取得・再集計の責務はない。

## 追加の攻撃と閉じている契約

以下は発見事項ではなく、反例を試みて棄却した監査記録である。

| 攻撃 | 非互換を狙う下位実装 | 棄却根拠 |
| --- | --- | --- |
| 同頻度の順序 | 集計側は入力順、整形側は語順にソート | P AD-2 は頻度降順・Unicode 符号位置昇順を固定し、formatter の再ソートを禁止。F の継承表と一致。 |
| 正規化の二重所有 | tokenizer は casefold、formatter は NFC または初出綴りへ戻す | P AD-2 は追加正規化と表示語の復元を禁止。F の継承表にある略記を親制約の緩和とは読めない。 |
| 総数 API 名の分岐 | 一方は `total_words`、他方は新名称のみ実装 | P AD-5 本文は関数名を再掲しないが、P:125,129 は F AD-101・102 を詳細の固定先とする。F:54,84 が公開入口を固定し、現行コードも一致。親本文の省略だけで未決とはならない。 |
| 総数の省略とゼロの混同 | formatter が `if total_count` で割合有無を決め、ゼロを未指定扱い | P AD-5 と F AD-101 は `None` と非負整数を区別。空 pairs は計算せず既存空出力なので、通常経路のゼロ除算は許されない。無効内部入力の防御方式は別途 Deferred。 |
| 二進浮動小数点・偶数丸め | text は float の丸め、JSON は独自の十進丸め | P AD-6 は単一の純粋 helper・正確な整数演算・half-up・float 不使用を固定。F AD-102 は `divmod` の式まで固定。 |
| 合計の帳尻合わせ | 一方の形式だけ最後の語を増減して合計100にする | P AD-6、F AD-102、S:30,41–43 が合計補正を禁止。 |
| JSON の数値化 | text は `50.00%`、JSON は数値 `50.0` または `%` 付き文字列 | P AD-6 は `%` なしの文字列 `percent` と同じ2桁値を固定。F AD-102 と S:63 が型と項目順も固定。 |
| text の追加列位置 | 一方は先頭に割合、他方は第3列 | P AD-6 から参照する S:51 と F AD-102 が第3列とタブ・改行を固定。 |
| 割合未指定での出力変更 | JSON を compact 化・非ASCII化、末尾改行を除去 | P AD-6 は未指定時の文字列表現・順序・エスケープ・改行を維持し、S:72,75–77 が旧出力との文字列一致を要求。 |
| CLI 選択方法の分岐 | 一方は `--percent=true` を受理、他方は省略形を拒否 | P AD-6 の「選択方法は採用済み OpenSpec を正」と P:129、F:66、S:10,25–27 に反する。 |
| 取得前エラーと正常出力の混在 | 不正引数でも先に入力を読み、入力失敗または正常 JSON を返す | P AD-1・3 に加え、参照先 S:72,91–94 と F:66–68 が引数検証順・終了コードを固定。 |
| 呼出し間の状態共有 | aggregator に前回 counts を残し、形式ごとに異なる集計を得る | P AD-4 は一回の呼出し限りの状態とし、共有キャッシュ・永続保存を禁止。F の継承表と一致。 |

## feature spine の取り込み確認

- **AD-1〜4**：既存番号を保ち、責務、共通ペア、入力失敗、ローカル実行の契約を維持している。F が継承する制約との衝突は検出しなかった。
- **AD-5 / AD-101**：全件分母、同一 counts、変更禁止区間、pairs 非拡張、総数別渡し、`None` の意味、空結果、既存一引数呼出しの維持が一致。公開 helper 名の詳細は既に F にあり、親が参照している。
- **AD-6 / AD-102**：単一純粋 helper、整数 half-up、ASCII 2桁、合計非補正、text/JSON の同値、未指定互換性が一致。P は規則を抽象化して採録し、F は具体的整数演算を保持している。演算の抽象化自体は緩和ではない。
- F の「設計のみ」と旧 OpenSpec パスは来歴。P:125 が現行実装状態と区別しており、現行の採用仕様を未採用へ戻す理由にはならない。
- AD 番号・本文は一切変更していない。

## 実行した確認

1. 公式 `lint_spine.py --workspace _bmad-output/product/architecture-product`：`ok: true`、`total_findings: 0`。
2. `PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 pytest -q -p no:cacheprovider`：**127 passed in 3.60s**。既存 suite の両形式、分母、丸め境界、空、未指定互換、引数・入力失敗、help の機械検証を含む。試験成功だけで任意の将来実装の整合性まで証明したとはしない。
3. 直接コード照合：上記の aggregator、formatter、CLI に加え、`tokenizer.py:6–18` の既定抽出と casefold の経路を確認。

### 実行上の問題と回復

- 最初の `uv run pytest` は import path の不一致により収集時に `ModuleNotFoundError: wordfreq`。`uv run python -m pytest` では workspace 側 interpreter に pytest がなかった。最終的に既存 pytest 実行環境へ `PYTHONPATH=.` を明示し、全 suite が成功した。インストールや依存宣言の修正はしていない。
- 補助的な `python3 -c` プローブは承認ポリシーで拒否された。実行済み・成功済みとは扱わず、既存試験とコード読解で確認した。承認設定は変更していない。

## 保留・限界

- 無効な内部総数に対する防御、出力書込み失敗、対応環境全体、大容量保証は明示的 Deferred の範囲。通常 CLI 経路の遵守実装同士が衝突する根拠にはしない。
- 英語 help の明瞭性は既存の人による受入待ちを維持する。本報告で受入済みにしない。
- 本ファイル以外の製品骨格、feature spine、OpenSpec、コード、試験、memlog を変更しない。

## 指摘一覧

成立する遵守実装対がないため空配列。反例候補や仕様違反を指摘数に算入しない。

```json
[]
```
