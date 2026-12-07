---
phase: "09"
slug: "r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count"
status: validated
nyquist_compliant: true
wave_0_complete: true
created: "2026-12-08"
---

# Phase 09 — Validation Strategy

> 元の計画段階の検証契約を保存し、2026-12-08の独立validate-phase監査をmergeした。下記の計画時点のpending_creation・未実行・draft維持という記述は履歴であり、現在の技術検証状態はfrontmatter、Per-Task Map、末尾の実監査記録を正とする。人の受入は宣言しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python 3.12.15 / pytest 9.0.3、Python 3.14.9 / pytest 9.2.0（09-RESEARCH.mdの実測） |
| Config file | pyproject.toml（既存dev依存pytest、専用設定なし） |
| Quick run command | 下記Q312/Q314＋各作業で追加した上限用試験。選択件数0は不合格 |
| Full suite command | 下記F312/F314 |
| Estimated runtime | 既存quick約3〜4秒、既存全suite約143〜174秒。追加後に再計測 |

実行場所はrepo root。TMPDIRはHermes scratchであることを確認する。全てbytecode/cacheを抑止し、一時物をscratchへ置く。

```bash
# Q312
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# Q314
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-quick" tests/test_aggregator.py tests/test_cli.py -k 'not wave_terminal and (aggregator or tracer or usage_errors or help_contract or pipeline or existing_grammar)'
# F312
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-312-full"
# F314
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase09-314-full"
```

失敗条件: 非0終了、選択0件、期待した対象の未実行、assert不一致。全suiteを30秒以内のfeedbackと偽らない。

## Sampling Rate

- 各作業コミット前: Q312/Q314と変更した上限用の短い対象群、非0や選択0を拒否。
- 各plan wave後: F312/F314、前後互換比較、該当する隔離故障検査。
- 最終gate: 両版全回帰、差分仕様全33シナリオの対応と指定7種類の誤実装検出・復元を照合。
- Max feedback latency: quick対象は30秒未満に分割。全suiteは別の長時間gate。

### WARNING — Nyquist 8b: 自動検証の待ち時間30秒超

severity: warning。09-01/09-02/09-03の各wave終端にある両Python全回帰gateは、30秒を超える既知の待ち時間リスクを持つ。根拠は `09-RESEARCH.md:293-300` の追加前実測で、Python 3.12は142.81秒（約143秒）、Python 3.14は173.72秒（約174秒）。今回は製品・試験を実行しておらず、追加後の実測や成功結果ではない。coverage欠落ではなく長時間gateの警告であり、待ち時間を低減済み・30秒未満とは表示しない。

短時間task feedbackと両版の全回帰gateを分離したまま、全回帰・必須ケースを削減・skip・timeout打切りせず維持する。実行担当は各waveの対応する `09-01-SUMMARY.md` / `09-02-SUMMARY.md` / `09-03-SUMMARY.md` に、Python版別の実経過時間・command・終了コード・JUnit/logの証拠pathを記録する。未実行なら未実行と記録し、追加前baselineを転用しない。30秒超の実態は引き続き警告として報告する。draft/nyquist_compliant:false等の監査待ち状態は変更しない。

## Per-Task Verification Map

PLANの実taskへ対応済み。全新nodeは `pending_creation`、各担当taskのRED/最初の試験追加で作成する。計画時にnodeが実行済みとは扱わない。下記selectorは各PLANの完全な両版commandへ対応する（既存init commandの実行ファイル・環境を再使用、変更は対象selectorとscratch証拠basenameだけ）。各runnable automatedは直後にfails_whenを持つ。shell層は全18 commandを実際にbash -nでexit0確認、将来nodeのbehavior実行は未検証。

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command selector（両版） | File Exists | Status |
|---|---|---|---|---|---|---|---|---|---|
| 09-01-01 | 09-01 | 1 | REQ-19, REQ-21 | T-09-03 | 非破壊・Noneコピー・一度計数・分母identity | unit/E2E/spy | test_max_count_contract / test_max_count_tracer + 既存3pipeline | 両test file・node実在 | green / COVERED |
| 09-01-02 | 09-01 | 1 | REQ-19, REQ-21 | T-09-01, T-09-02 | 全解析先行・原因付き桁数・入力未読 | subprocess/direct main | test_max_count_syntax / usage_errors / digit_limit / priority | tests/test_cli.py・node実在 | green / COVERED |
| 09-02-01 | 09-02 | 2 | REQ-20, REQ-21 | T-09-06 | 入力なしhelp・3幅・正しい意味 | subprocess/no-read | test_max_count_help_contract + 既存help | 同上 | green / COVERED |
| 09-02-02 | 09-02 | 2 | REQ-19, REQ-21 | T-09-04, T-09-05 | 分母6/7・選別順・空/入力失敗分離 | subprocess/spy | test_max_count_composition / empty / input_errors / pipeline | 同上 | green / COVERED |
| 09-03-01 | 09-03 | 3 | REQ-19, REQ-21 | T-09-07 | tracked旧版と同一条件比較・固定oracle・bytes不変 | real CLI differential | test_max_count_compatibility（quickはnot wave_terminal、全直積はfull） | 同上 | green / COVERED |
| 09-03-02 | 09-03 | 3 | REQ-21 | T-09-08, T-09-09 | 7種個別AssertionError/復元・隔離 | isolated mutation | test_max_count_mutations（全7param、両版） | 同上 | green / COVERED |

Wave gateは各PLANのprior_verify_commands完全再使用の両版full。EVIDENCEは09-01-01がTMPDIR内へ一度作成してSUMMARYへ残し、後続は同値を復元する。前wave XML/logは退避してから同じ継承basenameを再使用し、PYTEST_ADDOPTSへ証拠optionを入れない。全suiteは3437 passed/10 subtestsの追加前baseline（RESEARCHの実行結果）を持つが、planningでは再実行していない。

## Wave 0 Requirements

- [ ] tests/test_aggregator.pyに上限境界・None独立コピー・入力不変・空のRED試験を追加。
- [ ] tests/test_cli.pyに両形式と全33シナリオの対応を追加しREDを確認。
- [ ] 入力未読spy・有限桁数から生成する正負境界・比較baselineを用意。
- [ ] 指定7種類の誤実装を隔離repoで検出し、本体/作業木を汚さず復元する。
- 既存pytest基盤を再利用する。新パッケージ・専用設定・空stubだけの試験は不要。

## Manual-Only Verifications

全ての追加機能契約は自動検証可能。先行工程の人確認待ち、エラー/helpの理解、実利用成果の受入は別であり、本phaseの技術合格で解除しない。

## Validation Sign-Off

- [ ] 実taskと上記表の対応・全automated verifyとfails_whenを確認
- [ ] 連続3taskの無検証なし
- [ ] Wave0で全未実装試験参照を解消
- [ ] watchなし、0件成功なし、quickは30秒未満
- [ ] 両版で全suite、全シナリオ、故障検査の実証
- [ ] validate-phase監査後だけnyquist_compliantを更新

**Approval:** 技術Nyquist監査validated（2026-12-08）。人の受入・help/通知の理解・利用者成果はpending。

## Post-execution Nyquist verification — 2026-12-08

- State A: 既存VALIDATIONへmerge。全3 PLAN・全3 SUMMARY、canonical spec全33見出し、実装と上限試験を読み、6 task→REQ-19/20/21→実nodeを照合した。active verify:postのnyquist hook有効を公式`loop render-hooks verify:post --raw`で確認。
- nested delegateなし。指定gsd-nyquist-auditor personaを読み、依頼で許されたinline独立監査を実施。製品・試験を変更せず、coverage gapがないためworkflow Step 3→6（gap選択質問・gap修正は不要）。COVERED=REQ-19/20/21、PARTIAL=0、MISSING=0。
- 新しい独立実行: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$A/nyquist-temp" --junitxml="$A/nyquist.xml" tests/test_aggregator.py tests/test_cli.py -k 'max_count and not wave_terminal'` → **168 passed, 4043 deselected, 17.09s、exit0**。これは短い追加監査であり、全回帰の代替ではない。
- `A=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-posthooks-y079Ux`。独立`A/audit.py`→`A/audit.json`、exit0。自己報告JSONだけでなく未加工JUnitを直接解析し、wave3の両Pythonそれぞれ4265 testcase、failure/error/skipped=0、wave2全nodeの包含、全33 Scenarioの実node、D-19の単独JSON1件を確認。S01/S02はtracer内の2つの固定assertionをsourceでも確認。
- 省略互換648直積は各tupleで空・Unicode/casefold/tie入力を実行するsourceと両版実JUnitを照合。追加12失敗比較と4固定oracleも含む。新しい全直積/full再実行という主張ではなく、既存実行原本の独立監査。
- 7変異×両版のfault/restored XMLとruns.jsonを直接照合。全てfault exit1・指定targetのAssertionError・error/skip0、復元は同一command/node集合でexit0・failure/error/skip0。失敗数/復元数はM1=2/2、M2=2/2、M3=4/4、M4=2/2、M5=2/2、M6=16/16、M7=3/3（各版）。新しい168件runも全7変異を再実行した。
- 実full原本: `E/wave3/{312,314}-post-full.{xml,json,log}`、`E=/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase09-execute-5ZewYN`。実時間はpytest 218.68秒/297.73秒。**Nyquist 8b latency WARNINGと既了承G2「Proceed anyway」を維持**し、30秒未満へ改称しない。試験削減・skipなし。
- Wave0の4準備項目は実source/JUnitで全充足。Sign-Offの実task対応・各task自動検証・node実在・watch無し/0件成功無し・両版全suite/全Scenario/故障検出を確認。quick追加監査17.09秒。計画時の未チェック項目は履歴として保存する。
- REQ-19/20/21 FLAGGED、先行human_needed、prohibitions未確認、Phase06 low OPEN2は解除しない。技術nyquist_compliantは人の受入ではない。既存dirty REQUIREMENTS/config/state.json、承認仕様/要求/設計/PLAN、製品・試験は無変更。commit/phase.complete/Kanban操作なし。

## Canonical Scenario → task/node audit（全33、実行はpending）

S番号は `openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md` のScenario見出し順。結合PRDと全33見出しを実読で照合した。略記nodeは全て `tests/test_cli.py::test_max_count_` を前置する。S01〜31はREQ-19/21、S32はREQ-20/21、S33はREQ-21。新param IDはS番号を保持し、実行後SUMMARYで実JUnit nameへ照合する。helper単体は別途 `tests/test_aggregator.py::test_max_count_contract`。

| ID | Canonical Scenario | Task | pending_creation node / observable oracle |
|---|---|---|---|
| S01 | 上限一致と上限超過 | 09-01-01 | tracer: apple3除外、banana2/cherry1、両形式完全出力 |
| S02 | 綴り別でなく合算後に判定する | 09-01-01 | tracer: Apple apple BANANA/max1→banana1、両形式 |
| S03 | 省略時に頻出語を落とさない | 09-01-01, 09-03-01 | tracer/compatibility: b a a→text `2\ta\n1\tb\n`、JSON a2,b1と改行 |
| S04 | 既存オプションの省略時互換性 | 09-03-01 | compatibility: tracked追加前commitと全有効直積のstdout/stderr/exit完全一致 |
| S05 | 一意でも短縮形を拒否する | 09-01-02 | usage_errors: --max/--max-c含む全非完全prefix、分離/等号、read0/exit2 |
| S06 | 製品固有の上限値で拒否しない | 09-01-02 | syntax: int変換可能な10の100乗、上限省略と同じ語/回数 |
| S07 | 非整数と値欠落 | 09-01-02 | usage_errors: abc/1.5/末尾欠落、read0/stdout空/exit2 |
| S08 | ASCII数字と先頭ゼロ | 09-01-02 | syntax: apple apple banana、02と=02→apple2/banana1 |
| S09 | 非対応の整数表記 | 09-01-02 | usage_errors: 1_0,+2,２,先頭空白,末尾空白、各単一argv、分離/等号 |
| S10 | 重複時は最後の上限 | 09-01-02 | syntax: a3,b2,c1で2→5、全部残す |
| S11 | 範囲検査は最後の値のみ | 09-01-02 | syntax: a2,b1で0→2、両形式正常 |
| S12 | 最後の上限が不正 | 09-01-02 | usage_errors: 2→0、max条件1以上、read0/exit2 |
| S13 | 途中の解析失敗は救済しない | 09-01-02 | usage_errors/digit_limit: abc/1_0/正負桁数超過→2、先行欠落→後続option、末尾欠落全て失敗 |
| S14 | ゼロと負数は入力失敗より先に通知 | 09-01-02 | usage_errors: missing入力+0/-1/-01/-0、max範囲のみ、read0 |
| S15 | 実行環境の整数変換桁数上限を超える | 09-01-02 | digit_limit: sys.get_int_max_str_digitsの有限実値+1桁、正、対象名/原因、exit2 |
| S16 | 負数でも桁数超過を先に通知する | 09-01-02 | digit_limit: 同じ超過列の負、範囲でなくinteger conversion digit limit原因 |
| S17 | 既存の範囲エラーを優先する | 09-01-02 | priority: top0/min-count0/min-length0/max0→top条件1件のみ |
| S18 | 最小回数と最小長を最大回数より先に検査する | 09-01-02 | priority: min-count0/min-length0/max0→min-count、min-length0/max0→min-length |
| S19 | 最大回数の解析失敗は既存の範囲エラーより先 | 09-01-02 | priority: top0+max abcの両argv順とtop0+max欠落→max解析診断のみ |
| S20 | 既存引数の解析失敗も最大回数の範囲エラーより先 | 09-01-02 | priority: max0+min-count abc→min-count解析のみ |
| S21 | 回数の上下限を含む閉区間 | 09-02-02 | composition: a3/bb2/ccc1、min2/max2→bb2 |
| S22 | 上限が下限より小さい | 09-02-02 | composition/pipeline: min3/max2、有効入力read1、text0バイト/JSON[]改行/exit0 |
| S23 | 指定語と短い語も候補に戻さない | 09-02-02 | composition: a2/bb2/ccc2/dddd1、exclude BB/length2/min1/max2→ccc2,dddd1 |
| S24 | 高頻度語が上位枠を消費しない | 09-02-02 | composition: a3/z2/b2/c1、max2/top2→b2,z2 |
| S25 | 表示順で選択集合を変えない | 09-02-02 | composition: x4/z3/b2/a1、max3/top2/word→b2,z3、a選択なし |
| S26 | 件数不足を上限超過語で補わない | 09-02-02 | composition: apple2/banana1、max1/top省略→banana1のみ。別12語fixtureで既定10も照合 |
| S27 | 上限で外れた語も分母に含める | 09-02-02 | composition: apple3/banana2/cherry1、max2/top1/percent→banana2、text33.33%/JSON文字列33.33、分母6 |
| S28 | 指定語だけは分母から除く | 09-02-02 | composition: the2/apple3/banana2/c1/dddd1、exclude THE/max2/min2/length2/top1/word/percent→banana2/28.57、分母7 |
| S29 | 上限指定での両形式 | 09-02-02 | composition: apple2/banana1、max1→text `1\tbanana\n`、JSON banana1と改行 |
| S30 | 空になる各理由と割合 | 09-02-02 | empty: 4理由×割合2×形式2=16、text空/JSON[]改行、stderr空/exit0、仮行なし |
| S31 | 有効な上限でも入力エラーを隠さない | 09-02-02 | input_errors: missing/hello+不正UTF-8×両形式、max2有効、stdout空/stderr通知/exit1 |
| S32 | 入力なしのヘルプ | 09-02-01 | help_contract: 3幅、全意味要素、filename不要、stdout/exit0/read0 |
| S33 | 誤実装を検出できる試験 | 09-03-02 | mutations: M1〜M7別々のtarget AssertionError RED→同selector復元GREEN |
| D-19 | 依頼者追加のmax-count＋JSON受入例（既存33 Scenarioとは別の1ケース） | 09-02-02 | composition[D-19-json]: 入力 `x x y`、`--max-count 1 --format json` → stdout厳密に `[{"word": "y", "count": 1}]\n` の1行、stderr空・終了0。既存両版composition commandで実行、未実行/skip/不一致は不合格。pending_creation |

## Seven-fault audit

| ID | Exact behavioral fault | Source in disposable copy | Detection target | Restore contract |
|---|---|---|---|---|
| M1 | 包含一致語を除く | aggregator.py filter_max_count | tracer S01 | 同target exit0 |
| M2 | top後に上限除外 | __main__.py max/top配線 | composition S24 | 同target exit0 |
| M3 | 上限後分母 | __main__.py total_count | composition S27/S28 | 同target exit0 |
| M4 | word順候補からtop | __main__.py pairs選択 | composition S25 | 同target exit0 |
| M5 | 省略時有限上限1 | __main__.py max_count default | compatibility S03固定oracle param | 同target exit0 |
| M6 | 桁数原因を通常の型不正だけへ | __main__.py max_count_integer | digit_limit S15/S16 | 同target exit0 |
| M7 | helpから上限なし説明を落とす | __main__.py max help、default: none保持 | help_contract S32 | 同target exit0 |

全faultはexit1・指定target failureあり・AssertionError・errorなし、復元はexit0/failureなし/errorなし/skipなし。既存mutation harnessや実treeを書換えない。固定anchorの一意性はexecutorが実sourceで検査する。planning時のgrep/count gateではなく将来の隔離変異preconditionであり、HEAD countを捏造しない。

## Multi-source audit（GOAL / REQ / RESEARCH / CONTEXT）

| SOURCE | ID | Item | Task(s) | Status |
|---|---|---|---|---|
| GOAL | Phase09 | --max-countの包含上限、省略互換、1未満の分かる通知、Phase08依存維持 | 09-01-01/02, 09-03-01 | COVERED |
| REQ | REQ-19 / FR-201 | 上限と既存条件併用、両形式・空・入力失敗 | 09-01-01/02, 09-02-02, 09-03-01 | COVERED |
| REQ | REQ-20 / FR-202 | help全意味・入力不要 | 09-02-01 | COVERED |
| REQ | REQ-21 / FR-203 | pure/CLI/spy、全33、7故障、両版回帰 | 全6task、最終責任09-03-02 | COVERED |
| RESEARCH | R01 | Responsibility Map: pure core / imperative shell / unchanged formatter、依存方向 | 09-01-01, 09-02-02 | COVERED |
| RESEARCH | R02 | Noneは新Counter、空もコピー、再正規化なし | 09-01-01 | COVERED |
| RESEARCH | R03 | _get_option_tuplesの局所拡張、既存省略と除外hook保持 | 09-01-01/02, 09-03-01 | COVERED |
| RESEARCH | R04 | 各重複の型変換と最後値の範囲を分離、全解析先行・4範囲順 | 09-01-02 | COVERED |
| RESEARCH | R05 | 単純ascii_integer流用で桁数原因喪失、専用境界で原因保持 | 09-01-02 | COVERED |
| RESEARCH | R06 | 旧3identity spyへmax段階、内容/identity/一度計数/分母保持 | 09-01-01, 09-02-02 | COVERED |
| RESEARCH | R07 | top前上限・top後sort・除外後かつ全選別前分母 | 09-01-01, 09-02-02 | COVERED |
| RESEARCH | R08 | 既存共通formatter/half-up/JSON構造/空結果と入力失敗保持 | 09-02-02, 09-03-01 | COVERED |
| RESEARCH | R09 | 実runtime有限桁数、正負、同sys.executable、固定値/解除しない | 09-01-02 | COVERED |
| RESEARCH | R10 | help/no-read、全33シナリオ固定oracle、既存pytest/fixture再使用 | 09-01-01/02, 09-02-01/02, 09-03-01/02 | COVERED |
| RESEARCH | R11 | 7故障は隔離コピーでAssertionErrorと復元、起動障害不採用 | 09-03-02 | COVERED |
| RESEARCH | R12 | quick/full分離、全suite30秒超、両版baselineを新機能成功と混同しない | 全PLAN verification | COVERED |
| RESEARCH | R13 | ASVS1/high、入力検査/read順/非破壊・分母完全性、installなし | T-09-01〜09、T-09-SC | COVERED |
| RESEARCH | R14 | 既存human_needed/flags/low OPEN2保持、STATE/board不変更 | 全PLAN success_criteria、09-03 human-check | COVERED |
| CONTEXT | D-01 | 正規化後包含・省略None・互換 | 09-01-01, 09-03-01 | COVERED |
| CONTEXT | D-02 | 完全名/等号のみ、既存省略保持 | 09-01-01/02 | COVERED |
| CONTEXT | D-03 | ASCII全一致/先頭ゼロ/1以上/独自上限なし/環境制限維持 | 09-01-02 | COVERED |
| CONTEXT | D-04 | 重複全解析・最後値範囲、途中失敗非救済 | 09-01-02 | COVERED |
| CONTEXT | D-05 | 全解析→top/min-count/min-length/max-count→read、原因通知 | 09-01-02 | COVERED |
| CONTEXT | D-06 | 全条件AND/逆転正常空/既定10/非補充 | 09-01-01, 09-02-02 | COVERED |
| CONTEXT | D-07 | 一度計数/除外/total分岐/min/max/length/top/sort/formatter | 09-01-01, 09-02-02 | COVERED |
| CONTEXT | D-08 | 除外後全選別前分母・既存half-up/text/JSON | 09-02-02 | COVERED |
| CONTEXT | D-09 | 両形式/空/入力失敗のstream・exit | 09-01-01, 09-02-02 | COVERED |
| CONTEXT | D-10 | help全意味・入力不要 | 09-02-01 | COVERED |
| CONTEXT | D-11 | exact filter_max_count signature/新Counter/None/非破壊 | 09-01-01 | COVERED |
| CONTEXT | D-12 | CLI単独責務・葉非依存・同pairs/別total・formatter不変更 | 09-01-01, 09-02-02 | COVERED |
| CONTEXT | D-13 | pure/CLI全Scenario/実桁数/具体oracle | 全6task | COVERED |
| CONTEXT | D-14 | 7故障・既存併走・人受入区別 | 09-03-01/02 + 全wave full | COVERED |
| CONTEXT | D-15 | apple/banana/cherry、casefold、b a a | 09-01-01, 09-03-01 | COVERED |
| CONTEXT | D-16 | 上下限/除外長さの正本例 | 09-02-02 | COVERED |
| CONTEXT | D-17 | 上限前top禁止/選択後wordの正本例 | 09-02-02 | COVERED |
| CONTEXT | D-18 | 33.33/28.57と分母6/7の正本例 | 09-02-02 | COVERED |
| CONTEXT | D-19 | x x y / max1 / JSON → y1と末尾改行、stderr空・終了0の試験を1ケースだけ追加し、その他は不変更 | 09-02-02（composition[D-19-json]、両版の既存command） | COVERED |

差分RULE-201〜206はD-01/03/06/07/08、AD-201〜204はD-11/07/12/02〜05/10/13/14に対応し上表で全件COVERED。親AD-1〜10は変更しない。Deferredは最大長/新sort/除外照合/形式/正規化/外部入力/DB/cache/auth/依存追加/配布性能/出力書込保証/不正内部入力保証の全てを除外し、欠落扱いにしない。裁量は新helper名・maximum_filtered_counts・既存testファイル内配置を選択した。

## Specless fallback / prohibition audit

09-SPEC.mdのEdge Coverage/Prohibitionsはsupplied=false、fallback toggle absent→true。外部OpenSpecは読み取り専用の強いcanonical sourceであり、存在しない09-SPECの節を創作/上書きしない。

| Requirement | Deterministic edge report | Authored destination / real canonical scenarios |
|---|---|---|
| REQ-19 | category unclassified; status unresolved; verification/resolution/reason null; probe unclassified — review manually | 09-01 contextのFLAGGED、S01〜31/S04互換 |
| REQ-20 | 同じ未分類・未解決 | 09-02 contextのFLAGGED、S32 help |
| REQ-21 | 同じ未分類・未解決 | 09-03 contextのFLAGGED、S33/全33・7故障 |

edge coverageはapplicable3/resolved0/unresolved3/unclassified3、byVerification explicit0/backstop0を維持。resolved edgeを新たに作っていないためtruthへのlift0、flagged3、no-silent-drop 3=0+3。これらを製品方針の新たな承認質問にはしない。

### Prohibition Stage1 recall → Stage2 precision

各要求に対するadversarial recallを行った。以下はraw候補と処分であり、新たな仕様命令ではない。C=通常correctness/hygieneとしてDROP、K=canonへbreadcrumbしてDROP、T=製品固有のtransparencyとしてKEEP。

| Req | 約10 raw candidates | Precision |
|---|---|---|
| REQ-19 | 境界逆転、top後除外、上限後分母、casefold再解釈、None有限化、入力破壊、黙った外部送信、OS権限迂回、結果を意味的重要性と称する、候補不足の補充 | 最初5と補充はC。入力破壊は明示済み境界のC。外部送信/OS権限はprivacy/security canon K。意味的重要性はsourceに意味分析要求がなく新倫理要件を作るためDROP |
| REQ-20 | 引数名欠落、一致説明欠落、上限なし欠落、既定誤記、filename必須help、狭幅分割、他option説明破壊、読込副作用、helpへ秘密を出す、説明要素成功を人理解と称する | 最初8はC。秘密はcanon K。最後はTだがREQ-21の受入誤称と同じintentへ統合 |
| REQ-21 | 空stubだけ成功、全Scenario未実行、0件成功、起動障害を検出扱い、復元欠落、両版の片方未実行、期待値を実装で生成、既存試験skip、ログに個人本文を保存、機能成功を人受入/利用者成果と称する | 最初8はC。個人本文保存はprivacy canon K。最後はTとしてKEEP |

Canon breadcrumb: privacy/秘密/OS権限迂回は `/gsd-secure-phase` の対象へ参照し、ここでbespoke prohibitionを新設しない。Web用eslintやauth/DB対策を本Python CLIへ創作しない。

重複統合後に残るbespoke intentは1件だけ。純粋ローカルutilityの通常correctnessをvaluesへ格上げして2〜3件を捏造しない。sourceが明示する技術成功・人の受入・利用者成果の区別を1件に保つ。

実installed `bin/lib/probe-core.cjs::projectProhibitions` にdescriptor-less item（status unresolved、verification/resolution/reason null）を渡した実結果は `[{statement: 機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。, status: unresolved}]`。09-03 must_haves.prohibitionsにそのまま配置。serializerはnull verificationを省略する。dispositionForProhibition実結果はstatus unverified / flagged true / tier null。descriptorは追加しない。prohibition no-silent-dropは1=authored1+flagged-only0（authored item自身は下流flagged）。

## Planning gates / grounding / reachability

- Mandatory initial CONTEXT、installed full plannerと指定全references、全4contributionをarray順（api-coverage→assumption-delta→schema-gate→security）で読み実行。research/pattern-mapperは既に完了した成果を読み直し、重複実行しない。
- API detectorはactive bin/lib/api-coverage.cjsへPhase09 ROADMAP section+全PLANをstdinで入力し `detected:false, signals:[]`、exit1。skippedではないためcheckpoint不要。外部API matrixを創作しない。
- assumption-delta scan09はdetected:false/signals空。noun decisionや追加承認質問を創作しない。schema scanはROADMAP+CONTEXT+RESEARCH+PLANの指定ORM path match0、DB push不要。
- securityはASVS1/high、T-09-01〜09をphase内一意、各PLANに予約T-09-SC。installはscope外で実行しない。
- history digestから08（明示依存・両版試験/証拠）、07（除外parser/非分割help）、04（数値境界/未読）を選び3 SUMMARYを全読した。Phase08の両版修正と既存人受入待ちは保持。mapは指定path不在、graphify disabled、global learnings設定未有効なので注入なし。
- git ls-filesで既存の製品/test/pyproject/CONTEXT/RESEARCH/VALIDATION/ROADMAP/REQUIREMENTS/STATE/親とfeature PRD/architecture/差分spec/選択SUMMARYをtracked確認、git submodule status空。参照ソースはtracked正本だけ。09-PATTERNS.mdと結合PRDは初期未追跡だったため本セッションで読んだcontextではあるがexecutorのsource-of-truth includeにはせず、同じ内容をtracked実ソース/feature PRD/spec/architectureで確認した。未追跡ファイルを勝手にstageしない。
- Reachability: --max-count→build_parser.max_count→main→filter_max_count→filter_by_length→top_words→共通formatter→stdout。新helperはCLI importとunit、CLIはrun_cli+main、各test artifactは明示pytest node/全suiteから到達。dead新pathなし。
- Constraint Analysis: 最も危険な桁数原因/解析優先順は09-01-02へ前倒し。Pre-mortemの3失敗（既存identity破壊、桁数原因喪失、共通誤oracleで偽合格）は3spy更新・専用変換/実有限桁数・固定oracle+7変異で対処。
- MECE: featureの最終done責任はREQ-19=09-01-02+09-02-02+09-03-01、REQ-20=09-02-01、REQ-21=09-03-02。部分実装/検査の重複を明示しshared testsは全て順次wave、非ファイル可変資源writerなし。
- Reversibility: 公開flag/APIはone-wayだがD-02/D-11で既決、再質問なし。他はreversible。official structure validatorの09-01 warning1はこの既決例外を自動認識できない注意であり、未承認doorではない。
- 全3PLANはfrontmatter schema plan valid=true、verify.plan-structure valid=true/exit0、各2tasks、closing output tag・write-continue無しを機械確認した。全18 automatedの直後fails_whenとbash-n exit0。新nodeは全て担当taskでpending_creation、実行済み主張なし。grep/count acceptance gateを作っていないためHEAD baseline記法の対象なし。
- 既存3437 baseline全suiteはresearchから継承しplanningでは再実行しない。新製品/testは未変更。nyquist_compliant:false / wave_0_complete:false / status:draft / Approval:pendingは実行後監査まで維持。

## Validation Audit 2026-12-07

| Metric | Count |
|---|---|
| Gaps found | 0 |
| Resolved | 0 |
| Escalated | 0 |
