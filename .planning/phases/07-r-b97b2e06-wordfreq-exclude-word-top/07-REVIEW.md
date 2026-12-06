---
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
reviewed: 2026-12-06T18:00:09Z
depth: standard
files_reviewed: 5
files_reviewed_list:
  - tests/test_cli.py
  - tests/test_exclusion.py
  - wordfreq/__main__.py
  - wordfreq/aggregator.py
  - wordfreq/tokenizer.py
findings:
  critical: 0
  warning: 0
  info: 0
  total: 0
  necessity: 0
status: clean
---

# Phase 07: コードレビュー報告

**Reviewed:** 2026-12-06T18:00:09Z
**Depth:** standard
**Files Reviewed:** 5
**Status:** clean

## Narrative Findings (AI reviewer)

対象の正確性・セキュリティ・信頼性・必要性について、根拠を示せる指摘はなかった。Critical（BLOCKER）・Warning（WARNING）・Infoはいずれも0件。試験ファイルは信頼性に関係する欠陥に限定して評価し、表記上の好みや性能は指摘対象にしていない。

- `wordfreq/tokenizer.py:9–11` と `wordfreq/aggregator.py:11–13`：除外値は値全体のcasefoldだけで集合化され、正規化済み計数キーとの完全一致で除外される。追加の語分割・trim・NFC/NFD正規化はなく、空の除外集合でも新しいCounterを返し、元の計数と残存回数を変更しない。
- `wordfreq/__main__.py:31–59`：現物stdlibのargparse走査・action消費処理も読み、pending状態の初期化とfinally復元、除外action直後だけのASCII負数形分類、実在オプション・曖昧候補の保持を確認した。raw値を変更せず、値欠落や型エラーの通知は既存のaction消費側へ残している。
- `wordfreq/__main__.py:109–135`：引数検証は入力取得前。計数後の除外Counterが割合分母と回数下限へ渡り、回数下限→文字数下限→頻度上位→表示順→共通整形の順序を維持する。`sources.py` と `formatters.py` も追跡し、入力失敗の伝播と、空ペア列では割合演算を行わないことを確認した。
- `tests/test_cli.py:409–450`：最新Nyquist追加は、等号形式の`-word`が抽出語`word`を消さないこと、および`--ex`・`--e`が一致語を実際に消すことを、両形式の固定stdout・空stderr・終了0で直接検査する。故障投入はscratchの製品コピーに限定され、assertion失敗と復元後成功を要求する。
- 必要性基準も適用した。負数形の限定とhelpのトークン内非分割は承認済み要求を満たす処理であり、入力境界の検証や試験用の接合点を「不要」とする根拠はなかった。

## Summary

### 範囲と実行条件

引数`07`をinstalled `code-review-flags.cjs`で解析した結果は`fix=false / all=false / auto=false / depth="" / files=""`。phase存在確認と`workflow.code_review=true`を確認し、installed `code-review-depth.cjs`は最終5ファイルに対して`standard / source=config / ok=true / downgraded=false`を返した。深さoverrideは空。fallowは無効、manifestは`structural-pre-pass`と`dispatch-fix`を除外しており、外部laneも修正処理も実行していない。追加のcode-reviewer向けcontribution hookと設定済みagent skillsはなかった。

範囲resolverを再実行し、親の結果と一致する`status=degraded / reason=no-task-commit-rows / source=phase-range`を確認した。`rangeBase`は`f4c2e1a20beefb11055556e876abdd831b729479`で、返された対象はfrontmatterの5ファイル。`missingOnDisk / outsideUnion / unreachable`はいずれも空だった。3件のSUMMARYは本文にTask Commits表を持つものの、resolverは全件を`unparsedSummaries`として返した。このためtask-commit unionによる厳密な範囲確定ではなく、広いphase-rangeに基づくレビューである。

SUMMARYの`key-files.created/modified`はインライン配列で、公式workflowの行単位抽出器が対象とするブロック形式の`- path`項目を持たない。SUMMARYの宣言内容を全読して照合したところ、その和集合は同じ5ファイルであり、resolverの対象に不足はなかった。最新Nyquist commitの試験も現行ファイルの全文に含めて確認した。対象5ファイルにignore適用はなかった。

対象5ファイルは全文を読み、差分だけでなく呼出し元とimport先を照合した。補助文脈として`wordfreq/sources.py`、`wordfreq/formatters.py`、既存tokenizer/aggregator試験、依存宣言、承認済みPRD・仕様・設計、07-01-PLAN、CONTEXT、SUMMARY、VALIDATION、G2/I1回答を参照した。補助参照は変更対象5ファイルの件数には加えていない。

### 承認済み契約との照合

CONTEXT D-17〜19とG2回答に従い、sort/percentの導入条件は成立済みとして評価した。割合分母は「除外後、min-count・min-length・topによる選別前」で正しく、これを既存契約違反とは判定していない。I1の承認は不足していた直接CLI試験の追加であり、新機能や仕様変更として扱っていない。

### 今回の実検証

すべて`PYTHONDONTWRITEBYTECODE=1`、pytest cache無効、`$TMPDIR`配下の専用basetempで実行した。

| 検証 | 実結果 |
|---|---|
| `python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-review-focused" -q tests/test_exclusion.py tests/test_cli.py -k 'exclude and not compatibility and not priority_pairs'` | 377 passed、3011 deselected、63.78秒、終了0 |
| `python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/07-review-full" -q .` | 3437 passed、10 subtests passed、255.48秒、終了0 |
| `git diff --check` | 終了0 |

full suiteはフィルタなしで実行し、最新Nyquistの直接CLI試験と故障試験、既存互換直積・順序試験も含めた。試験成功だけを正しさの根拠とはせず、上記の値の流れ・stdlib境界・例外伝播の読解と併せて判断した。

### 制限と未確認事項

この範囲のレビューでは指摘なし。未測定OS/Python、性能、stdout書込失敗保証、人のhelp理解・最終受入・利用者成果を検証したという意味ではない。既存のhuman_needed、未確認assumption/prohibition、先行phaseの未確認判断は変更しない。

補助の`verification-before-completion` skill読込みはパートの許可リストによって拒否されたため、その内容を適用したとは主張しない。公式code-review workflow・reviewer role・necessity基準と上記の実検証に従った。最初の推定phaseパスは存在しなかったが、実在ディレクトリを発見して07-01-PLANを読み直した。inline Node実行は実行ポリシーで拒否された後、設定を変更せず標準入力から同じread-only resolverを実行して成功した。

変更は本報告の新規作成のみ。製品・試験・承認済み文書の変更、commit/push/PR/merge、board操作は行っていない。

---

_Reviewed: 2026-12-06T18:00:09Z_
_Reviewer: gsd-code-reviewer_
_Depth: standard_
