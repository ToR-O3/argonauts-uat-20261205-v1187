---
phase: 06-r-4cbf5335-wordfreq-min-length-n-n-n-1
plan: "03"
subsystem: testing
status: complete
tags: [python, pytest, subprocess, counter, percent, mutation]
requires:
  - phase: "06-02"
    provides: "長さ選別・完全名の整数引数・helpと既存sort/percent/min-count"
provides:
  - "省略/明示1互換とN2併用の実CLI固定oracle全直積"
  - "空・失敗分離・既定10件・full pipeline identity・入力不変の実証"
  - "指定5mutationの隔離REDと復元GREEN"
affects: [phase06-verifier]
tech-stack:
  added: []
  patterns: ["製品関数を使わない固定候補表と実subprocess", "実関数wrapによるidentityと非破壊の追跡"]
key-files:
  created:
    - .planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-03-SUMMARY.md
  modified: [tests/test_cli.py]
key-decisions:
  - "既実現挙動の初回GREENをREDと呼ばず、指定mutationだけをTMPDIRのコピーに適用"
  - "人のhelp/通知明瞭性・利用者成果・prohibitionは未検証のまま引継ぐ"
requirements-completed: [REQ-12, REQ-13]
actuals:
  tokens: 3896.75
  tasks: 2
  commits: 2
plan_head_before: ce9794438df799f2edc7f5f7aff0abf3e2b7603e
plan_head_after: 755eb410945ef61d8eca277ce13e4b7fa467e634
coverage:
  - id: D1
    description: "長さ省略/1の固定結果互換とN2併用の全直積・half-up境界"
    requirement: REQ-12
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_combined_tracer
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_default_compatibility
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_combination_matrix
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_percent_half_up
        status: pass
    human_judgment: false
  - id: D2
    description: "空/単一語/全除外・既定10・入力失敗・入力と隔離repoの不変"
    requirement: REQ-12
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_empty_single
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_default_ten
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_input_errors
        status: pass
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_leaves_input_and_git_worktree_unchanged
        status: pass
    human_judgment: false
  - id: D3
    description: "元counts12→全分母→両選別→top→sort→formatterの順序・identity・非破壊"
    requirement: REQ-12
    verification:
      - kind: integration
        ref: tests/test_cli.py#test_min_length_full_pipeline
        status: pass
    human_judgment: false
  - id: D4
    description: "既存min-countと長さhelpを含む全suite回帰"
    requirement: REQ-13
    verification:
      - kind: other
        ref: 'PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/p0603-task2-full" -q . --junitxml="$TMPDIR/p0603-full.xml"'
        status: pass
    human_judgment: false
  - id: D5
    description: "help/不正引数通知の人による明瞭性・符号位置の説明の誤読防止・利用者成果"
    verification: []
    human_judgment: true
    rationale: "人の確認と実利用成果は未実施。自動成功から受入を推定しない。human_neededとしてphase終端verifierへ渡す。"
prohibitions:
  - statement: "機能試験・計画の成功を、人の受入または利用者成果の実証と称してはならない。"
    status: unverified
    flagged: true
    disposition: flagged-unverified
    reason: "D-12。descriptorなし。人のjudgmentは未実施。"
duration: 10min55s
completed: "2026-12-06"
---

# Phase 06 Plan 03: 全互換直積と全計数経路 Summary

**製品を変更せず978ケースを追加し、実CLIの両形式・全件分母・top後sort・失敗分離を固定oracleと5隔離mutationで検証した。**

## Performance / Actuals

- 開始2026-12-06T13:57:27Z、監査時点2026-12-06T14:08:22Z、655秒。
- 2/2 tasks完了。変更は既存試験1ファイル、本SUMMARYを新規作成。
- 基点はdispatch後実測の`ce9794438df799f2edc7f5f7aff0abf3e2b7603e`。git内部ledgerは作らず、この永続SHAで測定した。
- `git diff <before> <after>`の実文字数15587 / 4 = 3896.75。`git rev-list --count <before>..<after>` = 2。本SUMMARY自身のコミットはactuals測定範囲外。

## Accomplishments / 収集内訳

| 新試験symbol | 実行ケース数 | 固定した結果 |
|---|---:|---|
| test_min_length_combined_tracer | 2 | a a bb bb ccc、N2/count2/top1/word/percentでbb2、40.00 |
| test_min_length_default_compatibility | 384 | 長さ省略/1×形式2×percent2×sort3×min-count4×top4 |
| test_min_length_default_compatibility_canonical | 4 | 正本A a bbの省略/1×両形式、a2/bb1 |
| test_min_length_combination_matrix | 192 | N2×形式2×percent2×sort3×min-count4×top4 |
| test_min_length_percent_half_up | 4 | 1/32→3.13、201/20000→1.01、両形式 |
| test_min_length_empty_single | 216 | 空、!!!、短語全除外、bb BB、bb下限一致/回数不足、長さ3全除外 |
| test_min_length_default_ten | 18 | 短い高頻度a除外後aa〜jj、top20でaa〜ll、top1でaa |
| test_min_length_input_errors | 144 | N1/N2×両形式×percent2×sort3×回数省略/2×不存在/UTF-8/ディレクトリ |
| test_min_length_full_pipeline | 2 | 全counts/各別Counter/total12/top limit2/sort後pairsのidentityと非破壊 |
| test_min_length_leaves_input_and_git_worktree_unchanged | 12 | 両形式×percent2×sort3、実入力bytes/入力ディレクトリ/git status不変 |

合計978。候補語・回数・shareは計画指定の固定表を試験内に保持し、期待値計算に製品filter/top/formatterを使わない。top適用後だけword表示順にする。raw stdoutでタブ、%列、JSON ASCII-safe一行・末尾改行・キー順・int count・文字列percentを照合。分母12には除外されたa4とd1も残る。

pipelineは実関数をwrapし、full Counterそのものがtotal_wordsに渡ること、回数選別がa4/zebra3/beta2/cc2、長さ3選別がzebra3/beta2になること、top→sort→formatterの順序と返値identityを確認。formatterへはbeta2/zebra3とtotal12を渡す。既存MinCountPipelineTestsは無変更で残る。

## Task Commits

1. **06-03-01** — `0488c2b07bf2e4a3b23804587880694d856ddf61` — combined tracer、既定/併用直積、丸め境界。
2. **06-03-02** — `755eb410945ef61d8eca277ce13e4b7fa467e634` — 空/失敗/default10/pipeline/input不変。

両taskは検証成功後直ちに個別commit。本SUMMARYはwrite直後に単独docs commitする。

## TDD / 実試験とmutation

全pytestは`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider`、basetemp/JUnit/隔離repoはすべてTMPDIR配下の固有名。

1. combined tracerのみ先行追加し初回実行`p0603-tracer-first` → **2 passed in 0.16s**。製品は06-01で実現済みと確認。feedback再実行`p0603-tracer-feedback` → **2 passed in 0.17s**。このGREEN後に残り直積を書いた。
2. Task1全CLI `p0603-task1-first -q tests/test_cli.py` → **1110 passed, 6 subtests passed in 49.49s**。commit後の公式tracer feedbackとして全CLI `p0603-task1-feedback`再実行 → **1110 passed, 6 subtests passed in 48.57s**。end-of-phase/automated-only、blocking-humanなし。ここまで確認後にTask2へ進んだ。
3. Task2新5群の初回焦点 `p0603-task2-first` → **392 passed, 1110 deselected in 22.60s**。同じく既実現挙動のGREENで、新製品実装は不要。
4. 指定mutationは`$TMPDIR/p0603-mutations/`のwordfreq/testsコピーだけへ一つずつ適用。各pytestは意図したassertionでexit1、復元後exit0。元の製品・既存葉は変更していない。

| Mutation | RED実測 | 予定assertionで観測した誤り | 復元GREEN実測 |
|---|---|---|---|
| 長さ選別結果を分母へ誤配線 | 6 failed, 1104 deselected, 0.59s | tracerの40.00、丸め境界3.13/1.01が100.00へ変化 | 6 passed, 1104 deselected, 0.37s |
| top前にword順から件数選択 | 24 failed, 168 passed, 918 deselected, 8.21s | top1でzebra3の代わりbeta2、top2でzebra消失 | 192 passed, 918 deselected, 8.90s |
| top後に長さ除外 | 12 failed, 6 passed, 1484 deselected, 1.18s | 既定10枠が9語、top1が空 | 18 passed, 1484 deselected, 0.91s |
| 長さ選別後に元counts.clear() | 2 failed, 1500 deselected, 0.18s | 最終元Counterが空、固定full countsに不一致 | 2 passed, 1500 deselected, 0.16s |
| InputErrorを正常空textへ握り潰す | 1 failed, 1358 deselected, 0.27s（-x） | 入力失敗の期待exit1に対しexit0。最初の失敗で停止 | 144 passed, 1358 deselected, 11.85s |

元counts mutationのin-process importは隔離コピーのcwdで実行してコピーの実関数を確実に検査した。他の実CLIはコピーtestsのROOTから起動。各mutationの未加工JUnitをTMPDIRに保持し、監査でassertion failureあり・error要素なしを確認。最後にコピーCLI/aggregatorと本体のcmp一致。これらは検出力の負方向証拠であり、新実装前の自然なREDや公式classifier判定を捏造しない。

5. 最終全suite `--basetemp="$TMPDIR/p0603-task2-full" -q . --junitxml="$TMPDIR/p0603-full.xml"` → **1551 passed, 10 subtests passed in 71.04s、exit0**。収集した全新symbolと978件は実JUnitから集計した。
6. Task2 commit後のpipeline/tracer/half-up/input不変/部品/既存min-count usage・grammar・pipeline・help焦点回帰 `p0603-postcommit-focus` → **66 passed, 1445 deselected in 4.98s、exit0**。

### TDD Gate Compliance

本planは`type: execute`、init実測`tdd_mode=false`。tdd=true taskの対象挙動は06-01/02で実装済みのため、初回GREENをREDと偽らず計画指定の隔離mutationを実施。製品変更・feat/fix・不要refactorコミットを作らない。実装を許可するための新RED gateは不要であり、未実行のclassifierを合格とは記録しない。

## Self-Check: PASSED

- 全task commitがHEAD祖先。削除ファイルなし、git diff --check成功。
- 基点のtests/test_cli.py既存トップレベル関数/class64件がAST完全一致。既存試験の削除・弱体化なし。
- 追跡Python27ファイルをHEADの内容からcompileして構文成功。新規stub/TODO/FIXME/skip検索なし。
- 基点→task完了HEADの差分はtests/test_cli.pyだけ。ascii_integer/min-count、全製品、既存葉、依存、openspec、PRD/設計不変。新しいnetwork/auth/schema/file入力経路なし。
- T-06-05は分母・順序/identity/非破壊・半端丸めとmutation、T-06-06は実ファイル失敗分離と入力/git不変、T-06-SCはinstall/依存追加なしで確認。T-06-07の全読込み/全件sort残余リスクは受容済み範囲のままで性能保証を追加しない。
- 既存dirty/untracked一覧は開始時と同じ。他者差分をstage/変更しない。SUMMARYのwrite確認はtoolのverifiedを使用し直後commitする。

## Decisions / Deviations from Plan

- G2/I1の同一事項回答を再利用。06-01-01仕様訂正はskipのまま。OpenSpec元81–94行の一意省略受理/曖昧エラーとの仕様差は残るが、製品・試験は完全名限定、--min/--min-c/--min-lはunknown/exit2を維持。承認済み仕様を訂正しない。
- sort/percentは導入済みなので条件付き併用を検証。未導入オプション終了2シナリオは現環境に非適用であり、未実行の適用試験として扱わない。
- basetempはdispatch指定の固有名。全CLI約49秒・全suite71.04秒となったため焦点回帰を別実行とし、大直積の省略はしていない。
- STATE/ROADMAP/REQUIREMENTS/config/state.jsonは親所有なので変更しない。requirements-completedはPLAN配列の逐語転記であり、REQ全体・phase検証・人の受入完了の宣言ではない。
- git内部ledgerの代わりに開始時実測SHAを本SUMMARYへ永続記録。actualsは同一chars/4尺度と実rev-list件数。

## Issues Encountered

- LSPがSystemExit.codeの型を指摘したため、試験にint型assertionを追加。全suite・再回帰成功、製品の型/挙動変更なし。
- verification-before-completion skillのロードは当該part許可リスト外として拒否された。設定変更や別入口での回避なし。許可済み公式execute-plan/summary/checkpoints/tddと実試験・監査で完結。
- 未解消の実装ブロッカー、新たな必須の人の設計回答なし。

## Files Created/Modified / Next Readiness

- `tests/test_cli.py`: 新10試験関数（指定9symbolと正本互換の補助1）・固定rows照合helper、計300行追加。
- `06-03-SUMMARY.md`: 本実測記録。
- 一時成果はTMPDIRのmutationコピー、JUnit5件と全suiteJUnit、監査script `p0603-audit.py`。恒久製品成果物とは扱わない。

外部設定不要。**06-03だけ完了**。phase verification、新phase、milestoneには進んでいない。help/通知の人の明瞭性・符号位置説明の誤読防止、人の受入、利用者成果は未検証で **human_needed**。descriptorなしprohibitionは **flagged-unverified（unverified / flagged=true）** のままphase終端verifierへ渡す。06-02の説明prohibitionも解除しない。branch切替/worktree作成/push/PR/merge/board操作なし。
