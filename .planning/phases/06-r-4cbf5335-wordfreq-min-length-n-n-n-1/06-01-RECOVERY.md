# 06-01 再実行・途中コミット置換記録

- 再実行開始: 2026-12-06T13:35:48Z。
- 基点: `0d65693c828aaa43f9da41a6b54a57619ca6a3d3`（tracer試験とI1記録だけ、製品実装・SUMMARYなし）。
- `.argonauts-line/framework-answers.json` のI1復旧回答は「最初から再実行する — 途中コミットを取り消すか置き換えてから再実行する」。safe_resume確認済みの親dispatchに従い、この記録のコミットで旧途中実行をsupersedeする。履歴は書き換えず、0d65693のtracer試験内容はそのまま保持して再使用する。
- 06-01-01はI1の明示指示でスキップ。OpenSpec・承認済み仕様は一切変更しない。元仕様81–94行の一意省略受理・曖昧エラーと異なり、製品・試験はG2方針E（完全形`--min-length`のみ受理、`--min 2` / `--min-c 2` / `--min-l 2`は`unrecognized arguments`・stdout空・終了2）に従う。
- この復旧記録を先にコミットし、既存tracerの本物のREDを再確認してから06-01-02を実装する。全層tracer GREENと再実行gate通過までは06-01-03へ拡張しない。
- 作業は現root・`argonauts/line/r-4cbf5335`のみ。既存他者差分を保持。STATE/ROADMAP/REQUIREMENTSは親所有のため変更しない。push/PR/merge/branch切替/board完了なし。
