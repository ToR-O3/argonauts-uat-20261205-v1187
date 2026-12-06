# Reviewer Gate — UPDATE rubric walker 独立レビュー

## 判定

**PASS（本担当の rubric 判定）。阻害指摘なし。** initiative 層が所有する機能間の共有分岐は AD-1〜AD-6 と採用済み下位契約で閉じており、要求・現行コード・feature spine・運用境界に実質的な矛盾を認めない。全 Reviewer Gate の統合判定や人の受入完了を意味しない。

上位指摘：なし。critical / high / medium / low として起票する修正要求もなし。

## 対象・方法

- 対象：`_bmad-output/product/architecture-product/architecture-product.md`（138行）。
- 基準：公式 `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist。
- 親ゲートから割り当てられた rubric walker のみを実施。他担当の review / reconcile 結果を読まず、subagent とボード操作を行っていない。
- 全文照合：製品PRD、追加PRD、feature spine、採用済み `openspec/specs/word-frequency-percentage/spec.md`、`wordfreq/__main__.py`・`aggregator.py`・`formatters.py`・`sources.py`・`tokenizer.py`、`pyproject.toml`、既存 `01-VERIFICATION.md`。
- 試験根拠：`tests/test_formatters.py` 全文と `tests/test_cli.py:1-220` の期待値・型・非破壊・入力前終了の検査を読解し、残る試験の所在は定義検索で確認した。全試験の再レビューや127件の再実行とは主張しない。
- 書込みは本ファイルのみ。spine、memlog、コード、spec、PRDには手を加えていない。

## Good-spine checklist

| 観点 | 評価 | 根拠 |
| --- | --- | --- |
| 一段下の実装が分岐する点を固定し、見落とさない | 適合 | L27-37 / AD-1 は CLI と各葉の責務・依存方向を固定。AD-2 は正規化後キー、共通 pairs の型・順序・非再集計を固定。AD-5/6 は全件総数と上位結果の分離、および両形式共通の精度・型・未指定互換を固定する。詳細書式は採用済み OpenSpec に明示的に拘束され、独自選択の余地ではない。 |
| 各 AD が実効的で、掲げた分岐を防ぐ | 適合 | 下記の AD 別検査で責務所有者、データ契約、前提条件、エラーと状態の境界を具体的に追跡できる。単なる指針語に留まらない。 |
| Deferred が互換性の穴を残さない | 適合 | L129 は割合詳細を既決として扱い、他の既存詳細も現行コードと tests に拘束する。L130-134 は内部防御、出力失敗、配布、追加基盤、成果計測を明確な再開条件へ分離。現在の通常経路に必要な決定を未決へ戻していない。 |
| 技術名・版が現実確認されている | 適合 | Python 3.14.9 / pytest 9.2.0 は今回の実コマンドでも一致。wordfreq 0.1.0、依存なし、既存 setuptools 宣言は pyproject.toml と一致。L79/87/89 は観測値と対応保証・最新版採用を明確に区別し、公式文書参照も示す。新規技術選定や未確認の starter に依存しない。今回はWebの再取得を行っておらず、リンク先の最新内容を再検証したとは主張しない。 |
| brownfield の実装と矛盾せず追認する | 適合 | CLI の実配線、Counter の計数・総和・ソート、casefold、UTF-8取得と InputError、純粋な共通百分率 helper、既存 None 経路が AD に一致。code-owned seed と契約上の invariant も区別されている。 |
| 要求を漏らさない | 適合 | L114-121 は FR-1〜FR-4 / RULE-1〜RULE-4 を全件対応付け。L122/125 は追加 FR-103 ヘルプ / FR-104 試験を拾い、人の明瞭性確認を未受入のまま保持。成果指標除外と初回／追加範囲も L123/134/138 に残る。 |
| 継承制約を弱めず、階層間で矛盾しない | 適合 | 対象は親を持たない initiative spine。feature spine が継承した AD-1〜AD-4 の番号と意味を維持し、新しい AD-5/6 は feature の AD-101/102 と整合する。feature AD の改番・上書き・再決定なし。 |
| 当該高度の全構造次元が決定・延期・質問へ分類される | 適合 | モジュール境界・データ・状態・エラーに加え、AD-4 と L108/131-134 でローカル同期実行、配備、OS権限、永続化・外部基盤なし、秘密管理・監視新設なし、資源保証除外、配布と対応環境の再開条件を扱う。運用／環境次元の沈黙なし。 |

## AD 別の実効性

| AD | 独立実装で生じ得る分岐 | 契約と現行コードの確認 |
| --- | --- | --- |
| AD-1 | formatter 自身の再読込み、形式別計数、葉から CLI への依存 | CLI だけが sources/tokenizer/aggregator/formatters を束ねる。`__main__.py:30-41` が取得・配線・書込み・終了を所有し、葉同士の import はない。sources の取得I/Oは明示的な許可範囲。 |
| AD-2 | text/json で集計キー・同頻度順位・表示綴り・ペア形が異なる | `tokenizer.py:18` の casefold、`aggregator.py:16-18` の頻度降順／語昇順、formatter の入力順保持が一致。追加 Unicode 正規化や初出表記への逆変換はない。 |
| AD-3 | 入力失敗を空正常として出力、部品ごとの終了判断 | `sources.py:17-22` が取得・復号失敗を InputError に変換し、`__main__.py:32-34` が stderr / exit 1 で遮断。正常出力の生成は後段のみ。BOM の扱いは UTF-8 読取りと既定 `\w+` 抽出に一致。 |
| AD-4 | feature ごとの保存先、外部provider、前回集計混入 | 計数状態は main の局所値で、入力は read-only。現行コードに DB、共有キャッシュ、network、独自認証なし。ローカル単一同期呼出しを前提とする運用境界が明示されている。 |
| AD-5 | top後の表示和を分母にする、二重計数、形式別の引数不一致 | `__main__.py:35-39` は一度の計数から同じ counts の total_words と top_words を取得し、選択した両 formatter に同じ keyword を渡す。`aggregator.py:11-13` は全件和を非破壊で返す。共通 pairs と一引数呼出しを維持。空経路で計算しない。 |
| AD-6 | float誤差・偶数丸め、数値JSON化による末尾ゼロ消失、互換変更 | `formatters.py:5-10` が単一の整数 divmod half-up helper、L13-29 が text の%列／JSON文字列と None の旧経路を実現。OpenSpec が列・項目順・escape・改行・空出力を固定。固定期待値と非順位順pairs試験が、再ソートや自己生成oracleを避けている。 |

## Deferred の対立実装テスト

- **引数・字句境界・書式の詳細**：自由選択なら分岐するが、L129 は既存コード・tests と、割合の採用済み OpenSpec / feature AD を正としている。「下位所有」は「未決」を意味しない。
- **内部の不整合総数**：CLI が全件 Counter から正しい値を渡す AD-5 の事前条件で通常経路を閉じる。公開API化前の防御方法の差は、現在のCLI機能間互換性を壊さない。
- **出力書込み失敗**：AD-3 と L131 が追加保証の範囲外と明示。入力失敗の RULE-3 を借りた勝手な保証拡張は認めていない。
- **配布・OS/Python対応・更新運用**：現在の実行入口・配備単位は決定済み。対応環境全体の保証や配布要求発生時の決定だけを延期し、観測環境を対応保証へすり替えていない。
- **大容量・保存・GUI・外部基盤**：現範囲への不導入を AD-4 と L108/133 が固定。勝手な導入は適合実装ではない。
- **成果計測**：PRD OQ-5 による受入範囲外。試験成功を利用者成果の代用品にせず、再開条件を明示している。

## 留意点（修正指摘ではない）

1. feature spine の旧 change-spec 参照および「設計のみ」、追加PRDの「割合選択肢なし」は過去工程の記録である。今回の対象 L20/75/125 は採用specと現行コードを明示し、現在の設計分岐にしない。読取り専用の feature spine の改変は求めない。
2. `01-VERIFICATION.md` は frontmatter の passed と本文の human_needed が異なるが、対象 L125/138 は本文とUATに従い help の明瞭性を人の受入待ちとしている。今回の文書確定で受入済みにしていない。
3. 本判定は依頼された rubric 担当の独立結果のみ。別担当の技術確認・adversarial結果や親ゲートの統合判定を先取りしない。

## 実行確認と制限

公式 lint を読み取り専用で再実行：

```text
PYTHONDONTWRITEBYTECODE=1 python3 <bmad-architecture skill>/scripts/lint_spine.py --workspace _bmad-output/product/architecture-product
=> exit 0; ok=true; total_findings=0; findings=[]
```

`python3 --version` は `Python 3.14.9`、`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version` は `pytest 9.2.0`。これらは版の照合であり試験実行ではない。127試験成功は依頼の提示情報と既存検証記録に由来し、本担当では書込み範囲を守るため入力ファイル・一時領域を作る回帰試験を再実行していない。対象外の既存作業差分には変更を加えていない。

**結論：共有分岐の未固定、AD の無効化、Deferred による契約の再開放、要求漏れ、運用境界の欠落は認めず、spine への修正要求なし。**
