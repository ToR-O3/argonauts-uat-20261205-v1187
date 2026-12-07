# Phase 08 — 多ソースcoverage audit

対象計画: `08-01-PLAN.md`（wave 1、2 tasks）。これは計画coverageであり実行成功・人の受入ではない。正本は同phaseのCONTEXT/RESEARCH/PATTERNS/VALIDATION、`.planning/STATE.md`・ROADMAP・REQUIREMENTS・`.planning/argonauts/r-90a78ef7-prd.md`。

## Source Audit

| SOURCE | ID | Feature/Requirement | Plan/task | Status | Notes |
|---|---|---|---|---|---|
| GOAL | ROADMAP Phase8 | 試験用の main で、プロジェクトの試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q、Python 3.1 | 08-01 / 1,2 | COVERED | 既存Goal原文をそのまま保持。表示は途中までだがCONTEXT/PRDが両版6件・製品不変を具体化する。Goalを書換えない |
| REQ | REQ-17 / FR-201 | 両版の既存境界4件 | 08-01 / 1,2 | COVERED | requirements frontmatterに明記。機械分類未解消は下記FLAGGED |
| REQ | REQ-18 / FR-202 | 両版の誤修正検出2件 | 08-01 / 1,2 | COVERED | requirements frontmatterに明記。機械分類未解消は下記FLAGGED |
| CONTEXT | D-01 | min-length値とruntime targetのみ | 08-01 / 1,2 | COVERED | 一括tracer、期待全bytes比較 |
| CONTEXT | D-02 | 他target/検出先/製品/依存/期待を保持 | 08-01 / 1,2 | COVERED | 他試験追加なし・manifest・diff照合 |
| CONTEXT | D-03 | 4条件、変換後下限、終了2、空stdout、未読 | 08-01 / 1 | COVERED | 既存helper・assert不変 |
| CONTEXT | D-04 | 全角top・t/f JSON・--後filename | 08-01 / 1,2 | COVERED | 固定出力＋改行とstderr・未読保持 |
| CONTEXT | D-05 | runtime全角space失敗3名 | 08-01 / 1,2 | COVERED | 新targetと両版fault.xmlの外部照合 |
| CONTEXT | D-06 | global全角top下限不一致 | 08-01 / 2 | COVERED | exclusion0〜3の全失敗名・AssertionError本文 |
| CONTEXT | D-07 | 同Python子・REDと復元GREEN・error排除 | 08-01 / 1,2 | COVERED | 既存証拠assert不変、復元XML/logの照合 |
| CONTEXT | D-08 | 版別pre/full・post/6/full・集合差 | 08-01 / 1,2 | COVERED | 既知6失敗のbaseline非zeroを許容、unexpected別記 |
| CONTEXT | D-09 | 指定Python/pytest存在版 | 08-01 / 1,2 | COVERED | 固定2実行ファイル・3.12のPYTHONPATH、別Python不可 |
| CONTEXT | D-10 | 版別証拠・厳密差分・Scratch | 08-01 / 1,2 | COVERED | 8実行単位分離、秘密env dumpなし、原本非commit |
| CONTEXT | D-11 | 親AD/RULE・受入待ち保持 | 08-01 / 1,2 | COVERED | 記録とmanifest、human_needed解除なし |
| CONTEXT | D-12 | 新基盤なし・PRD再照合/学び引継ぎ | 08-01 / 1,2 | COVERED | HANDOFF、PRD自体無変更 |
| RESEARCH | Summary / Architectural Responsibility Map | 試験保守・検証記録の責務、製品変更なし | 08-01 / 1,2 | COVERED | 製品→試験への逆依存なし |
| RESEARCH | Standard Stack / Package Legitimacy Audit | 指定2環境、既存pytest、導入なし | 08-01 / 1,2 | COVERED | installs不要、予約T-08-SC維持 |
| RESEARCH | Architecture Patterns 1 | 分類/変換/下限の区別、-1_0版差・-10共通 | 08-01 / 1 | COVERED | -1e3などで代替しない |
| RESEARCH | Architecture Patterns 2 | 除外限定ASCII、既存72検出先 | 08-01 / 1,2 | COVERED | 検出先本体不変、Unicode3件照合 |
| RESEARCH | Architecture Patterns 3 | fault.xml保存→復元result.xml | 08-01 / 1,2 | COVERED | 外側GREENを詳細証拠で補う |
| RESEARCH | Don't Hand-Roll | parser/runner/helper/JUnit基盤/CI追加なし | 08-01 / 1,2 | COVERED | 既存harness＋試験外標準XMLのみ |
| RESEARCH | Pitfalls 1〜3 | 3.14現状成功・旧runtime見逃し・復元失敗 | 08-01 / 1,2 | COVERED | 両編集一括、RED/GREENと詳細証拠を分離 |
| RESEARCH | Pitfalls 4〜7 | directory番号/symlink・exit混同・上書き・計数 | 08-01 / 1,2 | COVERED | 実体重複排除、8単位分離、classname/name集合、subtestは件数と混同しない |
| RESEARCH | Pitfall8 / Assumptions / Open Questions | 先行受入と基準鮮度、変更後未実測 | 08-01 / 1,2 | COVERED | baseline新規採取とHANDOFF、選択待ちではない |
| RESEARCH | Environment Availability / Validation Architecture | 版/環境・Quick/Fullコマンド・既存基盤 | 08-01 / 1,2 | COVERED | 各版6 selector収集確認、Full別予算、TDDなし |
| RESEARCH | Phase Requirements → Test Map / mandatory JUnit | 未読/境界/変異/全回帰/外部証拠 | 08-01 / 1,2 | COVERED | 全部をacceptance criteriaとverifyに対応 |
| RESEARCH | 変更前実測基準 / Evidence Ledger | 3.12既知6失敗・3.14空、post-pre差 | 08-01 / 1,2 | COVERED | 調査結果をpost成功へ転記しない、鮮度再採取 |
| RESEARCH | Security Domain | 入力境界・起動誤認・証拠上書き・argv | 08-01 / 1,2 | COVERED | ASVS1/block high、T-08-01〜03、SC |
| RESEARCH | Sources / Metadata / 引継ぎ | 公式文書と実行版の区別・観測範囲 | 08-01 / 1,2 | COVERED | 他Python保証なし、PRD再照合と学び |

Deferred Ideas、研究で明示した対象外は計画へ追加しない。GOAL/REQ/RESEARCH/CONTEXTに未計画の要求なし。以下のFLAGGEDは要求欠落ではなく分類器の未解消結果であり、そのまま後続へ渡す。

## PRD aggregate全受入との対応

| 原本節 | 受入項目 | Task |
|---|---|---|
| FR-201・AD-202 / 差分spec「4条件で同じ下限診断」 | 除外なし/完全形/e/exで-10→下限、終了2/stdout空/未読 | 1 |
| 既存省略形と全角負数保持 | top -５、JSON正確値＋改行、stderr空、--後-filenameとpear出力 | 1 |
| FR-202・AD-203 / 「除外値制限の無効化」 | runtime→parser、if False、fault失敗名3件全て、別値代替不可 | 1,2 |
| 「全体のASCII限定化」 | 全角topの下限不一致・exclusion0〜3・AssertionError・全失敗名 | 2 |
| 「環境障害を誤検出としない」 | 同sys.executable、子exit1/failure/no error、復元exit0、pytest不在拒否 | 1,2 |
| SM-201/202・AD-204 / 「両版の受入記録」 | baseline→同条件post、対象6GREEN、版別全suite集合差、既存失敗別記 | 1,2 |
| RULE-201/202・AD-201 / 「差分で保守範囲」 | 固定2か所、他target/試験/製品/依存不変、skip/期待弱化なし | 1,2 |
| Change boundary / Inherited Invariants / Deferred | PRD再照合・学び、親AD-1〜10/RULE-1〜7・人確認待ち・文書差維持 | 1,2 |

## SPEC-less fallback — FLAGGED原本

SPECless fallback ON(default)、EDGE_ABSENT=true、PROHIB_ABSENT=true。phase SPEC/UI-SPEC/AI-SPECは新設しない。

```json
{"items":[{"requirement_id":"REQ-17","category":"unclassified","status":"unresolved","verification":null,"resolution":null,"reason":null,"probe":"unclassified — review manually"},{"requirement_id":"REQ-18","category":"unclassified","status":"unresolved","verification":null,"resolution":null,"reason":null,"probe":"unclassified — review manually"}],"coverage":{"applicable":2,"resolved":0,"unresolved":2,"unclassified":2,"byVerification":{"explicit":0,"backstop":0}}}
```

REQ-17/18のREQUIREMENTS本文は参照リンクのみ。両行とも **FLAGGED assumption（unclassified/unresolved/verification=null）** のまま。勝手なshape付与、auto-resolved/backstop化、削除はしない。PRD詳細は別途全て上表とTaskに計画した。edge 2 surfaced = 0 resolved truths + 2 explicit flagged assumptions。計画網羅と分類解消を混同しない。

## Fallback prohibition recall（公式prohibition-probe.md準拠）

各REQについて原問「What could this feature silently become that the author would NOT want, but the spec does not forbid?」でrecallし、precisionでroutine engineering・既に明示された禁止・canonを分離した。入力リンク先の詳細PRDを参照しても新しい製品方針は補作しない。

| REQ | recall候補（各10） | precision |
|---|---|---|
| REQ-17 | 片版だけの合格、下限を欠落診断に置換、入力既読、Unicode除去、省略形変更、終端の誤解析、JSON改行欠落、版別期待、他試験skip、製品修正 | 全て通常の正確性または既にD-01〜04/D-08/09・RULE-201/202で明示済みの制限。新しいbespoke values/safety/ethics禁止として保持しない |
| REQ-18 | tracer見逃し、別値失敗だけの合格、子起動失敗を成功、JUnit errorを成功、復元REDの隠蔽、別Python使用、fault上書き、前後集合未比較、ログの秘密値漏れ、未実施受入を完了と呼ぶ | 最初の8は通常の正確性/既に仕様の禁止。秘密値はcanon securityで新規mintせずASVS/T-08-03とsecure-phaseへ参照。未実施受入の扱いは親PRDとD-11/12の明示契約で、未規定の新規values要求にしない |

保持0、dismissedとしてmintしたitem0、未解消の新規prohibition0。共有 `bin/lib/probe-core.cjs` の **projectProhibitions([])** を実行し出力 **[]**、exit0。PLAN frontmatter `must_haves.prohibitions: []`へ同じ結果を採用。保持item数0 = projection0 + 新規flagged0。check_kind/check_target/check_rule/check_violation_fixture等の捏造なし。先行工程の本物のprohibitionsはこの0件と相殺せず、STATE/親PRDの未確認状態で継承する。

## Goal-backward / dependency / budget

利用者が両版で境界と誤修正を検査できる → PLANの6 truths → 既存test_cliとBASELINE/ACCEPTANCE/HANDOFF → parser正本・mutation target・XML記録へのkey_links、という順で導出。成果物は作成taskがあり到達可能、新symbolなし。

| Task | needs | creates | checkpoint | 依存 |
|---|---|---|---|---|
| 08-01-01 tracer | Phase7追跡正本、指定2Python/pytest、固定PRD | 2か所保守、BASELINE、ACCEPTANCE quick記録 | なし | Phase7の実装、先行人受入は不要 |
| 08-01-02 auto | Task1原本・版別基準/Quick証拠 | Full/XML/diffのACCEPTANCE完成、HANDOFF | なし | 08-01-01 |

単一計画wave1・同一試験ファイルを一括保守。task1の一方だけの修正を独立planへ分断しない。task2は検証の拡張であり新しい製品層は作らない。2 tasks、task1変更3ファイル、task2変更2ファイル。estimate-calibration: factor1/sample_count0/confidence low。raw16000 × factor1 = tokens16000。標準粒度は件数目標でなくこの一つの関心から決定。分割はyolo自動承認対象、他の必須質問を自己選択していない。公式/入力に新規の依頼者必須質問なし。

## 実行可能性・公式seam実測

- `git ls-files -- tests/test_cli.py wordfreq/__main__.py pyproject.toml`は3正本を返す。ミラーを正本として採用しない。
- 指定3.12: Python3.12.15 / pytest9.0.3、指定3.14: Python3.14.9 / pytest9.2.0を再確認。両版の3 node selectorを `--collect-only -q -p no:cacheprovider` で実行し、exclusion0〜3＋2変異の6件を収集、各exit0。実装や変異の試験本体は計画中実行していない。
- 全8 `<automated>` bodyはbash -nでexit0。後続生成のScratch verify-evidence.pyだけはtarget本体未存在をUNVALIDATABLEとして明記、実行前ast.parseと実証が必要。
- prior_verify_commandsの対象関数名を再利用。ただし先行の `not wave_terminal` と汎用python3は本phaseでは受入条件違反となるため採用せず、D-09固定実行ファイルと6件selectorへ置換した。
- `loop render-hooks plan:pre`のplanner contributionsを全文読込み。API detectorをPLAN全文＋Phase8節に実行しexit1のtyped `detected:false`、signals空。skippedではないためAPI checkpoint省略、架空COVERAGE行なし。
- `query assumption-delta scan 08 --json`: typed `detected:false`、signals空。noun変更/判断を捏造せずcheckpoint省略。
- phase/CONTEXT/RESEARCH/PLANのORM pathパターン走査: schema filesなし、schema push省略。
- graphify disabled、project skills/HERMES.mdなし、agent-skills gsd-planner --skills-only空、追加導入なし。
- 最終 `frontmatter.validate --schema plan`: valid=true、missing/invalidValue空。`verify.plan-structure`: valid=true、errors=[]、warnings=[]、task_count=2、tracer→auto。検査successは実装・受入successではない。

## 計画作成の変更境界

新規PLANと本SOURCE-AUDIT、ROADMAPのPhase08計画placeholderのみ。ROADMAP既存Goal、他phase、STATE/REQUIREMENTS/config/state.json、PRD、tests/product/dependenciesは編集しない。入力時点でROADMAPはPhase8登録がdirtyであり、その登録内容を保持した上でplaceholderだけ局所更新する。commit対象はこれら明示3ファイルに限定し、他のdirty/untrackedを含めない。Scratch scriptsはcommitしない。branch作成/切替・push・publish・kanban lifecycle操作なし。
