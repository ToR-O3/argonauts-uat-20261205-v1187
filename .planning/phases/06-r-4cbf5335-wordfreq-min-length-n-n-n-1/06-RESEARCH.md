# Phase 06: 最小単語長 — Research

**Researched:** 2026-12-06（`date -I` 実測）
**Domain:** Python ローカルCLI、正規化済みCounterの純粋選別、既存引数互換
**Confidence:** MEDIUM（公式文書を交差確認した `query classify-confidence --provider websearch --verified` の返値）
**Status:** RESEARCH COMPLETE / READY FOR PLANNING。実装完了・受入合格を意味しない。

<user_constraints>
## User Constraints (from CONTEXT.md)

<!-- DATA_6a8f20c1_START -->
## Implementation Decisions

### 長さ・集計・出力
- D-01: 字句抽出後 casefold 済みキーの Unicode 符号位置数 `len(word)` が N 以上なら残す。境界一致を残し、NFC・書記素・バイト数・字句規則変更をしない。`a bb ccc bb`、N=2 は bb:2, ccc:1。`ß s SS`、N=2 は ss:2。`é e\u0301`、N=1 は é と e を別々に数える。
- D-02: 既定値1、省略と明示1は従来と同じ出力・終了。`A a bb` は a:2, bb:1。text/JSON 両形式を守る。
- D-03: 長さ選別→既存 top 選択、頻度降順・同頻度は語の Unicode 符号位置昇順。`a a a bb bb ccc`、N=2, top=2 は bb:2, ccc:1。`cc bb a`、N=2, top=1 は bb:1。
- D-04: text の回数・タブ・語・改行、JSON の word/count 配列・順序・末尾改行を保持する（導入済み percent 使用時はその既存拡張を保持）。空入力・全除外は text 空、JSON `[]\n`、stderr 空、終了0。読み込み失敗は stdout 空、既存 stderr、終了1。

### 引数とヘルプ
- D-05: 既存 argparse に `--min-length`, `type=int`, `default=1`, `metavar="N"` の store 引数を追加。最後の有効値が1未満ならファイル取得前に `parser.error("--min-length must be >= 1")`。非整数 abc/2.5/2e0/0x2・欠落は引数エラー、stdout 空、stderr 通知、終了2。既存引数との複合エラー優先順は規定しない。
- D-06: Python 十進 int の規則で全角２、単一引数の空白付き ' 2'、+2、0_2 を受理する。重複時は各値を変換し、最後の値だけ下限検査。0→3 は3、3→0 は終了2、abc→3 は救済しない。途中欠落も救済しない。
- D-07: 方針E（`.argonauts-line/framework-answers.json` の G2 回答・notes）を最優先する。マージ済み `--min-count`（PR #3、main a7cea12）の契約とコードを変更しない。`--min-length` も完全名だけを受理し、`--min 2`・`--min-c 2`・`--min-l 2` は stdout 空、stderr に `unrecognized arguments`、終了2とする。既存のその他のオプションの省略受理は維持する。前回の一意前方一致・曖昧エラーという差分仕様の記述はこの回答で置換された。正本変更の許可は `openspec/changes/r-4cbf5335` の該当場面だけで、マージ済み `openspec/specs`、機能骨格、親文書を変更しない。今の計画工程は `.planning` だけを変更し、正本の最小訂正は実装計画の最初に明記して後続工程へ渡す。AD-101 の前方一致記述もこの回答に反する部分のみ適用しない。
- D-08: ファイル名なし `--help` は用途・`--min-length N`・1以上の整数・既定1・casefold後の Unicode 符号位置数を stdout に説明し、stderr 空、終了0。

### 所有責務・既存機能
- D-09: aggregator 所有の純粋 `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` は検証済み1以上を受け、条件一致キーと元の回数を新 Counter に残し入力を変更しない。再正規化しない。count_words/top_words の公開契約は不変。CLI が取得・配線・標準ストリーム・終了を所有し、葉間依存を増やさない。
- D-10: sort/percent は新規追加しない。導入済みの場合のみ、sort は長さ除外・top 後に表示順適用、percent は選別前の全出現数を分母にする。`a a bb bb ccc`, N=2, top=1, percent は bb の2/5、表記は既存規則。未導入引数のエラー試験は未導入環境のみ適用。今回の実作業環境には両者と min-count が存在するため条件付き併用を照合する。
- D-11: 親AD-1〜4の配線/純粋部品、正規化済みstrと共通ペア、入力失敗分離、同期ローカル・呼出し単位状態を保持。標準ライブラリのみ、依存・DB・ネットワーク・認証・GUI・新入力/出力形式を追加しない。
- D-12: 利用者成果は未検証。試験実行前の計画を実装合格としない。PRD補足前提を維持できない時は依頼者確認が必要。

### Claude's Discretion
- 試験ファイル・関数分割、具体データの配置、計画のタスク分割。ただし上記仕様の意味は変えない。
- min-count と長さ選別の内部順序は全計数を保持し、両条件を top 前に満たす範囲で設計する。既存 min-count の引数契約は独断で変更しない。

## Deferred Ideas

選別関数の前提を破る直接利用への追加保証、sort/percent 新規実装、他機能の内部API拡張、大容量/ストリーミング保証、対応OS/Pythonや配布運用拡張、成果数値化は範囲外。
<!-- DATA_6a8f20c1_END -->

上記は CONTEXT の決定・裁量・延期事項を原文転記した。[VERIFIED: .planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md:14-36,63-65]
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description（原文） | Research Support |
|---|---|---|
| REQ-12 | CLI 利用者が `--min-length N` で、結果に残す単語の最小文字数を指定できる | 純粋Counter選別、両フィルタ→top→sort、全件分母、完全形限定、整数・重複・失敗回帰 |
| REQ-13 | CLI 利用者が `--help` で最小単語長の指定方法を確認できる | 入力不要help、説明要素とread未呼出しを既存試験様式で検証 |

ID原文は `REQ-12` / `REQ-13`、依存原文は `**Depends on:** Phase 4`。[VERIFIED: .planning/REQUIREMENTS.md:19-20,37-38; .planning/ROADMAP.md:56-64; _bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md:55-56]
</phase_requirements>

## Summary

**推奨：最初の実装タスクで承認済み差分仕様だけを狭く訂正し、既存の完全形限定候補除外へ長さオプションを追加する。次に純粋選別とCLI配線を縦に通す。** G2回答の原文は「方針E（マージ済みの機能を正とし、仕様の側を最も狭く直す）」「--min-length も同じ決まりにして完全形だけを受け付け」「--min-count のコードは変えないでください。」。前回の unknown / ambiguous 衝突は回答済みで、再質問しない。古いAD-101やPRD統合スナップショットは回答を上書きしない。[VERIFIED: .argonauts-line/framework-answers.json:3-34; CONTEXT:25]

実コードは既に `--sort`、`--percent`、`--min-count` を登録・利用する。全体基線は今回 `460 passed, 7 subtests passed in 18.39s`、焦点回帰は `44 passed, 369 deselected in 1.83s`。新しい長さ機能は未実装であり、この成功はその受入結果ではない。[VERIFIED: wordfreq/__main__.py:32-48,64-71; 本セッションpytest出力]

## Architectural Responsibility Map

以下は既決所有の計画への適用推奨。親の原文は「葉同士の相互依存と、葉から CLI への依存は認めない」。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:34-37,49-95]

| Capability | Primary Tier | Secondary Tier | Rationale |
|---|---|---|---|
| 引数登録・完全形限定・最終下限・help | CLI / imperative shell | — | 入力取得前の利用者契約と終了を単独所有 |
| 字句境界・casefold | tokenizer / functional core | — | 変更せず正規化済みキーを受け取る |
| 非破壊長さ選別・既存回数選別 | aggregator / functional core | CLI配線 | 新Counterに元回数を残す |
| 全件総数・頻度上位選択 | aggregator | CLI配線 | 全計数と表示対象を分離 |
| top後の表示順 | CLI | — | 選択集合と分母は変えない |
| text/JSON・percent | formatters | — | 同じペアと全件総数を受け、再選別しない |
| UTF-8取得・入力失敗 | sources | CLI通知・終了 | 計算層に副作用を持ち込まない |

## Project Constraints (from HERMES.md)

このセッションの存在検査では `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` はいずれも存在しなかった。`query agent-skills gsd-phase-researcher --skills-only` は空。したがって追加のproject skill・HERMES指示は抽出なし。`graphify status` は `"disabled": true` なので直接ソースを読む。設定原文 `"agent_skills": {}`、`"claude_md_path": "./.hermes/HERMES.md"` は実在を意味しない。[VERIFIED: 本セッション存在検査・agent-skills・graphify出力; .planning/config.json:65-66]

依頼による境界：この工程は `.planning` のみ変更、scratchは `$TMPDIR`、現在枝を維持しpush/PR/実装/board完了操作なし。後続実装の仕様訂正権限も対象deltaだけであり、親文書・機能骨格・マージ済み仕様を変更しない。[VERIFIED: ユーザー指示; CONTEXT:10,25]

## Standard Stack

| Component | Version / declaration（原文） | Prescription |
|---|---|---|
| Python | 実測 `Python 3.14.9` | argparse、Counter、len、既存標準ライブラリのみ |
| ローカルwordfreq | `version = "0.1.0"` | PyPIの同名製品をインストールしない |
| pytest | 実測 `pytest 9.2.0`、`dev = ["pytest"]` | 既存pytest / unittest混在基盤を利用 |
| 実行依存 | `dependencies = []` | 追加なし |
| ビルド | `requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"` | 変更・再固定・ビルドを前提にしない |

[VERIFIED: pyproject.toml:1-14; 今回のversionコマンド出力]

Python公式取得表題の `Python 3.14.10 documentation` と実行3.14.9を区別する。表は観測・宣言であって対応Python/OSや最新版採用の保証ではない。[CITED: https://docs.python.org/3.14/library/argparse.html]

**Installation / Package Legitimacy Audit:** インストール不要。新規外部パッケージ推奨なしのためregistry最新版・公開日・legitimacy gateは非適用。既存依存宣言を維持する。[VERIFIED: pyproject.toml:8-11; CONTEXT:31,65]

## Architecture Patterns

### データフロー（計画推奨、未実装）

```text
argv → parse → help ─────────────────────────→ stdout / exit 0
         └ invalid ─────────────────────────→ stderr / exit 2
         ↓ validate final lower bounds
local UTF-8 file → read ─ InputError ─────────→ stderr / exit 1
         ↓
extract → casefold → full counts ────────────→ full total（percent時）
                         ↓                              │
               existing min-count filter               │
                         ↓                              │
                   length filter                        │
                         ↓                              │
                 frequency top pairs                    │
                         ↓                              │
                  CLI display order                     │
                         └──────────→ text / JSON ←──────┘
                                          ↓ stdout / exit 0
```

推奨順は既存回数選別→長さ選別→top。元の全件countsを保持するので両選別は順序交換可能だが、全件分母はどちらの選別結果からも計算しない。現行原文 `total_count = total_words(counts) if args.percent else None` と `pairs = top_words(filtered_counts, args.top)` の間へ長さ段階を挿入し、top後sortを維持する。[VERIFIED: wordfreq/__main__.py:64-71; wordfreq/aggregator.py:11-23; CONTEXT:29-36]

### 最初のタスク：承認された狭いdelta訂正

訂正対象の原文見出しは `### Requirement: 長いオプション名の前方一致`、旧シナリオは `#### Scenario: 一意な省略形` と `#### Scenario: 他機能追加後の曖昧な省略形`。この要件説明・シナリオの矛盾部分だけを完全形限定／未知引数・stdout空・終了2へ整合する。今回研究では変更しない。実装計画の最初に明記し、G2を出典とする。`openspec/specs`、親文書、feature spine、PRDスナップショットへ波及訂正しない。[VERIFIED: openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md:81-94; .argonauts-line/framework-answers.json:34; CONTEXT:25]

### 完全形限定の実装ルート

現行 `WordfreqParser._get_option_tuples` は `return [item for item in candidates if item[1] != "--min-count"]`。この既存除外を撤去・置換せず、同じ候補列から新しい長さオプションも除外する局所拡張を行う。min-countの変換器 `ascii_integer`、登録、下限、集計ロジックは不変とする。共有parserの候補除外拡張はD-07が要求する新オプション対応であり、既存min-countの意味変更ではない。[VERIFIED: wordfreq/__main__.py:12-24,33-34,55-58,66; CONTEXT:25,36]

`allow_abbrev=False` は全体へ作用するので不採用。標準argparseの一意前方一致を利用するだけでも不適合。公式文書の既定は `allow_abbrev=True` であり、個別完全形限定は現行独自parserの責務。private hook依存は現環境で回帰試験して維持するが、将来Python版での安定性は保証しない。[CITED: https://docs.python.org/3.14/library/argparse.html#allow-abbrev; VERIFIED: wordfreq/__main__.py:19-24; tests/test_cli.py:933-942; 今回parserプローブ]

### Component responsibilities

| 変更先（後続実装の推奨） | 行うこと | しないこと |
|---|---|---|
| CLI | 長さのstore/type=int登録、完全形候補除外追加、read前最終下限、help、配線 | min-count契約変更、全体省略禁止、分母再計算 |
| aggregator | `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` を独立追加 | 既存関数改名・一般化、再casefold、元Counter変更 |
| tests | unit、subprocess、readガード、両フィルタpipelineの追跡 | 既存min-countのエラー期待値削除・変更 |
| tokenizer / sources / formatters | 既存動作を利用して回帰検証 | 原則ソース変更不要、新形式・新正規化なし |

関数シグネチャと条件の原文は `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]`、`len(word) >= min_length`。[VERIFIED: _bmad-output/initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md:54-60,92; CONTEXT:29]

## Focused Read-only Probe Evidence

scratch `phase06-refresh-probe.py` は既存parserを開き、一時的なメモリ内parserへ長さ引数メタデータと候補制限診断を加えた。製品の長さ選別・下限検査は実装せず、入力も読まない。実行：`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD" python3 "$TMPDIR/phase06-refresh-probe.py"`。[VERIFIED: 本セッションwrite/terminal出力]

<!-- DATA_b39d742e_START -->
```text
baseline --min 2: code=2, wordfreq: error: unrecognized arguments: --min 2
ordinary-registration --min 2: code=0, min_length=2
restricted-diagnostic --min 2: code=2, wordfreq: error: unrecognized arguments: --min 2
restricted-diagnostic --min-c 2: code=2, wordfreq: error: unrecognized arguments: --min-c 2
restricted-diagnostic --min-l 2: code=2, wordfreq: error: unrecognized arguments: --min-l 2
restricted-diagnostic --min=2 / --min-l=2: code=2, unrecognized arguments
restricted-diagnostic --min-length 2 / --min-length=2: code=0, min_length=2
restricted-diagnostic --t 2 --f json --so word --perc: code=0, min_length=1
２ / ' 2' / +2 / 0_2: code=0, min_length=2
abc / 2.5 / 2e0 / 0x2: code=2, invalid int value
0 → 3: parse min_length=3
3 → 0: parse min_length=0（下限検査前）
abc → 3: code=2
途中欠落 → 3: code=2, expected one argument
ß s SS: [('ss', 2), ('s', 1), ('ss', 2)]
é e\u0301: [('é', 1), ('e', 1)]
baseline-no-read guards: PASS
```
<!-- DATA_b39d742e_END -->

上記は実出力の要約転記（各キー・数値は実出力どおり）。特にparseの最終0は正常CLI終了を意味しない。下限検査は後続実装で必要。新ルートについて確認したのはparser機構の成立性であり、完成製品のe2eではない。[VERIFIED: 今回parserプローブ出力; CONTEXT:23-24]

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| 長さ整数・重複 | ASCII専用変換、argv先読み、途中不正の救済 | 長さだけ `type=int`、store、parse後の最終下限 | min-countのASCII文法とは別契約 |
| Unicode長 | 書記素ライブラリ、NFC、bytes計数 | 正規化済みキーの `len(word)` | 字句境界とcasefold後符号位置数を維持 |
| 百分率 | float計算・新formatter | 既存formatterと元counts総数 | 整数half-up・2桁・JSON文字列を保つ |
| 頻度選択 | top後の除外・全語word順から選ぶ | 既存topへ両条件を満たすCounter | 枠の消費と選択集合の変化を防ぐ |
| 省略形 | 特定argv文字列だけのエラー偽装 | 既存候補除外への局所追加 | 等号形式や他の接頭辞も同じ機構で拒否 |

根拠原文は `type=int`、`default=1`、`metavar="N"`、`q, r = divmod(count * 10000, total_count)`、`if 2 * r >= total_count:`。[VERIFIED: CONTEXT:23-25; wordfreq/formatters.py:5-10; wordfreq/aggregator.py:21-23]

## Common Pitfalls

1. **旧BLOCKEDの再利用。** G2回答がunknownを維持し長さも完全形限定にした。旧deltaやAD-101だけを根拠に再質問しない。未訂正箇所は最初の実装タスクへ渡す。[VERIFIED: framework-answers.json:34; CONTEXT:25]
2. **型と下限を同時検査。** 長さの通常int変換後、最後の値だけ下限検査する。0→3を拒否したりabc→3を救済したりしない。min-countのASCII変換を共通化しない。[VERIFIED: CONTEXT:23-24; wordfreq/__main__.py:12-16,33; プローブ]
3. **casefold前の長さ判定。** `ß` は `ss` へ変わる。公式casefold例と現tokenizerの実測が一致。分解アクセントの結合文字は現字句境界で語に含まれないのでNFCで合成しない。[CITED: https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold; VERIFIED: wordfreq/tokenizer.py:6-18; プローブ]
4. **選別後分母。** 原文 `total_words(counts)` を維持し、min-count・長さのどちらの除外も分母へ反映しない。top→sortも保持。[VERIFIED: wordfreq/__main__.py:64-71; CONTEXT:30]
5. **pipeline identity試験。** 現試験の `self.assertIs(counts, values["filtered"])` は回数選別Counterが直接topへ渡ると仮定。長さの別Counter段階を追跡する試験へ拡張する必要がある。既存回数選別・元counts非破壊の確認を弱めない。これは試験観測点の適応であってmin-countコード変更ではない。[VERIFIED: tests/test_cli.py:765-809]
6. **古い未導入seedの誤適用。** PRDの不存在記述は歴史的snapshot。現環境でsort/percentの未対応エラーを期待しない。条件付き併用の導入済み分岐を使う。[VERIFIED: wordfreq/__main__.py:36-48; feature PRD:35,85; minimum-word-length/spec.md:134-152; 親architecture:37]
7. **巨大入力や巨大intの保証追加。** 現入力は全読込み、topは全件sort。独自桁数制限解除やストリーミングを追加しない。下限外の直接関数利用への追加保証も範囲外。[VERIFIED: wordfreq/sources.py:17-22; wordfreq/aggregator.py:21-23; CONTEXT:65]

## Code Examples

以下は既存ソースの検証済み引用であり、新機能の実装パッチではない。

<!-- DATA_81ac4e29_START -->
```python
# wordfreq/aggregator.py:16-18
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    """Select counts at least the validated minimum without changing the input."""
    return Counter({word: count for word, count in counts.items() if count >= minimum})
```
<!-- DATA_81ac4e29_END -->

上例先頭の関数は通常のトップレベル定義。長さ部品も新Counter・元回数保持の同じ既存様式とし、条件だけ既決の `len(word) >= min_length` を使う。既存回数関数は変更しない。[VERIFIED: wordfreq/aggregator.py:16-18; feature architecture:60]

<!-- DATA_075dc2b8_START -->
```python
if args.top < 1:
    parser.error("--top must be >= 1")
if args.min_count < 1:
    parser.error("--min-count must be >= 1")
```
```python
counts = count_words(iter_tokens(text))
total_count = total_words(counts) if args.percent else None
filtered_counts = filter_min_count(counts, args.min_count)
pairs = top_words(filtered_counts, args.top)
```
<!-- DATA_075dc2b8_END -->

既存下限優先順は保ち、長さ下限はread前へ置く。長さとの複合エラー順序は新規規定しない。エラー原文は `parser.error("--min-length must be >= 1")`。[VERIFIED: wordfreq/__main__.py:55-67; CONTEXT:23]

## Assumptions Log / Open Questions

- 新しい設計上の確認待ちは検出していない。前回の省略形衝突はG2により解消済み。変更範囲も明示され、狭いdelta訂正を計画に含めれば進行可能。[VERIFIED: framework-answers.json:34; CONTEXT:25]
- PRD補足前提の来歴はそのまま保持する。原文「依頼者による単位の明示承認ではない」「依頼者の追加指定ではない」を承認済みという別主張へ変換しない。今回のCONTEXT固定どおりに計画する。[VERIFIED: feature PRD:89-91; CONTEXT:17-24,32]
- [ASSUMED] 将来の別Python版でもprivate parser hookが同じ形で動くとは仮定しない。今回の根拠は実行3.14.9のみ。対応環境拡張は延期事項で、今の計画ブロッカーではない。
- 人によるhelp・通知の明瞭性確認と利用者成果は未検証。既存基線や本調査を人の受入・利用成果の実証と呼ばない。[VERIFIED: 親PRD:98-112; CONTEXT:32]

## Environment Availability

実測 `Python 3.14.9`、`pytest 9.2.0` で基線実行成功。製品の外部サービス・新規依存は不要。Context7 MCPは提供ツール一覧になく、`command -v ctx7` もパスを返さなかったため、research-planが指定したcontext7の代わりに許可済みweb_search / web_extractと公式資料を使用した。インストールによる回避は行っていない。[VERIFIED: 今回tool一覧・availability・pytest出力; pyproject.toml:8-11; CONTEXT:31]

## Validation Architecture

設定原文は `"nyquist_validation": true`。全コマンドは指定workspaceで実行し、`PYTHONDONTWRITEBYTECODE=1`、`-p no:cacheprovider`、`--basetemp` をscratch配下に置く。既存試験が作る隔離Git repoもその配下になる。[VERIFIED: .planning/config.json:21-25; tests/test_cli.py:369-401; 今回pwd/pytest出力]

### Test Framework / 実在コマンド

既存 `pytest 9.2.0`。新framework/config導入不要。[VERIFIED: pyproject.toml:10-14; tests/test_cli.py:10-25; 今回実行]

```bash
# F: full / per-wave / phase gate（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-full" -q .
# Q: focus / per-task regression（実行済み）
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-focused" -q tests/test_cli.py -k 'min_count_usage_errors or min_count_existing_grammar or min_count_pipeline or min_count_help'
# C: CLI coverage / length tests追加後にも使う実在ファイル
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-cli" -q tests/test_cli.py
# U: aggregator unit / length tests追加後にも使う実在ファイル
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/phase06-refresh-unit" -q tests/test_aggregator.py
```

今回Fは `460 passed, 7 subtests passed in 18.39s`、Qは `44 passed, 369 deselected in 1.83s`。C/Uは実在ファイルに基づく計画用コマンドで今回単独実行していない。Fには両者を含む。追加前の基線であって長さ機能合格ではない。[VERIFIED: 今回pytest出力; tests/test_cli.py:1-965; tests/test_aggregator.py:1-99]

### Phase Requirements → Test Map

コマンド欄は上記の実コマンド識別子。存在しないtest nodeを捏造せず、追加ケースをWave0として区別する。

| Req | Behavior | Type | Command | File Exists / Gap |
|---|---|---|---|---|
| REQ-12 | 境界N一致、新Counter、非破壊、元回数、空、既定1 | unit | U / F | aggregatorファイル既存、長さケースWave0 |
| REQ-12 | casefold後長、ß、NFCなし・字句境界 | unit + subprocess | U / C | 両ファイル既存、長さケースWave0 |
| REQ-12 | 短い高頻度語を除外してtop、同頻度Unicode順、既定10 | subprocess | C | 既存top/min-count様式を拡張、Wave0 |
| REQ-12 | 省略と明示1、text/JSON、percentなし/あり、sort count/word、min-count併用 | regression matrix | C / F | `test_min_count_compatibility` 等既存、長さ直積Wave0 |
| REQ-12 | 両選別前の全件分母・両選別→top→sort・全計数不変 | pipeline + subprocess | C / F | `MinCountPipelineTests` と分母試験を拡張、Wave0 |
| REQ-12 | 空入力・句読点・全除外、text空/JSON改行、percentありの空正常 | subprocess | C | 既存空出力試験、長さ全除外Wave0 |
| REQ-12 | 0/-1、abc/2.5/2e0/0x2、欠落、入力取得前検出 | subprocess + read mock | C | `assert_min_count_no_read` 様式既存、長さケースWave0 |
| REQ-12 | 全角・空白単一引数・+2・0_2、等号、0→3/3→0/abc→3/途中欠落 | parser + subprocess | C | parserプローブのみ、受入ケースWave0 |
| REQ-12 | 完全形のみ、--min/--min-c/--min-l未知、等号省略拒否、旧--t/--f/--so/--perc保持、--位置引数 | parser + no-read + subprocess | Q + C | 回数用回帰既存、長さ完全形ケースWave0 |
| REQ-12 | 有効長さと不存在/UTF-8失敗はstdout空・終了1・既存通知 | subprocess | C | `test_min_count_input_errors` 等既存、長さ併用Wave0 |
| REQ-13 | filename不要help、用途・--min-length N・1以上・既定1・casefold後符号位置、stderr空・終了0・未読 | subprocess + read mock | C / F | `MinCountHelpTests` 等既存、長さhelp Wave0 |

試験原文例は `"unrecognized arguments: " + " ".join(args)`、`for flag in ("--min", "--min-c")`、`read.assert_not_called()`。既存の回数診断は変えない。[VERIFIED: tests/test_cli.py:861-905,933-942; 最小長delta:9-152（省略形だけG2で置換）]

### Sampling / Wave 0 Gaps

- per-task：対象UまたはCとQ。per-wave：F。phase gate：長さの全ケースを追加したF green後に検証へ渡す。Qだけで新機能を合格にしない。
- [ ] 既存aggregator試験へ長さ専用contract・Unicode境界を追加。
- [ ] 既存CLI試験へ上表の長さtracer・直積・help・no-read・構文ケースを追加。
- [ ] pipeline identityを両段階追跡へ適応し、元countsと既存回数選別の保証を残す。
- [ ] 最初に承認済みdelta箇所を狭く整合し、古い曖昧エラー期待値を新試験へ持ち込まない。
- framework、fixtureファイル、依存パッケージの新設は不要という推奨。既存subprocessとmonkeypatchを使う。[VERIFIED: tests/test_cli.py:30-34,135-152,765-835,861-881; CONTEXT:25,35-36]

## Security Domain

設定原文 `"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。HIGH以上の新規未対処リスクは後続の実装レビューでブロック対象とする。本調査は認証済みASVS評価や包括的脆弱性監査ではない。[VERIFIED: .planning/config.json:50-52]

ASVS公式はWebアプリ・Webサービスの基準。ここでは **ASVS 5.0.0** の名称でローカルCLIへ適用できる観点だけを使う。公開原文は `Published 30 May 2025`、`V2 Validation and Business Logic`。旧版テンプレートのカテゴリ番号を混用しない。[CITED: https://asvs.owasp.org/; https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md]

| Applicable category / control | Applies | Local control |
|---|---|---|
| V2 Validation and Business Logic / v5.0.0-2.1.1, 2.2.1 | 適用観点あり、L1 | 文法・最終下限・完全形限定を仕様と試験へ固定、read前検査 |
| V2 / v5.0.0-2.2.2 | 類推適用 | Web trusted service layerを新設せず、実際のCLI境界で検証 |
| V2 / v5.0.0-2.3.1 | 順序制御の観点 | parse/validate/read、両選別/top/sortを省略しない |
| ファイル・エラー処理 | 限定適用 | OSユーザー権限、UTF-8読取り、InputError分離、stdout正常結果なし |
| 認証・session・認可・暗号・通信 | 新規対策は非適用 | ローカル同期処理、DB/ネットワーク/認証・秘密管理を追加しない |

L1の入力制御と順序の公式根拠をOWASP Cornucopiaの同版索引でも交差確認した。[CITED: https://cornucopia.owasp.org/taxonomy/asvs-5.0/02-validation-and-business-logic/02-input-validation; https://cornucopia.owasp.org/taxonomy/asvs-5.0/02-validation-and-business-logic/03-business-logic-security] ローカル境界は親AD-3/4の「ファイルアクセスは実行ユーザーの OS 権限に従い」「独自の認証・認可基盤を追加しない」。[VERIFIED: 親architecture:61-71]

| Threat pattern | STRIDE | Mitigation / residual risk |
|---|---|---|
| 不正閾値のままファイル取得 | Tampering | argparse型変換とread前下限、read mock |
| argvをshell/evalで解釈する新経路 | Elevation / Tampering | 直接openを維持しshell/evalを追加しない |
| 読取失敗で正常結果を出す | Information Disclosure / Integrity | InputError経路でstdout空、stderr/終了はCLIだけ |
| 元counts変更・選別後分母 | Tampering / Integrity | 新Counter、full total分離、pipeline/出力試験 |
| 巨大ローカルファイルのメモリ/CPU | Denial of Service | 現行全読込み・全件sortの残余リスク、今回性能保証や桁制限解除を追加しない |

実装原文 `with open(self._path, "r", encoding="utf-8")`、`except (OSError, UnicodeDecodeError) as error:`、`return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]`。[VERIFIED: wordfreq/sources.py:17-22; wordfreq/aggregator.py:21-23] 上表は脅威モデル推奨であり侵害・HIGH脆弱性の発見宣言ではない。

## Sources / Research Protocol

### このセッションで本文を開いた一次資料

- CONTEXT `:14-36,63-65`、framework-answers `:3-34`：回答優先順位・許可境界。
- `.planning/argonauts/r-4cbf5335-prd.md:1-374`：統合snapshot（旧省略形と不存在記述は現状態の証拠にしない）。
- REQUIREMENTS `:19-20,37-38`、ROADMAP `:56-64`、config `:1-80`。
- feature PRD `:1-96`、feature architecture `:1-116`、最小長delta `:1-152`、既存minimum-word-count仕様 `:1-143`。
- 親PRD `:1-133`、親architecture `:1-174`。
- `wordfreq/__main__.py:1-77`、`aggregator.py:1-23`、`tokenizer.py:1-18`、`formatters.py:1-29`、`sources.py:1-22`、`pyproject.toml:1-14`。
- `tests/test_cli.py:1-965`、`tests/test_aggregator.py:1-99`。

引用の省略名は次の完全パスを指す（すべて今回read済み）。

| 省略名 | 完全パス |
|---|---|
| CONTEXT | `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md` |
| framework-answers.json | `.argonauts-line/framework-answers.json` |
| feature PRD | `_bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md` |
| feature architecture / feature spine | `_bmad-output/initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md` |
| minimum-word-length/spec.md / 最小長delta | `openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md` |
| 親PRD | `_bmad-output/product/prd/prd-product.md` |
| 親architecture | `_bmad-output/product/architecture-product/architecture-product.md` |

検証タグのローカル離散値は引用を併記した。ファイル変更先は観測済みの既存ファイルまたは明示的な計画提案であり、生成済み新実装パスの主張ではない。

### 公式文書（CITED / seam tier MEDIUM）

- https://docs.python.org/3.14/library/argparse.html — 既定省略受理、parser-wide制御、store/type/help。
- https://docs.python.org/3.14/library/functions.html#int — intの参照。長大抽出結果は行単位でtruncateされたため、この研究の個別表記受理はCONTEXTと実測を一次根拠にした。
- https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold — ß→ssの公式記述を検索結果でも再確認。
- https://asvs.owasp.org/ — 対象とversion。
- ASVS固定版V2およびCornucopia同版索引 — 上のSecurity DomainにURL記載。

### Seam / 実行証拠

`query research-plan --input "$TMPDIR/phase06-refresh-plan.json"` はPython2問に `context7`、ASVSに `websearch` を指定。Context7利用不可のため許可済みweb fallbackを使用した。`classify-confidence --provider websearch --verified` は `MEDIUM`、`--provider curated --verified` は `LOW`（curatedを根拠にHIGHへ昇格しない）。出典の `[VERIFIED: path:lines]` はこのセッションで開いたリポジトリ一次資料の確認方法を示し、外部調査のseam tierと区別する。

`research-store put --source web --provider websearch --confidence MEDIUM` をproject cacheへ保存したキー：
- `a2f0caea6725b851e6daa84044a3eb7d0e73503cacaf2c2959390eca27c720a9`
- `7712922328d057c14e26b770ac51b6d2ff93014abf14e393eed974b45ae9ff17`
- `03e1f94cba7df9235972739672847320600f3e38163bc361e03eaefc0a34f430`

scratchの診断と基線実行のみ行い、新しい製品・試験コードは書いていない。既存RESEARCHを先に読んでから、前回BLOCKEDに依存せず今回の回答・ソース・実行により本書を刷新した。[VERIFIED: 本セッションread/write/terminal結果]

## Metadata

| Area | Confidence | Reason |
|---|---|---|
| Stack | MEDIUM | ローカル宣言・version・実行、公式資料fallback |
| Architecture | MEDIUM | 親/feature/回答/実コードを今回照合 |
| Compatibility / pitfalls | MEDIUM | G2と既存試験・一時parser反証/成立プローブ |
| Validation | MEDIUM | 全体・焦点基線を実行、新機能Wave0を明示 |
| Security mapping | MEDIUM | ASVS固定版公式と現ローカル境界を区別 |

**Readiness:** 計画作成へ進める。新たなブロッカーなし。最初のタスクは許可されたdelta訂正。実装・受入は未実施。
**Valid until:** CONTEXT/G2の変更またはparser/pipelineの変更時に再照合する。対応環境の無期限保証なし。
**Missed-risk review:** 等号省略、他の接頭辞、旧別名、位置引数区切り、重複途中欠落、private hook、pipeline identity、両選別前分母、空percent、古い未導入seed、人の未受入を点検。rename/refactor/migrationではなく機能追加のためRuntime State Inventoryは非適用。
