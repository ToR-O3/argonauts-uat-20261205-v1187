---
phase: 08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si
verified: 2026-12-07T18:54:33Z
status: human_needed
score: 6/6 must-haves verified
behavior_unverified: 0
overrides_applied: 0
covered_files:
  - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-01-PLAN.md
  - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-01-SUMMARY.md
  - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-ACCEPTANCE.md
  - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-BASELINE.md
  - .planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-HANDOFF.md
  - pyproject.toml
  - tests/test_cli.py
  - wordfreq/__main__.py
covered_digest: "v4:sha256:32f524305ba595b41ba5df9970cf9e53e26b63e4218e5ec98f5a57946536a0c5"
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
  skipped: true
  reason: workflow.context_coverage_gate is false
flagged_assumptions:
  - {requirement_id: REQ-17, category: unclassified, status: unresolved, verification: null, flagged: true}
  - {requirement_id: REQ-18, category: unclassified, status: unresolved, verification: null, flagged: true}
human_verification:
  - test: "REQ-17のunclassified/unresolved/verification=nullの分類不能FLAGGEDを人が確認する。"
    expected: "FR-201の両版境界GREENを、分類解消・requirements完了・人受入へ変換しない。未確認ならFLAGGEDを保持する。"
    why_human: "08-01-PLAN:83-90と08-SOURCE-AUDIT:54-62。検証者に未分類edgeを独断でresolved/dismissedへ変換する権限がない。"
  - test: "REQ-18のunclassified/unresolved/verification=nullの分類不能FLAGGEDを人が確認する。"
    expected: "FR-202の故障検出・復元GREENを、分類解消・requirements完了・人受入へ変換しない。未確認ならFLAGGEDを保持する。"
    why_human: "08-01-PLAN:83-90と08-SOURCE-AUDIT:54-62。具体的JUnit証拠は分類不能の権威的解消とは別である。"
  - test: "Phase06の人確認3項目と未確認prohibitions2件を、既存記録のままマージ時の人受入へ引き継ぐ。"
    expected: "helpの符号位置長の明瞭性・通知の原因と修正方法・自動成功と人受入/利用者成果の区別は未確認。06-UATやVERIFICATION frontmatterのpassを人判断実施と読み替えない。"
    why_human: "06-VERIFICATION:27-36,182-205と08-HANDOFF:28-36。本文human_neededと機械statusの不整合を検証者が承認へ転換できない。unverified-prohibition — human review recommended。"
  - test: "Phase07の人確認7項目と未確認prohibitions3件、先行Phase01/02/04のhuman_neededをマージ時の人受入へ引き継ぐ。"
    expected: "helpの明瞭性・受理と一致/Unicode比較の区別・エラー修正の理解、REQ-14/15/16分類不能3件、禁止条件3件、先行人受入を未確認のまま保持する。"
    why_human: "07-VERIFICATION:50-71,251-294と08-HANDOFF:29-36。機械上passedと本文human_neededが併存しているため、技術GREENを人の判断の代用にしない。unverified-prohibition — human review recommended。"
---

# Phase 08: CLI試験のPython 3.12・3.14互換性 — 独立検証

**Status:** human_needed  
**Score:** 技術truth 6/6 VERIFIED、behavior_unverified=0。人判断・分類不能FLAGGEDは技術得点に含めない。  
**Re-verification:** No — 本phaseの既存VERIFICATIONなし。  
**Checkout:** 供給root、branch `argonauts/line/r-90a78ef7`、検証時HEAD `88442696f0f7ffd17c9a8147a3983f53c391aeca`。

## Phase Goal / 目標の正本

公式 `query roadmap.get-phase 08 --pick goal` の原文：

> 試験用の main で、プロジェクトの試験（PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q、Python 3.1

末尾の切れを修正していない。公式queryは `success_criteria: [] / mode: null`。08-SOURCE-AUDIT:9の説明に従い、PRDのREQ-17/FR-201・REQ-18/FR-202、全8 Scenario、AD-201〜204、CONTEXT D-01〜12、PLAN全6 truthsを使って具体的な達成を検証した。SUMMARYの完了主張だけを根拠にしない。

## Goal Achievement

### Observable Truths

以下は08-01-PLAN frontmatter原文。全truthにコード・実配線・実行証拠を対応付けた。

| # | Truth | Status | Evidence |
|---|---|---|---|
| 1 | 指定Python 3.12・3.14で境界exclusion0〜3と対象変異2件がそれぞれ6件すべて合格する。 | ✓ VERIFIED | 既存8runのpost-target XML各6、failure/error/skipなしを独立解析。さらに本verifierが両版の境界関数とruntime/globalの名前付き試験を別々に再実行し、各版4+1+1 passed。 |
| 2 | 4条件で--min-length -10と--top -５は終了2・stdout空・下限診断・入力未読を維持し、省略形JSONと引数終端の既存成功経路も保持する。 | ✓ VERIFIED | tests/test_cli.py:533-554→1666-1686。両版の新規境界4件GREEN。固定JSON/改行/stderr、top全角、filename保持とpear出力、同一process Mock read.assert_not_calledが実行された。 |
| 3 | 両版のruntime fault.xmlに指定された全角負数spaceの3失敗名がすべてあり、global故障は全角topの下限診断不一致で検出される。 | ✓ VERIFIED | 既存/新規両方の実fault.xmlを標準ElementTreeで解析。runtimeは312=3、314=15 failuresで指定3名を各包含。global各4名、全failureにtop -５行・期待下限/実値欠落の不一致・AssertionError。 |
| 4 | 各変異の子は親sys.executableで終了1・failureあり/errorなし・AssertionErrorとなり、復元後は終了0・failureなしとなる。 | ✓ VERIFIED | tests:721-736の不変harness。新規runtime/global各版の名前付き試験GREENによりexit assertを実行。新規/既存fault errorなし、復元result.xml failure/error/skipなし。runtime復元72、global復元4。 |
| 5 | 同一版・cwd・環境の全試験前後失敗集合差に新規失敗がなく、既存失敗と環境障害を別記できる。 | ✓ VERIFIED | 既存8runのJSON/exit/log/XMLを独立照合。版内env/cwd/executable一致、312 pre既知6件→post空、314前後空、error/skip全0、post−pre空。補助literal設定障害はACCEPTANCE:50-60で分離。 |
| 6 | コード差分は境界値1個とruntime-exclusionのtarget1行だけで、製品・依存・検出先・既存受入待ちは変わらない。 | ✓ VERIFIED | 開始原本に一意な固定2置換した全bytesと現test_cliが一致。347 manifest原本hashを全再検算し、製品/依存/他試験不変。後発VALIDATIONと親trackingの変更は別列挙し、不変と偽称しない。HANDOFFの未確認状態保持を照合。 |

**Score: 6/6技術truth。** 状態/順序/復元は名前付き行動試験で裏付け、presence-only判定なし。overrideなし、coincidental-relianceの具体的根拠なし。版別実行ファイル・環境は明示された前提であり未宣言の偶然ではない。

### Required Artifacts

公式 `query verify.artifacts <08-01-PLAN.md>` はall_passed=true、4/4。

| Artifact | L1/L2/L3判定 | 詳細 |
|---|---|---|
| tests/test_cli.py | ✓ VERIFIED | 存在・実アサーション・pytest収集/実行。新symbolなし。453-473の検出先、533-554の境界、693-736の隔離変異、1666-1686の未読helperが実CLIへ接続。 |
| 08-BASELINE.md | ✓ VERIFIED | HEAD/env/原本hashと版別pre記録。参照先8runを実読し3.12既知6と3.14空集合に一致。 |
| 08-ACCEPTANCE.md | ✓ VERIFIED | post/集合差/全失敗名/診断/復元/厳密diff/全PRD受入対応。参照する実XMLを独立再解析して一致。 |
| 08-HANDOFF.md | ✓ VERIFIED | PRD再照合、環境採取の学び、Phase06/07人待ち/禁止条件/FLAGGEDと権限境界を保持。SUMMARYから参照され後続へ接続。 |

### Key Link Verification

公式 `verify.key-links` は**2/3、all_verified=false**。最後のlinkは `Target not referenced in source`。これは見逃さず、実際の方向を次のように検証した。

| From → To | Via | 判定と実証 |
|---|---|---|
| tests → wordfreq/__main__.py | 境界→helper→main/build_parser | WIRED。tests:535/544/1668/1682、CLI:89/111-120。実processとsubprocessの境界試験が両版成功。 |
| tests → tests | runtime→parser、global→legacy boundaries | WIRED。tests:718-723、検出先:457/534。新規変異実行も成功し、各targetのXMLへ到達。 |
| tests → ACCEPTANCE | fault/result/log/外側JUnit→試験外記録 | WIRED（人手コード追跡＋独立自動照合）。tests:730-734がScratchに証拠を生成し、ACCEPTANCE:5-6/62-129が実体path/全名/診断を記録。製品/試験がplanning文書をimportしないことは所有境界どおりであり、文字列referenceの不在を未接続と誤認しない。 |

第3行は承認overrideや機械query成功への書換えではなく、宣言された試験外データフローの実証で最終WIREDと判断した。

### Data-Flow Trace (Level 4)

| 値 | Source → Output | 判定 |
|---|---|---|
| 下限診断/未読 | 実argv→build_parser type=int→main下限→stderr/SystemExit、読取前終了 | FLOWING。固定mock出力ではなく実CLIと同一processの未読assert。 |
| JSON/pear | 実一時入力→FileSource→既存集計/書式→stdout | FLOWING。JSON固定値/改行と1\tpear\nを比較。 |
| 故障/復元記録 | 隔離コピーへの一意変異→同版pytest→failure XML保存→原文復元→GREEN XML→外部記録 | FLOWING。番号directoryを意味とせずXMLの失敗関数で同定、resolveによるsymlink重複排除。 |

## Behavioral Spot-Checks / 新規独立実行

本verifierはfull suiteを再実行していない。下記は各々名前付き試験で、単一commandはいずれも10秒未満。製品treeを変異させず、コピー/ログは許可されたScratchだけに書く。

共通引数：`-m pytest -q -p no:cacheprovider --basetemp=<O/label-temp> --junitxml=<O/label.xml>`。312は指定PYTHONPATH付き `/usr/bin/python3`、314はPRD指定venvでPYTHONPATH未設定。完全argvはOのJSONに保存。

| 版 / selector末尾 | 実出力 | exit |
|---|---|---|
| 312 / test_exclude_legacy_parser_boundaries | 4 passed in 0.57s | 0 |
| 314 / test_exclude_legacy_parser_boundaries | 4 passed in 0.73s | 0 |
| 312 / test_exclude_parser_mutations[wave_terminal-runtime-exclusion] | 1 passed in 5.43s | 0 |
| 312 / test_exclude_parser_mutations[wave_terminal-global-negative] | 1 passed in 2.21s | 0 |
| 314 / test_exclude_parser_mutations[wave_terminal-runtime-exclusion] | 1 passed in 7.32s | 0 |
| 314 / test_exclude_parser_mutations[wave_terminal-global-negative] | 1 passed in 2.13s | 0 |

新規の各変異fault.xmlも再解析し、指定Unicode3名/global全角top不一致・AssertionError・errorなし・復元GREENを確認した。

**O（新規証拠絶対path）:** `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-verifier-independent`。`report.json`、`mutations-report.json`、各label `.log/.xml` と `-temp/` が対応する。

### Probe Execution

本phaseに恒久probe-*.sh宣言なし。計画で指定された試験外 `verify-evidence.py` を全文読んだ。元scriptは原本manifest不変を要求し、今は正式VALIDATION/親trackingが後から変わったため、そのまま再実行して成功と偽称しない。品質leafのscriptを本verifierが実行した際もROADMAPのbytes差でAssertionErrorとなった。これはソース回帰ではなく比較時点の制約であり、失敗を記録した上で自作の独立照合へ切り替えた。

実行した独立probe：

- `PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 "$TMPDIR/phase08-verifier-check.py"` → exit0、`PASS independent raw XML, eight runs, exact bytes, manifest separation, named behavioral checks`。
- `PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 "$TMPDIR/phase08-verifier-mutations.py"` → exit0、`PASS all fresh mutation XML and restorations`。

元script・元manifest・元JUnit・元受入原文を変更/上書きしていない。

### 既存正式8runの独立照合

E = `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`。

| 版 | pre-full | pre-target | post-target | post-full | 新規失敗 |
|---|---|---|---|---|---|
| 312 | 6 failure / 通常case3437 / exit1 | 6 failure / exit1 | 6 passed / exit0 | 3437 passed・10 subtests / exit0 | ∅ |
| 314 | 3437 passed・10 subtests / exit0 | 6 passed / exit0 | 6 passed / exit0 | 3437 passed・10 subtests / exit0 | ∅ |

312のpre失敗名はexclusion0〜3とwave_terminal-runtime-exclusion/global-negativeの6件ちょうど、314 preは空。classname/nameをキーに解析し、error/skipは全run 0。版内env/executable/cwd一致、3.14へ3.12 PYTHONPATHの混入なし。

両版runtime指定名（XML name属性そのもの、単一backslash）：

```text
test_exclude_parser[-\uff15-space---exclude]
test_exclude_parser[-\uff15-space---e]
test_exclude_parser[-\uff15-space---ex]
```

runtime全名はEのACCEPTANCE:75-105とO/report.jsonに全列挙し、独立解析が一致した。314の他12名のみで代用しない。globalは両版exclusion0〜3全4名、全failureで `"--top", "-５"`、期待 `--top must be >= 1`、実際 `argument --top: expected one argument` の不一致を確認。fault/resultはEの版別post-target-temp内、今回の実体はruntime `_0` / global `_1`。復元は各72/4 caseで全GREEN。子exitはXMLから推定せず不変harnessのassertと外側GREENで裏付けた。

親literal suite 3437 passed/10 subtests（135.43秒）と回帰6files 3434 passed/10 subtests（135.40秒）は提供された親実測として区別し、自分の再実行と呼ばない。

### 差分/manifestの時点分離

保存原本347 entriesのhashを再計算し、許可2置換の期待全bytesと現test_cli全bytesが一致。現時点で開始manifestと異なるのは次の5 pathsのみだった：

- tests/test_cli.py：指定2か所。
- 08-VALIDATION.md：公式post gateの意図した更新。
- .planning/ROADMAP.md、.planning/STATE.md、.planning/state.json：親tracking更新（自分の変更ではない）。

製品/依存/他試験・PRD/承認済み仕様設計は開始bytesと同一。baseline以降の実commit diffも試験2か所だけ。`git diff --check ad1fa5d2f636b64d3768c6ebceca6509ee49c4f5 --` はexit0。既存dirty/untrackedをstage/復元しない。

## Requirements Coverage

| Requirement | Source Plan | Description | 判定 | 実証 |
|---|---|---|---|---|
| REQ-17 | 08-01 | r-90a78ef7/FR-201：既存境界4件を両版で検証 | 技術SATISFIED / 分類・受入NEEDS HUMAN | truths1/2/5/6、両版新規4件、下限/Unicode/JSON/終端/未読。unclassified/unresolved/null FLAGGEDは保持。 |
| REQ-18 | 08-01 | r-90a78ef7/FR-202：誤修正検出2件を両版で検証 | 技術SATISFIED / 分類・受入NEEDS HUMAN | truths1/3/4/5/6、両版新規2変異、指定Unicode全3名/global診断/復元/同版子。unclassified/unresolved/null FLAGGEDは保持。 |

REQUIREMENTS Phase08割当はこの2 IDのみでPLAN unionと一致、orphanなし。Pending/未チェックを変更せず、requirements-completed空の契約を保持。

全PRD Scenario対応：4条件下限→truth2、top全角→2/3、省略形と終端→2、runtime無効化→3/4、global ASCII限定化→3/4、両版受入記録→1/5、環境障害拒否→4/5、保守範囲→6。RULE-201/202・AD-201は厳密bytes、AD-202は境界、AD-203は指定失敗と復元、AD-204・SM-201/202は8run前後集合差へ対応。PRD再照合/学びはHANDOFFで後続へ渡し、要求本文自体を変更していない。

### Decision Coverage

Decision coverage gate disabled by config.

公式 `check.decision-coverage-verify` はskipped=true/blocking=false、reason=`workflow.context_coverage_gate is false`。返値0/0を12決定の全合格と呼ばない。別途D-01/02は厳密bytes、D-03/04は境界実行、D-05/06/07は既存/新規XMLと復元、D-08/09/10は8run metadataとScratch、D-11/12は製品/承認済み文書不変とHANDOFF/未確認保持へ全件対応した。

### Test Quality Audit / Anti-Patterns

| Test File | Linked Req | Active | Skipped | Circular | Assertion Level | Verdict |
|---|---|---|---|---|---|---|
| tests/test_cli.py | REQ-17/18 | 両版各4境界+2変異、全6 | 0 | なし | 固定値/終了値/streams/未読/RED→復元GREEN | 技術適合 |

検索でTBD/FIXME/XXX、TODO/HACK/PLACEHOLDER、pytest/unittest skipの該当なし。新規skip/分岐/期待弱化/fixture/依存なし。入力writeとfault XML writeはScratchの入力/証拠であり期待値生成の循環ではない。oracleはPRD固定JSON・pear・下限診断。存在や終了0だけの試験ではない。

反証候補：(1)外側GREENでもUnicode検出を欠く、(2)global REDが最小長の別失敗、(3)復元や製品bytesを変えて通す、を実XML/全failure本文/原本bytesで棄却した。残る部分的未確認は分類・先行人受入でありコード欠落と混同しない。想定外の起動errorは故障成功にせず、既存補助literalのPYTEST_ADDOPTS採取障害は別記されている。未知の他Python/OS/性能は対象外。

## Shared Gates / 限定

- VALIDATION：validated/compliant=true、gap0。Full 30秒超Nyquist WARNINGは保持（coverageとlatencyを同一視しない）。
- SECURITY：4 closed、blocking/nonblocking open0。先行Phase06 low OPEN2 T-06-04/07は別件のまま未受容。
- UI-REVIEW：nonUI/consumes UI-SPEC不存在でSKIPPED、視覚PASSと呼ばない。
- REVIEW：standard、1file全文、clean、critical/warning/info/necessity0。scope degraded/no-task-commit-rowsを保持し、git実diffによる補完を確認。

## Human Verification Required

**4引継ぎ項目、いずれも未実施。** 新しい手動CLI試験や製品方針を作らず、元から未確認の判断を次の出典のまま残す。確認はマージ工程で親が案内する。このパートはhuman_needed記録で停止する。

1. **REQ-17分類不能FLAGGED**：08-PLAN:83-90 / SOURCE-AUDIT:54-62。具体的境界GREENと分類解消を区別し、unclassified/unresolved/nullを保持。
2. **REQ-18分類不能FLAGGED**：同出典。故障/復元GREENを分類解消・requirements完了としない。
3. **Phase06の3人項目/2 prohibitions**：06-VERIFICATION:27-36,182-205。符号位置長helpの理解、不正引数通知の理解、人受入/成果との区別。**unverified-prohibition — human review recommended**。
4. **Phase07の7人項目/3 prohibitionsと先行受入**：07-VERIFICATION:50-71,251-294。help/エラーの理解、受理と一致/Unicode比較の区別、未分類3件、禁止3件、先行01/02/04/06受入。**unverified-prohibition — human review recommended**。

Phase06/07のfrontmatterは現在passedだが本文はhuman_neededかつhuman_verificationが非空。この不整合は本verifierの修正権限外で、承認の証拠にはしない。08の技術成功でも未確認状態を消さない。08-PLANの新規prohibitions=[]は継承5禁止条件の解除ではない。新規公式必須質問/選択肢の発生なし、検証者による選択なし。

## Gaps Summary / 最終判断

FAILED truth、MISSING/STUB artifact、実際の未配線、test-quality blockerは見つからなかった。roadmap.analyzeにPhase08より後のphaseはなく、gapを後続へ隠すdeferredもなし。ただしFLAGGEDと継承人判断が残るため、決定木は「技術FAILEDなし→人項目あり→**human_needed**」。技術6/6は人受入/利用者成果の実証ではない。

作成したrepository artifactは本08-VERIFICATION.mdのみ。自分のprobeと新規実行証拠はScratch内のみ。製品・試験・計画・承認済み要求仕様設計・STATE/ROADMAP/REQUIREMENTS・既存dirty・既存UATを変更せず、commit/phase.complete/kanban/task close/push/PR/merge/nextphase/milestoneを行っていない。公式fingerprintはPLAN/SUMMARY自動包含と実装/固定受入文書を対象にし、自己report・親tracking・変化するgate出力は対象外とした。UAT merge/永続化・commitは親所有。

_Verifier: independent gsd-verifier（leaf、nested delegateなし）_
