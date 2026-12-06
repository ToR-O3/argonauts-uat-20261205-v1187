---
phase: 06-r-4cbf5335-wordfreq-min-length-n-n-n-1
plan: "02"
subsystem: cli
status: complete
tags: [python, argparse, unicode, help, tdd]
requires:
  - phase: "06-01"
    provides: 通常intの長さ引数・完全名制限・read前最終下限・長さ選別
provides:
  - 入力不要helpの長さ用途・整数下限・既定値・casefold後符号位置の説明
  - 十進整数全表記・重複・完全名限定・入力取得前エラーの実CLI契約
  - 指定3mutationの負方向と復元GREENの実測
affects: [06-03]
tech-stack:
  added: []
  patterns: [実subprocessと同じargvの直接mainを比較しread未呼出しを検証]
key-files:
  created:
    - .planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-02-SUMMARY.md
  modified: [wordfreq/__main__.py, tests/test_cli.py]
key-decisions:
  - G2方針EとI1を維持し承認済み仕様を編集しない
  - 既実現構文の初回GREENを新実装のREDと呼ばず隔離mutationで検出力を確認
  - help明瞭性はhuman_neededとしてphase終端verifierへ引継ぎ
requirements-completed: [REQ-12, REQ-13]
actuals:
  tokens: 2000.25
  tasks: 2
  commits: 3
plan_head_before: 855bdb9fa30f1ba96a2b23ab8cef6a232307e4ce
plan_head_after: cd190f900865e986f7d0ba906337c47b98e1fcb4
coverage:
  - id: D1
    description: filenameなしhelpの説明要素・stdout・終了0・read未呼出し
    requirement: REQ-13
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_help_contract
        status: pass
    human_judgment: false
  - id: D2
    description: 整数全表記・重複・変換不能と欠落の非救済・完全名限定
    requirement: REQ-12
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_syntax
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_min_length_usage_errors
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_min_length_exact_option_names
        status: pass
    human_judgment: false
  - id: D3
    description: 既存省略形・min-count併用・全件分母とhelpエラー順の維持
    requirement: REQ-12
    verification:
      - kind: e2e
        ref: tests/test_cli.py#test_min_length_existing_grammar
        status: pass
      - kind: integration
        ref: tests/test_cli.py#test_min_length_help_error_order
        status: pass
      - kind: other
        ref: PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/p0602-complete-full" -q .
        status: pass
    human_judgment: false
  - id: D4
    description: helpの明瞭性と符号位置を自然言語の文字単位保証と誤解させない説明
    requirement: REQ-13
    verification: []
    human_judgment: true
    rationale: 説明要素の自動試験は人の理解・明瞭性の受入ではない。人の判断未実施、human_neededをphase終端で確認する。
prohibitions:
  - statement: helpは符号位置による長さを、書記素数や言語学的な単語長の保証であるかのように説明してはならない。
    status: unverified
    flagged: true
    disposition: flagged-unverified
    reason: D-01/D-08。descriptorなし。人の明瞭性確認が未実施であり自動GREENで解除しない。
duration: 7min33s
completed: "2026-12-06"
---

# Phase 06 Plan 02: helpと整数引数境界 Summary

**最小単語長の包含下限とcasefold後Unicode符号位置をhelpに明記し、実CLI・直接main・未読guardで引数契約を固定した。**

## Performance / Actuals

- 開始: 2026-12-06T13:45:29Z、監査時点: 2026-12-06T13:53:02Z（453秒）。
- 2 tasks完了。製品1ファイル・試験1ファイル変更、本SUMMARYを作成。
- `git diff 855bdb9fa30f1ba96a2b23ab8cef6a232307e4ce cd190f900865e986f7d0ba906337c47b98e1fcb4` は8001文字、chars/4 = 2000.25。`git rev-list --count <before>..<after>` は3。SUMMARY自身のコミットは測定範囲外。
- dispatch直後に実測した基点SHAを本書の永続基点に用いた。git内部ledgerは作成していない。ハーネスtoken数や見積値からの推計ではない。

## Accomplishments

- helpに `keep words with length >= N; integer >= 1; default: 1; Unicode code points after casefold` を追加。既存argparseのhelp早期終了を使い、独自help経路は追加しない。既存min-count/sort/percent helpは変更していない。
- 構文96ケースを追加し初回GREENを観測。固定rowsでtext/JSON双方を実subprocessと直接mainに照合。エラー・helpでは同一argvのstreams/終了を照合し、Mockの `read.assert_not_called()` を確認する。
- 通常2、全角２、前後空白の単一引数、+2、0_2、02、1を完全名の空白/等号両形式で確認。0→3および2→3は最後の値だけで選別する。
- 0/-1/-0、abc/2.5/2e0/0x2/空文字、値欠落、3→0、abc→3、途中欠落→3の正確な診断と終了2を確認。不存在filenameを前置してread前検出を確認した。
- --mから両minオプション完全名直前までの真prefixを集合生成し、値分離/等号の26ケースすべてunknownで拒否。--min/--min-c/--min-lも含む。--t/--f/--so/--perc併用、--区切り後の--min/--min-lengthのfilename解釈・両既定1を維持。
- `b b b aa aa c` はN2/min-count2/top2/sort word/percentでaa:2、全6語分母の33.33を両形式の固定oracleで確認。
- help先頭なら後続の不正値/欠落より先に正常終了、逆順は変換/欠落エラーとなり、すべて未読。長さと他引数の複合エラー優先順は新規固定しない。

## Task Commits

| Task | Commit | 内容 |
|---|---|---|
| 06-02-01 RED | `97a69956e5e993e49d0fd41dbae9ee3ec09d96b4` | 未読helpの説明欠落を検出する試験 |
| 06-02-01 GREEN | `38595dc1086f742a08539210273eaed6e1db7d11` | 長さhelpの局所説明追加 |
| 06-02-02 | `cd190f900865e986f7d0ba906337c47b98e1fcb4` | 既実現引数契約の試験拡張 |

不要なrefactor・製品構文修正はない。SUMMARYはこのwrite直後に単独commitする。

## TDD / 実行証拠

全pytestは `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider` を使用し、basetempはTMPDIR配下の固有名。

1. help新試験を製品変更前に実行: `--basetemp="$TMPDIR/p0602-help-red" -q tests/test_cli.py::test_min_length_help_contract --junitxml="$TMPDIR/p0602-help-red.xml"` → **1 failed in 0.23s、exit1**。read未呼出し・同じstdout/stderr・終了0のassertion通過後、`keep words with length >= N` 欠落で予定assertionが失敗。collection/import/fixture障害ではない。
2. 未加工JUnitを含む `.gsd/tdd-evidence/06-02/help.json` に対し公式 `check tdd-red-evidence ... --raw` → **RED_EVIDENCE_OK / target_test_failed**。semanticAssessmentも上記予定失敗と一致。classifier確認後にGREENへ進んだ。
3. help局所実装後 `--basetemp="$TMPDIR/p0602-help-green-cli" -q tests/test_cli.py` → **428 passed, 6 subtests passed in 23.61s、exit0**。
4. tracer commit後のfeedback gateで全CLI再実行 `--basetemp="$TMPDIR/p0602-help-feedback"` → **428 passed, 6 subtests passed in 23.88s、exit0**。ここまでGREENを確認して初めて06-02-02へ拡張した。dispatch指示に従いhuman-checkはphase終端verifierへ引き継ぎ、人の受入は宣言しない。
5. 追加構文5群を `-k 'min_length_syntax or min_length_usage_errors or min_length_exact_option_names or min_length_existing_grammar or min_length_help_error_order'` で初回実行 → **96 passed, 428 deselected in 5.72s、exit0**。06-01で実現済みのため新製品修正は不要。
6. TMPDIRの `p0602-mutations/` にコピーしたwordfreq/testsだけで負方向を試験。本作業ツリーの製品は変更しない。
   - 長さtypeをascii_integerへ誤配線: `-k min_length_syntax` → **20 failed, 20 passed, 484 deselected in 3.02s、pytest exit1**。全角・空白・符号・underscoreの成功oracleが誤ったexit2を検出。復元後 **40 passed, 484 deselected in 2.28s、exit0**。
   - 候補除外から長さだけ削除: `-k min_length_exact_option_names` → **18 failed, 8 passed, 498 deselected in 2.17s、pytest exit1**。略名を受理して入力エラーexit1へ進む誤りを予定したexit2 assertionが検出。復元後 **26 passed, 498 deselected in 1.31s、exit0**。
   - 出現ごとに下限を検査するconverterへ誤変更: `-k min_length_syntax` → **4 failed, 36 passed, 484 deselected in 2.69s、pytest exit1**。0→3の空白/等号×両形式が誤ったexit2を検出。復元後 **40 passed, 484 deselected in 2.66s、exit0**。
   - 各失敗は予定assertionでありcollection等の障害ではない。最後にコピーと本体CLIの`cmp`成功。helpは本物のREDを得たため、初回GREEN時だけ要求されるhelp単位句除去mutationは非適用。
7. 最終全CLI `--basetemp="$TMPDIR/p0602-complete-cli" -q tests/test_cli.py` → **524 passed, 6 subtests passed in 30.17s、exit0**。
8. 最終全suite `--basetemp="$TMPDIR/p0602-complete-full" -q .` → **573 passed, 10 subtests passed in 32.14s、exit0**。
9. task commit後、長さ新試験と既存min-count usage/existing grammar/pipeline/help焦点回帰 → **141 passed, 383 deselected in 8.59s、exit0**。

## Self-Check: PASSED

- 全task commitがHEAD祖先であることを `git merge-base --is-ancestor` で確認。削除ファイルなし、`git diff --check`成功。
- 基点にあったtests/test_cli.pyの57トップレベル関数/classはAST一致。既存試験の削除・期待値変更なし。
- 製品差分は長さhelpだけ。ascii_integer・min-count登録/下限/選別・既存help・他オプションの製品挙動は不変。
- 変更Python2ファイルのcompile構文確認PASS。製品のTODO/FIXME/placeholder等は検索0件。意図的stub・skipped test・未実行の担当automated verifyなし。
- openspec、PRD/設計、aggregator、tokenizer、sources、formatters、pyprojectの基点→HEAD差分なし。依存install・ネットワーク/auth/schema/新入力経路追加なし。T-06-03は型/最終下限/完全名/no-read、T-06-04はhelp/no-read試験で確認し、明瞭性の残余判断は人へ渡す。
- SUMMARYのwrite成功をtoolのverifiedで確認し、その直後commitする。既存dirty/untracked差分は保持しstage対象外。

## Decisions / Deviations from Plan

- I1/G2方針Eを継承。OpenSpec元81–94行の一意省略形受理/曖昧エラーは訂正せず残るが、製品・試験は完全形限定/unknown/exit2を正とする。元AD-101の矛盾部分も適用しない。新たな仕様変更判断なし。
- 明示dispatchによりSTATE/ROADMAP/REQUIREMENTSおよびconfig/state.jsonは親所有として変更しない。requirements-completedはPLANの配列を逐語転記した担当記録で、REQ全体・phase・人の受入の完了ではない。
- basetempはdispatch指定どおり各実行に固有名を使用。全CLIが約30秒、全suiteが32.14秒となったため、最終焦点回帰は別実行に分離した。
- 既実現構文の初回GREENに対しては計画どおり隔離mutationを使用。新実装のRED/GREENコミットを捏造しない。

## Issues Encountered

- verification-before-completion skillロードは当該partの許可リスト外として拒否された。許可済み公式execute-plan/summary/checkpoints/tddと実試験・監査で完結した。設定変更・別入口による回避なし。
- 未解消の実装ブロッカー、新たな必須の人の設計質問はない。

## Files Created/Modified

- `wordfreq/__main__.py`: 長さhelpの説明追加のみ。
- `tests/test_cli.py`: help、構文全表記、専用no-read helper、エラー、全prefix、既存構文併用、help順序。
- `06-02-SUMMARY.md`: 本記録。ローカル自己ignoreのhelp証拠JSONは`.gsd/tdd-evidence/06-02/`、runner生成JUnitおよびmutationコピー・監査helperはTMPDIR配下。一時証拠を恒久製品成果物と誤称しない。

## User Setup / Next Phase Readiness

外部設定不要。06-02のみ完了。06-03とphase verificationは親担当で未実施。help/通知の人による明瞭性確認・利用者成果は未検証、**human_needed**を維持する。prohibitionはdescriptorなしの **flagged-unverified（unverified / flagged=true）** のまま、自動GREENからpassedへ変換しない。他環境・性能保証は追加していない。branch切替/push/PR/merge/board操作なし。
