# Phase12 — Multi-source coverage / probe audit

## Scope and provenance

計画のみ。standard / granularity standard / TRACER_MODE=true / REVERSIBILITY_GATES=true / MVP_MODE=false / WALKING_SKELETON=false / CHUNKED=false / tdd_mode=false。既存パターンと研究でdiscovery Level0を充足。変更対象は既存trackedなwordfreq/aggregator.py、wordfreq/__main__.py、tests/test_aggregator.py、tests/test_cli.pyだけ。git ls-filesで全て確認済み。tokenizer/sources/formatters/pyprojectはtracked参照のみ。新製品ファイル、ORM、外部API、frontend、AI integration、installなし。graphify statusはdisabled:true、agent-skills gsd-planner --skills-onlyは空。

入力の統合PRDとPATTERNSは開始時untrackedの提供資料であり、既存sourceの編集先ではない。この計画commitへ混入させない。ROADMAP/REQUIREMENTS/config/state.jsonの開始時dirtyも保持しcommitしない。STATE/board進行・枝作成/切替・push/PRなし。ROADMAPのplan count/annotation更新は既存他者dirtyを所有しないため親orchestratorに委ねる。

## Dependency graph / estimates

| Task | Needs | Creates | Checkpoint | Plan / Wave |
|---|---|---|---|---|
| 12-01-01 | Phase9 tracked CLI/core/test patterns | E2E maximum-length/API・既存spy/mutation移行 | none | 12-01 / 1 |
| 12-01-02 | 12-01-01の登録/配線 | action限定hook・全整数/優先順 | none | 12-01 / 1 |
| 12-02-01 | 12-01と両版full | help6意味/順序 | none; 人明瞭性pending | 12-02 / 2 |
| 12-02-02 | 12-02-01 tracer再確認 | 全AND/表示/割合/空/失敗oracle | none | 12-02 / 2 |
| 12-03-01 | 12-02と両版full、固定Git object | 固定省略互換 | none | 12-03 / 3 |
| 12-03-02 | 12-03-01 tracer再確認 | 8故障/復元と31シナリオ証拠 | none; 人受入pending | 12-03 / 3 |

shared CLI/testによりwave1→2→3の直列。各plan2 tasks、各plan先頭tracer。見積rawは読み取り対象+変更+検証出力から38000/29000/32000 tokens。estimate-calibration実出力factor=1、sample_count=0、confidence=low、applied=falseで補正なし。永続移行・公開破壊の新one-way決定なし。各taskにreversibleと理由あり、one-wayが新発見された場合action前blocking-human checkpoint:decisionを置く。

制約分析: 3.12で空白区切り-1_0が値へ届かない点は12-01-02、既存identity/anchor破損は12-01-01で先に扱う。premortem対策は一意anchor/AssertionError復元、最大長限定pending復元、固定hash別fixture。製品を壊してREDを作らず既実現behaviorの初回GREENを識別する。

## Multi-source audit

| SOURCE | ID | Feature / constraint | Plan / task | Status |
|---|---|---|---|---|
| GOAL | Phase12 | casefold後コードポイント包含最大長、既存結果維持 | 12-01-01/02,12-02-02,12-03-01 | COVERED |
| REQ | REQ-22 / FR-301 | 最大長指定 | 12-01,12-02,12-03 | COVERED |
| REQ | REQ-23 / FR-302 | help | 12-02-01,12-03-02 | COVERED |
| REQ | REQ-24 / FR-303 | 全シナリオ/互換/故障 | 全6 tasks | COVERED |
| REQ | RULE-301 / AD-301 | Unicode長・非破壊Counter・None | 12-01-01 | COVERED |
| REQ | RULE-302 / AD-302 | top前選別、sort後置 | 12-01-01,12-02-02 | COVERED |
| REQ | RULE-303 / AD-302 | 除外後分母を維持 | 12-01-01,12-02-02 | COVERED |
| REQ | AD-303 | 最大長だけのparser/help | 12-01-02,12-02-01 | COVERED |
| REQ | AD-304 | 独立oracle/版差/全回帰/人境界 | 全6 tasks | COVERED |
| RESEARCH | R01 | existing CLI→leaf責務/共通pairs、親AD-1〜11 | 12-01-01,12-02-02 | COVERED |
| RESEARCH | R02 | local pending・親分類先行・finally復元・等号漏れ防止 | 12-01-02 | COVERED |
| RESEARCH | R03 | identity3群・M2/M4/word-firstの同時移行 | 12-01-01 | COVERED |
| RESEARCH | R04 | 0/-1と-1_0の両版・help順序・桁数制限 | 12-01-02,12-02-01 | COVERED |
| RESEARCH | R05 | baseline01868c4398b998b50a87d174fffe99bd16ca996e、旧hash維持 | 12-03-01 | COVERED |
| RESEARCH | R06 | exact runners・quick30秒目標/新時間unknown・full250/341秒WARNING | 各plan全task/wave verification | COVERED |
| RESEARCH | R07 | 全31 Scenario/8故障・一意anchor/JUnit/同node復元 | 12-03-02 + 下表 | COVERED |
| RESEARCH | R08 | ASVS L1/high blocking・新依存なし・input read only | 全plan threat_model、VALIDATION threat map | COVERED |
| RESEARCH | R09 | human_needed/low OPEN2/未分類・禁止flag保持 | 全plan assumptions/prohibitions/success | COVERED |
| CONTEXT | D-01 | 正規化後len<=N、NFC等なし | 12-01-01 behavior/action/truths | COVERED |
| CONTEXT | D-02 | None新Counterと省略互換 | 12-01-01,12-03-01 action/truths | COVERED |
| CONTEXT | D-03 | 完全名、既存省略形/文法維持 | 12-01-01/02 action | COVERED |
| CONTEXT | D-04 | int全表記/反復/-1_0 | 12-01-02 behavior/action | COVERED |
| CONTEXT | D-05 | 下限順/help順/read0 | 12-01-02,12-02-01 action/truths | COVERED |
| CONTEXT | D-06 | common pipeline/AND/top/sort | 12-01-01,12-02-02 action | COVERED |
| CONTEXT | D-07 | 分母/half-up/空/失敗 | 12-02-02 behavior/action/truths | COVERED |
| CONTEXT | D-08 | help6意味/入力不要 | 12-02-01 behavior/action | COVERED |
| CONTEXT | D-09 | 全Scenario/独立照合/両版 | 全tasks、12-03-02 audit | COVERED |
| CONTEXT | D-10 | 旧試験移行/8故障/削除禁止 | 12-01-01,12-03-02 action | COVERED |
| CONTEXT | D-11 | 親AD/境界/flag維持 | 全plan action/success/prohibitions | COVERED |

除外はCONTEXT Deferredのみ（書記素/追加正規化/語分割、他filter/入力/形式、性能/配布/CI、stdout追加保証/API防御、親製品文書更新）。要求された最大長/help/testsの延期なし。

## 全31 Scenario → task / planned node / fixed oracle

S番号はRESEARCH台帳であり正本の既存IDではない。以下CLI nodeはtests/test_cli.py::test_max_length_を前置。正常はstderr空/exit0、不正引数はstdout空/exit2、入力失敗はstdout空/exit1を必ずassert。text/JSONの両形式、正確な末尾改行、JSON順/escape/型まで検証する。実行前のplanned nodeであり未実行。

| ID | 正本Scenario名 | Task | Planned node / ID | Oracle |
|---|---|---|---|---|
| S01 | 境界一致と超過 | 12-01-01 | tracer[S01-*] | a bb ccc bb/max2→bb2,a1、両指定形式 |
| S02 | casefold後の長さを用いる | 12-01-01 | tracer[S02-*] | ß s SS/max1→s1のみ |
| S03 | 既存の字句境界を維持する | 12-01-01 | tracer[S03-*] | é e\u0301/max1→e1,é1、合成なし |
| S04 | 長い語も省略時には残る | 12-03-01 | compatibility[S04-*] | longword2,a1、text/JSON固定 |
| S05 | 既存の組合せを保持する | 12-03-01 | compatibility[wave_terminal-S05-*] | 固定旧新1944 tuples、各空/Unicode比較 |
| S06 | 一意な短縮形も拒否する | 12-01-02 | parser[S06-*] | --max-l/--max-len=2/--max拒否・read0 |
| S07 | 既存の省略形を保持する | 12-01-02 | parser[S07-*] | a a b/既存短縮+max1→a2/66.67 JSON |
| S08 | 既存の完全名限定と引数終端 | 12-01-02 | parser[S08-*] | min-c/max-c/min-l拒否、終端-filename/pear1 |
| S09 | 最小長と同じ整数表記 | 12-01-02 | parser[S09-*] | ２/' 2 '/+2/0_2→a1,bb1 |
| S10 | 最後の値を採用する | 12-01-02 | parser[S10-*] | 0→2成功/a1,bb1 |
| S11 | 途中の解析失敗は救済しない | 12-01-02 | parser[S11-*] | abc→2/2.5/2e0/0x2/欠落→解析2/read0 |
| S12 | 符号と下線を含む途中の値を両版で受理する | 12-01-02 | parser[S12-*] | -1_0両形式→2成功、両版 |
| S13 | 符号と下線を含む最後の値を両版で下限検査する | 12-01-02 | parser[S13-*] | 最後-1_0両形式→正確下限/read0、両版 |
| S14 | 実行環境の整数変換上限 | 12-01-02 | digit_limit[S14-*] | 実有限limit+1→解析2/Tracebackなし/設定不変 |
| S15 | ゼロと負数は正常な空結果ではない | 12-01-02 | validation[S15-*] | 0/-1×有効/不存在file→下限/read0 |
| S16 | 最後の値が下限違反 | 12-01-02 | validation[S16-*] | 2→0→最大長下限 |
| S17 | 既存の複合エラー順を維持する | 12-01-02 | validation[S17-*] | max-count0先、top0+abcは解析先 |
| S18 | 全条件の共通部分 | 12-02-02 | composition[S18-*] | 全AND→cc2,ddd2のみ |
| S19 | 有効な長さの逆転 | 12-02-02 | composition[S19-*] | min3/max2→空text/[]改行、read1 |
| S20 | 長い高頻度語が枠を消費しない | 12-02-02 | composition[S20-*] | long3,z2,b2,a1→b2,z2 |
| S21 | 表示順で選択対象を変えない | 12-02-02 | composition[S21-*] | long4,z3,b2,a1→b2,z3、aなし |
| S22 | 長さで除いた語も分母に含める | 12-02-02 | composition[S22-*] | 除外THE/分母6→bb2/33.33、両形式 |
| S23 | 通常の両形式 | 12-02-02 | composition[S23-*] | a bb bb ccc/max2→bb2,a1 |
| S24 | 空結果の各理由 | 12-02-02 | empty[S24-*] | 空5理由×2形式×percent有無=20条件 |
| S25 | 入力失敗を空結果で隠さない | 12-02-02 | input_errors[S25-*] | 逆転でも不存在/不正UTF8×2形式×percent=8条件 |
| S26 | 入力なしで説明を見る | 12-02-01 | help_contract[S26-*] | 6意味/幅20,40,80/既存help/read0 |
| S27 | helpは下限違反より優先する | 12-02-01 | help_order[S27-*] | helpとmax0両順序→help0、両版 |
| S28 | helpと整数解析失敗は処理順による | 12-02-01 | help_order[S28-*] | help→abc=0、abc→help=2、両版/read0 |
| S29 | helpと値欠落は処理順による | 12-02-01 | help_order[S29-*] | help→欠落=0、欠落→help=2、両版/read0 |
| S30 | 下限検査を両Python版で確認する | 12-01-02 | validation[S30-*] | 0/-1明示、両版、値欠落代用禁止 |
| S31 | 振る舞いの誤りを検出する | 12-03-02 | mutations[M1..M8] | 8種AssertionError/同node復元、実bytes不変 |

## Spec-less fallback / assumptions（全件flagged）

phase SPEC pathはabsent。spec-sectionによるedges/prohibitionsのsupplied:falseを親から受領。変更OpenSpecの存在をphase SPECの構造化sectionと同一視しない。fallbackはdefault enabled、disabled noteなし。

以下は受領した実edge-probe JSONをそのまま保持し、unclassified3件をauto-resolved/backstopへ変換しない。独立の具体仕様oracleがあることは分類解消ではない。

```json
{"items":[{"requirement_id":"REQ-22","category":"unclassified","status":"unresolved","verification":null,"resolution":null,"reason":null,"probe":"unclassified — review manually"},{"requirement_id":"REQ-23","category":"unclassified","status":"unresolved","verification":null,"resolution":null,"reason":null,"probe":"unclassified — review manually"},{"requirement_id":"REQ-24","category":"unclassified","status":"unresolved","verification":null,"resolution":null,"reason":null,"probe":"unclassified — review manually"}],"coverage":{"applicable":3,"resolved":0,"unresolved":3,"unclassified":3,"byVerification":{"explicit":0,"backstop":0}}}
```

- REQ-22: unclassified/unresolved、verification/resolution/reason=null、flagged:true、probe=unclassified — review manually。人確認未実施。
- REQ-23: unclassified/unresolved、verification/resolution/reason=null、flagged:true、probe=unclassified — review manually。人確認未実施。
- REQ-24: unclassified/unresolved、verification/resolution/reason=null、flagged:true、probe=unclassified — review manually。人確認未実施。

no-silent-drop equality: probe3 = must_havesへ解決済みlift0 + flagged assumptions3。truthsの通常仕様oracleとprobe結果を混同しない。

## Prohibition recall → precision → serializer

Stage1では各REQに対して「作者が望まないものへ黙って変わるなら何か」を検討した。

| Req | raw candidates（約10件ずつ） | Stage2 |
|---|---|---|
| REQ-22 | 入力改変、Counter破壊、NFC合流、書記素化、有限既定、top後選別、分母縮小、外部送信、独自認証、結果を成果実証と誤称 | 最初7件は通常正確性としてDROP、外部送信/認証はcanonへDROP、成果誤称はtransparency KEEP |
| REQ-23 | flag欠落、意味欠落、token分割、既存help削除、help時read、順序違反、整数制限解除、架空承認、利用者成果の誤称、人確認の代理承認 | 最初6件は通常正確性DROP、制限解除はcanonへDROP、最後3件は同じtransparency intentへ統合KEEP |
| REQ-24 | 試験削除、skip、弱い期待値、自己oracle、anchor未発見、子起動失敗を検出扱い、復元なし、環境変更、試験成功を人承認と表示、利用成果捏造 | 最初7件は通常正確性/証拠hygiene DROP、環境変更はscope/security gate、最後2件はtransparency KEEPへ統合 |

Canon breadcrumb: input validation/巨大整数DoS/ネットワーク流出・認証等の一般セキュリティはASVS L1 threat_modelと/gsd-secure-phaseの所有であり新prohibitionとしてmintしない。

KEEPは既存から継承する同一transparency intent 1件: 「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」。projectProhibitionsを実際に呼び、返却されたstatement/status:unresolvedを全planのmust_haves.prohibitionsへそのまま投影した。verification:nullはserializerが省略、check_*なし。下流dispositionはunverified/flaggedであり合格truthではない。新しい未配線checkを捏造せずauto-dismissもしない。継承Phase06禁止2/07禁止3/09禁止1と各unknown flagは親記録のまま参照し、重複を新たな閉鎖/承認にしない。

## Contributions

loop render-hooks plan:pre --rawの全planner contributionsを読了: API coverage、assumption-delta、schema-gate、security。assumption-delta scan 12の実結果detected:false/signals:[]、skippedではなくnegativeのためcheckpointなし。lockedな最大長追加を新identityモデルの選択へ変換しない。

schema-gate対象ORM path（Payload/Prisma/Drizzle/Supabase/TypeORM）は実scope/CONTEXT/RESEARCH/全plan変更先に0。local PythonのみでDB push taskなし。intel inactive、frontend/AI integrationの実phase keywordsなし、AI/UI specsなし。

API detectorを実PLAN body3件+query roadmap.get-phase 12 --pick sectionの実scopeで実行した。返却はexit1、{"detected":false,"signals":[]}（skippedなし）。これは本当のnegativeでありmatrix/COVERAGE.mdは不要。schemaHits=[]、assumption-deltaもdetected:false/signals:[]。外部APIのcapabilityを捏造しない。

## Planning-only validation results

- 全3planのfrontmatter.validate --schema plan: valid:true、missing/invalidValue空。
- 全3planのverify.plan-structure: valid:true、errors/warnings空、各task_count=2。
- 26 automated commandを実際にbash -nへstdinとして渡しexit0。これはshell構文だけの証拠であり未存在の新試験の実行証明ではない。各command直後のfails_whenはcheck verify-failure-directionsで26件status:ok、blocker0/warning0。
- check verify-command-pathsはPythonの26commandをstatus:not_applicable、blocker0/warning0と返した。ターゲット実行可能性の証明ではない。既存変更先4fileはgit ls-filesでtracked、新selectorは各task先頭で作成する。
- requirements frontmatterのunionにREQ-22/23/24、FR-301/302/303、RULE-301/302/303、AD-301〜304、S01〜S31全てがあり、SOURCE-AUDITのScenario行31件・重複0、phase固有脅威9件・重複0を機械確認。
- compatibility直積は1944 tuples/3888入力比較、empty20/input errors8をスクリプトで計数。新テスト件数・実時間・成功を計画時に捏造しない。
- decision-coverage queryはpassed:true/skipped:true、reason=workflow.context_coverage_gate is false、total0/covered0。これを11決定合格と解釈せず、上記D-01〜D-11 action/truth対応表で独立に全11を監査した。設定変更なし。
- 各PLAN末尾は</output>、write-continue sentinelなし。製品/試験の実行・変更は行っていない。git diff --exit-code -- wordfreq tests pyproject.tomlはexit0、git diff --checkもexit0、固定baseline objectはcommitと再確認。

## Carry-forward / WARNING

先行human_needed、unclassified/unresolved/null/flagged、unverified/flagged、T-06-04/T-06-07 low OPEN2を保持。No accepted risksを勝手にacceptへ変えない。新highは各plan mitigationsで対応を予定するが、計画を実装済みsecurity合格と呼ばない。

latency WARNING（Dimension 8b／Phase12固有例外承認済み）: full baselineはPython3.12で250.16秒、Python3.14で341.53秒。`.argonauts-line/framework-answers.json` のG2第2エントリ choice="1" と追記に基づき、依頼の確認に両版全回帰が必要との理由で30秒待時間目標の例外を人が承認。各wave終端の両版全回帰・全task/commandとD-01〜D-11/REQ-22〜24/S01〜S31を維持し、新planなし。quickは30秒目標、新設selector/追加直積時間は未測定。実装時に両版各commandを測定し、quick超過時はparam/故障へ分割して全件保持、重い直積は終端fullで全件実行する。Phase09のProceed anywayは流用しない。承認原文は12-VALIDATION.md。nyquist_compliant:false、wave_0_complete:false、VALIDATION draft/技術sign-off pendingを維持し、30秒達成・高速化・機能受入を主張しない。収束処理は今回falseとして扱いconfigは編集しない。
