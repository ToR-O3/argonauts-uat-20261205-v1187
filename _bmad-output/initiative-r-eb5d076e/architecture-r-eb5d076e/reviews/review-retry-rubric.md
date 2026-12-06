# Reviewer Gate — retry rubric walker

## Verdict

**partial / draft 維持（未承認）**。公式 `bmad-architecture/references/reviewer-gate.md` の good-spine checklist を現行本文・親 spine・PRD・仕様・コードに独立照合した。既知の Q-101 以外に追加の設計欠落は認めない。rubric walker の結果であり、他レンズを含む Gate 全体の合格や実装許可ではない。

## Findings

### High — Q-101：親 AD-2 との契約衝突が未解消

- **根拠:** 親 `architecture-product.md:45–49` は formatter 入力を頻度順に拘束する。子 `architecture-r-eb5d076e.md:48` の `word` は選択済み列を単語順にするため、そのままでは両方に従えない。
- **現状:** 子の適用ゲート（29行）と Open Questions（102–106行）は衝突、承認・否認の選択肢、推奨、停止対象を明示している。これは適切な隔離であり、解消や承認の証拠ではない。
- **扱い:** **discuss / open item 維持**。権限のある工程で親 AD-2 を正式改訂し子を再確認するまで、`word` 経路の実装開始と spine の final 化を止める。否認なら表示順要求を再検討する。レビューでは親・子とも変更しない。

## Checklist 照合

| 観点 | 判定・根拠 |
| --- | --- |
| 下位の実装分岐を拘束 | AD-101 が頻度上位選択→CLI 一か所の表示順→両 formatter の順序保存を固定。選択 API・formatter の sort 拡張を禁じ、責務と共通ペア形の分岐を抑える。word 部分は Q-101 条件付き。 |
| AD の強制可能性 | AD-101 の語・回数・選択集合・順序と、AD-102 の choices/default/store・解析→top 検査→入力取得はコード確認と仕様の入出力試験で検査可能。Prevents と Rule の対応に追加の穴はない。 |
| 要求網羅 | PRD FR-101〜105 を Capability Map が列挙。既定/count、word、top 選択、両形式、既定10件、Unicode 順、help、不正値を規定。仕様の空結果・入力失敗・等号・省略形・重複・help 優先順も AD-101/102 と Deferred の検証対象へ接続している。 |
| Deferred の安全性 | 変数名・折返し・試験分割は契約を変えない局所詳細。配布・容量・成果測定は再検討条件があり、順序・所有・ペア形は Deferred に逃がしていない。 |
| 親継承 | AD-1/3/4 の依存方向、失敗処理、ローカル状態を維持。AD-2 の唯一の既知衝突は上記 Q-101。暗黙の上書きや承認扱いはない。 |
| code 実態 | `wordfreq/__main__.py:11–31` の解析・top 検査・入力取得・選択・形式分岐、`aggregator.py:11–13` の順位、`formatters.py:5–13` の順序保存と一致。現行コードに `--sort` は未実装であり、提案を実装済みとは扱わない。 |
| 技術の実在・適合 | `pyproject.toml:1–14` で wordfreq 0.1.0・実行依存なしを確認。公式 argparse 文書を取得し標準 CLI 解析用途を確認。新規の版採用・更新判断はなく、追従版文書を対応環境保証にしない記述も妥当。 |
| 運用・環境の抜け | Structural Seed と親 AD-4 が単一ローカル同期実行、読取り専用、呼出し内状態、永続化・ネットワーク・外部 provider なしを拘束。配布・対応環境・容量は明示的に延期され、feature 層が所有する次元に黙示の空白はない。 |

## 検証範囲

- `lint_spine.py --workspace _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e`：`ok: true`、指摘0件。
- PRD・仕様・親・CLI・aggregator・formatters・既存 CLI 試験・ビルド宣言を実読。既存レビューの判定を今回の検証結果へ転用していない。
- 提案 argparse 設定の追加動作プローブは実行環境の承認制約で起動前に拒否された。動作確認済みとは扱わず、試験成功や機能受入は主張しない。
- 作成物は本レビュー文書のみ。spine の draft、Q-101 の未決、親文書を維持する。
