# Reviewer Gate — 公式 rubric walker

## Verdict

**PASS — 下位の独立実装を不整合にする未固定の分岐点、親契約の弱体化、要求漏れは検出しなかった。** 設計としての合格であり、割合機能の実装完了・追加試験合格を意味しない。修正必須の指摘はない。spine は編集していない。

## 対象・入力

- 対象: `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md` 全文。
- 親: `_bmad-output/product/architecture-product/architecture-product.md` 全文。
- PRD: `_bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md` 全文。
- 外部動作仕様: `openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md` 全文。
- brownfield 根拠: `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`tests/test_cli.py`、`pyproject.toml`。
- 判定基準: `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist。本レビューは rubric walker に限定し、別の adversarial/editorial レンズの代行や統合はしていない。

## 主要な判定

1. **全件分母と formatter 境界が固定されている。** AD-101 は同一 counts の総和と上位選択を分離し、変更禁止期間、CLI の配線責任、両形式の共通 keyword 引数、割合未指定を示す `None` を定める。上位結果の合計を分母にする経路や、形式ごとの引数解釈の分岐を防いでいる。
2. **丸めと互換性が実装可能な Rule になっている。** AD-102 は単一 helper、整数商余りによる四捨五入、ASCII の2桁固定、JSON 文字列、合計非補正を指定する。割合なしの経路では従来の表現・項目・順序・エスケープ・改行まで維持するため、RULE-101 を項目の有無だけに狭めていない。
3. **Deferred は現在必要な境界契約を再び開いていない。** helper 名や試験配置は局所判断に留まり、総数の意味・formatter の入口・演算は変更禁止。内部不整合値への防御は、CLI に事前条件を必ず満たす義務があるため通常経路の意味を未決にしない。公開 API 化を再検討条件にしている。
4. **親・PRD・運用環境との整合がある。** 親 AD-1〜AD-4 を同じ番号で継承し、単一ローカル同期実行・状態寿命・依存方向・エラー所有を維持する。FR-101〜FR-104 と RULE-101 は能力表と検証契約に接続されている。配備、外部基盤、運用・秘密管理、対応環境、資源保証は採用または明示的な対象外／条件付き延期で覆われ、沈黙した運用次元はない。

## チェックリストの全判定

| 観点 | 判定 | 根拠と評価 |
| --- | --- | --- |
| 実際の分岐点の網羅 | PASS | L25–35、L50–68、L84–109。責務と依存方向、総数と順位の分離、形式共通の百分率、選択肢とヘルプ、正常／引数エラー／入力失敗／空結果の各経路が固定されている。具体的な出力と argparse の端の動作は名指しした OpenSpec を正とするため、本文で全シナリオを再掲する必要はない。 |
| AD-101 の強制性 | PASS | L52–54。全件 counts、変更禁止、CLI の配線、両 formatter の共通入口、非負総数、非空時の前提、空時の計算禁止を検査できる。総数 helper の具体名は他の葉から呼ばれず CLI のみが配線するため、ここでの局所延期は不整合を生まない。 |
| AD-102 の強制性 | PASS | L58–60。演算手順と出力の型・装飾・未指定経路が具体的。共通 helper の所有者も formatters 内に固定され、親の葉間依存禁止に反しない。 |
| Deferred の安全性 | PASS | L113–116。現在の意味契約を保持した局所選択と、公開 API／配布要求／要求変更時の再検討のみ。異常な内部呼出しの防御実装を統一する必要は、今回の非公開・CLI 所有の経路にはない。 |
| brownfield の追認 | PASS | 現行 aggregator は純粋な Counter 集計と順位選択、formatter は純粋な文字列化、CLI が入出力と終了を所有。提案はこの責務を保って引数を後方互換に追加する。未実装の新入口を既存コードが既に実装しているとは述べていない。 |
| PRD 全要求 | PASS | FR-101: text 第3列。FR-102: JSON percent 文字列。FR-103: ヘルプ。FR-104: 厳密な期待値による単体／サブプロセス試験。RULE-101: 未指定時の文字列表現を維持。分母・2桁は回答済み決定を変更せず、正規化／順位／入力元を拡張しない。 |
| 親の不変条件 | PASS | L39–46 と L97。親の詳細は読み取り専用で継承される。継承表の要約が casefold 以外の親 AD-2 の制約や OS 権限等を再掲していないことを、原文の取り消しとは解釈しない。新 AD に矛盾はない。 |
| 技術の現行確認と適合 | PASS | 新技術・依存の追加はない。ローカルで Python 3.14.9／pytest 9.2.0 を確認し、wordfreq 0.1.0 と依存宣言は pyproject.toml に一致。標準ライブラリの公式文書を取得し、文書の `/3` が返した 3.15.2 と実行環境を同一視しないという L80 の注意も適切。観測 seed を最新版採用や対応下限の保証とは扱わない。 |
| 運用・環境次元 | PASS | L68、L72–80、L97、L115–116。ローカルパッケージ／同期一回、永続状態なし、ネットワーク・provider・クラウド・追加秘密管理なし。対応 Python/OS・配布／更新手順は親の条件付き Deferred を継承。大容量・ストリーミング・出力失敗保証も明示的に範囲外である。 |

## 実行による裏取り

- 公式 `lint_spine.py --workspace _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20`: `ok: true`、`total_findings: 0`、終了コード0。
- 独立した scratch probe で Python 3.14.9、pytest 9.2.0 を確認。
- 同環境の argparse で `store_true` の `--p --percent` を受理。`--percent=true --help` は終了2・stdoutなし・stderrあり、逆順は終了0・stdoutあり・stderrなしであった。これらは提案の実現可能性の確認であり、まだ追加されていない製品オプションの受入試験ではない。
- AD-102 の整数演算を probe で実行し、`1/32 → 3.13`、`201/20000 → 1.01`、`1/3 → 33.33`、`1/1 → 100.00` を期待値 assertion と照合した。
- 公式文書取得先: https://docs.python.org/3/library/argparse.html 、https://docs.python.org/3/library/functions.html#divmod 、https://docs.python.org/3/library/json.html 。

## 限界・残作業

- 対象自身の L109 が明記する通り設計工程であり、製品への `--percent` 実装と OpenSpec 全シナリオの試験実行は後続作業である。既存試験ファイルは読んだが、本レビューでは製品の試験一式を実行していない。
- 当初の `python3 -c` probe は実行ポリシーに拒否されたため、scratch 内の通常の Python ファイルを実行して裏取りを完了した。判定を妨げる未解決のツール障害はない。
- spine／親／PRD／spec／製品コードは変更していない。修正必須、要相談、Deferred への追加が必要な指摘はいずれもない。
