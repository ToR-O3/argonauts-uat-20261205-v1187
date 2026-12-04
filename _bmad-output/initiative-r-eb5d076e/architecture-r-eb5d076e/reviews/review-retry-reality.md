# 独立レビュー — Reviewer Gate / reality（再確認）

## Verdict

**PASS（reality lens 限定）**。確定済みの設計判断について、既存コードまたは現行公式文書で裏付けられない技術的主張は見つからなかった。新しい stack の採用はない。これは spine の final 化または実装開始の承認ではない。既知の Q-101 は引き続き未解決である。

## 対象と方法

- 対象: `../architecture-r-eb5d076e.md`。
- 公式手順: `bmad-architecture/references/reviewer-gate.md` と、カスタマイズ解決結果の `workflow.finalize_reviewers` 第1項。判断が訓練データ上の知識だけで断定されていないか、既存プロジェクト・公式 web の実態に照合した。
- 独立したレビューとして実施。他の reviewer の所見は参照していない。
- 指定された `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`pyproject.toml` を全読し、補助根拠として tokenizer、sources、既存 CLI 試験、親 spine、PRD、OpenSpec の result-ordering 仕様を確認した。

## Findings

追加の修正指摘なし（`[]`）。

## 判断と根拠の対応

| 対象 | 実態の確認 | 結論 |
| --- | --- | --- |
| 継承パラダイム・責務境界（本文27–50行） | 親 AD-1〜AD-4、`wordfreq/__main__.py:5-8,19-32`、各葉モジュールの依存と副作用を確認。CLI が配線・出力・終了を所有し、計数・整形は独立する。 | 既存構造の採用であり、新たな framework の推測ではない。 |
| AD-101 の頻度上位選択 | `wordfreq/aggregator.py:11-13` は `(-wc[1], wc[0])` でソートしてから `[:n]`。`wordfreq/__main__.py:29` の呼出し形と一致。`wordfreq/tokenizer.py:14-18` は casefold する。 | 頻度・同頻度・正規化後キーの契約を実装で確認。 |
| AD-101 の表示順と formatter の互換性 | `wordfreq/__main__.py:30` が形式分岐を所有。`wordfreq/formatters.py:5-13` は受け取った順序で走査し、ソートしない。選択済みリストを語で非破壊ソートし、そのまま両 formatter に渡す検証を実施。 | CLI 内一か所への配置は現行境界と適合する。`word` 経路は現時点で未実装であり、既存機能だとは認定しない。 |
| AD-102 の argparse | `wordfreq/__main__.py:11-23` が既存 parser と解析後の top 範囲検査を所有。現行公式 argparse 文書で choices、default、store、長いオプションの一意省略、help と error の機能を確認。現行 parser へメモリ上だけで提案引数を追加し、15ケースを実行。 | 指定 API は実在し用途に合う。重複の最後採用、先行不正値の拒否、等号・空値・省略・値欠落・必須 filename・help/型/選択肢の順序を確認。 |
| AD-102 の入力失敗・出力所有 | `wordfreq/__main__.py:24-32` と `wordfreq/sources.py:17-22`。入力・復号失敗は InputError に変換され、CLI が stderr と終了1を処理し、正常出力より前に終了する。 | 従来経路を維持する設計に技術的な不一致なし。 |
| Structural Seed・バージョン（本文68行） | `pyproject.toml:1-14` は製品0.1.0、実行時依存なし、既存 setuptools 宣言と開発用 pytest のみ。新ライブラリ・starter の導入判断はない。 | 既存宣言の保持であり、最新版採用や対応 Python 下限の保証ではない。新 stack の版調査を追加要求する根拠なし。 |
| 運用・環境境界（本文81行） | sources はローカルファイル読取り、集計状態は一呼出し内。コードに DB・通信・外部 provider の導入なし。親 AD-4 と一致。 | 現状を ratify する設計。新しい配備・認証・監視方式の未検証断定なし。 |
| 親との衝突（Q-101） | 親 `architecture-product.md:45-49` は formatter へ頻度順の共通値を要求する。子の29行・104行は承認と親契約整合化を word 実装および final 化の前提にする。 | 衝突は実在するが、未検証の技術仮定や暗黙上書きとして隠されていない。既知の停止条件として継続管理する。 |

## 実行結果

- `lint_spine.py --workspace _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e`: `ok: true`、`total_findings: 0`。
- 隔離した scratch の確認スクリプトを Python 3.14.9 で実行: `argparse reality probes: 15 PASS (in-memory parser only)`。
- 同じ確認スクリプトで、選択と表示順の分離、元リストの保持、両 formatter、空出力、非 ASCII の符号位置順を確認: `PASS`。
- web 根拠: https://docs.python.org/3/library/argparse.html 。取得時の文書は3.15系の記述も含むため、実行環境3.14.9と同一とは扱わず、今回の境界動作はローカルでも確認した。

## 制約・変更範囲

製品コード、親 spine、対象 spine、試験、依存宣言は変更していない。新機能の受入試験や既存試験一式の実行を済ませたとは主張しない。`python3 -c` の最初の検証呼出しは実行ポリシーで拒否されたため、scratch ファイル経由で同等の読み取り中心の検証を実行し成功した。レビュー成果物は本ファイルのみ。検証用一時ファイルは profile の scratch に置いた。
