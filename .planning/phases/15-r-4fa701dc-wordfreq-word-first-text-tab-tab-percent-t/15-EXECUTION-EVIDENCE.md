# Phase 15 execution evidence — 15-01 / 15-02 / 15-03

## Wave3 / task15-03-02 — current evidence collected; legacy gate HALTED

**現在状態: task15-03-01完了。task15-03-02は技術証拠を作成・実行済みだが、legacy audit incompleteの停止gateは未回答。plan status=halted、全完了/人受入/legacy承認ではない。3.12 fullは原形/JUnitとも12843 passed・既知1 failed・10 subtests passed、各exit1。新回帰0、旧node欠落0。3.14は未検証。**

### Real local / terminal / full commands and actuals

全runは固定root、attached exact branch `argonauts/line/r-4fa701dc`、Python3.12.15/pytest9.0.3、指定PYTHONPATH、親PYTHONDONTWRITEBYTECODE=1、scratch TMPDIR、PYTEST_ADDOPTS unset。大きいrunは重複並行せず **terminal → 原形full → JUnit full → collection** の順で同background job内実行し、process_manage waitで完走確認。notify要求はruntime非対応、wait窓180秒のtimeoutは試験中断ではない。

| Label | Actual | Exit | pytest seconds / wall seconds |
|---|---|---:|---|
| p03-quick.collect | 固定3family+help4の全40node、compatibility0 | 0 | 0.71 / 0.9735728009982267 |
| p03-quick | 40 passed | 0 | 2.19 / 2.4779005110030994 |
| p03-terminal | 全word-first（全直積含む）+help4、4942 passed | 0 | 343.27 / 344.28978642099537 |
| exact-post312-final | 12843 passed / 既知1 failed / 10 subtests passed | 1 | 1023.02 / 1025.524117266992 |
| wave3-312 | 同件数、JUnit原本保存 | 1 | 1042.31 / 1045.330797919989 |
| p03-post312.collect | 12844 collected | 0 | 1.26 / 2.2438210980035365 |
| p03-audit-terminal-final | faults passed、scope passed、current JUnit新回帰0、34見出し対応、**legacy incomplete** | 1 | wall18.29211769500398 |

局所quickはPLANの7 selector全文、terminalもPLAN末尾command全文を実行。raw各metaに実commandを保存。quickの40はtracer4・columns22・json_legacy10・help4、compatibility fixture/直積混入0。局所2.19秒をterminal343.27秒や全回帰の成功推定/全環境保証へ転用しない。3.14 quick/terminal/fullはI1により実行せず、この環境で確かめられない（未検証）。

指定原形は**改変なし**で別run:
`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`

JUnit版:
`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-wave3-312" --junitxml="$TMPDIR/phase15-wave3-312.xml"`

監査terminal:
`PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 .planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-audit.py --faults --scope --junit`

原形開始06:16:30.893208Z、JUnit開始06:33:36.461001Z。fullは両方exit1/既知traceabilityだけ。外側background shellの最後collection exit0をfull成功と扱わない。先行preの原形記録 `exact-pre312` は実際には末尾 `.` がある別commandであり、字面まで指定原形と同一の変更前証拠だとは主張しない。先行pre/JUnit・全失敗ログはそのまま保持し、既存3.12成功で3.14を補完しない。

### Audit fail-first / six isolated faults

stdlib-only `15-audit.py` を監査fixtureの先行失敗から実装。missing XML / malformed XML / empty collection / unauthorized test-source diff の4copy fixtureは `p03-audit-fixtures.red` で **4 failed/exit1**（不正証拠を拒否しないためDID NOT RAISE AssertionError）。実装後同4fixtureは `p03-audit-fixtures.green` で **4 passed/exit0**。製品feature REDとは区別し、構文/import/fixture crashのRED流用なし。

M1〜M6は既存新機能の **5 exact collected selectors**（M3/M4だけ同selector）をそれぞれ隔離copyへ実行。各Mにbaseline/fault/restored **0/1/0**、各1testcase、faultだけ1failure・意図したAssertionError、error/skip0。M1列未交換、M2割合第2列、M3行逆順、M4word sort後top選択の誤り、M5JSON空白、M6省略既定変更を検出。各1anchor一致/AST成立、同command/cwd/env/interpreter/入力相対pathとbytes、復元全source bytes、finallyの実checkout不変を確認。scratchは `p03-faults.json` に実path、各実command/入力/source/XML SHA256・開始/秒/exitを保存。既存注入関数をコピー改造していない。

### Scope / JUnit / all 34 source headings

- baseline `4c37025fb6705054810a343193bde5141b9992e5` から全tracked diffを `p03-all-tracked.diff` に保存、親所有planning dirtyは別区分。全旧product/test/宣言のbytesと関数source segmentを比較。製品変更は15-01の既認可CLI/format_text snapshotだけ、葉4source・_format_percent/format_json・依存は不変。既存CLIは4help nodeの2関数だけ、全target3行はbyte-identical。今回の製品/旧試験変更0、word-firstは先行fileがbyte-identical prefix。
- **I1第3回答による明示的例外:** reverse旧diffは **exact `b68f9d31e6afc56c23dc2fab21dd9f2a344a1926`** のusage/help/M5期待更新だけを許可された歴史差分として監査。現reverse bytesはそのcommitと完全一致、他tracer/注入/証拠/targetは不変。`p03-authorized-reverse.diff` にexact diff/SHA256を保存。この人指示はD11/D12原文を書き換える理由ではなく**明示deviation**。禁止扱いへ戻したり追加修正したりしていない。
- retry-junit scratch `phase15-retry-wave1-312/test_reverse_faults_M5_0` のruns.jsonとbaseline/fault/restored XMLを再解析。同`test_reverse_parser[S10---rev]`、同command/cwd、0/1/0、faultはassert_reverse_no_readのAssertionError、全6sourceの復元bytes一致。人認可の検出力を保持。
- 全collection/JUnit multiset: **7906 → 7962 → 8232 → 12844**、旧node欠落0、重複0、新回帰0、error0/skip0、既知1失敗集合完全一致。unittest classを含むclassname/name変換、10subtestsは別集計。`p03-junit.json` に外部結果。
- `15-SCENARIO-EVIDENCE.json` は4仕様原本から逐語34見出し/行番号を抽出、requirements/decisions/実callspec/argv/input/固定stdout・stderr条件/exit/read/全exact nodes/JUnitを対応。33の通常項目は該当全param成功、C01はscope/current JUnit成功とlegacy incompleteを分離。W22は外部6故障、C02は3幅全node、C03は1node。全4942nodeをcatalog255とsupplemental4687にno-drop保存。supplementalはE1〜E6/direct-API/pipeline/互換全直積であり、未実行扱いへ落としていない。matrixのexpected:nullは固定pinとの実raw differentialを表す元callspec値であり、空stub/oracle省略ではない。

### Legacy audit incomplete — official blocking decision, not an accepted exception

外部監査でpre/post各 **37 canonical fault XML = pre-reverse legacy30 + reverse7** を実列挙（合計74）。pytestの`*current` symlinkによるraw128 entryはresolveでcanonical74へ正規化しalias対応を保存。最初の監査がaliasを独立実行として二重計数したため、監査だけを修正し指定terminalを再実行した。最初のraw/reportは `p03-first-terminal-audit/` に保存、最終が `p03-audit-terminal-final`。**期待25を30/37へ変更して成功化していない。**

各版別ではなく利用可能3.12のpre/postそれぞれ、完全baseline/fault/restoredが15件、baseline欠落のfault/restoredだけが22件。後者を0/1/0と呼ばない。command欠落もruns.jsonの有無で明示。両段のruntime-exclusionは全角負数space形式3件が意図どおり失敗→同72node復元、global-negativeは既存--top診断4件失敗→同4node復元、help-hyphensは同family復元を外部XMLで確認。pre/postの該当node/failure集合も一致。これら部分証拠でlegacy全監査を受容済みにしない。

`15-03-PLAN.md` task15-03-02 acceptance/verifyおよび15-COVERAGE.md:64-70に従い、legacy不足を隠さずaudit **exit1/incomplete**。既知full1失敗と3.14だけはI1が継続許可しているが、**legacy final audit不足の完了承認はない**。範囲外の旧試験/producer/期待母集団を修復せず、親へ次の公式decision gateを返して停止する。

Source: profile `gsd-core/workflows/execute-plan.md`, `verification_failure_gate`, line389。
> Verification failed for Task [X]: [name]. Expected: [criteria]. Actual: [result]. Repair attempted: [summary of what was tried].
> Retry | Skip (mark incomplete) | Stop (investigate)

代入: Task15-03-02「新固定試験の六故障感度と外部JUnit/差分監査を照合する」。Expected: 六故障・34対応・旧node保持とlegacy証拠の監査gateを実証。Actual: 新技術証拠は上記成功、terminal audit exit1、legacy期待25対実canonical30(+reverse7)、pre/post各22件baseline不足。Repair attempted: none（legacy範囲外修復/承認を自動で選ばない）。**選択肢は未選択。**

### Artifact / raw ledger and preserved holds

`.planning/tmp/phase15-evidence/` の各runlabel `.stdout/.stderr/.meta.json`、`wave3-312.xml`、`p03-{scope,junit,legacy,faults,audit}.json`、`M1`〜`M6`の各`-{baseline,fault,restored}-312.{stdout,stderr,meta.json,xml}`、`M?-source.diff`、`M?-312.collect.stdout`。元pre/retry/p02原本は削除/上書きしない。preliminary fault runは `p03-preliminary-faults/`、最初のterminal auditは `p03-first-terminal-audit/` に保存。補助exportの初回はbytesをJSON化できずexit3、hex型付き保存へ直した`p03-feature.collect-retry`が全4942非0collection/exit0。これはfeature REDではない。helpers/rawはscratchまたは.planning/tmpだけ、commit対象外。

REQ28〜32 FLAGGED、unclassified E7〜E9 unresolved/null/flagged、descriptor-less prohibitions2件unverified/flagged、先行human_needed/人未受入、low OPEN2(T-06-04/07)、medium OPEN1/WR-01、Nyquist PARTIAL/nyquist_compliant:false/wave_0_complete:false、source-scope/UI保留を全保持。STATE/ROADMAP/REQUIREMENTS/config/state.jsonは親所有のまま編集/commitせず。承認仕様/PLAN変更、requirements.mark-complete、phase.complete、次phase、独立phase verification、kanban lifecycle、push/PR/merge/stash/clean/resetは行わない。


## Task15-03-01 — immutable six-source omitted-flag compatibility

2026-12-10T06:03:38Z開始probe: pinned root/attached exact branch/protected=falseを実確認。Python3.12.15/pytest9.0.3、Python3.14.9/pytestなし。I1現3回答を適用し、3.14は未検証・導入/再計画なし。既存pre312/pre312.collect/baseline.jsonおよびwave2証拠を保持。

literal pin `4c37025fb6705054810a343193bde5141b9992e5` の6sourceをscratch内へgit show復元、失敗はpytest.fail・fallbackなし、復元bytes一致をassert。10軸直積は **2304 unique tuple × 2入力 = 4608 node**、独立固定apple/beta-zebra/é-json/apple-percent4件を加え **4612**。全axisの積/tuple uniquenessをコードで検査。旧新同interpreter/env/argv/入力絶対path・別cwd、raw stdout/stderr/code、入力bytes不変を全件照合。全JSONは指定ありも旧raw bytesと一致。

- `p03-compat.collect`: 4612 collected / exit0、0.28s。
- `p03-compat.quick`: 指定quick（not wave_terminal）4 passed/4608 deselected / exit0、0.55s。
- `p03-compat.all`: 指定allの全4612 passed / exit0、336.55s。background順次完走、process_manage waitで実終了確認。

原本 `.planning/tmp/phase15-evidence/p03-compat.{collect,quick,all}.{stdout,stderr,meta.json}` は実command/cwd/start/wall/exit/env/HEADを保存。既実装に対するtest-only **初回GREEN**でありRED捏造/製品変更なし。既存word-firstはbyte-identical prefix、旧試験/製品/承認PLAN無変更。3.14・legacy final audit・人受入/flagsは未解消。

## Wave2 task15-02-02 / current completion — initial GREEN, zero new regressions

**現在状態（2026-12-10T05:59Z）: 15-02は2/2実行完了。製品変更0、追加270node全成功。原形full/JUnit fullは各8231 passed / 既知1 failed / 10 subtests passed・exit1。新回帰0だがfull greenではない。Python3.14はこの環境で確かめられない（未検証）。15-03未実行。**

Task1 commit `476d047a0a58319dbb6850213b21df251a27b67a` 後にtask2だけを追加。`p02-task2.collect` は **191 collected / exit0**（wall0.61238055099966s）。内訳formatter_empty9、empty168、input_errors4、json_legacy10。指定verify `p02-task2.initial` はtracer4込み **195 passed in6.85s / exit0**（wall7.230509961998905s）。既存製品が全assertionを満たす **初回GREEN**。RED/製品変更/不要refactorなし。

- E1/E4: 空pairs × word_first省略/False/True × total省略/None/0はexact空文字/helper呼出し0。単一appleは `apple\t1\n`、percentあり `apple\t1\t100.00%\n`、apple2/100.00はtask1で確認。nullや不整合totalの新契約なし。
- W15/O02/O04: 空/記号/全除外/全回数外/全長さ外/有効回数逆転/有効長さ逆転 × 両形式 × percent± × sort省略/count/word × flag± の168node。text0bytes/JSON `[]\n`、stderr空/int exit0/実read1/入力bytes不変。
- W16: missing/invalidUTF8 × 両形式、min-length3/max-length2でも実FileSource.read_text wrapでread1、stdout空/int exit1、既存path/UTF-8またはNo such file診断、Tracebackなし、実CLIとin-process stderr一致。missingを作成せず、不正bytesも不変。
- W12〜W14/O01/O03: JSONのflag±を各固定raw全文と比較。count整数、percent文字列、キー/配列順・空白・ASCII escape・改行をliteralで保持。未指定textの既定/明示text・percent±も旧count-first全文一致。さらに外部 `.planning/tmp/phase15-02-raw.py` はtext=Falseの**8実CLI run**でJSON bytes（newline正規化なし）を固定期待と比較、flag有無のbytes一致/exit0/stderr空/input bytes不変を確認。実stdout hexとargvは `p02-raw-bytes.json`。

### Wave2 real full / collection ledger

すべてpinned root cwd、3.12.15/pytest9.0.3、指定PYTHONPATH、親PYTHONDONTWRITEBYTECODE=1、scratch TMPDIR、PYTEST_ADDOPTS unset。既存 `.planning/tmp/phase15-run.py` を再利用、各label `.stdout/.stderr/.meta.json` は原本を保存し先行証拠を上書きしない。

| Label | Command | Exit / result | Pytest seconds | Wall seconds |
|---|---|---|---:|---:|
| p02-exact312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` | 1 / 8231 passed・既知1 failed・10 subtests passed | 753.39 | 755.4162757820013 |
| wave2-312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-wave2-312" --junitxml="$TMPDIR/phase15-wave2-312.xml"` | 1 / 同件数 | 731.11 | 733.1192726829904 |
| p02-post312.collect | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --collect-only -q -p no:cacheprovider` | 0 / 8232 collected | 1.25 | 2.255178994004382 |
| p02-final-local | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-02-final" tests/test_word_first.py tests/test_formatters.py` | 0 / 352 passed | 9.51 | 9.784789141995134 |

原形開始 `2026-12-10T05:34:10.689959+00:00`、JUnit開始 `2026-12-10T05:46:46.145289+00:00`。各fullのstderr空、実exit1。background timeout1800/notify/heartbeat要求で順次実行し、notify/heartbeatはruntime非対応のためprocess_manage waitで完走取得（wait窓timeoutは試験終了ではない）。外側shell exit0は最後のcollectionのexitであり、**full exit1を成功へ変換しない**。

### Wave2 external evidence / scope checks

外部 `.planning/tmp/phase15-02-audit.py` 実行exit0 → `.planning/tmp/phase15-evidence/wave2-comparison.json`。JUnit原本 `$TMPDIR/phase15-wave2-312.xml` のbytesを `.planning/tmp/phase15-evidence/wave2-312.xml` に保存。

- 元pre7906 → wave1 **7962** → wave2 **8232**。wave2追加 **270 = task1 79 + task2 191**。全collection/JUnitの正規化classname/name multisetが完全一致、重複0、pre/wave1の旧node欠落0。unittest class名も含む変換を実XMLと全件照合し、10 subtestsは通常nodeと混同しない。
- failure集合はpre/wave1/wave2および原形で **tests.test_reverse::test_reverse_scenario_traceability だけ**。new failures0/errors0/skips0。既知spec不在を修復/skip/xfail/除外していない。I1回答に従い再質問せず続行するがfull green未達は保持。
- `git diff 5356722 -- wordfreq tests/test_reverse.py tests/test_formatters.py tests/test_cli.py pyproject.toml` は空。既存word-first fileはbase内容がbyte-identical prefix、新規試験の追記だけ。_format_percent/format_json/aggregator/source/tokenizerの製品変更なし。git diff --check成功、追加TODO/FIXME/placeholder/skip/xfail0、新規network/auth/schema/製品I/O surfaceなし。
- 15-03が所有する互換直積・新六隔離故障・34 Scenario最終対応・旧mutation子JUnit最終監査は未実施であり、このwaveのproofを代替としない。legacy final audit/manual-only/incomplete/unverified、旧fault25対30、Phase13 medium OPEN1/WR-01は残す。
- REQ28〜32 FLAGGED/未分類E7〜E9（unresolved/verification:null/resolution:null/reason:null/flagged:true）、prohibitions2件unverified/flagged、人受入/先行human_needed/security low OPEN2(T-06-04/07)/Nyquist PARTIAL・nyquist_compliant:false・wave_0_complete:false/source-scope/UI hook保留を全て継承。要求完了や人の承認に変換しない。
- 親所有STATE/ROADMAP/REQUIREMENTS/config/state.jsonへのwrite/commitなし。raw/helperは`.planning/tmp`とscratchのみ・commit対象外。追加skill読込はpart制限で拒否されたため迂回なし。新しいhuman checkpointなし。requirements.mark-complete/phase.complete/15-03/次phase/kanban遷移/worktree/push/PR/merge/clean/reset/stashなし。

## Wave2 task15-02-01 — tests-first, initial GREEN

実行開始probe `2026-12-10T05:29:57Z`、base `5356722ab610b9cbd169d56f673187e866ee7463`。I1全3回答を今回再読し、3.12のみ・既知1失敗継続の明示許可を適用。reverse27件の許可は15-01で消費済み、今回reverse試験変更0。最初の編集前にpinned root/git toplevel完全一致、attached branch `argonauts/line/r-4fa701dc`、実branch引数の `query git.base-branch --is-protected` = false。3.12.15/pytest9.0.3、3.14.9/pytest不在を再probe、TMPDIR writable、既stage空。初期dirty4共有fileと未追跡入力は親/利用者所有のまま。

`tests/test_word_first.py` にformatter9・columns22・pipeline48 = **79新node**を先行追加。`p02-task1.collect` は79 collected/exit0（wall0.4549101779994089s）。同新selector + tracer4 + 既存formatter26の指定verify `p02-task1.initial` は **109 passed in 3.76s / exit0**、wall4.104423861004761s。既存製品が全assertionを満たす **初回GREEN** であり、RED/製品修正/refactor commitなし。collection/fixtureエラーをREDと扱っていない。

- E2/E5: 意図的非頻度順pairs、非ASCII、語内TAB/改行、casefold語/ASCII小数固定oracle。word_first省略/False/True × total省略/None/3、元pair identity/値保持。共通helperをwrapし1/3・2/3・1/32で呼出し引数と3.13を確認。
- W08〜W11/P01〜P04/O01/O03: 形式省略/text、percent/flag±、top→sort word→reverse、全条件bb2/33.33、half-up3.13、閾値2のcount/length1/2/3・casefold後ss長2を固定期待で実CLI照合。正常はstderr空/int exit0/read1/input bytes不変。
- pipeline48: flag2×format2×percent2×sort3×reverse2。実tokens/Counter/総数12/選別/top/final pairsをwrap、全Counter独立・各段identity/snapshot非破壊、分母はexclude後・全bounds/top前、sort/reverse呼出し順、final pairs identity、total identity、text指定だけTrue、未指定text/全JSONは旧kwargs、非選択formatter未呼出しを確認。固定row値だけから期待を組立て、製品serializerから期待生成なし。

raw原本は `.planning/tmp/phase15-evidence/p02-task1.{collect,initial}.{stdout,stderr,meta.json}`（各labelは `p02-task1.collect` / `p02-task1.initial`）。runner `.planning/tmp/phase15-run.py` を全文読後再利用。実command/cwd/start/elapsed/exit/env/HEADはmetaへ保存、stderrはいずれも空。task1 verifyはPLAN69行の指定commandをそのまま実行。3.14同selector/fullはI1により実行せず **この環境で確かめられない（未検証）**。wave2 fullはtask2後に採取する。

---

**Wave1履歴（2026-12-10T05:26Z、wave2現在状態は本書上段）:** I1第3回答の明示Retry許可に限定してreverse期待27件を保守。原形fullとJUnit fullはいずれも7961 passed / 既知1 failed / 10 subtests passed、exit1。新回帰0、15-01は2/2完了。全試験greenではなく、Python3.14は未検証。以下の停止記録とRetry記録は履歴として保存する。

## Historical pre-change checkpoint

## Status and scope

2026-12-10、15-01-01の変更前full採取で停止。完了task 0/2、製品/試験変更なし、RED/GREEN未着手、task commitなし。SUMMARYは計画指定の「tasks done後」に達していないため未作成。Phase/plan/requirements完了、後続plan実行、push/PR/mergeなし。初期dirtyのREQUIREMENTS.md、STATE.md、config.json、state.jsonと未追跡入力は変更・stageしていない。

実行開始 2026-12-10T12:53:41+09:00。最終証拠検査まで1519.520701秒（最終書類作成時間を含まない）。cwdは常に `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work`。root pin確認、attached branch `argonauts/line/r-4fa701dc`、実branch引数付き保護判定false。SEQUENTIAL=true。最初の保護判定は引数不足警告が出たため、その結果に依存せず実branchを渡して再確認した。

## Preconditions / immutable baseline

- `/usr/bin/python3 --version`: Python 3.12.15。
- `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --version`: pytest 9.0.3、exit0。
- `python3 --version`: Python 3.14.9。
- `python3 -m pytest --version`: No module named pytest、exit1。
- TMPDIR設定済み・directory存在・writable。実値 `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch`。PYTEST_ADDOPTS未設定、実試験はPYTHONDONTWRITEBYTECODE=1を親環境に設定。
- `git ls-files -- wordfreq tests pyproject.toml` で6 product sourceと既存試験/宣言の追跡確認。
- 固定pin `4c37025fb6705054810a343193bde5141b9992e5` の6sourceをgit show取得bytesと実ファイルbytesで全一致確認。SHA256原本は `.planning/tmp/phase15-evidence/baseline.json`。
- 実HEAD `02188553ce144680f9b21f7ff8e44209f74b2bb8`。前後 `git diff --exit-code 4c37025fb6705054810a343193bde5141b9992e5 -- wordfreq tests pyproject.toml` exit0。mutable HEADをoracleにしていない。
- tests/test_word_first.py と本evidenceは実行開始時not_found。project HERMES.md/SKILL.md検索0件、executor project agent-skills出力空。

### Explicit human-directed deviation: Python3.14 unverified

`.argonauts-line/framework-answers.json` I1は今回15-01-01の前提に対する新しい回答であり、過去Phase13承認の転用ではない。回答原文:

> この環境の Python 3.14（Hermes の環境）には pytest が無く、ここでは入れません。Python 3.14 での全試験は「この環境で確かめられない（未検証）」として記録してください。各 wave は、Python 3.12 での全試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q）で進めてください。pytest を入れる事と、計画を組み直す事はしないでください。

この指示に従い3.14 fullは **この環境で確かめられない（未検証）**。導入・再計画・承認済みPLAN変更なし。3.12結果で3.14成功を代替しない。

## Real commands and results

raw evidence directory: `.planning/tmp/phase15-evidence/`。各labelの `.stdout` / `.stderr` / `.meta.json` は実コマンド、cwd、開始UTC、wall秒、exit、TMPDIR、PYTEST_ADDOPTSを保存。両fullのstderrは空。runnerのexit0は採取完了だけであり子pytest exit1を成功にしていない。

| Label | Command | Exit | Actual result | Wall seconds |
|---|---|---:|---|---:|
| pre312.collect | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --collect-only -q -p no:cacheprovider` | 0 | 7906 tests collected in 0.84s | 1.484960914007388 |
| pre312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-pre-312" --junitxml="$TMPDIR/phase15-pre-312.xml"` | 1 | 1 failed, 7905 passed, 10 subtests passed in 670.83s | 672.7954445999931 |
| exact-pre312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q .` | 1 | 1 failed, 7905 passed, 10 subtests passed in 689.76s | 691.3278041379963 |

pre312 start `2026-12-10T03:55:13.573996+00:00`、exact-pre312 start `2026-12-10T04:06:26.372300+00:00`。JUnit原本 `$TMPDIR/phase15-pre-312.xml` のbytesを `.planning/tmp/phase15-evidence/pre312.xml` に保存。XMLをstdlibで実解析: 7906 testcase、failure1、error0、skip0。failureはclassname `tests.test_reverse` / name `test_reverse_scenario_traceability`。collectionも7906件。まだpostがないため前後集合比較/新回帰0の主張はしない。

## Inherited-known failure (out of scope)

両fullで `tests/test_reverse.py::test_reverse_scenario_traceability` が失敗。tests/test_reverse.py:735の `spec.read_text(encoding="utf-8")` が、存在しない `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` を参照しFileNotFoundError。これは15-COVERAGE.md:68に記載された既知範囲外失敗の今回再観測。修復、skip、xfail、selector除外、期待緩和は行っていない。新機能REDではなく変更前full失敗、full green未達。

## Blocking checkpoint / exact official wording

15-COVERAGE.md:70、15-01-PLAN.md:113に従い、既知failureを親判断なしに乗り越えて次工程へ進めない。official execute-plan.md `verification_failure_gate`（389行）の提示文/選択肢を原文で親に返す（既存失敗は現在task起因でないためnode repairで範囲外修復しない）。

> Verification failed for Task [X]: [name]. Expected: [criteria]. Actual: [result]. Repair attempted: [summary of what was tried].
>
> Retry | Skip (mark incomplete) | Stop (investigate)

今回の代入値: Task15-01-01、固定baselineとREDを保存し単語先頭の実CLI・helpを一括接続する。Expected: pre-change full終了0/0件ではない。Actual: 上記既知failure1、7905 passed/10subtests、exit1。Repair attempted: none（範囲外修復は禁止）。選択肢は未選択。I1のPython3.14回答はこの別の既存失敗ゲートへの回答とは扱わない。

## Remaining / operational issues

新規test収集/AssertionError RED/test-only commit、production GREEN、tracer feedback gate、15-01-02、wave1 post full、SUMMARY、進捗更新は未実行。REQ28〜32 FLAGGED/human acceptanceと先行未確認は維持。

長時間runnerはtracked backgroundで完走取得。runtimeはnotify/heartbeat非対応を返したためprocess_manageでwait、waitの180秒窓timeoutは試験終了ではない。証拠解析の最初のpython -c commandはapproval制約で実行前blocked。設定を変えず `.planning/tmp/phase15-inspect-evidence.py` をファイル実行して実XML/ログを確認した。全補助script/raw証拠はuntracked `.planning/tmp` 内。製品stub scan/plan完了self-checkは未着手であり成功表示しない。

## Resume 15-01 — explicit current I1 answers

再開開始の時刻probe `2026-12-10T04:24:49Z`。`.argonauts-line/framework-answers.json` のI1 **2件とも**直接読込。

- 第1回答に従い3.14へpytestを導入せず、この環境で確かめられない（未検証）のまま3.12で進行。再probeもPython3.14.9/No module named pytest、3.12 pytest9.0.3。
- 第2回答のSkip(mark incomplete)は先行変更前full gateを未完了として扱う回答。notesはこの後も既知の `test_reverse_scenario_traceability` 1件だけなら再質問せず進めると明示。実装のskipではない。既知の1件を今回の欠陥扱い・修復していない。
- 最初の試験作成前 `git diff --exit-code 4c37025fb6705054810a343193bde5141b9992e5 -- wordfreq tests pyproject.toml` exit0、6source追跡確認済み。従って既存pre312/pre312.collect/変更前baseline証拠を再利用し、約11分のpre-fullを再実行していない。baseline定数をHEADへ変更していない。
- root pin literal、pwd/git toplevel、attached exact branch、保護判定falseを再確認。commit helperは毎commitで同じroot/branch、0/0a sentinel/個別path包含/既stage空を検査し通常git hooksを使用。ledgerはgit-dir内 `gsd-plan-head-before-15-01`、base `02188553ce144680f9b21f7ff8e44209f74b2bb8`。
- HERMES.md、.hermes/HERMES.md、local .hermes/skills/.agents/skillsは不在、agent-skills --skills-onlyは空。kanban heartbeat tool検索は一致なし、role-builder追加読込はpart制限で拒否されたため別入口を迂回使用しない。進捗は親へtool-visibleメッセージで報告、kanban lifecycleは操作していない。

## Task 15-01-01 — real RED → GREEN

新規 `tests/test_word_first.py` の4 tracer + 3 help nodeを先行作成しcollection **7件/exit0**。固定CLI tuple期待 `apple\t2\nbanana\t1\n`、stderr空/exit0、正常実read1、入力bytes不変。help幅20/40/80で六意味/値なし/既定False/read0。

REDは同7nodeが **7 failed in 0.36s / exit1**。4件は存在しないflagによるCLI結果と固定期待のAssertionError、3件はhelpの新block不在のAssertionError。collection/import/fixture errorなし。JUnit target `test_word_first_help_contract[W18-columns-20]` をclassifierへ渡し実返却 **RED_EVIDENCE_OK / target_test_failed**。semanticAssessment: targetは実行され、新help blockの欠落を検出、設定/収集失敗ではない。

- RED原本: `.gsd/tdd-evidence/15-01/red-task1.stdout`, `.stderr`, `.meta.json`, `red.xml`, `red-record.json`。同directoryは `.gsd/tdd-evidence/.gitignore` の `*` とgit check-ignoreで無視確認。classifier実行: `node /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/gsd-core/bin/gsd-tools.cjs check tdd-red-evidence .gsd/tdd-evidence/15-01/red-record.json --raw` exit0。
- RED test commit `6b4d48b79b2b3ed17fbc2cc98070c0e8f217868a`。
- production: 完全名集合へflag追加/store_true/defaultFalse、help六意味、format_textだけkeyword-only word_first、直接pair整形と共通割合helper、mainはtextかつ指定時だけTrue。既定text/全JSONは旧呼出し形。旧test変更はhelp4 exact nodeだけ。
- Task1指定verify: **11 passed in 0.96s / exit0**、commit後feedback再実行 **11 passed in 1.16s / exit0**。
- GREEN commit `50715be2bb5c1e9a337d3e2a105c5273d44683ad`。不要なrefactorなし。

## Task 15-01-02 — test-only initial GREEN, wave gate incomplete

parser21 + existing_arguments28 = **49新node**を先行追加、collection exit0。値true/false/empty×text/json、値/help各順、prefix3種/help各順、後続filename、実 `-- -filename`、旧一意省略形、上下限完全名制約、parse→top→min-count→min-length→max-count→max-length→read優先順を固定。正常は実read1/input bytes不変、異常/helpはMock未呼出しをin-processで対応。task1実装で既に実現しており初回GREEN、RED捏造なし。

Task2指定verify（既存help-order/sort/exclude境界含む）は **67 passed in 3.30s / exit0**。test-only commit `198fa2dd88a114d05ac68af1ff2c8b3de6799309`。task2のwave全回帰「新回帰0」基準は下記で未達、task2/plan全完了とはしない。

## Actual run ledger (resume)

全runはroot cwd、/usr/bin/python3 3.12.15、指定PYTHONPATH、PYTHONDONTWRITEBYTECODE=1、TMPDIR scratch、PYTEST_ADDOPTS unset。各labelの原本 `.stdout/.stderr/.meta.json` は `.planning/tmp/phase15-evidence/`、REDのみ上記 `.gsd`。metaは実command/start/elapsed/exit/HEADを保存。JUnit/basetempは子へPYTEST_ADDOPTSとして継承していない。

| Label | Result | Wall seconds |
|---|---|---:|
| task1.collect | 7 collected / exit0 | 0.3127042679989245 |
| red-task1 | 7 failed / exit1 | 0.6211619199893903 |
| task1.green | 11 passed / exit0 | 1.2597267420060234 |
| task1.feedback | 11 passed / exit0 | 1.4774350249936106 |
| task2.collect | 49 collected / exit0 | 0.305351809001877 |
| task2.initial | 67 passed / exit0 | 3.5862749840016477 |
| post312.collect | 7962 collected / exit0 | 1.7866343299974687 |
| wave1-312 | 7934 passed / 28 failed / 10 subtests passed / exit1; pytest713.84s | 715.7140529899916 |
| exact-post312 | 7934 passed / 28 failed / 10 subtests passed / exit1; pytest712.91s | 718.8171518710005 |

wave1-312 command（実argvの出力先を明示、XML直接保存）:
`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-wave1-312" --junitxml=.planning/tmp/phase15-evidence/wave1-312.xml`

指定原形を改変せず別runで実行:
`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`

両fullは独立basetempでbackground実行しprocess_manage waitで実終了1を回収。実開始は04:29:17.377177Z / 04:29:39.728743Z。3.14 fullは未実行・未検証、3.12で代替成功を主張しない。

## External collection / JUnit / scope comparison

stdlib外部script `.planning/tmp/phase15-compare.py` の実解析出力 `.planning/tmp/phase15-evidence/wave1-comparison.json`:

- pre/post collection **7906→7962**、新56、旧欠落0、重複0。JUnit testcaseも同数、旧欠落0、重複0。
- pre failure1 → post failure28。**new_failure27、new_errors0、new_skips0**。既知traceability1だけではない。full green未達、新回帰0も未達。
- 新失敗: `test_reverse_compatibility[legacy-grammar-0]`〜`[legacy-grammar-22]` の23件、同 `[S29-columns-20/40/80]` の3件、`test_reverse_faults[M5]` の1件。
- usage23件はtests/test_reverse.py:160で `[--reverse]` だけを除く既存usage全文比較が新 `[--word-first]` tokenを許容しない。help3件は同:151の残余辞書完全一致が新blockを許容しない。M5は同:681の固定substring `, "--max-length", "--reverse"}` が集合への新名追加で消え、:613の注入前count(old)==1 assertionに失敗。これは意図した故障検出REDではない。
- `.planning/tmp/phase15-scope-check.py` 実行exit0: 既存test変更は許可4node以外0、reverse/formatter既存test不変、葉4sourceとformat_json/_format_percent source segment bytes不変。target3値/旧mutation/証拠検査は編集していない。git diff --check exit0。
- legacy子XML境界・旧fault25/30母集団の完了監査、15-03の外部監査は未実施。本planで既存incompleteを解決としない。

## New blocking-human checkpoint — not covered by prior I1

scopeは既存help4node以外の旧tests/test_reverse.py/tracer/mutation/証拠検査を変更禁止。今回の27件を既知1件へ混ぜたり、製品helpからflagを隠して通したりしない。node repairで禁止scopeへ拡張せず、修復attempt0で停止。公式execute-plan.md verification_failure_gate原文:

> Verification failed for Task [X]: [name]. Expected: [criteria]. Actual: [result]. Repair attempted: [summary of what was tried].
>
> Retry | Skip (mark incomplete) | Stop (investigate)

代入値: Task15-01-02「値付き・短縮形・helpの順序と既存構文を未読監視付きで固定する」。Expected: wave1前後失敗集合に新回帰0。Actual: 両3.12 fullとも28 failed/7934 passed/10 subtests、既知1+新27、exit1。Repair attempted: none（旧reverse比較・注入は明示変更禁止）。この新gateは未回答。先行既知1だけのI1質問を再提示するものではない。

PLAN15-02/03、phase verification/次phase/milestone、requirements/state/roadmap更新、kanban_complete/request_review、push/PR/mergeなし。REQ28〜32 FLAGGED、人受入、先行human_needed/unresolved/prohibitions/security/Nyquist保留は維持。新規stub/TODOなし、追加network/auth/file access境界なし。

## Retry continuation — I1 third answer, task15-01-02 only

2026-12-10T04:50:42Zにroot/branch/protected=false、Python3.12.15、Python3.14.9のpytest不在を再確認。framework-answers全92行を読み、第3回答 `Retry` と次のnotesを今回の限定許可として適用した。第1/第2回答も保持し、既知1件だけなら再質問しない。

> tests/test_reverse.py の usage・help の期待の文と、変異注入 M5 の期待を、--word-first が加わった今の文に合わせて直してください（この27件に必要な所だけ。確かめる中身を弱めない）。既知の1件（test_reverse_scenario_traceability）は直さずに残し、それ以外が通る事で先へ進めてください。

- 製品変更0。`tests/test_reverse.py`だけ15 additions/3 deletions。usageはreverse/word-first各tokenが1個存在することを検証して2tokenだけ除外、残り全文一致。helpは新word-first blockを存在確認・popし六意味/usage/値なし/%%禁止を検証、既存reverse意味/max-length/残余辞書全文一致/必須キーを保持。入力spy・tracer・既知失敗・他のmutation・証拠関数は不変。
- M5は新集合substringへ更新しreverseだけを除去、word-firstの完全名guardは保持。既存target `test_reverse_parser[S10---rev]` 不変。scratchの `phase15-retry-wave1-312/test_reverse_faults_M5_0/runs.json` と `baseline.xml/fault.xml/restored.xml` を外部解析し同targetのexit0/1/0、各1test、failure0/1/0、error/skip0、faultは `assert_reverse_no_read` 内の意図したAssertionErrorと確認。製品copy復元検証も既存機構で成功。
- 限定期待修正commit: `b68f9d31e6afc56c23dc2fab21dd9f2a344a1926`。前回の3task/TDD commitは全てHEAD祖先、再実装していない。root pin/exact attached branch/protected=false/SEQUENTIAL=true、個別stage/通常hooks/削除0。

### Retry real runs

rawは `.planning/tmp/phase15-evidence/{label}.stdout/.stderr/.meta.json`。interpreter/cwd/envは先行runnerと同じ、stderr全て空。順次実行、PYTEST_ADDOPTS unset。

| Label | Command | Actual / exit | Pytest seconds | Wall seconds |
|---|---|---|---:|---:|
| retry27-local | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider tests/test_reverse.py -k "legacy-grammar or S29-columns or M5"` | 30 passed, 1463 deselected / 0（新27と旧正常grammar3） | 4.24 | 11.666528654997819 |
| retry-exact312-complete | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q` | 7961 passed, 1 failed, 10 subtests passed / 1 | 662.25 | 666.408697966006 |
| retry-junit312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase15-retry-wave1-312" --junitxml=.planning/tmp/phase15-evidence/retry-junit312.xml` | 7961 passed, 1 failed, 10 subtests passed / 1 | 767.27 | 769.6151580669975 |
| retry-collect312 | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --collect-only -q -p no:cacheprovider` | 7962 collected / 0 | 1.22 | 2.2997419460007222 |

原形完走run開始05:01:33.853846Z、JUnit開始05:12:47.542220Z。先に原形fullをforeground timeout600で開始した試行はtool exit124で中断・結果未取得（pytest成功/失敗集合の証拠として不使用）。tracked backgroundで原形を再実行し実exit1を回収。wait窓180秒timeoutは試験中断ではない。

外部 `.planning/tmp/phase15-retry-audit.py` → `retry-comparison.json`: collection/JUnitはpre7906→post7962、旧欠落0/重複0、新56全成功。前後failure集合は `tests.test_reverse::test_reverse_scenario_traceability` だけで完全一致、new_failures/errors/skips=0。原形とJUnitの失敗集合も一致。既知旧spec不在は未修復・未skip・未xfail。AST監査で既存2関数内の許可help/usageとM5置換pairのみ変更、M5 target/他mutation/証拠検査は不変。最初の補助AST監査は同名help条件のsetup分岐を誤選択してassert停止し、監査だけを比較対象分岐へ訂正してPASS。製品/試験の追加修復はなし。

### Wave1 completion boundary (historical; wave2 follows below)

I1第3回答により旧scope禁止との限定衝突を明示解決。15-01は2/2 complete、新回帰0。full green未達・Python3.14はこの環境で確かめられない（未検証）、依存導入/再計画なし。前回28failed停止履歴は削除せず残す。REQ28〜32 FLAGGED、人受入・先行未確認・legacy最終監査/旧fault25対30母集団は未解除。親所有STATE/REQUIREMENTS/config/state.json/未追跡入力を編集/commitしない。15-02/03起動、requirements.mark-complete、phase.complete、kanban遷移、push/PR/mergeなし。stub/新規security surfaceなし。

