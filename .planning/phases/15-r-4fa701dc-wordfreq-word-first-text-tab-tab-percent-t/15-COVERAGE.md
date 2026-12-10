# Phase 15 — Source / Scenario / Probe Coverage and Execution Contract

本書は計画であり実装/現在の試験成功/人受入ではない。既存ソースはgit追跡を実確認し、ignored mirrorは使わない。Level0 discovery: stdlib/既存argparse・formattersの局所拡張だけ、新依存なし。pattern-mapを適用。`HERMES.md`はnot_found、project skill追跡/agent-skills queryとも空、graphify disabled。正本は合成PRD全460行と4仕様、CONTEXT D-01〜D-13。全34見出し（W23/O4/P4/C3）を以下で保持する。

## Dependency / artifact inventory

| Plan/task | needs | creates/refines | wave | checkpoint |
|---|---|---|---|---|
| 15-01-01 tracer | 現tracked6source、環境、固定pin | flag→formatter→stdout/help、4限定help期待、RED/GREEN | 1 | 前提未成立で停止 |
| 15-01-02 | tracer | parser/read0の全境界 | 1 | なし |
| 15-02-01 | 15-01（共有source/test） | formatter/割合/全pipeline oracle | 2 | 前提未成立で停止 |
| 15-02-02 | preceding task | 空/入力失敗/raw JSON/旧text | 2 | なし |
| 15-03-01 | 15-01/02、pin | fixed baseline互換 | 3 | 前提未成立で停止 |
| 15-03-02 | 全feature nodes、pre-full | 六隔離故障/34map/外部scope・JUnit監査 | 3 | 未達を親へ返す |

全planは2task。tests/test_word_first.pyと実行証拠の共有書込みのためwaveを直列化し、同wave競合なし。MVP_MODE=false/WALKING_SKELETON=false。first taskはproduction-quality tracer、単体formatterだけを先に実装しない。estimate factor1/sample0/confidence lowをqueryで実測、raw=calibrated。時間保証は設けない。

### 実装工程で生む全canonical paths / symbols

- `wordfreq/__main__.py`（既存変更）: `WordfreqParser._get_option_tuples` の完全名集合、`build_parser`の新flag `--word-first` (`action="store_true"`, `default=False`, Namespace `word_first`)、`main`のtext指定時だけのkeyword配線。
- `wordfreq/formatters.py`（既存変更）: `format_text(..., *, total_count=None, word_first: bool = False)`、直接pair整形だけ。`format_json`/`_format_percent`は既存のまま。
- `tests/test_cli.py`（既存変更）: `test_max_length_compatibility[help-columns-20/40/80]`と`test_percent_help_contract`の4nodeのみ。新word-first説明ブロックの別検査と限定免除。全target対応表は変更なし。
- `tests/test_word_first.py`（新規、全node **pending_creation**）: `run_word_first_cli`, `test_word_first_tracer`, `test_word_first_help_contract`, `test_word_first_parser`, `test_word_first_existing_arguments`, `test_word_first_formatter`, `test_word_first_formatter_empty`, `test_word_first_columns_percent`, `test_word_first_pipeline`, `test_word_first_empty`, `test_word_first_input_errors`, `test_word_first_json_legacy`, `WORDFIRST_BASELINE_COMMIT`, `word_first_legacy_repo`, `test_word_first_compatibility`。各param IDはScenario IDと軸値を含め、収集後の全exact IDsを下記JSONへ確定する。新試験ファイルはこの1つだけ、既存formatter/reverse/exclusion試験を変更しない。
- `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-audit.py`（新規、**pending_creation**）: stdlib-only外部監査CLI `--faults`, `--scope`, `--junit`。製品や既存testの注入機構へimport/結合しない。
- 同directoryの `15-SCENARIO-EVIDENCE.json`（新規、**pending_creation**）: source/title/requirement/decision/argv/oracle/read/collected_nodes/JUnit/actual_statusを全Scenarioへ対応付ける。未実行行はpendingのまま。
- 同directoryの `15-EXECUTION-EVIDENCE.md`（新規、**pending_creation**）: baseline hash、precondition probe、collection、RED/GREEN、全runの実argv/cwd/interpreter/version/start/elapsed/exit/ stdout/stderr、scope/fault/JUnit対照、既知failure、未検証/人判断の記録。
- 同directoryの `15-01-SUMMARY.md`, `15-02-SUMMARY.md`, `15-03-SUMMARY.md`（各実行後の新規summary、実証前は作成しない）。
- pytest raw XML/collection/logは`.planning/tmp/phase15-evidence/`に実run識別子で保存し、各完全pathを15-EXECUTION-EVIDENCE.mdへ列挙する。canonical run labelsは `pre312`, `pre314`, `wave1-312`, `wave1-314`, `wave2-312`, `wave2-314`, `wave3-312`, `wave3-314`, `exact-pre312`, `exact-pre314`, `exact-post312`, `exact-post314`。各runごと`.stdout`, `.stderr`, `.meta.json`、JUnit採取版だけ`.xml`、collectは`pre312.collect`, `pre314.collect`, `post312.collect`, `post314.collect`。故障子runは`M1`〜`M6`各`baseline/fault/restored`のlabelと版を付け同4拡張子。**これらは将来の実行生成物で現存証拠ではない**。

一時入力、旧6source復元、故障copy、pytest basetempはすべて`$TMPDIR/phase15-*`だけ（system /tmp禁止）。証拠は.planningに保存。一時product copyは試験の隔離実行専用でありソース探索にmirrorを使う許可ではない。

## Immutable baseline / environment / tests-first protocol

計画時 `git rev-parse HEAD` 実値は **4c37025fb6705054810a343193bde5141b9992e5**。`git diff --exit-code <このhash> -- wordfreq tests pyproject.toml`終了0を実確認。実装前にも6sourceと旧test bytesを同hashと照合し、既存dirty planningを分離記録する。計画親commitでHEADが進んでもbaseline定数を更新しない。製品に他者差分があれば止めてpinの妥当性を親へ確認し、黙ってHEADへ置換しない。

前提probe: `/usr/bin/python3 --version`、指定PYTHONPATHの`/usr/bin/python3 -m pytest --version`、`python3 --version`、`python3 -m pytest --version`、TMPDIRの設定/書込可を記録。3.14 pytestなしは既観測だが今回の実行結果ではない。**前提未成立なら最初の製品/試験編集前に停止し、親へ未検証として返す。install/更新/new dependencyの認可はない。** 過去Phase13 I1を今回のgate免除にしない。

新nodeは全てpending_creation。taskの順序は試験作成→exact selector `--collect-only -q`（exit0かつ非zero収集）→同selector初回RED→必要な範囲内実装→同selector GREEN。収集/構文/import/fixture失敗・0件収集はfeature REDではない。既実現の境界は初回GREENを明記、RED捏造のため実製品を壊さない。必要な検出力は15-03-02の隔離故障で証明する。個別新nodeのgreenだけで全suiteをgreenと扱わない。

## Full-run protocol (execution only; planningでは一切実行しない)

すべてrepo-root cwd、`PYTEST_ADDOPTS`未設定、watchなし。子へJUnit/basetempを環境継承させない。下記各commandの直後に`rc=$?`を記録し、非0は未達（exit5/collection0を含む）。既知失敗を除外selector/xfail/skipや`|| true`で成功化しない。現在のfeature local tests、full regression、legacy監査、人受入を別の欄に分ける。

### Pre-change と各waveの必須JUnit full

`STAGE=pre`を製品変更前に、`STAGE=wave1`/`wave2`/`wave3`を各wave末に設定し、次の**両commandを毎回**実行する。STAGEはその4値だけ、版別にbasetemp/XMLを分離。前提不足ならfull自体未実行として止める。

- `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-${STAGE}-312" --junitxml="$TMPDIR/phase15-${STAGE}-312.xml"`
  - fails_when: 非0、XMLなし/0 testcase、collection失敗、実行なしをpassとする。full failureが既知だけでもfull green未達は保持。
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-${STAGE}-314" --junitxml="$TMPDIR/phase15-${STAGE}-314.xml"`
  - fails_when: 非0（No module named pytestも含む）、XMLなし/0 testcase、別interpreter代用。未成立時は未検証として停止。

XMLの原本を`.planning/tmp/phase15-evidence/{pre312,pre314,wave1-312,wave1-314,wave2-312,wave2-314,wave3-312,wave3-314}.xml`へ保存しraw stdout/stderr/metaと対応。commandとexitを変更して転記しない。

### 依頼された原形fullの前後実行（JUnit版とは別run）

製品変更前とwave3末に以下の両原形を追加実行する。`TMPDIR`/`PYTHONDONTWRITEBYTECODE=1`は親環境で設定、pytestキャッシュの既定書込みは実行後証拠監査で区別（製品/test編集ではない）。原形実行はJUnit版成功から推定しない。

- `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`
  - fails_when: 非0/0件。実exitを必ず記録し、既知failure-onlyでもall greenとは言わない。
- `python3 -m pytest -q`
  - fails_when: 非0/0件/pytestなし。3.12成功は代替にならない。

### 版別JUnit / node / legacy evidence gate

1. pre/post `--collect-only -q`の全node集合を保存。JUnit testcase classname/nameはunittest classを含むnode変換を実データで検査し、subtestsと通常testcaseを別扱い、重複はmultisetも確認。
2. 版ごとold node欠落0。旧失敗/新失敗/error/skip集合を正規化して比較し、**new_failure = post_failures − pre_failures**、new_errors/new_skipsも0を要求する。前後異常終了で集合を取得できなければ「不明」で停止し、空集合へ補完しない。
3. `tests/test_reverse.py::test_reverse_scenario_traceability`のarchive前spec参照は既知範囲外。実baselineで再観測した場合だけinherited-knownとタグ付けし、先行333 passed/1 failedは今回の実行数にしない。新回帰は今回の許可scopeだけを調べ、範囲外の試験/仕様を修復しない。
4. 既存mutation試験が生む子XMLのパスは各meta/basetempから列挙し、runtime-exclusion全角負数対象とglobal-negative境界の実failure/復元組合せを同interpreter/command/原本XMLに結び付ける。`global-negative: test_exclude_legacy_parser_boundaries`, `runtime-exclusion: test_exclude_parser`, `help-hyphens: test_exclude_help`の3値は現状正しいまま。子XML単純件数だけで成功としない。legacy母集団期待25/観測30の先行不整合は未解決、根拠がなければ監査incomplete。
5. raw失敗一覧と全collection/JUnit対応を15-audit.pyで外部照合。既知failure残存なら「新回帰0」と「full green未達」を併記、全技術gateの総合greenは不可。親が判断するまで次工程/要求完了/承認へ進めない。

## Compatibility matrix (15-03-01)

10軸: format(text/json) × percent(False/True) × sort(省略/count/word) × exclude(省略/THE) × min-count(省略/2) × max-count(省略/2) × min-length(省略/2) × max-length(省略/3) × top(省略/1/2) × reverse(False/True)。直積のtuple数は実装で計算しuniquenessをassert、各tupleで空入力と`THE the Straße STRASSE Σ σ ς zebra zebra zebra beta beta alpha cc longword`の2入力。--word-firstは省略。既存固定誤実装を同時比較で見逃さないようapple/beta/zebra/éの固定例を別paramで持つ。固定例は`wave_terminal`を含めず、全直積paramだけに含める。省略text/JSON raw比較、正常exit0/stderr空・入力bytes不変。help/不正引数は新help追加によるusage差分があるため10軸raw出力直積には入れずparserとhelp専用nodeで検査する。

## Local feedback / terminal separation (15-03-02, revision 1)

局所gateは15-03-PLAN.mdの先頭quick commandを正とし、`test_word_first_tracer`（M1）、`test_word_first_columns_percent`（M2〜M4）、`test_word_first_json_legacy`（M5/M6）の固定oracle 3 family全paramと許可help4 exact nodesだけを選択する。`tests/test_word_first.py`全体や`test_word_first_compatibility`は局所selectorに含めない。互換直積比較をこれら局所family/fixtureへ混入させない。実行時のcollectionは7 selectorの展開内・compatibility node 0件を記録し、空collection/欠落/skip/失敗/直積混入は未達とする。ここでは故障を注入せず、検出対象oracleの通常時feedbackを先に得る。

局所gateは両指定interpreterで同selector/版別basetempを使い、局所とterminalそれぞれの件数/終了/所要時間を15-EXECUTION-EVIDENCE.mdへ別記録する。30秒は未測定の目標で保証しない。新nodeはpending_creationのまま、計画中にcollectionや機能試験を実行しない。

terminalは15-03-02の既存2 command（`15-audit.py --faults --scope --junit`と全新機能file+help4）をそのまま必須維持し、互換全直積・六故障の0/1/0・34 Scenario全対応・外部scope/JUnit監査・前後原形full・各wave両版JUnit fullを削減しない。quick成功をterminal/人受入の代替にしない。15-PLAN-REVIEW.mdのwarning履歴は変更せず、新checker証拠待ちとして保持する。

## 全Scenario → task / node contract

以下のW/O/P/Cは15-RESEARCHの逐語見出し表と正本4仕様の対応ID。全正常caseはstdout下記固定値、stderr空、int exit0、実read1、入力bytes不変。引数エラーはstdout空、stderr下記条件、int exit2、read0。helpは通常helpのraw stdout、stderr空、int exit0、read0。in-process read Mock/実wrapとsubprocess結果を対応させる。パラメータcollection後に全exact node IDsを15-SCENARIO-EVIDENCE.jsonへ記録する。

| ID / 原文Scenario見出し | task / pending node | exact behavior / axes |
|---|---|---|
| W01 完全名と反復指定 | 01-01 / test_word_first_tracer | apple apple banana; flag1/2回×format省略/text → `apple\t2\nbanana\t1\n` |
| W02 値付き指定を拒否する | 01-02 / test_word_first_parser | true/false/空×text/json、診断 `argument --word-first: ignored explicit argument 'true'` / `'false'` / `''` |
| W03 後続の位置引数を値として消費しない | 01-02 / test_word_first_existing_arguments | --word-first input.txt、apple apple→`apple\t2\n`、read1 |
| W04 一意な短縮形も拒否する | 01-02 / test_word_first_parser | --w/--word/--word-f、stderrに当該short tokenの未認識診断（全文/完全名案内は固定しない）、exit2/read0 |
| W05 既存省略形を維持する | 01-02 / test_word_first_existing_arguments | a a b; --t 1 --f text --p --s word --e absent --word-first→`a\t2\t66.67%\n` |
| W06 既存の完全名限定を維持する | 01-02 / test_word_first_existing_arguments | --min-c2/--max-c2/--min-l2/--max-l2各別→exit2/read0（実argvはflagと値2を別token） |
| W07 引数終端以降はファイル名 | 01-02 / test_word_first_existing_arguments | -filename=pear、--word-first -- -filename→`pear\t1\n` |
| W08 割合ありとなしの正確な列順 | 02-01 / test_word_first_columns_percent | apple apple banana cherry/top1、percent±→`apple\t2\t50.00%\n` / `apple\t2\n` |
| W09 上位選択と単語順を混同しない | 02-01 / test_word_first_columns_percent | Zebra zebra zebra beta beta alpha/top2/sort word→`beta\t2\nzebra\t3\n`、alphaなし。reverse併用時だけ逆順 |
| W10 全条件を併用しても除外後の分母を維持する | 02-01 / test_word_first_columns_percent + pipeline | the the long long long bb bb a/exclude THE/min-count2/max-count2/min-length2/max-length2/top1/sort word/percent→`bb\t2\t33.33%\n` |
| W11 丸めは列交換で変わらない | 02-01 / test_word_first_columns_percent | apple1/z31、percent/max-count1→`apple\t1\t3.13%\n` |
| W12 JSONは割合の有無それぞれで同一 | 02-02 / test_word_first_json_legacy | apple apple banana/top1; flag±/percent±→`[{"word": "apple", "count": 2}]\n` / `[{"word": "apple", "count": 2, "percent": "66.67"}]\n` |
| W13 未指定textも従来どおり | 02-02 / test_word_first_json_legacy | apple apple banana→`2\tapple\n1\tbanana\n` / `2\tapple\t66.67%\n1\tbanana\t33.33%\n` |
| W14 非ASCII語のJSON表現を維持する | 02-02 / test_word_first_json_legacy | é é、flag±→literal ASCII `[{"word": "\u00e9", "count": 2}]\n` |
| W15 空になる理由と割合 | 02-02 / test_word_first_empty | 空/記号/全除外/全回数外/全長さ外/回数逆転/長さ逆転×format2×percent2、text0bytes/json`[]\n` |
| W16 空になる条件でも入力失敗を隠さない | 02-02 / test_word_first_input_errors | missing/invalidUTF8×format2、min-length3/max-length2、stdout空/既存入力診断/exit1/read1 |
| W17 既存の引数エラーを維持する | 01-02 / test_word_first_existing_arguments | missing＋top0/format xml、`--top must be >= 1` / `invalid choice: 'xml'`、exit2/read0 |
| W18 入力なしでhelpを表示する | 01-01 / test_word_first_help_contract | 六意味全部、幅20/40/80、値なしmetavarなし、既存説明保持 |
| W19 helpが値付き指定より先 | 01-02 / test_word_first_parser | --help --word-first=true→通常help raw同一/0/read0 |
| W20 値付き指定がhelpより先 | 01-02 / test_word_first_parser | --word-first=true --help→値付き診断/stdout空/2/read0 |
| W21 短縮形とhelpは両順序でhelpを表示する | 01-02 / test_word_first_parser | --word-f --help/--help --word-f→通常help raw同一/0/read0。追加で--w/--wordも両順序 |
| W22 交換しない誤実装を検出する | 03-02 / external --faults | M1〜M6全0/1/0とAssertionError原因、数字語だけのoracle不可 |
| W23 引数とhelpの互換性も確認する | 01-02 + 03-02 / parser/help + external map | stdout/stderr/code/read、全両順序、既存4help、全paramのXML |
| O01 テキストと JSON で同じ語と順序を得る | 02-01 + 02-02 / columns_percent/json_legacy | zebra3/beta2/alpha1 top2/word、未指定text`2\tbeta\n3\tzebra\n`、JSON beta2→zebra3 raw |
| O02 空結果の互換性 | 02-02 / test_word_first_empty | flagなし空×sort省略/count/word×format2、text空/json`[]\n` |
| O03 単語先頭でも行順とJSONは維持する | 02-01 + 02-02 / columns_percent/json_legacy | top2/word/flag、text`beta\t2\nzebra\t3\n`、JSON`[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n` |
| O04 単語先頭でも空結果を維持する | 02-02 / test_word_first_empty | flagあり空×sort3×format2×percent2、正常空 |
| P01 text の正確な表現 | 02-01 / test_word_first_columns_percent | apple apple banana cherry/percent/top1、format省略/text、flagなし`2\tapple\t50.00%\n` |
| P02 単一語の全体割合 | 02-01 / test_word_first_columns_percent | apple apple/percent/text、flagなし`2\tapple\t100.00%\n` |
| P03 単語先頭時も割合は第3列 | 02-01 / test_word_first_columns_percent | P01にflag→`apple\t2\t50.00%\n`、100へ補正しない |
| P04 単語先頭の単一語 | 02-01 / test_word_first_columns_percent | P02にflag→`apple\t2\t100.00%\n` |
| C01 差分で保守範囲を確認する | 03-02 / external --scope --junit | 許可差分だけ、全target3値/旧tracer/注入/証拠不変、版別failure比較・境界子XML |
| C02 3幅のhelp比較は追加ブロックだけを免除する | 01-01 / 既存help-columns-20/40/80 | reverse/max-length検証・残余辞書全文一致/必須key保持、新ブロックだけ追加免除し六意味別検査 |
| C03 割合helpの記号数検査を既存説明に限定する | 01-01 / 既存test_percent_help_contract | 新ブロックのみ除外した既存%2、従来説明/usage/値なし、全体%%禁止 |

## Fault sensitivity (15-03-02; existing mutation mechanisms unchanged)

| Fault | isolated source alteration | exact node family after collection | intended assertion |
|---|---|---|---|
| M1 | Trueでもcount-firstのまま | test_word_first_tracer W01 | apple\t2と2\tappleの固定不一致 |
| M2 | percentを第2列へ移す | test_word_first_columns_percent W08/P03 | 第3列50.00%全文不一致 |
| M3 | formatterでpairsを逆順にする | test_word_first_columns_percent W09 | beta→zebraの行順不一致 |
| M4 | word sort後にtop選択する | test_word_first_columns_percent W09 | alpha混入、選択集合不一致 |
| M5 | JSONの空白/キー順/escapeの一つを変える | test_word_first_json_legacy W12/W14 | raw JSON不一致、意味比較だけでpass不可 |
| M6 | flag省略でもtextをword-firstにする | test_word_first_json_legacy W13 | 従来2\tapple全文不一致 |

各copyは現在の製品と新試験だけ、cwdをcopy root、PYTHONPATHから実checkoutを除き、同interpreter/同node/同inputs/同envで0→1→0。既存mutation関数をコピーして改造しない。すべて子JUnit failureは0 errors/0 skippedで意図したAssertionErrorを含むこと。故障がcollection/import/環境で落ちた場合は検出証拠ではない。scriptの不正XML/空集合/許可外差分fixtureも一時copy内で行い、実証前にauditを信じない。

## Spec-less edge no-drop ledger

`15-EDGE-PROBE.json`は実engineの未加工9行。`.planning/tmp/15-edge-reqs.json`はREQUIREMENTSのaliasを合成PRD FR-401〜405で展開した本文であり架空shape overrideなし。rawは全9 unresolved/verification:null。以下は計画で許される明示acceptanceの解決であって実装検証成功ではない。

| row | req/category | raw state | planning resolution / source | authored target |
|---|---|---|---|---|
| E1 | REQ-28 empty | unresolved/null | resolved/explicit: 空0bytes/単一apple1、null入力新設なし（W15/AD-401） | 15-02 must_haves.truths E1 / task02-02 |
| E2 | REQ-28 encoding | unresolved/null | resolved/explicit: casefold語/Unicode符号位置長/直接pairのtab改行保持（RULE403/AD401） | 15-02 truth E2 / task02-01 |
| E3 | REQ-29 boundary | unresolved/null | resolved/explicit: 包含count/length閾値2の1/2/3、除外後全選別前分母（W10/親継承AD8〜12） | 15-02 truth E3 / task02-01 |
| E4 | REQ-29 empty | unresolved/null | resolved/explicit: 空total0/None helper未呼出し、apple2は100.00%（AD401/P04） | 15-02 truth E4 / task02-02/01 |
| E5 | REQ-29 encoding | unresolved/null | resolved/explicit: ASCII2桁、正規化語を変更しない（percentage spec） | 15-02 truth E5 / task02-01 |
| E6 | REQ-29 precision | unresolved/null | resolved/explicit: apple1/z31/max-count1→3.13% half-up（W11） | 15-02 truth E6 / task02-01 |
| E7 | REQ-30 unclassified | unresolved/null | **unresolved/verification:null/resolution:null/reason:null/flagged:true**, probe unclassified — review manually | flagged assumption A-15-01（以下） |
| E8 | REQ-31 unclassified | unresolved/null | **unresolved/verification:null/resolution:null/reason:null/flagged:true**, probe unclassified — review manually | flagged assumption A-15-02 |
| E9 | REQ-32 unclassified | unresolved/null | **unresolved/verification:null/resolution:null/reason:null/flagged:true**, probe unclassified — review manually | flagged assumption A-15-03 |

**A-15-01/02/03 SURFACE:** REQ-30/31/32の形分類はengineに未分類。raw JSONのprobe=`unclassified — review manually`を保持、既存の明示JSON/help/test試験を設計しても分類を解決/棄却していない。downstream verifierへ人判断として渡す。no-drop: surfaced9 = explicit truths6 + flagged assumptions3、dismissed0/backstop0。前工程の同種flagsも消さない。

## Prohibition recall → precision → single projection

各reqへ「黙って何へ変質すると作者が望まないか」を適用したraw候補（各約10）。

| Req | recall candidates (raw; precision dispositions below) |
|---|---|
| REQ-28 | 列不交換、既定変更、行順変更、回数変更、入力破壊、flag値消費、空例外、旧短縮拒否、ネット追加、技術成功を受入と表示 |
| REQ-29 | 割合列移動、浮動丸め、分母再計算、総和補正、桁省略、Unicode数字、空ゼロ除算、pair破壊、性能保証捏造、計測を成果承認へ変換 |
| REQ-30 | JSONキー追加、型変更、escape変更、空白変更、配列順変更、改行欠落、署名変更、別計数、秘密漏洩、未実行を成功表示 |
| REQ-31 | help不明瞭、値ありmetavar、既定誤記、既存説明消失、%escape漏れ、先走査、版保証捏造、性能保証捏造、権限越境、先行承認を暗示 |
| REQ-32 | 試験存在だけ、oracle自己参照、skip、旧assert緩和、mutable HEAD、0収集GREEN、過去pass転記、既知失敗隠蔽、未測定成果保証、未受入を承認扱い |

Precision: 列/丸め/型/空/順序/署名/入力非破壊/試験実行/argparse/help正確性等routine-engineeringはedge/test/code-reviewへDROPし、禁止を大量新設しない。ネット追加はD-13で既に対象外。秘密漏洩/権限越境はcanon security → `/gsd-secure-phase`へbreadcrumb、ここで禁止mintしない。残すのは既存入力が明示するtransparencyの2件のみ（新しいプロダクト要求を足さない）。

`15-PROHIBITIONS.json`は`probe-core.cjs::projectProhibitions`を実呼出しした唯一のprojection。そのprojected配列を15-03 frontmatterの`must_haves.prohibitions`へ転記する。2件ともstatus unresolved、verification null（serializerはnull keyを省略）、descriptorなし。`dispositionForProhibition`実値は両件status unverified/flagged:true。check_*を作らず、人承認/実証の代替にしない。no-drop: kept2=authored2、unresolvedを黙ってdismissしない。

## Multi-source audit

| SOURCE | ID/feature | Plan/task | Status |
|---|---|---|---|
| GOAL | text行内の単語/回数交換、値なし既定無効、percent共存、JSON/既存結果不変 | 01 tracer→02→03 | COVERED |
| REQ | REQ-28 / FR401 | 01-01/02、02-01/02、03-01/02 | COVERED |
| REQ | REQ-29 / FR402 | 02-01/02、03-02 | COVERED |
| REQ | REQ-30 / FR403 | 02-02、03-01/02 | COVERED |
| REQ | REQ-31 / FR404 | 01-01/02、03-02 | COVERED |
| REQ | REQ-32 / FR405 | 全taskと全34map | COVERED |
| RESEARCH | stdlib既存parser集合/store_true、help両順序/no-read | 01-01/02 | COVERED |
| RESEARCH | text-only kwargs、直接pair・共通helper/総数、空0/Unicode | 01-01→02-01/02 | COVERED |
| RESEARCH | raw JSON/省略互換、入力不変・full/JUnit/copy faults | 02→03 | COVERED |
| RESEARCH | 環境不足/既知failure/legacy audit未完・先行人判断 | 全plan前提/証拠/非goals | COVERED（解除しない） |
| CONTEXT | D-01 | 01-01/02 完全名/反復/位置引数/終端 | COVERED |
| CONTEXT | D-02 | 01-02 値付き/短縮help両順序 | COVERED |
| CONTEXT | D-03 | 01-01/02 集合/store_true/既存検査順 | COVERED |
| CONTEXT | D-04 | 01-01/02-01 署名/kwargs | COVERED |
| CONTEXT | D-05 | 01-01/02-01/02-02 直接整形/空/割合 | COVERED |
| CONTEXT | D-06 | 02-01 選別・top/sort/reverse/分母 | COVERED |
| CONTEXT | D-07 | 02-02/03-01 raw JSON/省略互換 | COVERED |
| CONTEXT | D-08 | 01-02/02-02 空/失敗/既存エラー | COVERED |
| CONTEXT | D-09 | 01-01/02 help六意味/入力不要 | COVERED |
| CONTEXT | D-10 | 全task固定oracle/全34map/故障感度 | COVERED |
| CONTEXT | D-11 | 01-01/03-02 4help node限定、不弱化 | COVERED |
| CONTEXT | D-12 | 01/02/03 scope制限/target不変/試験外JUnit | COVERED |
| CONTEXT | D-13 | 全plan前提/責務/禁止/未確認継承 | COVERED |

source scope外/deferred: 第三形式、新選別/新sort/新割合、全短縮一括変更、新依存/永続/サービス/認証/移行、配布/対応OS/Python/性能/streaming/成果保証。旧故障母集団・reverse参照不整合の修復、人受入は計画で勝手に解決しない。

## Hooks / warnings / acceptance boundary

`15-HOOKS.json`はplan:preの実render-hooks出力、`15-HOOK-CONTRIBUTIONS.md`はactive planner contributionのinline本文を**array順（API→assumption-delta→schema→security）で逐語保存**。各本文をこのplannerへ注入済みとして適用し、研究/mapperは既成果を消費し再launchしない。
API detectorは最終PLAN本文+Phase15 ROADMAP sectionを実入力として実行し、そのpayloadを15-PLAN-CHECKS.jsonへ保存（falseならcheckpoint不要、trueなら理由付きCOVERAGE.mdを別作成）。assumption-delta scan15は実detected:false/signals[]、checkpoint不要。schema対象ORMファイルなし、pushなし。ASVS1/high各planにthreat_model、T-15-01〜07連番、SCだけ共通。
UI inactive、AI関連featureなし/AI-SPECなし、intel inactive、generic stepなし、TDD hook inactiveだがtests-first mandatory。stall_detection false、runtime同期。codebase driftは実no-structure-md skip、context drift15再実行はstale_artifacts[]でblock:false（親のno-upstream skipと混同しない）。
先行human_needed、REQ flags、unverified prohibitions、low OPEN2（T-06-04/07）、Phase13 medium OPEN1/WR-01、Nyquist PARTIAL/nyquist_compliant:false/wave_0_complete:false、source-scope/UI hook保留、legacy final audit manual-only/incomplete/unverified、旧fault25対30は未解除。現在のplan完成をこれらの承認にしない。local quick目標30秒は未測定、必須fullは長時間でNyquist warning別評価を保持。
