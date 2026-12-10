---
phase: 15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t
reviewed: 2026-12-10T07:05:32Z
depth: standard
files_reviewed: 5
files_reviewed_list:
  - tests/test_cli.py
  - tests/test_reverse.py
  - tests/test_word_first.py
  - wordfreq/__main__.py
  - wordfreq/formatters.py
findings:
  critical: 0
  warning: 0
  info: 0
  total: 0
  necessity: 0
status: clean
---

# Phase 15: 独立コードレビュー

## Summary

指定されたPython 5ファイルを全文読み、変更基点 `10aa74e71331fb1f067fc6e98f7952f4feb228bf` の差分、呼出先、現行の変更仕様と照合した。今回の変更について、具体的な不正動作・セキュリティ上の問題・試験信頼性の欠陥として立証できる指摘はなかった。`clean` はこの範囲・深度のレビューで指摘がないことを表し、全試験成功やフェーズ受入完了を意味しない。

**スコープの制約:** 上位のscope resolverは `degraded/no-task-commit-rows`（SUMMARY 3件とも解析できず）を返し、phase-range fallbackで上記5パスを選択している。この劣化状態を引き継ぎ、明示された5パスをレビュー対象とした。追加のコミット推測による範囲拡大はしていない。Structural/external reviewer laneの証拠は提供されていない。

## Narrative Findings (AI reviewer)

CR / WR / INに該当する立証済みの指摘なし（BLOCKER 0件、WARNING 0件、INFO 0件）。

### 確認した境界

- `wordfreq/__main__.py:87-89,149-154,189-194`: 完全名限定の候補除外、値なしの既定False、反復指定、値付き指定とhelpのargparse処理順、およびtextだけに新keywordを渡す分岐を追跡した。既存オプションの一意な短縮形と、`--`以降の位置引数を変更する処理は追加されていない。
- `wordfreq/__main__.py:171-194`: 入力取得→正規化・集計→除外→割合分母→回数/長さ絞込み→top→表示順→reverse→整形を呼出先と照合した。新フラグは選択集合・行順・分母を変更しない。
- `wordfreq/formatters.py:13-22`: 各ペアを直接整形し、単語と回数の列だけを交換する。割合は既存helperで第3列に付け、空リストではhelperを呼ばない。入力ペアを変更せず、既存のJSON整形にも変更はない。
- Python固有の例外・可変デフォルト・注入・ファイル管理を確認した。今回の変更にbare except、eval、シェル実行、入力をコードとして評価する経路はない。入力取得は既存の`FileSource.read_text`のwith文と`InputError`変換を経由する。非空pairsで総数0を渡すような契約外の直接呼出しは、新規製品欠陥として扱わない。
- 追加試験の固定期待値、終了コード・両ストリーム、入力取得有無、単語内タブ/改行、空結果、percent丸め、JSON不変、既存省略形、reverseとの合成を確認した。既存試験の変更は新helpブロックのみの比較免除とその内容検証、usageの新token検証、M5の置換対象更新であり、それ自体を欠陥として扱わない。
- `references/necessity-review.md`を読み、不要な防御・架空要件の根拠を確認した。新フラグの分岐とhelp追加は実在する仕様に対応しており、necessity指摘を裏付ける根拠はなかった。

### 読み合わせに使用した補助資料

`wordfreq/aggregator.py`、`wordfreq/sources.py`、`wordfreq/tokenizer.py`、`pyproject.toml`、`.gitignore`、`openspec/changes/r-4fa701dc/specs/`の4仕様、`.argonauts-line/framework-answers.json`。補助資料は5ファイルの呼出し・前提確認に使用し、`files_reviewed_list`のスコープには加えていない。

プロジェクト直下の`HERMES.md`、`.claudeignore`、`.hermes/skills/`、`.agents/skills/`は存在しない。設定済みagent skillsの照会結果は空。指定された5パスは`git check-ignore`で除外対象になっていない。

### 承認済みの例外・未検証事項の保持

`.argonauts-line/framework-answers.json`の人判断を変更しない。

- Python 3.14のpytest環境は用意しない。3.14での全試験は**未検証**のままとする。依存導入は行っていない。
- `tests/test_reverse.py::test_reverse_scenario_traceability`の旧仕様ファイル不在による既知失敗は、新規回帰として数えず、修復もしない。
- 旧reverseのusage 23件・help 3件・M5 1件の計27件に必要な期待更新は明示承認済みであり、その変更だけを禁止違反としない。
- 旧監査の期待25件に対する実在30件＋reverse7件、およびpre/post各22件のbaseline証拠不足は、**未完了・未検証**のまま保持する。本レビューはこれらを受容済み・解消済みにはしない。
- 既存の人確認待ち・禁止フラグを変更していない。新計画作成、修復、次工程、Kanban終了、commitは行わない。

### 実行上の制約

親が全試験を実行中のため、本レビューでは追加の全試験を実行していない。補助の読取専用assertionプローブはランタイム承認ゲートにより実行前に拒否されたため、実行結果として採用していない。`verification-before-completion`スキルの読込みもパート制限により拒否された。結論は全文読解・差分・呼出先・仕様の静的照合に基づき、親の試験結果を独立再実行済みとは主張しない。

本レビューで書き込んだ成果物は本ファイルのみ。ソース変更は行っていない。
