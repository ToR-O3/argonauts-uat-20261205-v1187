# 入力照合レビュー — code / spec

## 判定

**設計の機能契約は整合。検証記録の明示に補足推奨1件。**

4仕様差分と指定された製品・試験・依存宣言を照合した。列交換、parser責務、既存経路の保存、help試験の更新境界に矛盾は見つからなかった。AD-403の「全シナリオ」参照で仕様上の確認義務は継承されるが、試験コード外で作る検証記録が具体化されていない。これは機能設計の否定ではなく、後続実装への証拠引渡しの補足である。

本書は設計入力の照合結果であり、機能実装・全試験成功・人の受入を認定しない。spine・製品・既存試験・依存宣言は変更していない。board操作なし。

## 照合対象

- 設計: `_bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md`（以下spine）
- `openspec/changes/r-4fa701dc/specs/word-first-output/spec.md`
- `openspec/changes/r-4fa701dc/specs/result-ordering/spec.md`
- `openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md`
- `openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md`
- `wordfreq/__main__.py`、`wordfreq/formatters.py`、`wordfreq/aggregator.py`
- `tests/test_cli.py`（全体）、`tests/test_formatters.py`（全体）
- `pyproject.toml`

レビュー範囲は仕様と設計の入力照合。一般的な文体添削や範囲外の製品改善は指摘対象にしない。

## 指摘 RCS-01 — 試験コード外の検証記録を具体化する

- **場所:** spine:78–82（AD-403）、114–118（Deferred）。
- **条件:** `cli-parser-test-compatibility/spec.md:11–13` は、全試験結果と修正差分に加え、「JUnitの境界照合」と「修正前後の失敗一覧比較」を試験コード外の検証記録で行うことを明記している。
- **現状:** AD-403は全シナリオの照合と既存証拠検査の不変を要求するため、仕様と正面から矛盾してはいない。ただし本文では、この外部記録を作る担当工程、保存先、修正前の記録を採る時点が特定されていない。「既存の証拠検査を変更しない」と「別途検証記録を作る」は異なる作業である。
- **補足案:** AD-403に「後続実装工程で変更前後の全試験失敗一覧とJUnit境界照合を試験コード外の検証記録へ保存し、許可された差分のみであることを照合する。記録先は後続作業文書で固定する」を追記する。既存試験への証拠処理追加や人確認待ちの解除は行わない。
- **未補足時の影響:** 追加機能・help試験の成功のみを成果物とし、先行境界保守の比較証拠を引き渡さない可能性が残る。

## 仕様別の照合結果

| 入力 | spine側の対応 | 結果・根拠 |
| --- | --- | --- |
| word-first-output:9–45 値なし・反復・位置引数・完全名限定・既存省略形・終端 | AD-402 | `store_true`、既定False、既存候補フィルタへの名前追加、全体のallow_abbrevを維持する方針は現コードに接続可能。`__main__.py:87–89` が既存の完全名限定集合である。argv先走査を禁止し、既存parserのaction処理を使うためhelp優先順も仕様と整合する。 |
| word-first-output:47–70 列順・選択・分母・丸め | AD-401、AD-403、親AD-5〜AD-12継承 | formatterだけで列交換し、CLIが確定したpairsを保存する。`__main__.py:165–174` は除外後の総数、各上下限、top、表示sortの順。`aggregator.py:21–45` の選別・順位付け変更は不要。`formatters.py:5–10` の整数half-upを再利用し、3.13%固定期待も記載されている。 |
| word-first-output:72–102 JSON・既定・空・失敗 | AD-401〜AD-403 | JSONへの新keyword漏出を禁止。未指定時の一引数／total_countだけの呼出しを維持するため、既存pipeline spyの厳密なkwargs検査と整合する。空pairsでは割合helperを評価しない現構造も保存できる。入力取得を逆転条件で省略しない規定は現コードと一致。 |
| word-first-output:104–135 helpと試験 | AD-402、AD-403 | 値付き指定とhelpの左右順、未認識短縮形とhelpの両順序を明記。固定期待、stderr、終了値、入力取得、非ASCII JSON、非頻度順pairs、非破壊の確認方針を持つ。具体例は全シナリオ参照で拘束され、旧未実装記述による省略も禁止している。 |
| result-ordering:5–26 | AD-401、AD-403 | text列順と行順を分離し、JSON配列順を保存する。空結果のsort省略/count/word・percentありなしは「残る3仕様差分の全シナリオ」への参照で対象になる。`tests/test_cli.py:2387–2535` の既存選択・順序・空結果試験とも矛盾なし。 |
| word-frequency-percentage:5–23 | AD-401、AD-403 | 交換するのは第1・第2列のみ。第3列・ASCII数字と小数点・2桁・%を既存helperで保存する。単一語100.00%も全シナリオ参照の対象。 |
| cli-parser-test-compatibility:5–23 | AD-403、Deferred | 既存help4件のみ更新、3幅でmax-length検証と既存説明全体比較・必須キーを残す。割合helpはword-firstブロックだけ除いて%2個、全体の%%禁止を保持。target対応・tracer・変異注入・依存を変更しない方針も一致。外部検証記録の具体化だけRCS-01。 |

## コード・試験との接続確認

- 現在の`format_text`は`pairs`とkeyword-onlyの`total_count`を取り、count-firstを返す（`formatters.py:13–20`）。spineはここへのkeyword-only `word_first=False`追加だけを定める。既存の一引数呼出しと既存試験を破らない拡張である。
- `format_json`は現在`word`、`count`、必要時`percent`の順で、`ensure_ascii=True`と末尾改行を使う（同:23–29）。AD-401の表現不変契約と一致する。
- 既存pipeline試験は未指定時のkwargsを厳密照合する（`tests/test_cli.py:647–653,1059–1063,1392–1396,3390–3393`）。「textかつ指定ありだけTrueを渡す」はこの互換境界を守る。新機能の検証は追加試験側に置けば既存spyの弱化は不要。
- help互換の3幅比較は`tests/test_cli.py:61,96–109`、割合helpは同:2070–2084。spineが指定する更新境界は実在する。max-lengthの検証を残しつつ新ブロックだけ除外する設計である。
- target対応表は同:1917–1919で、runtime-exclusion=`test_exclude_parser`、global-negative=`test_exclude_legacy_parser_boundaries`、help-hyphens=`test_exclude_help`。先行の対応更新は現コードに存在しており、新機能を理由に再変更する必要はない。
- `tests/test_formatters.py:42–115` は非頻度順pairs、非ASCII表現、非破壊、空総数0の既存契約を持つ。AD-403は新しいTrue/False分岐を追加確認する方針で、既存検出器を置換しない。
- `pyproject.toml:5–14` はwordfreq 0.1.0、実行時依存なし、開発依存pytest（版未固定）。spineのStack・新依存なしの記述と一致。対応Python版の保証を新たに作っていない。
- spineのsourcesと本文のローカル参照先は、実パス解決で存在を確認した。リンク不達の指摘なし。

## 実測と限界

実行環境は`python3 -V`でPython 3.14.9。`python3 -m pytest --version`は`No module named pytest`で終了1だった。依存は追加していないためpytest一式は実行しておらず、全試験成功を主張しない。spine:93の未導入・未実行の記述に矛盾しない。

製品を変更しないscratch上の小さなプローブから、`python3 -B -m wordfreq`を実行した。入力は`apple apple banana`。結果は以下。

| 指定 | 終了値 | stdout | stderr |
| --- | --- | --- | --- |
| 未指定text | 0 | `2\tapple\n1\tbanana\n` | 空 |
| `--percent` | 0 | `2\tapple\t66.67%\n1\tbanana\t33.33%\n` | 空 |
| `--word-first` | 2 | 空 | `unrecognized arguments: --word-first` |
| `--format json --word-first` | 2 | 空 | `unrecognized arguments: --word-first` |
| `--word-first=true --help` | 0 | help | 空 |
| `--help --word-first=true` | 0 | help | 空 |

新フラグがまだ登録されていないため、後半のhelp挙動は現行baselineの観測にすぎない。新仕様の値付き指定先行時の終了2は後続実装・追加試験で確認する対象であり、設計の矛盾としては数えない。新formatter keywordもまだない。spine:31は実装前の整合契約と明記しており、現実装との差分自体は設計欠陥ではない。

指定製品・試験・pyprojectに対する`git diff --exit-code`は終了0。変更したリポジトリ成果物は本レビューのみ。新機能、全試験、JUnit境界照合、修正前後の失敗比較、人の受入の完了判定は本レビューの範囲外である。
