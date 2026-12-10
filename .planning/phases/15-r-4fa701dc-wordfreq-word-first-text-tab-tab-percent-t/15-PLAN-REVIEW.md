# Phase15 独立計画検査

## VERIFICATION PASSED

**現行判定: iteration 2 / 修正版全3 plans・6 tasks・3 wavesの独立再検査。** 現行issuesなし。以下のiteration 1は履歴として保存し、現行判定とは区別する。計画検査の合格であり、実装・機能試験・全suite成功・人受入の認可や実証ではない。

### 前回required_propertyの再判定

「taskの局所フィードバックは30秒を目標とする限定selectorで得られ、必須の長時間全回帰・全直積・証拠監査とは分離されていること」は修正版で満たす。

- `15-03-PLAN.md:91,99-103`はtracer / columns_percent / json_legacyの固定oracle 3 family全paramと許可help4 exact nodesだけをquickに指定。compatibility node・全feature file・故障注入・総合監査を局所selectorから除き、fixtureへの互換直積混入も明示禁止。collectionで7 selector展開内・compatibility 0件を確認する実行契約がある。
- 同計画91,104-112行のterminalは元のauditと全feature file+help4の2 commandを維持。15-03-01のquick/allも維持し、全互換直積・六故障・34 Scenario・外部scope/JUnit・両版full・指定原形前後を削減しない。`15-REVISION1-CHECKS.json:258-298`の静的記録もこの分離・旧4 command保持と整合する。
- 同計画91,103行、COVERAGE76-82行、VALIDATION20,28,43行は同selectorの両版実行と局所/terminalの件数・終了・所要時間の別記録を要求する。30秒は未測定の目標であり達成保証なし。過去Phase13の了承を流用せず、quickからterminal成功を推定しない。

よって前回唯一のnyquist_compliance指摘は計画上解消。長時間terminal自体を削る要求、実測速度の合格認定、先行Nyquist PARTIAL解除ではない。

### 全計画のgoal-backward再検査

| 要求 | 具体的な実行task | 判定 |
|---|---|---|
| REQ-28 / FR-401 | 01-01/02のflag・parser・実CLI、02-01/02の直接formatter/空/境界 | Covered |
| REQ-29 / FR-402 | 02-01/02の第3割合列・既存分母・half-up・空helper | Covered |
| REQ-30 / FR-403 | 02-02のraw JSON/escape/旧text、03-01の固定6source互換 | Covered |
| REQ-31 / FR-404 | 01-01/02の六意味help・入力未取得・順序・許可4期待 | Covered |
| REQ-32 / FR-405 | 全taskの固定oracle/read/exit、03-02の六故障/全node/外部証拠 | Covered |

ROADMAP Phase15、REQUIREMENTS、PROJECTが指す親PRD/architecture、合成PRD全文の4仕様34 Scenario、CONTEXT/RESEARCH/PATTERNS/VALIDATION/COVERAGE/reportを再照合。全3 plansのrequirementsはREQ-28〜32。D-01〜03→01-01/02、D-04/05→01-01・02-01/02、D-06→02-01、D-07→02-02・03-01、D-08→01-02・02-02、D-09→01-01/02、D-10→全task・03-02、D-11→01-01・03-02、D-12/13→全計画の範囲/証拠/停止契約として実行内容まで確認した。W01〜23/O01〜04/P01〜04/C01〜03の全条件は維持され、新規の後送り・未実装を理由とする省略なし。

| 検査dimension | iteration 2結果 |
|---|---|
| Task completeness / derivation | 今回の公式verify.plan-structureは全3 valid:true、各2 tasks、Files/Action/Verify/Doneあり。must_havesも公式queryで取得し、利用者挙動/互換/証拠へ接続を確認 |
| Dependencies / temporal coupling | wave1→2→3、02 depends01、03 depends01/02。共有test/source/証拠を直列化、同waveのplan対なし、循環/欠落なし |
| Key links / cross-plan data contracts | parser→main→format_text、同一最終pairs/既存総数、text指定時だけTrue、全JSON/未指定text旧kwargs。再集計・再sort・split/rejoinなし。固定baseline→比較→fault/JUnit/mapの接続あり |
| Scope | 01=2tasks/5files、02=2tasks/4files、03=2tasks/4files。今回estimate-check --calibrated: 01/03=26000、02=24000、budget100000、over_budget:false、confidence:low、sample_count:0。校正精度を主張しない |
| Context / full scope / tier / patterns | 全D-01〜13、AD-401〜403と親契約を維持。CLI/formatter責務とreverse/parser/help/formatter analog整合。任意のformatter試験分割は必須でない。deferred基盤/保証や範囲外修復なし |
| One-way | 構造queryの条件付きcheckpoint注意はcanonical Already settled例外104-119行で処理。D-01/D-04/D-05の同じ既決選択を維持し、新規の人判断を自答しない |
| Research resolution | 新規製品方針の未決なし。研究末尾の環境不足・旧失敗・人受入引継ぎは新しい未決方針ではなく明示停止/未解決状態として維持 |
| HERMES.md / project skills | HERMES.md、.hermes、.agentsは今回not_found。公式agent-skills gsd-plan-checker --skills-onlyは空。Dimension10: SKIPPED (no HERMES.md found) |
| Command sanity / validation records | watch/エラー握潰し/無根拠count passなし。全commandにshell VALIDATEDとpending targetの具体的UNVALIDATABLE。shell parseのexit0はrevision静的証拠を参照し、機能成功としない |

### Dimension 8: Nyquist Compliance

| Task | Plan | Wave | Automated局所gate | Failing direction | 計画判定 |
|---|---|---|---|---|---|
| 15-01-01 | 01 | 1 | tracer/help + help4 | ok | PASS |
| 15-01-02 | 01 | 1 | parser/existing_arguments | ok | PASS |
| 15-02-01 | 02 | 2 | formatter/columns/pipeline | ok | PASS |
| 15-02-02 | 02 | 2 | empty/input_errors/json_legacy | ok | PASS |
| 15-03-01 | 03 | 3 | compatibility not wave_terminal / 全直積は別gate | ok | PASS |
| 15-03-02 | 03 | 3 | 固定3 family + help4 / 全体・auditは別gate | ok | PASS |

Sampling各wave2/2。VALIDATIONあり、MISSING sentinelなし。新試験/auditは作成taskとcollection先行の契約があるpending_creationで、不在エラーにも実行成功にも変換しない。draft/nyquist_compliant:false/wave_0_complete:falseを維持。

### Supplied official probes（再導出なし）

- `.planning/tmp/15-checker2-paths.json`: status **not_applicable**、9 commandsすべてnot_applicable/severity none、counts blocker0/warning0/total9、readError:null。Python path解決成功を意味しない。
- `.planning/tmp/15-checker2-directions.json`: status **ok**、9 commandsすべてok/severity none、counts blocker0/warning0/total9、readError:null。非0・0収集・出力不一致・復元/証拠欠落等の意味的失敗条件も適切。両probeを再実行・再導出していない。
- native decision gateはconfig disabledによるskipのまま。別normalized fixtureだけ13/13というrevision記録と分離し、原文D-01〜13への独立semantic照合で補った。

### 実施範囲と残る状態

今回実行はread-only公式init/agent-skills/structure/must_haves/estimate queryとgit差分検査のみ。terminalの実exit0、製品/tests/pyproject.tomlの固定baseline差分なし、git diff --check問題なし。新機能・collection・全suite・故障・auditは実行していない。Python3.14 pytest不足は継承観測で再測定しておらず、最初の製品/試験編集前の停止契約は有効。known reverse failure、full green未達、legacy audit incomplete/25対30、人確認、unclassified3/descriptor-less禁止2と先行security/Nyquist/source-scope/UI flagsは解除しない。

**今回変更:** 本15-PLAN-REVIEW.mdのみ。計画/source/test/config/承認文書/commit/push/PR/board/branch操作なし。

---

## iteration 1 — 以下は変更せず保存した旧判定の履歴（現行判定ではない）

## ISSUES FOUND

**検査対象:** 15-01/02/03-PLAN.md、3 plans / 6 tasks / 3 waves。  
**判定:** blocker 0 / warning 1 / info 0。機能要求の欠落・承認契約との矛盾は検出しなかったが、15-03-02の局所フィードバック設計にNyquist警告を残す。実装開始の承認ではない。

## Structured issues

```yaml
issues:
  - severity: warning
    plan: "15-03"
    dimension: "nyquist_compliance"
    required_property: "taskの局所フィードバックは30秒を目標とする限定selectorで得られ、必須の長時間全回帰・全直積・証拠監査とは分離されていること。"
    description: "15-03-02のverify（98〜103行）は15-audit.py --faults --scope --junitとtests/test_word_first.py全体の2本だけで、短いselectorがない。後者は15-03-01の全互換直積を再び含む。COVERAGE 74行の10軸は2304 tupleで、2入力×新旧比較により1 interpreter当たり最低9216 CLI subprocessを要する設計。auditのactionも両版full/JUnitを含む。既存fullの789.65秒は親architecture 305行の過去記録であり今回の実測ではないが、長時間gateである根拠になる。新機能の実時間は未測定。15-03-01に存在するnot wave_terminalのquick分離が15-03-02にはない。"
    task: "15-03-02"
    fix_hint: "例として、故障対象の固定oracleと許可help4件などの限定selectorを先行局所gateにし、全直積・両版full・六故障・外部JUnit/scope監査は別の必須terminal gateとして全件維持する。実行時は局所とterminalの所要時間・結果を別記録する。過去Phase13の了承をPhase15の警告受容へ転用しない。"
```

このwarningは機能scope削減の要求ではない。既に記載された長時間回帰の注意を独立検査でも保持する。新しい人の回答や警告受容は存在すると仮定していない。

## Requirement / decision / scenario coverage

| 要求 | 主な実行task | 判定 |
|---|---|---|
| REQ-28 / FR-401 | 15-01-01/02、15-02-01/02 | 値なし・既定False・完全名・反復・位置引数・text列交換を具体化 |
| REQ-29 / FR-402 | 15-02-01/02 | 第3割合列、除外後/選別前分母、half-up 3.13、空総数を固定 |
| REQ-30 / FR-403 | 15-02-02、15-03-01 | JSON raw/escape/キー順/型/空白/改行、未指定textと固定変更前比較 |
| REQ-31 / FR-404 | 15-01-01/02 | 六意味help、入力未取得、値付き/helpとprefix/helpの順序 |
| REQ-32 / FR-405 | 全task、15-03-02 | 固定oracle、read監視、34 Scenario、六故障、外部証拠監査 |

REQ-28〜32は全3計画のrequirements frontmatterに明記。CONTEXT D-01〜D-13を参照の有無だけでなくaction/acceptanceまで確認した。原本4仕様のW23/O4/P4/C3をCOVERAGEの各task/node予定へ照合し、必須組合せ・出力・終了・read条件の省略を検出しなかった。追加nodeはpending_creationであり、実在や実行成功は判定していない。

## その他の検査結果

- **構造/依存:** 今回の公式query verify.plan-structureは3計画ともexit0/valid:true、各2 tasks、Files/Action/Verify/Doneあり。01→02→03で共有source/test/証拠を直列化し、同wave競合・循環・未宣言の同wave資源依存なし。
- **Tracer-first:** canonical planner-mvp-modeはphase先頭のtracerを要求する。15-01-01は試験基盤だけではなく実入力→既存pipeline→formatter→stdout/helpを接続する。後続はその境界/互換/検出力の拡張であり、02/03に別tracerを要求しない。MVP/Walking Skeletonは無効。
- **責務/配線:** parserの既存候補filter/store_true、text限定word_first=True、未指定text/全JSONの旧kwargs、format_text直接pair整形、共通割合helperを維持。RESEARCH Responsibility Map・AD-401〜403・親AD-1〜13と整合。製品変更対象はCLI/format_textだけで、集計/分母/top→sort→reverseを別経路化しない。
- **One-way gate:** 構造queryは15-01にcheckpoint欠落の条件付きwarningを出した。canonical planner-reversibility 104〜119行のAlready settled例外と照合したところ、公開列順契約はCONTEXTのdecisions D-01/D-04/D-05および承認PRD/AD-401の同じ選択として既に記録されており、Decided autonomously項目ではない。ratingと根拠を保持したcheckpoint非追加は妥当。この構造warningを独立issueとして機械転記しない。新規のone-way選択を独断で承認していない。
- **Scope:** 01は5 files、02/03は各4 files。今回estimate-check --calibratedは26000/24000 tokensについてbudget100000、over_budget:false、confidence:low、sample_count:0。01/03=26000、02=24000で予算内だが精度校正済みとはしない。六隔離故障と証拠scriptはFR-405/AD-403に対応し、新しい製品基盤ではない。直積の長時間性は上のwarningと分離。
- **Nyquist:** VALIDATIONあり、draft/nyquist_compliant:false/wave_0_complete:falseを維持。全taskにautomatedがあり、各wave 2/2 tasksでsampling欠落なし。新test作成は該当task内、先行collection/非0件/真正REDまたは初回GREENの区別あり。未作成を理由に警告しない。長時間局所gateのみ上記warning。
- **既存help/検出器の境界:** 許可旧help4 node以外の旧試験変更なし、説明辞書完全一致/必須キー/max-length/reverse検証・既存%2/全help%%禁止を保持する計画。target3値・旧tracer/注入/証拠検査を変更しない。実コードにはtests/test_reverse.py 677〜682行のliteral mutation anchors（従来output呼出し式、完全名集合の末尾）があるため、実装者は新分岐/集合拡張でこれらの検出器を壊さない制約を守る必要がある。計画は旧機構不変と新回帰0を要求しており、検出器側修正を許可していない。
- **Baseline/JUnit:** 固定4c37025fb6705054810a343193bde5141b9992e5の6source復元、製品変更前のcollection/full/JUnit、各wave両版full、指定原形の前後別run、版別old nodes/failure/error/skip集合差、子JUnit故障/復元対応、外部scope監査まで具体化されている。legacy期待25対実在30は根拠なく変更せずincompleteとし、既知reverse traceability失敗を修復しない。検証scopeの拡張は承認済み保守証拠を弱めず検査するためのもの。
- **ASVS1/high:** 新しい認証・サービス・ネットワーク・依存なし。各計画のthreat modelはparser/read/serializer/証拠境界を扱い、install必要時は停止・人checkpoint前提。既存low OPEN2、medium OPEN1/WR-01等の受容を創作しない。
- **研究/パターン:** 新規製品方針の未解決質問なし。環境不足と先行受入/監査未確認は未決製品方針ではなく、停止/引継ぎとして明示。PATTERNSのreverse/parser/formatter/help analogは現tracked sourceで確認した。任意test_word_first_formatters.pyを採用しないことは欠落ではない。
- **プロジェクト指示:** HERMES.md、config指定.hermes/HERMES.md、.hermes/skills、.agents/skillsは今回not_found。公式agent-skills gsd-plan-checker --skills-onlyは空出力。Dimension10はSKIPPED (no HERMES.md found)。PROJECTの親PRD/architectureも確認し、関連する既存契約の脱落なし。

## Official probe verdicts — supplied payloadを変更せず消費

- verify-command-paths 15 --raw: **not_applicable**、8 commandsすべてnot_applicable/severity none、blocker0/warning0/total8、readError:null。Python未対応でありpath成功ではない。再実行・手導出していない。
- verify-failure-directions 15 --raw: **ok**、8 commandsすべてok/severity none、blocker0/warning0/total8、readError:null。直後に対応するfails_whenあり。再実行・別verdictへの置換なし。意味上も非0/0件/不一致等を挙げており空虚な文言ではない。
- native decision gateはconfig falseのためskipped:trueであり13件合格ではない。別normalized fixtureの公式gateだけが13/13。今回のsemantic検査は原文D-01〜13に対して独立して行った。

## 今回の実行証拠と未実行の区別

今回実行したのはread-onlyな公式構造/must_haves/estimate/agent-skills query、git追跡/HEAD/status/diff/diff-check、算術確認、15-03-02の2 command本体のbash -nだけ。HEADは固定baselineと一致し、wordfreq/tests/pyproject.tomlの固定baselineとの差分とgit diff --checkはexit0。15-03-02のshell構文再検査は両方exit0。全8 commandのshell構文は既存15-PLAN-CHECKS.jsonの観測値を参照し、shell構文をfeature成功へ変換していない。

新機能試験・全suite・新監査scriptは実行していない。3.14 pytest不足は継承観測であり、今回環境probeで再測定したとは称さない。計画は最初の製品/試験編集前に前提不足で停止し、Phase13 I1を今回の免除にしない。既知失敗、人受入、未分類3、descriptor-less禁止2、その他先行flagsは維持する。

verification-before-completion skillの追加読込はplan-phase allow-listで拒否され、未読。node -p/bash -cをまとめた最初の静的commandは実行前approval制約でblocked。代わりにexprとprintf→bash -nで上記算術/構文結果を実測した。blocked callの結果は採用していない。

**作成ファイル:** 本15-PLAN-REVIEW.mdのみ。計画本文、製品、試験、承認文書、config、branch/commit/push/PR/boardには変更なし。
