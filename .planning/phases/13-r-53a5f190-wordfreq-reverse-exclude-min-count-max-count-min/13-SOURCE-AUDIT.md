# Phase 13 — Source Audit / Planning Decisions

計画入力監査。製品・試験は未実装。独立checkerの合格を自己認定しない。

## Discovery / capability evidence

- 全required inputと正本差分・PRD・feature/親architecture・旧result-orderingを読了。Phase12の全3 SUMMARYとPhase02/08のSUMMARYをhistory-digestで選定して全文確認。最終反転seam、変更直前pin、旧help結合、版別子実行・証拠保全を採用する。
- Level0: 新依存なし、既存WordfreqParser/main/pytest/標準listだけ。PATTERNSが同role/dataflow類例を供給するため外部再研究は不要。
- HERMES.md、.hermes/HERMES.md、.hermes/skills、.agents/skills、.planning/codebaseは実探索で不存在。agent-skills gsd-planner --skills-onlyは空。graphify statusはdisabled:true。RETROSPECTIVE名の文書なし、global_learnings有効化はstate.loadにないため注入なし。
- installed api-coverage.cjs --jsonへPhase13の実ROADMAP節と3 PLAN本文を渡した: exit1 / detected:false / signals:[]（入力なしskipではない）。外部API capability matrixは不要。ローカル関数APIを外部serviceと誤認しない。
- query assumption-delta scan 13 --json: detected:false / signals:[]、skipではない。identity移行やassumption_delta_decisionを創作しない。
- ORM scan: CONTEXT/RESEARCH/ROADMAPを含む.planningの実文書と変更対象pyを確認。Prisma/Drizzle/SQLAlchemy/Django/entity/table定義パターンなし。変更対象はCLIとtestだけ。schema push gateは非該当、DB/interactive人setupなし。
- UI-SPEC/phase SPECなし。UI/AI hooks非該当。keyword wordfreqをAI統合扱いしない。intel inactive、upstreamなしのdrift context/codebase mapはskip。
- state.load/init.plan-phaseでmode=yolo/commit_docs=true/auto_advance=falseを確認。新one-way決定なし、全task reversible。分解はyolo自動承認。実装開始・state.planned-phase・phase遷移はこの担当では行わない。

## Structured decomposition and dependencies

Constraint Analysis: hardest seamは反転構文でなく局所完全名・解析優先とhelp旧比較。13-01のtracer内でparser/help/最終list/両stdoutまで同時に接続し、旧help保守を後waveへ押し出さない。
Pre-mortem: (1) 新helpで旧比較全滅→13-01-01で3幅限定保守、(2) helpと短縮を早期拒否→13-01-02で両順序とMock未読、(3) 自己照合/0件selector→固定oracle・実collection・同node故障復元・実JUnit監査。
MECE: 製品/構文/help=13-01、表示/割合/失敗境界=13-02、独立基準/検出感度/全追跡=13-03。REQ横断は検証の必要な重なりで、同じproduction実装を重複所有しない。
Occam: 新reverse helper/APIは作らず標準list反転。責務はCLIだけ、葉同士依存なし。既存baseline fixtureの機構だけ継承し古いpin値を流用しない。

| Task | Needs | Creates | Checkpoint | Plan/Wave |
|---|---|---|---|---|
| 13-01-01 | 既存Phase12経路、変更前6source、正本 | 最終反転/局所parser/help、固定pin、CLI tracer、限定help保守 | none | 01 / 1 |
| 13-01-02 | tracer GREEN | 構文/優先/旧引数/未読oracle | none | 01 / 1 |
| 13-02-01 | 01のCLIとhelper | 全AND/分母8の実E2E | none | 02 / 2 |
| 13-02-02 | 02-01 GREEN | 表示/空/失敗/非破壊spy | none | 02 / 2 |
| 13-03-01 | 01の固定pin、01/02の本番tracer | 固定例と省略全直積比較 | none | 03 / 3 |
| 13-03-02 | 01/02の固定oracle、03-01 GREEN | 7隔離故障と全30対応 | none | 03 / 3 |

Plan dependency: 13-01 → 13-02 → 13-03、03は01のpinにも直接依存。tests/test_reverse.py共有のため順次wave。各wave1planなので同wave file overlap0。各plan2tasks、各task最大3変更files。新symbol全て各PLANのArtifacts欄に列挙し、新test nodeは作成taskを明記。新flagは既定Falseとmain consumerを持ち、全artifactは実CLI/pytestから到達可能。
推定raw 28000/24000/32000、calibration実測factor1/sample_count0/confidence lowで同tokens。読み込み+変更量+検証証拠の概算であり実績tokenを偽装しない。200k contextの50%未満へ分割済み。

## Multi-source audit

| SOURCE | ID | Item | Plan / Task | Status |
|---|---|---|---|---|
| GOAL | Phase13 | ROADMAPの実Goalどおり値なし既定無効reverseを表示順最後に追加 | 01-01、02全、03全 | COVERED |
| REQ | REQ-25 / FR-401 | 最終表示反転、既存契約・省略互換 | 01/02/03 | COVERED |
| REQ | REQ-26 / FR-402 | 入力不要help・完全名/値なし/既定/適用後 | 01-01、03-01 | COVERED |
| REQ | REQ-27 / FR-403 | 全固定oracle・互換・誤実装検出 | 全6tasks | COVERED |
| CONTEXT | D-01 | store_true/defaultFalse/反復/等号拒否/help位置 | 01-01/02 | COVERED |
| CONTEXT | D-02 | 全選別top/sort後、新list、非破壊、単独CLI所有、両形式 | 01-01、02全 | COVERED |
| CONTEXT | D-03 | 構造/割合/除外後分母/整数half-up/空/1件 | 02全、03-02/full | COVERED |
| CONTEXT | D-04 | 局所完全名、旧短縮と局所値分類保持 | 01全、03-02 | COVERED |
| CONTEXT | D-05 | 短縮/help/choices/必須filename/下限優先 | 01-02 | COVERED |
| CONTEXT | D-06 | 値付きhelp両順序/前option欠落/等号値/終端/入力失敗 | 01-02、02-02 | COVERED |
| CONTEXT | D-07 | 全help意味・入力なし・旧説明と優先順 | 01全 | COVERED |
| CONTEXT | D-08 | 全30Scenario/固定期待/全観測と混在例 | 全6tasks、下表 | COVERED |
| CONTEXT | D-09 | 変更直前pin/3幅限定help保守/旧試験と変異証拠保持 | 01-01、03全 | COVERED |
| CONTEXT | D-10 | top前/sort前/反復/分母/短縮/早期拒否/旧短縮の検出 | 02全、03-02 | COVERED |
| CONTEXT | D-11 | 新依存/基盤なし、承認/成果/先行flag境界 | 全PLANのsuccess/output | COVERED |
| RESEARCH | R01 | CLI shell責務、純粋core/formatter/source/tokenizer参照のみ | 01-01、02-02 | COVERED |
| RESEARCH | R02 | _get_option_tuplesだけ拡張、_parse_optional/pending不変更 | 01全 | COVERED |
| RESEARCH | R03 | sort→新list→共通serializer、無指定identity保持 | 01-01、02-02 | COVERED |
| RESEARCH | R04 | formatter API/half-up/ensure_ascii/末尾改行保持 | 02全、03/full | COVERED |
| RESEARCH | R05 | help新%なし、percent後登録、旧max-length範囲保持 | 01-01 | COVERED |
| RESEARCH | R06 | 旧fixtureと独立した変更直前6source pin、git失敗はfail | 01-01、03-01 | COVERED |
| RESEARCH | R07 | sys.executable / subprocess + direct main Mock未読 | 01-02、02-02 | COVERED |
| RESEARCH | R08 | sort診断の版suffixを過固定しない、対象/原因/単一通知 | 01-02、03-01 | COVERED |
| RESEARCH | R09 | 逆転空でもread/UTF8失敗は1 | 02-02 | COVERED |
| RESEARCH | R10 | 全Scenario表と型/choices/欠落/help追加混在 | 01-02、03-02 | COVERED |
| RESEARCH | R11 | コピー隔離・同node AssertionError/復元・実原本bytes不変 | 03-02 | COVERED |
| RESEARCH | R12 | G2に従い局所30秒/両版full別評価、full超過了承、旧node集合とJUnit | 全PLAN verification | COVERED |
| RESEARCH | R13 | 3.12実在prefix、各wave末両版full必須、3.14 pytest不足なら停止・親へ返却 | 全PLAN verification/success | COVERED |
| RESEARCH | R14 | security ASVS1/primary境界/high block/no installs | 全PLAN threat_model | COVERED |
| RESEARCH | R15 | source pinを実装前再照合、dirty保全、承認待ち継承 | 01-01、03-02、全output | COVERED |

Deferred（配布/CI/性能/版・OS対応保証/親正本採録/成果実証/先行人受入実行）は計画に実装タスクを作らない。D-11の禁止境界を維持することはDeferredの実行ではない。GOALの既存切れた見出し/文字列を勝手に補完しない。MISSINGなし、hard featureの削減・後回しなし。

## Canonical Scenario → executable node map

S番号はRESEARCHと同じ見出し順の追跡ID。すべて`tests/test_reverse.py::`がprefix（S29の旧nodeは例外）。以下は作成するnode/param指定で、実装済みではない。実行後は全必要paramの実node名とJUnitをSUMMARYへ記録する。

| ID | 正本Scenario名（逐語） | Planned node / task | Evidence |
|---|---|---|---|
| S01 | 既定値と明示 count の一致 | test_reverse_compatibility[S01-*] / 03-01 | zebra3,alpha2,beta2両形式 |
| S02 | 既定順と count の最終反転 | test_reverse_output[S02-*] / 02-02 | beta2,alpha2,zebra3省略/count×両形式 |
| S03 | 選択済みの語を昇順表示 | test_reverse_compatibility[S03-*] / 03-01 | alpha1,beta2,zebra3 |
| S04 | 非 ASCII 文字も符号位置順に並ぶ | test_reverse_compatibility[S04-*] / 03-01 | alpha,zebra,ångström,éclair |
| S05 | 単語順の反転と上位選択の分離 | test_reverse_tracer[S05-*],test_reverse_output[S05-*] / 01-01,02-02 | zebra3,beta2、alpha不在 |
| S06 | 非 ASCII の逆順 | test_reverse_output[S06-*] / 02-02 | éclair,ångström,zebra,alpha、ASCII json |
| S07 | 反復は一度の指定と同じ | test_reverse_parser[S07-*] / 01-02 | a1,z2、単独/反復 |
| S08 | 等号形式の値を拒否 | test_reverse_parser[S08-*] / 01-02 | 両値stdout空/code2/read0 |
| S09 | 値付き指定とhelpは処理順による | test_reverse_parser[S09-*] / 01-02 | 両値×help両順序2/0 |
| S10 | 一意な短縮形も拒否 | test_reverse_parser[S10-*] / 01-02 | 4短縮、未認識2/read0 |
| S11 | 短縮形があってもhelpは終了できる | test_reverse_parser[S11-*] / 01-02 | help両順序0/read0 |
| S12 | 選択肢エラーが短縮形より優先 | test_reverse_parser[S12-*] / 01-02 | sort bad両順序2 |
| S13 | 短縮形とファイル名欠落 | test_reverse_parser[S13-*] / 01-02 | filename欠落だけ、top0ありなし |
| S14 | 短縮形が数値下限より優先 | test_reverse_parser[S14-*] / 01-02 | filenameあり、top0両順序未認識 |
| S15 | 全絞り込みとの共通部分を先に選ぶ | test_reverse_composition[S15-*] / 02-01 | 全AND、ddd2,cc2 |
| S16 | 同頻度の選択境界を変えない | test_reverse_output[S16-*] / 02-02 | alpha1,zebra2、beta不在 |
| S17 | 既定件数で選んだ列だけを反転 | test_reverse_output[S17-*] / 02-02 | k→b各2、a不在 |
| S18 | 両形式の具体出力 | test_reverse_tracer[S18-*],test_reverse_output[S18-*] / 01-01,02-02 | beta2,zebra3の固定全文 |
| S19 | 割合は絞り込みや反転で変わらない | test_reverse_composition[S19-*] / 02-01 | 分母8、cc/bb25.00全文 |
| S20 | 空結果を変えない | test_reverse_empty_single[S20-*] / 02-02 | 6空理由×両形式×percent×sort |
| S21 | 1件結果を変えない | test_reverse_empty_single[S21-*] / 02-02 | z2だけ |
| S22 | 省略時の回帰照合 | test_reverse_compatibility[wave_terminal-S22-*] / 03-01 | 全軸直積・2入力/固定pin |
| S23 | 既存省略形と完全名限定 | test_reverse_existing_arguments[S23-*] / 01-02 | z66.67,a33.33と上下限短縮2、--sも |
| S24 | 値の位置の逆順指定は値欠落 | test_reverse_existing_arguments[S24-*] / 01-02 | 3引数列/前option欠落/read0 |
| S25 | 逆順名と同じ除外値は等号で渡す | test_reverse_existing_arguments[S25-*] / 01-02 | reverse2,pear1非反転 |
| S26 | 引数終端後はファイル名 | test_reverse_existing_arguments[S26-*] / 01-02 | --reverseファイル、pear1 |
| S27 | 入力失敗を空結果で隠さない | test_reverse_input_errors[S27-*] / 02-02 | 不存在/不正UTF8、両形式、逆転/code1 |
| S28 | 入力なしで逆順の用途を読む | test_reverse_help_contract[S28-*] / 01-01 | 全意味×3幅/help単独・reverse+help/read0 |
| S29 | 既存help互換比較の限定保守 | tests/test_cli.py::test_max_length_compatibility[help-columns-*],test_reverse_compatibility[S29-*] / 01-01,03-01 | 新ブロック検査→限定除去、既存max-length/残余完全一致 |
| S30 | 具体的な期待値で誤りを検出 | test_reverse_faults[M1〜M7],test_reverse_scenario_traceability / 03-02 | 各0/1/0、同node、AssertionError |

型/choices/値欠落/help混在と全下限の優先順は01-02の追加param、非破壊/無指定identity/呼出一回は02-02のtest_reverse_pipeline。どちらも30 Scenarioを置き換えず追加する。

## Edge fallback — flagged assumptions retained

phase SPEC/edge節なし。orchestratorがREQUIREMENTSの正確な3textで実行したfallbackの結果を保持する。REQ-25/26/27は全てcategory=unclassified、status=unresolved、verification/resolution/reason=null、probe=`unclassified — review manually`、flagged=true。coverage applicable3/resolved0/unresolved3/unclassified3/explicit0/backstop0。全3件を13-01 frontmatter assumptionsへ格納し後続全SUMMARYへ引継ぐ。30具体Scenarioが存在しても未分類をauto-resolveしない。edge surfaced3=authored truth0+flagged assumptions3。独立したScenario固定truthはこの未分類分類を解消した件数へ算入しない。backstop objectの追加はない。

## Prohibition probe — recall → precision → projection

PROHIB_ABSENT=true。各REQの参照先FR全文とD-11を読んだ上で「この機能が作者の望まない何へ密かに変質し得るか」を広く列挙した。R=routine（通常正確性/境界試験へ）、C=canon（専任securityへbreadcrumb）、K=bespoke values/transparency（保持）。

| Req | Recall candidates（各候補の処分を明示） |
|---|---|
| REQ-25 | 1 top前反転[R]; 2 分母縮小[R]; 3 元list破壊[R]; 4 locale順への変更[R]; 5 入力の外部送信[C]; 6 任意ファイル破壊[C]; 7 空で例外[R]; 8 入力再計数[R]; 9 エスケープ変更[R]; 10 反復toggle[R] |
| REQ-26 | 1 値metavar誤表示[R]; 2 既定有効と記載[R]; 3 説明折返し欠落[R]; 4 旧説明削除[R]; 5 全Python/OSや性能保証への誤拡張[K]; 6 個人データをhelp例に記録[C]; 7 helpで入力取得[R]; 8 短縮推奨[R]; 9 適用順欠落[R]; 10 percent分母説明欠落[R] |
| REQ-27 | 1 出力存在だけで合格[R]; 2 製品から正解生成[R]; 3 0件選択を合格[R]; 4 未実行を実行済み表示[R]; 5 機能試験成功を人受入/成果実証と誤称[K]; 6 入力個人データの無期限証拠保存[C]; 7 故障copyを実原本へ混入[R]; 8 skipで通過[R]; 9 旧node消失[R]; 10 復元node不一致[R] |

Canon breadcrumb: 外部送信/任意ファイル破壊/個人データ/保存同意はsecurity canon — `/gsd-secure-phase` と当phaseのASVS1/STRIDE境界reviewへ参照し、独自prohibitionを重複発行しない。未承認のnetwork/保存機能はD-11で追加しない。

Precision survivors:
1. REQ-27 transparency: 「機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。」
2. REQ-26 transparency: 「今回の逆順追加を全Python・OS対応または性能保証として説明してはならない。」

両者status=unresolved、verification/resolution/reason=null。installed probe-core.cjsのprojectProhibitionsを実行し、13-01.must_haves.prohibitionsへそのstatement/status projectionを採用した。dispositionForProhibition実測は両者status=unverified/flagged=true/tier=null。check descriptorがないためcheck_* fieldを創作しない、自動dismiss/resolveなし。kept/surfaced2=authored2+flagged-only0。先行prohibitionsも解消しない。人の記述確認はhuman-checkに残し、yoloを人承認の代理にしない。

## Verify provenance / validation scope

- init.plan-phase 13のprior_verify_commandsとRESEARCHの実測3.12prefixを継承。先行計画時のpytest --versionは9.0.3で成功。各wave末の両版full必須を保持し、3.14 commandは版/pytest前提確認付きでautomatedに明示する。pytest未導入の研究結果を維持し、未実行コマンドを実行可能/成功と称さない。前提失敗なら停止し親へ返す、installなし。
- 新nodeはすべて作成taskとArtifacts欄に宣言。既存nodeはtests/test_cli.pyの現定義とPATTERNS/RESEARCHの実測を根拠にした。新nodeの合格・速度・実装はまだ主張しない。
- 全automated本文のbash -nは計画時exit0、直後fails_when対応も全件確認。Python test本体は未作成のためUNVALIDATABLEとして作成taskを記載し、shell構文成功とpytest意味/実行成功を混同しない。count/negative-grep gateは新規に設けず、HEAD基準を捏造しない。
- frontmatter.validate --schema plan / verify.plan-structureは各PLANに対し実行しvalid=true、errors/warningsなしを得た。これは構造検証であり親の独立checkerではない。各ファイルはclosing output tagまで存在しsentinelなし。
- long full-suite480.09秒はRESEARCHの追加前3.12 baseline観測。G2 choice=1のnotesにより30秒基準はこの依頼の局所確認だけ、両版fullは別評価の必須gateとしfull超過WARNINGは明示了承済み。新試験は未実装・未計測なのでVALIDATION draft/nyquist_compliant:false/wave_0_complete:falseを維持。高速化調査・新PLAN・oracle削減・未承認flags解除なし。
- 一度のnode -e補助probeはruntimeに拒否され未実行。安全設定を変更せず、scratchファイルをwrite_fileで作って通常node実行しserializer/計数/probeを取得した。製品/test実行・変更なし。
