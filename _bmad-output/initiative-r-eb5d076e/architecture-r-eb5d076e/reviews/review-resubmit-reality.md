# Resubmit Review — Reality / Web lens

## Verdict

**差分の reality/web 確認は合格。新規 findings はなし。Q-101 は未決のまま、partial / `status: draft` を維持する。final 化・word 経路の実装開始を承認するものではない。**

対象: `../architecture-r-eb5d076e.md`。公式 `bmad-architecture/customize.toml` の `workflow.finalize_reviewers` にある、各決定の技術を web・既存実体で確認し、学習知識だけの断定や未確認版・starter 既定への依存を指摘する lens の独立再確認。

## 差分と確認方法

- 指定された変更範囲は Q-101 の選択肢追加のみ。現行 L104 に「承認: 権限のある工程で親 AD-2 を正式改訂し、子を再確認する」「否認: 親 AD-2 を維持し、word 表示要求を再検討する」の両経路を確認した。
- `.memlog.md` L18 にも、AD と親契約を変えず選択肢を明示した再提出であると記録されている。
- 対象フォルダは Git 未追跡であり、`git diff` に比較可能な旧本文は出なかった。したがって「本文の他箇所が一字も変わっていない」ことを Git 差分で証明したとはしない。依頼の差分範囲、現行本文、既存 `review-reality.md` の決定別根拠、memlog を照合した。

## 独立確認した根拠

| 対象 | 今回の確認 | 判定 |
| --- | --- | --- |
| Q-101 の承認選択肢 | 親 spine AD-2 L49 は依然として頻度順の共通ペア列を formatter に渡す契約。子 L29/L38/L48/L104 は改訂権限をローカルに行使せず、承認と親契約整合化を先行条件にしている。 | 技術採用変更・暗黙上書きなし |
| Q-101 の否認選択肢 | 親 AD-2 維持と word 要求再検討を明示。要件を既に撤回したとも、親に反して実装可能とも述べていない。 | 未決の分岐として妥当 |
| AD-101 の既存実体 | `wordfreq/aggregator.py` L11–13 は頻度降順・同頻度の語昇順による top 選択。`__main__.py` L29–30 は同じ選択済み pairs を形式分岐に渡す。`formatters.py` L5–13 は受領順を保存。`tokenizer.py` L14–18 は casefold。 | 既存レビューの主要技術根拠を再確認 |
| AD-102 の既存実体・web | `__main__.py` L11–25 は argparse、choices/default の既存使用、parse→top 検査→入力取得。公式 https://docs.python.org/3/library/argparse.html を今回独立取得し、ArgumentParser、通常 store、default、choices の存在・用途を確認した。 | 新しいライブラリ・実行基盤を仮定していない |
| 依存・運用 | `pyproject.toml` は wordfreq 0.1.0、実行時依存なし、setuptools の既存宣言。`sources.py` はローカル UTF-8 読取りと InputError 変換。 | 技術採用・版選定・運用基盤追加なし |
| partial / draft | frontmatter L8 は draft、L29 は partial、L104 は word 実装開始と final 化を停止対象として保持。親 AD-2 は未改訂。 | 既知ゲートを維持 |

公式 web の取得タイトルは Python 3.15.2 documentation。追従先の版を実行版やサポート保証として扱わない。今回の差分は技術選定でも argparse 動作変更でもなく、starter は適用対象外。

## Findings・限界

新規 findings は **0 件**。選択肢追加に未検証技術、採用版の変更、実装済みという誤認を生む新規主張はない。

既存 `reviews/review-reality.md` のプローブ成功は前回の証拠として読んだものであり、今回は再実行していない。製品の `--sort` は現行コードには未実装である。今回の合格は差分の技術根拠確認に限定し、E2E・回帰合格や Q-101 解消を意味しない。

変更した成果物は本レビューのみ。対象 spine、memlog、親文書、製品コードは変更していない。
