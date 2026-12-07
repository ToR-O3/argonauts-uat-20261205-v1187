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

## Tracer feedback gate

Task1 commit `92f165d733fa519cc068f14be5bb8c399a69caa3` 後に同じ指定コマンドを新しいlabel `312-tracer-target` / `314-tracer-target`で再実行。各6 passed、exit0、error/skipなし、8.384秒/10.017秒。`human_verify_mode=end-of-phase`、automated-only、blocking-humanなしによりTask2へ継続（auto_advance/auto_chain=false）。元のpost-target証拠は上書きしていない。

## Task 2: 全回帰・版別集合差

| label | 実結果 | exit | runner秒 | pytest表示秒 |
|---|---|---:|---:|---:|
| 312-post-full | 3437 passed, 10 subtests passed | 0 | 134.622 | 134.02 |
| 314-post-full | 3437 passed, 10 subtests passed | 0 | 175.744 | 175.25 |

8単位すべての完全argv/cwd/関連env/exit/ログ/XMLはE配下の同labelで保存済み。前後envは版別で一致し、314に312のPYTHONPATHを渡していない。全Fullはselector・filterなし、全postはfailure/error/skipなし。

| 版 | pre-full failure集合 | post-full failure集合 | post−pre | error前後 | skip前後 |
|---|---|---|---|---|---|
| 312 | 下記6件 | ∅ | ∅ | 0→0 | 0→0 |
| 314 | ∅ | ∅ | ∅ | 0→0 | 0→0 |

312のpre集合（classname=`tests.test_cli`、全列挙）：

```text
test_exclude_legacy_parser_boundaries[exclusion0]
test_exclude_legacy_parser_boundaries[exclusion1]
test_exclude_legacy_parser_boundaries[exclusion2]
test_exclude_legacy_parser_boundaries[exclusion3]
test_exclude_parser_mutations[wave_terminal-global-negative]
test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
```

予定known-six以外の既存失敗はなし。新規失敗なし。通常testcase要素は両版Full各3437、Target各6で前後同一。Fullの30秒超Nyquist WARNINGは継続し、検査の削除・縮小・打切りで隠していない。

### literal commandの追加実行と採取設定の障害

依頼されたliteral commandもrootで別途実行した：

```bash
PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q
```

成功runは `E/312-literal-clean.log` / `.exit`、exit0、3437 passed, 10 subtests passed / 135.51秒。追加実行だけ `PYTEST_ADDOPTS=-p no:cacheprovider` を使用し、デフォルト一時領域もTMPDIR内。8単位の前後固定envへこの補助runの設定を混入していない。

最初の補助literal runで証拠取得用basetemp/JUnitをPYTEST_ADDOPTSへ渡したところ、子にも継承され、子cwdの祖先basetempをpytestがusage errorで拒否した。`E/312-literal.log/.exit`は15 failed / exit1。この15件はknown-sixや製品回帰に混ぜず、executorの採取設定起因として別記する。`E/literal-capture-diagnosis.json`に同コピーでのcollect-only再現exit4、`config source: via PYTEST_ADDOPTS`、`basetemp must not be empty, the current working directory or any parent directory of it`を保存。補助runのartifact optionをenvから除去すると上記literal commandはGREENとなった。製品・恒久試験・子exitアサーションの修正なし。正式8単位は最初から明示CLI引数で採取され、この障害を受けていない。

## 外部JUnit: 両版のruntime/global照合

標準ElementTreeでpost-targetの `fault.xml` を実体path集合にし、current symlink重複を排除。番号を検索条件にせずfailure名とコピー内targetにより同定した結果、今回は次の実体だった。

| 版/故障 | fault.xmlの絶対path（Eは上記絶対root） | failure数 | 復元case数 |
|---|---|---:|---:|
| 312/runtime | E/312-post-target-temp/test_exclude_parser_mutations_0/fault.xml | 3 | 72 |
| 312/global | E/312-post-target-temp/test_exclude_parser_mutations_1/fault.xml | 4 | 4 |
| 314/runtime | E/314-post-target-temp/test_exclude_parser_mutations_0/fault.xml | 15 | 72 |
| 314/global | E/314-post-target-temp/test_exclude_parser_mutations_1/fault.xml | 4 | 4 |

同directoryの `result.xml` は復元時に上書きされたGREEN（failure/error/skipなし）。`fault.log` / `restored.log`も同directoryにあり、復元ログは72 passedまたは4 passed。コピーの `wordfreq/__main__.py` は開始原本と全bytes同一に復元され、コピーのtestsは許可2置換後の原本と全bytes一致する。

### Runtimeの全失敗name属性

312は次の3件すべて、かつこの3件だけ：

```text
test_exclude_parser[-\uff15-space---exclude]
test_exclude_parser[-\uff15-space---e]
test_exclude_parser[-\uff15-space---ex]
```

314は次の15件すべて：

```text
test_exclude_parser[-1e3-space---exclude]
test_exclude_parser[-1e3-space---e]
test_exclude_parser[-1e3-space---ex]
test_exclude_parser[-1_000-space---exclude]
test_exclude_parser[-1_000-space---e]
test_exclude_parser[-1_000-space---ex]
test_exclude_parser[-0x5-space---exclude]
test_exclude_parser[-0x5-space---e]
test_exclude_parser[-0x5-space---ex]
test_exclude_parser[-1.-space---exclude]
test_exclude_parser[-1.-space---e]
test_exclude_parser[-1.-space---ex]
test_exclude_parser[-\uff15-space---exclude]
test_exclude_parser[-\uff15-space---e]
test_exclude_parser[-\uff15-space---ex]
```

XML parserが返したnameはASCIIの単一backslashを含む `\uff15`。両版の指定3名をそのまま文字列照合した。Python reprではそれぞれ `'test_exclude_parser[-\\uff15-space---exclude]'`、`'test_exclude_parser[-\\uff15-space---e]'`、`'test_exclude_parser[-\\uff15-space---ex]'`。JSON上のエスケープを二重に解釈して実U+FF15や別値へ置換していない。全nameと各reprは `E/verification-final.json`の `faults.312.runtime` / `faults.314.runtime` にも保存。314の他12失敗だけで合格とせず、両版とも指定Unicode3名の包含を必須assertした。

### Globalの全失敗nameと本文

312/global・314/globalの各faultに次の4件が全てあり、他のfailureなし：

```text
test_exclude_legacy_parser_boundaries[exclusion0]
test_exclude_legacy_parser_boundaries[exclusion1]
test_exclude_legacy_parser_boundaries[exclusion2]
test_exclude_legacy_parser_boundaries[exclusion3]
```

両版の全failure本文に既存 `("--top", "-５", "--top must be >= 1")` 行とAssertionError、次の診断不一致を照合した：

```text
- wordfreq: error: --top must be >= 1
+ wordfreq: error: argument --top: expected one argument
```

ASCII限定global matcherが全角topを値欠落にしたため、既存helperのstderr末尾一致が失敗する。別の最小長失敗へ代用していない。

### 子終了・復元の根拠

各版・各faultはfailureあり/errorなし、全failure本文にAssertionError。子は保持された `command=[sys.executable, ...]` で同じPythonを使用し、`fault.returncode == 1` と `restored.returncode == 0` の既存assertが外側6件GREENで通過した。終了値の根拠は変更していないharnessのassertであり、XMLだけからexitを推測していない。復元result.xmlとrestored.logを対応付け、pytest不在・起動失敗・errorを故障検出成功にしていない。

## 厳密bytes/manifest/範囲gate

`PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 "$E/verify-evidence.py" --mode final --evidence "$E"` はexit0、`E/final-verify.log`末尾 `PASS: all final acceptance criteria`。`E/verification-final.json`は版別8run・集合差・全失敗名/各repr・復元・manifestを関連付ける。

- 保存原本の指定2文字列はそれぞれ出現1回をassertし置換。現tests/test_cli.pyの全bytesと完全一致。単なる行数/AST同値で代用しない。
- 開始manifest347ファイルの保存原本hashを再検算し、tests/test_cli.py以外の全bytes不変。wordfreq全体、依存宣言、他試験、PRD/spec/design、既存planning dirtyも不変。
- git追跡集合と未追跡集合を開始時と比較し、他ソース/試験追加・削除なし。許可された記録文書だけ追加。既存未追跡をstage/復元/削除しない。
- `git diff --check "$BASE_HEAD" --` はexit0。新symbol/helper/fixture/skip/期待弱化/版別分岐/installなし。

## PRD全受入の再照合

正本 `.planning/argonauts/r-90a78ef7-prd.md` の本文は変更せず、FR/RULE/SM/ADと全8 Scenarioを次へ対応付けた。

| 原本項目 | 今回の実証 |
|---|---|
| FR-201 / AD-202 / 4条件で同じ下限診断 | 両版のexclusion0〜3 GREEN。-10、終了2/stdout空/未読の既存assert不変 |
| 上位件数の全角負数を下限検査へ渡す | 両版境界GREEN、global故障は全4条件のtop -５診断不一致でRED |
| 既存省略形と引数終端を検証する | 各4条件のt/f JSON固定出力＋改行・stderr空、-filename/pear固定出力GREEN |
| FR-202 / AD-203 / 除外値制限の無効化を検出する | runtime→parser、両版の指定Unicode3名包含、REDと復元72 GREEN |
| 全体のASCII限定化を検出する | 両版global4名、全failureのtop診断不一致・AssertionError、復元4 GREEN |
| 両版の受入記録を残す / SM-201 / AD-204 | 新規baseline/同cwd/env post、各対象6 GREEN、8runのargv/exit/XML/log |
| 環境障害を誤検出としない | 既存sys.executable・exit1/no error/AssertionError・復元0を保持。補助採取設定障害は別記して再実行 |
| 差分で保守範囲を確認する / RULE-201/202 / AD-201 / SM-202 | 全bytesとmanifest、製品・他試験不変、集合差∅、他2target保持 |
| Change boundary / Inherited Invariants / Deferred | 学びをHANDOFFへ。親RULE-1〜7/AD-1〜10、先行human_needed・未確認prohibitions・文書差を保持 |

技術的受入証拠は上記の範囲で揃った。requirements完了・人の受入・phase-wide独立検証・外部公開を意味しない。
