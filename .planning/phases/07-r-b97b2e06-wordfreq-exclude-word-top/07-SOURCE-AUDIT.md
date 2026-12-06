# Phase 07 — Four-source planning audit

Status: planning complete / implementation not executed。3 plans、3 waves、6 tasks。REQ-14/15/16はPendingのまま。全taskはtracer先行のTDD、各task最大5変更ファイル。context_window 200000、standard、MVP_MODE=false、WALKING_SKELETON=false、REVERSIBILITY_GATES=true。校正結果factor1/sample_count0/confidence lowによりraw=calibratedで38000/42000/34000 tokensを配分した。

## Authority / source reconciliation

D-17/18/19とG2回答は旧domain/deferred/D-13/14より優先。sort/percentは現物CLIに存在し、既存機能本体は変更せず除外接合・併用試験を今回対象にする。分母は除外後、min-count/min-length/top前。親AD-5の更新は後続製品設計パートへ委任、承認済みPRD/spec/designとマージ済み仕様は無変更。回答済みcheckpoint/OQ-101を再質問しない。

PATTERNSはcasefold/Counter変換・CLI一経路・既存no-read/pipeline/cold-copy試験を再利用する。ただし古いG-01未解決や条件付き併用除外の行はD-17〜19と更新RESEARCHにsupersededされ、実装根拠に使わない。PATTERNSは入力として読んだが未追跡のためexecutorの既存tracked-source参照には採用しない。新規unitファイルは両純粋APIのREDを最初のtracerに含めつつ変更を5ファイル以内にするための配置判断であり機能削減ではない。

HERMES.md/.hermes/HERMES.md、project skills両ディレクトリは不存在を確認。agent-skills gsd-planner --skills-onlyは空。graphifyはdisabled、追加graph文脈なし。History digestとPhase02/06 SUMMARY frontmatter、STATE/UATから、既存sort/percent・両下限・未確認受入の境界を継承。承認済み文書を訂正しない。新依存/install/API/DBは不要。

## Mandatory GOAL / REQ / RESEARCH / CONTEXT coverage

COVEREDは計画上の割当であり実行合格を意味しない。

| SOURCE | ID | Feature / constraint | Task | Status |
|---|---|---|---|---|
| GOAL | Phase07 | 繰返し除外・同じ正規化比較・指定なし互換・topとの併用 | 07-01-01/02,07-02-01,07-03-01/02 | COVERED |
| REQ | REQ-14 / FR-101 | 除外指定・意味/引数/順位/空/入力失敗 | 07-01-01/02,07-02-01,07-03-01/02 | COVERED |
| REQ | REQ-15 / FR-102 | help説明・2語例1つ・幅別保持 | 07-02-02 | COVERED |
| REQ | REQ-16 / FR-103 | 既存percent併用・除外後分母・分母0 | 07-01-01,07-03-01/02 | COVERED |
| RESEARCH | R1 | tokenizer単独正規化/aggregator非破壊/CLI shell所有 | 07-01-01/02 | COVERED |
| RESEARCH | R2 / A1 | Python3.14負数判定差、既存走査内の除外action限定分類hookを採用 | 07-02-01 | COVERED（研究解消済み852 checks / 0 failures、製品RED/GREENはpending） |
| RESEARCH | R3 | min完全名・top/min-length旧負数文法・help順序維持 | 07-02-01/02 | COVERED |
| RESEARCH | R4 | textwrapの両break設定・説明欄抽出・env継承 | 07-02-02 | COVERED |
| RESEARCH | R5 | pipeline spyの新Counter identityと元不変を正当に更新 | 07-01-01,07-03-01 | COVERED |
| RESEARCH | R6 | 除外後/両下限前総数・66.67/37.50・sort選択後 | 07-01-01,07-03-01 | COVERED |
| RESEARCH | R7 | 全除外/空/語なしの分母0・既存serializer | 07-01-02,07-03-02 | COVERED |
| RESEARCH | R8 | 実subprocess+unit/no-read/cold-copy・全Scenario | 全6 task | COVERED |
| RESEARCH | R9 | 新依存なし、入力read-only、ASVS L1/high blocking | 全PLAN threat_model,07-03-02 | COVERED |
| RESEARCH | R10 | 人の受入・先行prohibitions・別環境保証を混同しない | 07-03-02,全PLAN output | COVERED |
| CONTEXT | D-01 | append/default[]/WORD・casefold完全一致・除外機能限定 | 07-01-01/02 | COVERED |
| CONTEXT | D-02 | 非分割/非trim/NFCなし・本文tokenizer不変 | 07-01-01/02 | COVERED |
| CONTEXT | D-03 | normalize_exclusionsの所有/署名/一回呼出し | 07-01-01,07-03-01 | COVERED |
| CONTEXT | D-04 | exclude_countsの所有/署名/非破壊/共通経路 | 07-01-01/02,07-03-01 | COVERED |
| CONTEXT | D-05 | 重複・不一致無通知、他エラー優先 | 07-01-02,07-02-01,07-03-02 | COVERED |
| CONTEXT | D-06 | top補充/同数順/整数pairs/formatter再選別なし | 07-01-01/02,07-03-01 | COVERED |
| CONTEXT | D-07 | 空結果/無除外/既存入力・出力・責務 | 07-01-01/02,07-03-02 | COVERED |
| CONTEXT | D-08 | parser/top入力前、入力・復号失敗境界 | 07-02-01 | COVERED |
| CONTEXT | D-09 | e/ex/t/f・曖昧省略・一parser | 07-02-01 | COVERED |
| CONTEXT | D-10 | 除外限定ASCII負数・全列挙/等号/欠落/filename消費 | 07-02-01 | COVERED |
| CONTEXT | D-11 | help全意味要素・ファイル不要 | 07-02-02 | COVERED |
| CONTEXT | D-12 | 2語例1つ/等号例/トークン保持/3幅env | 07-02-02 | COVERED |
| CONTEXT | D-13 | 分母/分母0/既存書式・導入条件はD-17/18適用 | 07-01-01,07-03-01/02 | COVERED |
| CONTEXT | D-14 | sort本体非追加、選択後表示・D-17優先 | 07-03-01 | COVERED |
| CONTEXT | D-15 | 標準ライブラリ・pyproject/外部状態なし・保証境界 | 全task、07-03-02 | COVERED |
| CONTEXT | D-16 | unit/実CLI試験先行、全Scenario、先行未確認保持 | 全task | COVERED |
| CONTEXT | D-17 | 条件成立・top/sort/percent併用を今回対象 | 07-01-01,07-03-01/02 | COVERED |
| CONTEXT | D-18 | 分母は除外後・両下限/top前、既存本体不変 | 07-01-01,07-03-01/02 | COVERED |
| CONTEXT | D-19 | 承認済文書無訂正・planningだけ適用記録・受入限定 | 全PLAN objective/action/output | COVERED |

MISSINGなし。除外ファイル・regex/部分一致/意味除外・語分割変更・新たな配布/対応環境/streaming/stdout失敗保証/利用者成果計測は対象外。sort/percentの併用試験は対象外へ戻さない。

## 全27 Scenario ledger

規範はtracked `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` のWHEN/THEN全文。最後の条件付き4件もD-17/18により今回実行する。

| Spec lines | Scenario | Task / planned selector |
|---|---|---|
| 15-17 | 複数語と重複指定 | 07-01-02 / test_exclude_outputs |
| 19-21 | Unicode casefold による一致 | 07-01-02 / test_exclusion_core_boundaries,test_exclude_outputs |
| 23-25 | 正規化後の重複と不一致語は無通知 | 07-01-02 / test_exclude_outputs |
| 27-29 | 不一致語だけの指定は結果を変えない | 07-01-02 / test_exclude_outputs |
| 31-33 | 指定値を語分割しない | 07-01-02 / test_exclusion_core_boundaries,test_exclude_outputs |
| 35-37 | NFD 入力と NFC 指定を同一視しない | 07-01-02 / test_exclusion_core_boundaries,test_exclude_outputs |
| 45-47 | 除外で空いた順位を残る語で満たす | 07-01-01 / test_exclude_tracer |
| 55-57 | 全語を除外する | 07-01-02 / test_exclude_outputs |
| 59-61 | 除外指定なし | 07-01-02,07-03-02 / outputs,compatibility |
| 69-71 | 入力取得と復号の失敗 | 07-02-01 / test_exclude_errors |
| 73-75 | 不正な上位件数は入力取得より先に失敗する | 07-02-01 / test_exclude_errors |
| 83-85 | help の確認 | 07-02-02 / test_exclude_help |
| 87-89 | 先頭がハイフンの値 | 07-02-01 / test_exclude_parser |
| 91-93 | 除外語の欠落 | 07-02-01 / test_exclude_parser |
| 95-97 | 空白区切りの先頭ハイフン値 | 07-02-01 / test_exclude_parser |
| 99-101 | 空白区切りの負数形の値 | 07-02-01 / test_exclude_parser_tracer |
| 103-105 | ファイル名を除外語として消費する | 07-02-01 / test_exclude_parser |
| 107-109 | 空白区切りで受理する負数形の境界 | 07-02-01 / test_exclude_parser |
| 111-113 | 負数形の範囲外は等号形式で指定する | 07-02-01 / test_exclude_parser |
| 121-123 | 幅によらず両方の除外例を確認する | 07-02-02 / test_exclude_help |
| 131-133 | 一意な省略形の受理 | 07-02-01 / test_exclude_parser |
| 135-137 | help で完全形を推奨する | 07-02-02 / test_exclude_help |
| 139-141 | 既存オプションの省略形を維持する | 07-02-01 / test_exclude_legacy_parser_boundaries |
| 149-152 | 表示順で上位の集合を変えない | 07-03-01 / test_exclude_integration |
| 160-163 | 除外後の分母を上位選択で減らさない | 07-03-01 / test_exclude_integration_tracer |
| 165-168 | 割合の分母が0になる | 07-03-02 / test_exclude_percent |
| 170-173 | 空入力と語のない入力の割合 | 07-03-02 / test_exclude_percent |

## Spec-less fallback / flagged assumptions (not resolved)

07-SPECなし、spec-section edges/prohibitionsともpresent:false/dataRows:0/supplied:false。default-ON fallbackを適用し、REQUIREMENTSの原文参照文字列を入力してinstalled edge-probeを実行した。決定論的結果は変更しない：

| requirement_id | category | status | verification | disposition |
|---|---|---|---|---|
| REQ-14 | unclassified | unresolved | null | FLAGGED assumption、07-01/02/03へ引継ぎ |
| REQ-15 | unclassified | unresolved | null | FLAGGED assumption、07-02へ引継ぎ |
| REQ-16 | unclassified | unresolved | null | FLAGGED assumption、07-01/03へ引継ぎ |

coverage = applicable:3, resolved:0, unresolved:3, unclassified:3, byVerification explicit:0/backstop:0。自然言語の具体シナリオを計画済みでも、classifierの未分類を自動resolved/dismissedへ変換しない。別の研究仮定A1だけは07-RESEARCH.md「A1 Resolution」で解消済み。現物parser/mainの852 checks / 0 failuresと既存関連111 passed / 7.72sを根拠に、07-02-01は_parse_optionalのaction同一性/明示値なしに基づく局所A/O分類と_parse_known_argsのfinally状態復元を恒久実装する。分類時に即エラーを送出せず、既存action消費時の診断優先順を保持する。probe.py/jsonの.planning/tmp所在は一時証拠で実行時残存を前提にせず、RESEARCHへ方式・oracleを永続化済み。製品試験はpendingで、A1解消を上記edge3件/prohibitions3件の解消へ波及させない。製品方針の再承認は不要。

## Prohibition recall → precision → canonical projection

各REQに対し「作者が望まない何へ黙って変わり得るか」をrecallした。REQ-14:隠れた既定除外・意味除外・入力改変・保存・外部送信・重複処理・語境界・値評価・順位破壊・回数変更。REQ-15:自然言語的な同一視・受理と一致混同・狭幅破断・例欠落・入力要求・誤診断・省略説明不足・翻訳誤読・保証過称・help失敗。REQ-16:成果/受入過称・先行未確認解除・分母不正・丸め差・NaN・top/sort誤順・無除外回帰・入力改変・過去文書改変・誤った対応保証。

precisionで通常の正確性・非破壊・空処理・回数/文法等はedge/試験/reviewへDROP。入力の評価・外部送信・privacy canonはASVS threat_modelと後続secure-phaseへcanon-referralし、二重のprohibitionを作らない。製品の隠れた意味変更と説明/報告の透明性だけをKEEP、各REQ1件（計3件）。installed probe-core.cjsのprojectProhibitionsを実際に呼び、その出力を各PLANのmust_haves.prohibitionsへ一件ずつ転記した。status unresolved、verification nullはserializerが省略、descriptorなし。verification test/judgment・check_*の仮設は一切追加しない。下流dispositionはunverified/flaggedであり、試験greenで解除しない。

No-silent-drop: edges surfaced3 = authored truths0 + flagged assumptions3。prohibitions surfaced3 = authored prohibitions3 + omitted0。先行Phase01/02/04/06のhuman_neededと既存prohibitions（Phase06の2件を含む）は別途そのまま未確認。

## Installed contributions / detector outcomes

`loop render-hooks plan:pre --raw`のplanner contributions全文を受領して読み、API coverage / assumption-delta / schema / securityを適用した。assumption-delta scan 7はdetected:false/signals:[]、checkpoint不要。最終PLAN3本+ROADMAP Phase07 sectionをinstalled api-coverage.cjsへ渡しdetected:false/signals:[]/exit1を実測（正常なnegative、skippedでない）。schemaはROADMAP/CONTEXT/RESEARCH/全PLANのORMパターン走査でrequired:false/files:[]。API coverage checkpoint・schema pushは不要。securityは全3 PLANにASVS L1/high blocking threat_model、phase固有T-07-01〜09、予約SCだけ共通。新規one-way decisionなし。07-02/03のone-way ratingは既決D-09/10,D-17/18を保存し、installed構造検査の一般warningがあっても再checkpointしない。

## Command grounding / baselines

既存ソース・試験・設定・規範参照はgit ls-filesの出力で確認済み。新規実装対象はtests/test_exclusion.py、他production/testは既存trackedファイル。新規test namesはsearchで0件（pending_creation）。直接node IDでpytestがselector欠落を終了4、0 collectedを終了5として遮断し、各PLAN表のminimum collectedを実行前後に照合する。全deselectedをpassにしない。

今回の既存baseline（除外未実装の合格とは異なる）：
- 継承aggregator command: 9 passed / 4 subtests、0.01s。
- tokenizer+aggregator command: 15 passed / 4 subtests、0.01s。
- 継承CLI command: 1502 passed / 6 subtests、69.05s。

full/CLI commandは既存prior_verify_commandsを継承し、task focusedと異なるTMPDIR basetempを使う。fullは研究実測66.65s、今回未再実行。CLI suiteも30/60秒以内とは主張しない。両方とも各wave終端の必須gateだけへ配置し、task verifyから除いた。新規selectorは-k 'not wave_terminal'で代表を実行し、重い追加直積・故障コピーはparameter idで分離するが、フィルタなしwave gateで全件必須。表のminimumはtask実行件数にも適用、assertion/oracle/全回帰範囲の削減なし。taskはtargeted予算20秒+短い既存回帰で合計30秒以内とし、実装時に測定・超過なら重い追加組合せの配置を調整する。新規test実行は未実施。

今回revisionで選んだ既存focused commandを実行した結果：pipeline（既存MinCountPipelineTests::test_min_count_pipeline、test_min_length_full_pipeline、test_percent_two_thirds_e2e、test_sort_selected_pairs_e2e）は7 passed / 0.28s、parser/help（usage_errors/help_error_order/exact_option_names/existing_grammar/help_error_precedence/argument_diagnostics/help_contract）は111 passed / 1391 deselected / 6.29s、継承aggregatorは9 passed / 4 subtests / 0.01s。全文はVALIDATIONと各PLANのverifyに同期。研究の111 tests / 7.72sとは別実行で、除外機能の合格を意味しない。

## Revision iteration 1 / 3

checkerのresearch_resolution/blockerはA1の根拠付き研究解消と採用方式の同期で対応。nyquist_compliance/warningはtaskの短時間feedbackと必須wave終端CLI/full gateの分離で対応。D-01〜19・G2・3直列waves/6tasks・ASVS L1/high・tracer/reversibility gates・MVP falseを維持。未分類edge3件とdescriptor-less禁止3件はunresolvedのまま。新規製品試験の時間/合格は未測定、実装時に予算と全件gateを確認する。

verify-command-pathsを修正後12 automatedへ再実行し、全行status:not_applicable/severity:none、blocker0/warning0/readError:null。Python commandは認識文法外であり、パス解決成功の意味ではない。別途bash -nと直後fails_whenを全12件確認し、現物既存selectorのfocused回帰を上記のとおり実行した。新規selectorはpending_creation/実行件数guardのまま。

## Structural verification / parent boundary

PLAN3本のfrontmatter.validateとverify.plan-structureは全てvalid:true、2 tasksずつ。12 automated bodiesをbash -nで全てexit0確認、全taskの直後fails_when・最大5変更ファイル・tracked既存参照・closing output・9固有threat重複なし・27 Scenario/19 D-IDの監査表掲載も読み取り検査で確認した。git diff --checkもexit0。07-02/03のwarningは既決one-wayにcheckpointがないという一般検査のみ、例外根拠を各PLANに記載。独立checker/coverage/state更新とcommitは親に委任し、ここではbranch/push/PR/kanban遷移/実装を行わない。planningの新規ファイルは親がまとめて追跡・commitする。
