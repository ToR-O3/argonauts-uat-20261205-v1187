# Phase 08 — Acceptance evidence

## Task 1: 固定2か所の保守と対象GREEN

証拠root E: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`。
開始原本・実行ファイル・版・cwd・関連env・完全コマンド形式は [08-BASELINE.md](08-BASELINE.md)。各 `E/{label}.json/.log/.exit/.xml`を同じlabelの実行証拠として関連付ける。

| label | 実結果 | exit | runner秒 | JUnit failure/error/skip |
|---|---|---:|---:|---|
| 312-post-target | 6 passed | 0 | 8.562 | 0/0/0 |
| 314-post-target | 6 passed | 0 | 10.136 | 0/0/0 |

両版で正確に境界exclusion0〜3とwave_terminal-runtime-exclusion/global-negativeの6件。フィルタ/deselect/skipなし。全4条件の `--min-length -10` が整数変換後下限、終了2、stdout空、入力未読を既存helperで検査する。`--top -５`、`a a b`の省略形JSON＋改行・stderr空、`-- -filename`とpearの `1\tpear\n` の全アサーションを保持して合格。

コード差分は指定の値 `-1_0`→`-10` とruntime target `test_exclude_parser_tracer`→`test_exclude_parser`の2か所だけ。global/help target、検出先本体、tracer、変異注入、XML証拠検査、sys.executable、timeoutは変更なし。

`/usr/bin/python3 "$E/verify-evidence.py" --mode quick --evidence "$E"` はexit0。開始原本へ固定2置換した期待全bytesと現ファイル全bytesが一致し、manifest347ファイルの他追跡bytes不変、未知ソース追加/削除なし、既存dirty/未追跡保持を照合。両指定Pythonによる `ast.parse` もPASS（`E/check-syntax.py`）。

Task 2で全回帰と外部JUnitの版別詳細記録・PRD再照合を完成させる。外側6件合格だけでUnicode故障証拠の受入全体を代用しない。
