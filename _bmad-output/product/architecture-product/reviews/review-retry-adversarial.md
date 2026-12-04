# 再試行レビュー — 公式 Reviewer Gate / configured adversarial lens

## Verdict

**PASS（本 lens の範囲）。全 AD と明示的な委譲先の拘束を守ったまま、共有データ・所有・状態変異で非互換となる下位実装対は構成できなかった。重大指摘・修正必須指摘なし。**

これは Reviewer Gate 全体の合格、実装試験の成功、人による英語 help の受入完了を意味しない。

## 適用した手順と境界

- 対象 P：`_bmad-output/product/architecture-product/architecture-product.md`。
- 拘束先 F：`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`。
- 採用仕様 S：`openspec/specs/word-frequency-percentage/spec.md`。
- 現実照合：`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`wordfreq/__main__.py`。
- 公式手順：`bmad-architecture/references/reviewer-gate.md`。skill の `customize.toml` にある `workflow.finalize_reviewers` の adversarial 指示を直接読んだ。プロジェクトの `_bmad/custom/` に当該 skill の上書き TOML はないため、既定の指示を使用した。

適用する問いは「各 AD を文字どおり守る二つの下位部品が、それでも非互換になるか」。一般的な `bmad-review` adversarial reference の件数ノルマではなく、この configured lens の成立条件で判定する。仕様違反の実装を遵守実装として数えず、不成立の攻撃を指摘に水増ししない。

P:75 は選択方法・書式・期待値を S に、P:125,129 は割合の詳細を F AD-101・AD-102 と S に明示的に委譲している。これらを拘束として含めた。親本文に細部が再掲されていないこと自体は穴としない。F の旧 OpenSpec パスより、P が指定する現行採用先 S を使用した。

## 下位実装対の構成と攻撃

### 対 A — aggregator と formatter の共有データ・所有の衝突

**構成する二部品**

1. 集計部品 A：tokenizer の casefold 済み文字列を一度数え、全件 counts と総数を扱い、頻度降順・同頻度は Unicode 符号位置昇順で `list[tuple[str, int]]` を返す。
2. 整形部品 B：その pairs と keyword-only の `total_count: int | None = None` を受け、formatters 内の単一純粋 helper で百分率を文字列化する。一引数呼出しも受ける。

**衝突を作る変更候補**

A が割合を含む三要素タプルまたは辞書を返すと、B の二要素アンパックと衝突する。B が総数を pairs から復元すると、計数・総数の所有が二重化する。B が表示語を NFC 化したり再ソートしたりすると、集計結果と表示結果のキー・順位が衝突する。

**判定：遵守実装対の反例として不成立。**

- P AD-2（51行）が pairs の形・キー・順序と formatter の再正規化・再計数・再選別・再ソート禁止を固定する。
- P AD-5（69行）が pairs 非拡張、総数の別渡し、CLI の事前条件保証を固定する。
- F AD-101（54行）が `total_words(counts: Counter[str]) -> int` と両 formatter の具体的入口を固定する。
- P AD-1、AD-6 が所有を集計・配線・文字列化へ分離し、百分率計算を一つの純粋 helper に限定する。

したがって上の衝突を起こす変更は、少なくとも一部品が拘束を破る。遵守した A と B の間に残るのは内部アルゴリズムの自由であり、共通データ契約の非互換ではない。

現実照合：`aggregator.py:11–18` は総和と二要素ペア、`formatters.py:13,23` は共通入口、同ファイル5–10行は単一の整数演算 helper。`__main__.py:35–39` が両部品を配線している。

### 対 B — CLI と集計部品の状態変異・時点の衝突

**構成する二部品**

1. 配線部品 A：一回の入力取得・正規化・計数から得た counts を保持し、割合指定時は同じ counts から全件総数を取得し、上位 pairs とともに選択された formatter へ渡す。
2. 集計部品 B：counts の全件総和を返す入口と、順位規則に従って上位 pairs を返す入口を提供する。

**衝突を作る変更候補**

B の上位選択が counts を表示対象だけに縮小し、A がその状態で総数を取得する。別案として、総数取得が counts を消費・クリアする、A が総数用に入力を再計数する、または B が前回呼出しの counts を混ぜる。

**判定：遵守実装対の反例として不成立。**

- P AD-5（69行）は一度計数した同一 counts、総数取得と上位選択の間の変更禁止、上位選択に依存しない全件総和を要求する。
- F AD-101（54行）は総数入口が counts を変更せず返すことを明記する。
- P AD-4（63行）は集計状態を一回の呼出しに限定し、共有キャッシュ・永続状態を禁止する。
- formatter へ渡る総数・pairs の整合は CLI の責任として既に固定されている。

上位選択完了後に呼出し専有の counts を破棄する等、下流の値を変えない実装差は残り得る。しかしそこから遵守した下流部品の非互換は導けない。悪影響を生む変異と、観測結果を変えない内部実装差は区別した。

現実照合：`__main__.py:35–39` は計数→総数→上位選択→整形の一経路。`aggregator.py:13,18` は総和と `sorted(... )[:n]` であり、counts を破壊しない。

## 補助攻撃の照合記録

以下は指摘ではなく、穴の候補を棄却した根拠である。

| 攻撃 | 拘束・棄却根拠 |
| --- | --- |
| 両形式で別の集計経路を持つ | P AD-1 の CLI 配線と責務所有、AD-2 の共通 pairs に反する。 |
| casefold と追加 Unicode 正規化の混在 | P AD-2 は追加正規化なし、表示語は正規化後の文字列と固定。 |
| 同頻度の入力順と語順の混在 | P AD-2 は Unicode 符号位置昇順を固定。 |
| formatter ごとに総数引数名・位置を変える | P AD-5 と F AD-101 が keyword-only の共通入口を固定。 |
| 表示対象合計を総数にする | P AD-5、F AD-101、S の全単語分母要求に反する。 |
| `None` とゼロを混同し空結果で割り算する | P AD-5 は両者を区別し、空 pairs の百分率計算を禁止。 |
| text は float、JSON は別の丸め | P AD-6、F AD-102 の単一純粋 helper・整数 half-up に反する。 |
| 合計100への補正を片方だけで行う | P AD-6 と S が補正を禁止。 |
| JSON の percent を数値にする・列順を独自解釈する | P AD-6、F AD-102 と S が文字列型・2桁・第3列・項目位置を固定。 |
| 未指定で JSON のエスケープや改行を変更する | P AD-6 と S の文字列単位の互換要求に反する。 |
| 引数選択・省略形・help 優先順を独自に決める | P AD-6 の委譲先 S が固定し、F の規約も一致する。 |
| 入力失敗時に空の正常 JSON も出力する | P AD-3 が集計・整形・正常 stdout を禁止し、S が終了動作を固定。 |

## 指摘と対応

- **重大指摘：なし。**
- **修正必須の AD 追加・強化：なし。**
- 不整合な内部入力への追加防御は P:130 と F:114 の明示的 Deferred。通常 CLI 経路の保証と混同しない。
- 出力書込み失敗、大容量・対応環境全体への追加保証は明示的範囲外。これらの拡張要求を新しい穴として持ち込まない。
- 英語 help の明瞭性は既存の人の受入待ちを維持する。

## 確認の限界・変更範囲

今回の確認は文書とコードの静的読解のみ。コマンド、`uv run`、lint、pytest、動的プローブは一切実行していない。過去レビューに記載された実行結果を今回の検証結果として流用していない。

作成・変更は本レビュー文書のみ。骨格、採用仕様、feature spine、コード、試験、依存ファイル、memlog、skill は変更しない。
