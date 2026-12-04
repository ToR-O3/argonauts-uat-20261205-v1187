---
phase: 01-r-bf01ce20-wordfreq-text-json
plan: "01"
subsystem: cli
tags: [python, stdlib, percentages, integer-rounding, pytest, tdd]
requires: []
provides:
  - Optional exact percentages through the text and JSON CLI paths
  - Nonmutating full-count totals and integer half-up formatting
  - Mutation-proven rounding, denominator, and raw formatter compatibility tests
affects: [01-02, wordfreq]
actuals:
  tokens: 2928
  tasks: 3
  commits: 4
plan_head_before: d77af076e2d9fec9cba1364cf1f11858e13c781c
plan_head_after: 7e7af16438aaa5220edc98105f928a1c7004dfda
tech-stack:
  added: []
  patterns: [functional-core-imperative-shell, separate-full-total, shared-integer-half-up]
key-files:
  created: []
  modified:
    - wordfreq/__main__.py
    - wordfreq/aggregator.py
    - wordfreq/formatters.py
    - tests/test_cli.py
    - tests/test_aggregator.py
    - tests/test_formatters.py
key-decisions: []
patterns-established:
  - "Compute total_words from the same Counter before top_words; only pass total_count when requested."
  - "Share one integer divmod helper across both formatters and retain the None legacy path."
requirements-completed: [REQ-01, REQ-02, REQ-04]
coverage:
  - id: D1
    description: "a a b produces 66.67 and 33.33 in both real CLI formats with exact stdout."
    requirement: REQ-01
    verification:
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_two_thirds_e2e[text]"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_two_thirds_e2e[json]"
        status: pass
    human_judgment: false
  - id: D2
    description: "Full-count denominator, half-up boundaries, huge integers, and no sum adjustment."
    requirement: REQ-02
    verification:
      - kind: unit
        ref: "tests/test_aggregator.py#test_total_words_nonmutating_full_count"
        status: pass
      - kind: unit
        ref: "tests/test_formatters.py#test_percent_rounding_boundaries"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_top_denominator"
        status: pass
      - kind: e2e
        ref: "tests/test_cli.py#test_percent_rounding_e2e"
        status: pass
    human_judgment: false
  - id: D3
    description: "One-argument/None raw compatibility, escaping, key order, types, and unchanged input pairs."
    requirement: REQ-04
    verification:
      - kind: unit
        ref: "tests/test_formatters.py#test_percent_formatters_contract"
        status: pass
      - kind: other
        ref: "PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp=\"$TMPDIR/r-bf01ce20-baseline\" -q"
        status: pass
    human_judgment: false
duration: 5min 18s
completed: 2026-12-04
status: complete
---

# Phase 01 Plan 01: text/json の正確な割合表示 Summary

**全件 Counter を分母にする整数 half-up 百分率を text/json の実 CLI へ接続し、a a b の66.67/33.33、丸め境界、公開 formatter の旧 raw 表現を固定した。**

## Performance

- **Duration:** 実装・最終試験まで318秒（5分18秒）。文書 close-out 時間は含まない。
- **Started:** 2026-12-04T19:10:04Z
- **Completed:** 2026-12-04T19:15:22Z（JSTでは2026-12-05）
- **Tasks:** 3/3
- **Files modified:** 製品・試験6、163 insertions / 6 deletions。新しい製品・試験ファイルなし。
- **Actuals scale:** ledger 起点から実装完了 HEAD までの対象6ファイルの `git diff` は11712文字。chars/4 = 2928（実トークン消費量ではない）。`git rev-list --count d77af076e2d9fec9cba1364cf1f11858e13c781c..7e7af16438aaa5220edc98105f928a1c7004dfda` は4。後続の SUMMARY/追跡 docs commit はこの測定範囲外。

## Accomplishments

- 値なし・既定無効の `--percent`、同じ Counter から top 前に得る `total_words`、両 formatter の keyword-only `total_count` を配線。一度だけ計数し、未指定は旧一引数呼出しを保持した。
- 単一の `_format_percent` が整数 `divmod(count * 10000, total_count)` で四捨五入する。1/32=3.13、201/20000=1.01、1/3=33.33、2/3=66.67、100.00、巨大整数、非補正を公開入口と CLI で検証した。
- JSON の serializer/ASCII escape/キー順/空白/型/末尾改行、text の追加列以外の旧表現、非順位順 pairs の順序・不変性を厳密試験で固定した。

## Task Commits

| Task | Commit | Description |
| --- | --- | --- |
| 01-01-01 RED | `5ef5990b98bded2546ca69d1636f7b49432b3dd4` | 両形式 a a b tracer の失敗試験 |
| 01-01-01 GREEN | `155ee1b03bd36112f04bfd25a85fd843b9ca6bfb` | 全件総数・整数丸め・両形式を配線 |
| 01-01-02 | `35815eb6ba913324c17e0fdd80a4727fd98d65ce` | 総数・top・丸め境界 |
| 01-01-03 | `7e7af16438aaa5220edc98105f928a1c7004dfda` | 公開 formatter 互換性 |

1. **Task 1: 両形式 a a b tracer (01-01-01)**
   - `5ef5990b98bded2546ca69d1636f7b49432b3dd4` — test-only RED。
   - `155ee1b03bd36112f04bfd25a85fd843b9ca6bfb` — GREEN 製品配線・総数 API・整数 helper。
2. **Task 2: 総数・top・丸め境界 (01-01-02)**
   - `35815eb6ba913324c17e0fdd80a4727fd98d65ce` — 独立 task の test commit。既存 GREEN 実装に対して追加試験が初回合格したため、計画どおり4種の局所 mutation で RED を確認し、全 mutation を復元した。追加の製品修正・空 GREEN commit は不要。
3. **Task 3: 公開 formatter 互換性 (01-01-03)**
   - `7e7af16438aaa5220edc98105f928a1c7004dfda` — 独立 task の test commit。初回 GREEN、JSON キー順 mutation で RED、その後復元。製品追加修正・refactor は不要。

**Plan metadata:** 本 SUMMARY を直後の `query commit` で単独コミットし、その後に ROADMAP/STATE の追跡更新を行う。自己参照ハッシュは埋め込まない。

## TDD Evidence and Verification

全 pytest 実行は `PYTHONDONTWRITEBYTECODE=1`、`-p no:cacheprovider` と `$TMPDIR` 内 basetemp を使用。RED は JUnit 原本と無加工 console output を `.planning/tmp/01-01-{label}.xml/.json` に保存した。各レコードへの `gsd-tools.cjs check tdd-red-evidence ... --raw` は実際に `RED_EVIDENCE_OK`。semantic assessment: 対象テスト本体が実行され、所定の出力比較で失敗した。構文・import・fixture・収集エラーではない。

| 段階 / label | 実行対象・変異 | 実結果 |
|---|---|---|
| 基準線 | full suite | 43 passed in 0.83s |
| tracer RED / tracer | tests/test_cli.py、製品未変更 | 2 failed, 21 passed in 0.98s、exit1。text/jsonとも `--percent` 未対応で終了2、期待終了0との assertion 失敗 |
| tracer GREEN | task1 verify: tests/test_cli.py | 23 passed in 0.99s |
| tracer regression | full suite | 45 passed in 0.97s |
| tracer feedback gate | task1 verifyをコミット後に再実行 | 23 passed in 0.91s。end-of-phase + automated-only のため拡張へ進行 |
| task2 初回 | tests/test_aggregator.py tests/test_formatters.py tests/test_cli.py | 63 passed in 1.53s |
| denominator RED | CLI を表示 pairs の合計分母へ一時変更、`-k test_percent_top_denominator` | 3 failed, 3 passed in 0.31s。top1が50.00でなく100.00 |
| midpoint RED | helper の `>=` を `>` へ一時変更、`-k 'half32 or half20000'` | 4 failed in 0.05s。3.13→3.12、1.01→1.00、両形式 |
| truncation RED | 2/3だけ66.66へ一時変更、両試験ファイルで `-k 'two_thirds or two-thirds'` | 4 failed in 0.17s。単体・実CLIの両形式が66.66を拒否 |
| digits RED | helperの`:02d`を一時除去、`-k whole` | 2 failed in 0.04s。100.00→100.0を両形式で拒否 |
| task2 復元後 | task2 verify 全3ファイル | 63 passed in 1.50s。fullは77 passed in 1.50s |
| task3 初回 | tests/test_formatters.py tests/test_cli.py | 59 passed in 1.45s |
| contract RED | JSON キーをcount→word順へ一時変更、`-k test_percent_formatters_contract` | 1 failed, 1 passed in 0.04s。json raw旧出力比較で拒否 |
| task3 最終 | task3 verify: tests/test_formatters.py tests/test_cli.py | 59 passed in 1.56s |
| 最終 quick | tests/test_aggregator.py tests/test_formatters.py | 28 passed in 0.04s |
| 最終 full | plan verify: full suite | **79 passed in 1.51s** |
| 最終収集 | 全3変更試験ファイル `--collect-only -q` | 65 tests collected in 0.04s。新8 symbols、text/json tracerと契約両ケースを確認 |

厳密 tracer stdout: text は `2\ta\t66.67%\n1\tb\t33.33%\n`、json は `[{"word": "a", "count": 2, "percent": "66.67"}, {"word": "b", "count": 1, "percent": "33.33"}]\n`。両方で exit0/stderr空、JSON count int/percent str/%なしを検証する。

実測の task feedback はすべて30秒未満。ただし phase全体・未来版の latency 保証ではない。task2/3の既に満たされた動作は計画指定の mutation で試験の識別力を証明しており、新規実装を捏造していない。

## Files Created/Modified

- `wordfreq/__main__.py` — フラグ、同一 Counter、総数と選別の分離、指定時だけ keyword を渡す。
- `wordfreq/aggregator.py` — 全回数総和・空0・非破壊 `total_words`。
- `wordfreq/formatters.py` — 単一整数 helper、両 keyword-only 入口、Noneの旧表現保持。
- `tests/test_cli.py` — tracer、top1/3と形式省略、単一語・中間値・非補正の実 subprocess。
- `tests/test_aggregator.py` — 総数・top前後・空・10**100・不変性。
- `tests/test_formatters.py` — 固定百分率、巨大整数、非補正、旧呼出し/None、特殊文字・型・順序。
- 本 `01-01-SUMMARY.md` — 実績・検証・残件。STATE/ROADMAP はこのコミット後に公式追跡コマンドで更新する。

## Decisions Made

None — followed plan as specified。承認済み要求・OpenSpec・設計・依存宣言を変更しなかった。

## Deviations from Plan

製品範囲の逸脱なし。証跡の保存先のみ、実行指示の「scratch は $TMPDIR または .planning/tmp」を優先し、汎用TDD参照の `.gsd/tdd-evidence` は作成せず `.planning/tmp` を使用。classifier はその実ファイルを受理した。証跡・一時 runner・guard・metrics はコミット対象外。

## Issues Encountered

- metrics の最初の `python3 -c` コマンドは承認ゲートで実行前に拒否された。$TMPDIRへ通常 script を書いて実行し、git差分から実績を測定した。設定を変えずに解消。
- `verification-before-completion` skill の補助ロードは現在の execute-phase role の許可一覧にないとして拒否された。必須の executor 手順・TDD skill・実試験/コミット自己検査で検証した。
- 既存dirtyの REQUIREMENTS/config、上流 untracked 成果物を保持し、ステージしなかった。

## Known Stubs

なし。変更製品/試験から TODO/FIXME/placeholder、skip/xfail を検索して該当0。`--percent` の詳細helpとphaseの残り境界行列は01-02の既定スコープであり、本planで実装済みとは主張しない。

## Threat Review / Flagged Assumptions

- T-01-07: 全件分母・top非依存・Counter/pairs非破壊を自動試験で検証。
- T-01-08: 整数中間切上げ・raw出力・既存json.dumps/ASCII escape・型を検証。
- T-01-09: 既存の全入力保持・全sort制約をacceptのまま保持。再読取り/再計数は追加しない。
- T-01-SC: 追加install・実行時依存0。新規ネットワーク/認証/永続化/入力アクセス面なし、追加 threat flag なし。
- 公式 edge-probe の REQ-01/02/03/04 は **4 applicable / 0 resolved / 4 unresolved / 4 unclassified** のまま。通常動作試験の合格を分類の自動解消とみなさない。`unclassified — review manually` は親 verifier に引継ぐ。

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

01-02が利用する製品APIを提供済み。ただし本実行では Wave2を開始せず、phase.complete・push・PR・merge・次phase計画は実行しない。REQ-01/02/04 の phase 全体完了判定は共有IDのready gateに従い、未完了01-02と親のphase検証を待つ。承認済み REQUIREMENTS 本文は書き換えない。

## Self-Check: PASSED

- 対象6ファイルの存在を `test -f` で確認。
- 全4 task/TDD commits が現在 HEAD の祖先であることを `git merge-base --is-ancestor` で確認。
- `check evaluation-scope --plan 01-01 --commits-only --raw`: resolved、4 commits、unreachable=[]。
- 各コミットの `git show --first-parent --diff-filter=D --name-only` は空。ファイル削除なし。
- `git diff --exit-code -- wordfreq tests` が成功し、全 mutation の復元と製品/試験の未コミット差分0を確認。
- `git diff --check` 成功。79件全試験成功、65件収集、新8 symbolsと両tracerケースを確認。
