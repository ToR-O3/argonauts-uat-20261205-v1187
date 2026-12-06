# 再レビュー — Reviewer Gate / adversary lens

## Verdict

**PASS（本レンズの追加指摘なし）。** 親 AD-2 と word 経路の衝突 Q-101 は既知の未決事項として残るため、本判定は spine の final 化や word 経路の実装開始を許可しない。全体の draft / partial は維持する。

## 適用した公式レンズと範囲

`bmad-architecture` の `references/reviewer-gate.md` と、プロジェクトの customization resolver が返した `workflow.finalize_reviewers` の adversary 指示を適用した。

> 一段下の二つの実装が、すべての AD を字義どおり守っても、共有データ形・所有者・状態変更経路について互換性を失う組合せを構成する。

一般的な文章批評や、別スキル `bmad-review` の最低件数付き adversarial レンズではなく、上記の公式 reviewer gate の指定レンズを独立実施した。他レビュアーの報告は参照していない。

対象は `architecture-r-eb5d076e.md`。要求 `../prd/prd-r-eb5d076e.md`、仕様 `openspec/changes/r-eb5d076e/specs/result-ordering/spec.md`、親 `architecture-product.md` と、既存の `wordfreq/__main__.py`、`aggregator.py`、`formatters.py` を照合した。コード・spine・親文書は変更していない。

## Findings

**追加 findings: なし。** 以下の分岐候補はいずれも、片方が現行 AD に違反するか、許された局所詳細であり、両者が遵守したまま非互換になる反例にはならなかった。

| 攻撃した境界 | 二つの下位実装候補 | 反例が成立しない根拠 |
| --- | --- | --- |
| formatter 入力の共有形 | CLI が `list[tuple[str, int]]` を渡す／辞書・JSON用オブジェクト列・iterator を渡す | 子の Inherited Invariants（38行）と親 AD-2（49行）が、語・回数の `list[tuple[str, int]]` と空リストを拘束する。別形を共通境界に導入する候補は不適合。 |
| 語と回数の所有 | tokenizer の casefold 語をそのまま使う／表示時に原綴りへ復元・追加正規化する | 親 AD-1・AD-2 と子 AD-101（48行）が、正規化・計数の担当と変更禁止を固定する。表示語の独自解釈は許されない。 |
| 上位選択の所有と順序 | aggregator で頻度上位を選んでから CLI で並べる／単語順から先頭 N 件を選ぶ | 子 AD-101（48行）が既存 `top_words(count_words(iter_tokens(text)), args.top)` を指定し、追加の件数制限も禁止する。選択集合を表示順に依存させる候補は不適合。 |
| 表示順の所有 | CLI の形式分岐前に一度だけ決定／aggregator や各 formatter が独自に決定 | 子 AD-101（48〜50行）が CLI の一か所、選択 API への表示順引数禁止、formatter の sort 引数禁止、新モジュール・葉間依存禁止を定める。担当の競合は残っていない。 |
| 選択済み列の状態変更 | word 用に新しい列を作る／選択済み列を直接 in-place sort する | 子 AD-101（48行）が word では新しい列、既定/count では列順序維持を定める。変数名や count 時の同値コピーの有無は局所詳細であり、共有意味の非互換ではない。 |
| 形式間の結果と順序 | 同じ表示用ペア列を各形式に渡す／形式ごとに再選別・再ソートする | 子 AD-101 と親 AD-2 が、両 formatter の共通データ形・語・回数・順序保存を拘束する。JSON 内のオブジェクト化は既存 formatter 内の文字列化であり、別の共有契約ではない。 |
| 引数状態の更新と入力取得 | argparse の通常 store で全値を検証し最後の有効値を採用／独自走査で先勝ちにする・最後だけ検証する・入力を先に読む | 子 AD-102（64行）が parser・action・default・choices と parse→top 範囲検査→入力取得を拘束し、仕様への参照で help とエラーの順序も固定する。 |
| 入力失敗と状態寿命 | CLI が InputError を処理し呼出し内で完結／formatter が終了する・前回結果を共有キャッシュから使う | 親 AD-3・AD-4、子 Inherited Invariants（39〜40行）および AD-102 が、終了・通知の所有と状態寿命を固定する。 |

## 既知事項の扱い

- **Q-101（子29行、38行、104〜106行）:** 親 AD-2 の頻度順 formatter 入力と word 表示案は未整合。ただし子は局所上書きを明示的に禁止し、権限ある工程での親改訂と子の再確認を実装前提にしている。これを新規の穴として重複計上しない。
- word 経路は現時点で承認済みの実装経路ではない。Q-101 の条件付き案を点検しても、上記以外にデータ形・所有者・状態変更経路を下位が再選択できる穴は見つからなかった。親の改訂結果が案と異なる場合は、その新しい契約で再レビューする必要がある。
- 局所変数名、ヘルプの折返し、試験分割は Deferred（96行）で明示的に委譲されており、共通意味を変える自由ではない。

## 検証

公式 `lint_spine.py --workspace _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e` の実行結果は `ok: true`、`total_findings: 0`。これは機械的整合の補助確認であり、Q-101 の解消や本レンズ以外の reviewer gate 合格を意味しない。今回は文書レビューのため、アプリの試験・実装は実施していない。
