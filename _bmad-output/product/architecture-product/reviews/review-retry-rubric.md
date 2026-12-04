# 公式 Reviewer Gate — 独立 rubric walker（再レビュー）

## Verdict

**PASS — initiative 層で下位の独立実装を不整合にする共有決定の欠落、要件脱落、既存実装との矛盾は認めない。Critical / High の指摘なし。**

対象: `_bmad-output/product/architecture-product/architecture-product.md`。
基準: `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist。今回の担当は独立 rubric walker のみで、他レンズを含めた Gate 全体の合否や人の受入を代行しない。

## 検証範囲と証拠の区別

対象全文、製品 PRD 全文、追加 PRD 全文、feature spine 全文、採用済み OpenSpec 全文、`wordfreq/` の CLI・sources・tokenizer・aggregator・formatters、`pyproject.toml`、`tests/test_aggregator.py`・`tests/test_formatters.py`・`tests/test_cli.py`、README、docs/index、既存 `01-VERIFICATION.md` を独立に読み合わせた。他レビュアーの結論は判定根拠にしていない。

コマンドと `uv run` は実行していない。lint 指摘なし・pytest 127 成功は親からの引継ぎであり、このレビュアーの再実行結果ではない。既存検証報告にも 127 成功が記録されているが、今回の独立根拠は実コードと試験内容の読み合わせである。変更は本レビュー文書のみ。

## Good-spine checklist 判定

| 観点 | 判定 | 根拠 |
| --- | --- | --- |
| 下位の真の分岐点を固定し、欠落させない | 適合 | AD-1 の配線所有・依存方向、AD-2 の集計キー・共通ペア・順位、AD-3 の失敗境界、AD-4 の状態と実行境界、AD-5 の全件総数・別渡し、AD-6 の共通丸め・互換性が、別々の feature / 部品が選ぶと不整合になる点を固定する。 |
| Rule が検証可能で、Prevents を実際に防ぐ | 適合 | 各 AD は所有主体・値・禁止事項を明示する。総数の所有と同一 counts の配線、formatter の再選別禁止、共通整数 helper、None 経路はコードや試験で判別可能。単なる目標文ではない。 |
| Deferred に共有分岐点を逃がしていない | 適合 | 字句境界・書式等は自由な再選択ではなく、現行コード・試験を根拠に下位で採録する扱い。割合の詳細は OpenSpec / AD-101・AD-102 を固定済みと明記。防御実装・試験配置のみ局所裁量。配布等は要求発生時の再検討条件がある。 |
| 技術の確認と現行への適合 | 適合（確認範囲は下記） | 実行依存追加なし、標準ライブラリの整数演算・JSON が採用契約に合う。版表は観測 seed であり、最新版や対応下限を要求していない。 |
| brownfield の現実を追認する | 適合 | `__main__.py:30–40` の一読込み・一計数・総数/上位分離・同一 formatter 配線、`aggregator.py:11–18`、`formatters.py:5–29`、`sources.py:17–22`、`tokenizer.py:6–18` と一致。依存宣言も変更要求していない。 |
| 入力要求を全て扱う | 適合 | FR-1〜FR-4 / RULE-1〜RULE-4 に加え、初回/追加範囲、非目標、成果計測除外、help と試験、人の受入待ちまで扱う。対応表を以下に示す。 |
| 親の決定を弱めない | 非該当 / 関連文書と整合 | 本書自体は initiative の最上位で、継承する親 spine はない。feature spine の AD-101・AD-102 と AD-5・AD-6 は整合し、既存 AD-1〜AD-4 を弱めない。feature 文書の設計時点の記述も、現在の未実装状態と誤認しない。 |
| initiative が所有する全次元を扱う | 適合 | 境界・データ・依存・状態・互換・失敗・検証・セキュリティ・配備単位・環境・provider・運用・資源制約を、決定または明示した Deferred として扱う。ローカル CLI に不要なクラウド等を暗黙導入しない。 |

## initiative 要求の全体照合

| 製品 PRD の要求 / 制約 | 骨格の着地点 | 判定 |
| --- | --- | --- |
| FR-1 単一ローカル入力 | AD-1・AD-3・AD-4、構造図 | 漏れなし。UTF-8・読取りのみ・取得失敗の所有を固定。 |
| FR-2 単語頻度と上位結果 | AD-1・AD-2 | 漏れなし。casefold キー、共通ペア、順位が固定。 |
| FR-3 text / JSON の stdout 出力 | AD-1〜AD-3・AD-6 | 漏れなし。同一集計の整形と CLI の出力責任を固定。 |
| FR-4 両形式で任意の割合 | AD-5・AD-6、OpenSpec 参照 | 漏れなし。全件分母、上位独立、丸め、型、任意選択、未指定互換を共有。 |
| RULE-1 Unicode casefold・NFC なし | AD-2 | 一致。初出綴りに戻さない点も明確。 |
| RULE-2 頻度降順・同頻度は正規化語昇順 | AD-2 | 一致。formatter の再ソートも禁止。 |
| RULE-3 入力取得・復号失敗で正常出力なし、通知し失敗終了 | AD-3 | 一致。stdout と stderr、CLI と部品の責務を分離。 |
| RULE-4 任意表示・全件分母・未指定互換 | AD-5・AD-6 | 一致。書式だけでなく語・回数・順序・エスケープ・改行も保持。 |
| 目的・利用者 | Design Paradigm、ローカル CLI の実行境界 | 「頻出語確認の道具」を明記し、教材用途へのすり替えなし。 |
| 非目標・大容量保証なし | AD-4、Structural Seed、Deferred | GUI、ネットワーク、認証、保存、stdin/複数入力を導入しない。全読込み・全件計数・ソートの資源特性を明示。 |
| 初回範囲と別依頼の追加、既存規則の変更境界 | Design Paradigm、Capability Map | 初回回答を遡及変更せず、割合のみ追加。従来規則の変更は依頼者の範囲判断へ戻す。 |
| OQ-5 成果指標の除外・未検証 | Capability Map、Deferred | 指標や数値を創作せず、試験成功を利用者成果に置き換えない。 |
| 変更は文書のみ、コード・依存変更なし | Design Paradigm、Stack | 既存能力の採録であり新規実装や依存更新を要求しない。 |
| help と試験の追加、詳細を下位に置く | Capability Map と受入境界、OpenSpec / feature spine 参照 | FR-103・FR-104 が明示され、help の理解しやすさは自動試験では代替しない。 |
| 回答済み OQ を再質問しない | Open Questions | 回答済み分母・桁数と、人の help 受入待ちを区別。 |

## 運用・環境と Deferred の圧力試験

- **配備 / 環境 / provider:** ローカル Python パッケージ・同期 CLI 呼出しを現行単位とし、外部 provider・環境別基盤を不要とする。対応 Python/OS、導入・リリース・更新は配布要求時に決定するため、現在の各 feature が別々の基盤を選ぶ余地ではない。
- **状態 / セキュリティ:** 呼出し内の状態寿命、入力読取りのみ、DB/共有キャッシュ/ネットワーク禁止、実行ユーザーの OS 権限を規定する。独自認証や秘密管理・監視サービスを必要とする架空の運用要件を追加していない。
- **失敗 / 資源:** 入力失敗を明示的に固定し、出力書込み失敗の追加保証・大容量保証を範囲外としている。現在の計算資源特性も示しており、運用面を黙殺してはいない。
- **下位詳細:** Deferred 冒頭の「BOM・空出力・書式」は全面的な未決ではない。BOM の共有部分は AD-3、割合・空の具体的表現は採用済み OpenSpec に拘束される。現行コード/試験の採録と変更禁止の文脈を併読すれば、二つの下位実装が自由に別仕様を採れる記述ではない。
- **内部防御:** CLI が事前条件を保証するため、不正な内部総数の防御方式を公開 API 要求まで延期しても通常 CLI 経路の共有契約は分岐しない。

## 技術確認の範囲

公式 Python 3.14 文書を取得し、整数 `divmod` が整数の商・余りを返すこと、JSON が順序を既定で保持し、str を JSON string として扱い、`ensure_ascii` を指定できることを確認した。

- https://docs.python.org/3.14/library/functions.html#divmod （取得時は公式 builtins 配下へ転送）
- https://docs.python.org/3.14/library/json.html#json.dumps

`pyproject.toml` の製品版 0.1.0・実行依存なし・開発依存 pytest・既存ビルド指定は照合済み。Python 3.14.9 / pytest 9.2.0 のインストール実測および最新版調査は今回行っていない。骨格はそれらを最新採用宣言ではなく検証環境の観測 seed と明示しているため、新たな技術採用や互換下限の根拠不足とは判定しない。

## 重大指摘と残存事項

**Critical / High: なし。是正を要求する Medium / Low の指摘もなし。**

既存の英語 help の人の受入待ちは保持する。`01-VERIFICATION.md` は frontmatter の passed と本文の human_needed が一致しないが、対象骨格は本文を明示して人の確認待ちを正しく引き継いでいる。このレビューで受入済みに変更せず、既存報告も編集しない。文書の設計整合性 PASS は、利用者成果や help の明瞭性の合格を意味しない。
