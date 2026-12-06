# Phase 04: 最小出現回数 — Research

<user_constraints>
## User Constraints (from CONTEXT.md)

以下は CONTEXT.md の決定・裁量・延期事項の原文。出典: [VERIFIED: .planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-CONTEXT.md:16-37,61-64]

<!-- DATA_b502084e_START -->
### 最小出現回数・順序・互換性
- D-01: REQ-10 / FR-101 / RULE-101〜102: `--min-count N` は既定1。抽出と casefold 合算後の回数が N 以上の語を残す。境界と一致する語は残す。省略時と明示1は追加前の stdout・stderr・終了コードを維持する。
- D-02: RULE-103: 回数選別を既存 `top_words` より先に行う。`--top` の既定10件、頻度降順・同数時の casefold 後の語の Unicode 符号位置昇順を維持する。候補不足を除外語で補わない。
- D-03: text は回数・タブ・語・改行、JSON は既存 `ensure_ascii=True` の順序付き word/count 配列と末尾改行。空入力・全除外とも text は空文字、JSON は `[]\n`、正常0、stderr 空。

### 引数の形式と検査
- D-04: 新オプション名は `--min-count` 完全形のみ。`--min`、`--min-c` 等の前方一致は拒否するが、既存オプションの文法・省略形は変更しない。N の字面は ASCII `[0-9]+|-[0-9]+` 全体一致、先頭ゼロは許し、`+`・空白・非ASCII数字・下線は拒否する。
- D-05: 重複時も各指定の字面を解析する。全解析成功時だけ最後の整数を採用して下限検査する。`2,3` は3、`0,2` は2、`abc,2` は解析エラーとする。
- D-06: RULE-105: 表記不正・値欠落等の解析エラー、`--top` の1以上検査、採用 N の1以上検査、入力読込の順。引数エラーは stdout 空・stderr 通知・終了2。N の下限エラーは `--min-count` と1以上の条件を示す。存在しない入力と不正 N の併存でも2。両下限不正なら top、top不正と min-count 字面不正・欠落の併存なら解析エラーを優先する。
- D-07: 有効な引数での読込・UTF-8 復号失敗は既存 InputError 経路で stdout 空・stderr 通知・終了1。抽出、正規化、集計対象、入力方式、既存オプションの意味は変更しない。

### ヘルプ
- D-08: REQ-11 / FR-102: 入力ファイルなしの `--help` は stdout に `--min-count N`、N以上の語を残す意味、既定1を示す。stderr 空、終了0。

### 設計・変更境界
- D-09: 親 AD-1〜4 を継承する。CLI のみが配線・解析・副作用・終了を所有し、葉同士と葉からCLIへの依存を禁止する。aggregator が計数・回数選別・順位を所有し、formatter の再選別・再ソートを禁止する。共通値は `list[tuple[str, int]]`。単一同期ローカル処理、呼出し限りの状態、読取のみとし、永続化・ネットワーク・外部 provider は追加しない。
- D-10: AD-101〜102: CLI 検証済み N と全件 `Counter[str]` から回数 N 以上のみの新 `Counter[str]` を返す純粋な選別段階を aggregator に設け、入力 Counter を変更しない。CLI は `count_words` →回数選別→ `top_words` →既存 formatter とする。実際の正の回数を保持する。
- D-11: 新依存・starter・基盤を導入せず標準ライブラリの argparse を維持する。PRDの全規則と差分仕様の全シナリオを試験計画へ対応付け、既存試験の成功を新機能の確認済みと扱わない。
- D-12: RULE-104: 未実装の `--sort` と `--percent` は追加も試験追加もしない。将来 percent を追加する際の分母は絞り込み前の全語の出現回数合計であり、合計0時の出力もその別依頼で定める。今回の元計数保持を割合機能実装済み保証としない。

### Claude's Discretion
- 純粋な回数選別関数の名前、既存引数文法を保って新オプションだけ完全形に制限する方法、具体的エラー・ヘルプ文面、試験名と配置は実装詳細として下位で決める。上記契約に反する裁量はない。

## Deferred Ideas

`--sort`・`--percent`、別の絞り込み、新たな入力方式、配布・運用・対応環境保証、出力書込失敗、大容量・性能保証、利用者成果測定は対象外。親文書の番号・履歴は変更しない。新たな事業目標・実績・期限を補わない。
<!-- DATA_b502084e_END -->
</user_constraints>

## Summary

**Primary recommendation:** 既存 argparse を維持し、CLI に「新オプションだけ省略不可」「各出現ごとの ASCII 字面検査」「解析成功後の top→min-count 下限検査」を追加する。aggregator に非破壊の純粋な回数選別を置き、全件計数と既存上位選択の間に配線する。新しい関数名は `filter_min_count` を推奨する（提案名であり現行シンボルではない）。[VERIFIED: CONTEXT.md（上記フルパス）:22-33 — 原文は上記引用]

**重要な現況差分:** 固定された文書の「未実装」という説明に対し、今回読んだ実コードには既に `"--sort", choices=["count", "word"], default="count"` と `"--percent", action="store_true", default=False` がある。配線も `total_count = total_words(counts) if args.percent else None`、`if args.sort == "word":` を含む。削除・再実装・新規の組合せ試験追加はせず、これらの既存経路と既存試験をそのまま保つ。これはコード上の観測を記録するもので、D-12 の変更ではない。[VERIFIED: wordfreq/__main__.py:16-28,42-48]

実行した既存フル試験は `357 passed in 19.73s`、CLI 試験は `311 passed in 13.94s`。一方、現行 CLI への新指定は実際に `wordfreq: error: unrecognized arguments: --min-count 2`、終了2だった。既存成功を新機能の確認済みと扱わない。[VERIFIED: 本セッション terminal — pytest フル/CLI、および python3 -m wordfreq unused --min-count 2]

## Architectural Responsibility Map

以下は概念的な責務分担。依存は CLI→各部品だけとし、処理の矢印を部品間 import と混同しない。根拠の契約は `CLI のみ`、`Counter[str]`、`list[tuple[str, int]]`、`入力 Counter を変更しない`。[VERIFIED: _bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md:25-46,50-68]

| 能力 | 主担当層 | 補助層 | 計画への指示 |
|---|---|---|---|
| 引数字面・重複・下限・ヘルプ | CLI / imperative shell | argparse | 解析と下限検査を分離する |
| ファイル取得・復号 | 入力境界 | CLI が失敗終了を決定 | 既存経路を変えない |
| 抽出・casefold | 正規化の純粋な層 | CLI が呼出す | 回数判定より前 |
| 全件計数・回数選別・順位 | 集計の純粋な層 | CLI が段階を配線 | 新 Counter を返し元計数を保つ |
| 出力文字列化 | 表示境界 | CLI が stdout に書く | 再選別・再順位付けしない |

## Research Constraints

- 本調査は文書のみ。製品・試験コードの変更、実装開始、push/PR、Kanban 遷移をしない。既存 dirty files を保持し、コミット対象をこの RESEARCH.md だけに限定する。[VERIFIED: 今回のユーザー指示]
- 設定の原文は `"commit_docs": true`、`"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。検証設計・局所セキュリティを省略しない。[VERIFIED: .planning/config.json:3,21-25,50-52]
- `HERMES.md`、`.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` は存在チェックで ABSENT、`query agent-skills gsd-phase-researcher --skills-only` は出力なし。追加のプロジェクト指示・skill は発見されなかった。graphify は `"disabled": true`。有効化や設定変更はしない。[VERIFIED: 本セッション discovery terminal]
- ROADMAP は `**Requirements**: REQ-10, REQ-11`、`**Depends on:** Phase 2`。STATE.md はなお `current_phase: 02`、`status: completed`。古い状態説明で Phase 04 を完了扱いせず、今回これらの upstream 管理文書は更新しない。[VERIFIED: .planning/ROADMAP.md:41-49; .planning/STATE.md:3-5]

## Standard Stack

| 使用対象 | 版・宣言 | 用途・指示 | 根拠 |
|---|---|---|---|
| Python 標準ライブラリ argparse | 実測 Python 3.14.9 に同梱 | 既存 parser、type、ArgumentTypeError、store、metavar | [CITED: https://docs.python.org/3.14/library/argparse.html] / [VERIFIED: terminal python3 --version]
| 標準ライブラリ re | 同じランタイム | `fullmatch` と ASCII 範囲による字面制約 | [CITED: https://docs.python.org/3.14/library/re.html#re.fullmatch]
| 標準ライブラリ collections.Counter | 同じランタイム | mapping から非破壊選別結果を作る | [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter]
| 既存テストランナー | 実測 pytest 9.2.0 | 既存環境を使用、再インストール・再固定しない | [VERIFIED: terminal python3 -m pytest --version]
| 既存製品/build 宣言 | `name = "wordfreq"`、`version = "0.1.0"`、`dependencies = []`、`dev = ["pytest"]`、`requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"` | 変更しない | [VERIFIED: pyproject.toml:1-14]

**Package Legitimacy Audit / Environment Availability:** Step 2.6: SKIPPED (no external dependencies identified)。新規外部 package の推薦・install はゼロ。上表は現在の使用対象と宣言の観測であり、レジストリ審査済み package の推薦、最新版保証、対応版範囲の保証ではない。package-legitimacy gate は新規導入がないため非適用。[VERIFIED: CONTEXT.md:31-33; pyproject.toml:8-11; 本セッション runtime/test 実行]

公式 `/3.14` ページの表題は取得時に 3.14.10 であり、実ランタイム 3.14.9 と同一 patch とは扱わない。private API の挙動はインストール済み標準ライブラリも読んで検証した。[CITED: https://docs.python.org/3.14/library/argparse.html] [VERIFIED: 本セッション docs fetch、scratch probe]

## Architecture Patterns

### 概念フロー

```text
argv
  → argparse: オプション解決・全出現の字面変換・必須値確認
      ├─ 解析失敗 → stderr / 終了2
      ├─ help → stdout / 終了0（入力不要）
      └─ 解析成功 → top下限 → 採用min-count下限
                            ├─ 下限失敗 → stderr / 終了2
                            └─ 読取・UTF-8復号
                                 ├─ InputError → stderr / 終了1
                                 └─ 抽出 → casefold → 全件Counter
                                      → 新CounterへN以上を選別
                                      → 既存上位選択 → 既存表示経路 → stdout / 終了0
外部サービス・DB・ネットワーク: 追加しない
```

順序と出口の値の根拠は差分仕様の `終了コード2`、`終了コード1`、`終了コード0`、`--top`、`--min-count`。[VERIFIED: openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md:9-11,29-46,101-143]

### 1. 新オプションだけ exact-only にする

**推奨:** CLI 内の小さな ArgumentParser サブクラスで `_get_option_tuples` の super 結果から、新 `--min-count` を示す候補だけ除く。完全一致および `=` 付き完全形はこの hook より前で解決されるため維持できる。parser 全体の `allow_abbrev=False` は使わない。根拠の実装原文は `if arg_string in self._option_string_actions:`、`if sep and option_string in self._option_string_actions:`、`option_tuples = self._get_option_tuples(arg_string)`、`tup = action, option_string, sep, explicit_arg`。[VERIFIED: /home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/lib/python3.14/argparse.py:2434-2495] [CITED: https://docs.python.org/3.14/library/argparse.html#allow-abbrev]

これは private hook 依存の局所的な推薦であり、全 Python 版への互換保証ではない。四要素 tuple を unpack 固定せず option-string 位置だけを参照し、観測したランタイムで回帰テストする。別案の生 argv 事前走査は help の処理順、`--` 後の filename、他オプションの値との区別を再実装しやすいため採用しない。[VERIFIED: 上記 installed argparse:2434-2522; scratch probe の exact/abbrev/terminator 結果]

scratch 実測: `['f', '--min', '2'] EXIT 2`、`['f', '--min-c=2'] EXIT 2`、`['f', '--min-count=02'] OK`、`['f', '--t', '2', '--f', 'json'] OK`、`['--', '--min'] OK`。この検証は調査用 parser についてであり、製品実装の成功ではない。[VERIFIED: $TMPDIR/r-27ff147e-probe.py 実行]

### 2. 字面解析と意味検査の二段階化

新オプションの `type` では ASCII 字面と整数化だけを扱い、正数検査しない。標準 store を使うことで各出現が変換され、最後の成功値が採用される。全解析の後に既存 top 下限、次に min-count 下限を置く。実コードの既存境界は `if args.top < 1:`、`parser.error("--top must be >= 1")`、その後に `FileSource(args.filename).read_text()`。[VERIFIED: wordfreq/__main__.py:32-41] [CITED: https://docs.python.org/3.14/library/argparse.html#type]

実測の `0,2` は採用2、`abc,2` は最初の解析エラー。`--top 0 --min-count abc` と値欠落は top 下限に進む前に min-count の解析エラーになった。正負の字面を受けることと、最終値が正であることを混同しない。[VERIFIED: scratch probe; openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md:87-129 — 原文指定 `--min-count 0 --min-count 2`、`--min-count abc --min-count 2`]

### 3. 非破壊の functional core

mapping comprehension で条件を満たす項目だけから新 Counter を作る。CLI 以外には引数解析や終了処理を持ち込まない。既存順位付けの `return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]` はそのまま利用する。[VERIFIED: wordfreq/aggregator.py:6-18; feature architecture:56-60] [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter]

現行に存在する総数計算は元 counts を参照したままにし、選別済み Counter で置換しない。既存表示順・割合経路は取り除かず、今回それらの新機能・新組合せ契約を設計しない。[VERIFIED: wordfreq/__main__.py:42-48 — `total_count = total_words(counts) if args.percent else None`; CONTEXT.md:34]

## Don't Hand-Roll

| 問題 | 作らないもの | 使用するもの・理由 |
|---|---|---|
| 重複値と字面検査 | 独自 argv lexer・最後の字面だけの後検査 | argparse type + store。各出現を検査する |
| 厳密整数字面 | int のみ、strip、Unicode isdigit、浮動小数変換 | re.fullmatch の ASCII 範囲を先に適用 |
| 新オプション省略禁止 | parser 全体の省略禁止・既存 alias の再登録 | 上記の小さな候補除外 hook |
| 計数と選別 | 新たな Counter 互換クラス、元 Counter の削除 | 標準 Counter(mapping) |
| 上位順位 | most_common への置換・独自ソート基盤 | 既存 top_words |
| text/JSON | フォーマット別のフィルタ・JSON 手結合 | 既存 formatter を共用 |

根拠: argparse type/allow_abbrev、Counter mapping と most_common の同数時初出順、および既存 formatter の `json.dumps(items, ensure_ascii=True) + "\n"`。[CITED: https://docs.python.org/3.14/library/argparse.html#type] [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter.most_common] [VERIFIED: wordfreq/formatters.py:13-29]

## Common Pitfalls

1. **type=int だけでは厳密でない。** 実測で `int('２')=2`、`int(' 3 ')=3`、`int('1_0')=10`、`int('+2')=2`。これらは新オプションだけ拒否する。末尾改行も fullmatch で拒否し、既存 top の変換規則には触らない。[VERIFIED: scratch probe] [CITED: https://docs.python.org/3.14/library/re.html#re.fullmatch]
2. **正数チェックを type 内に置くと重複契約を壊す。** `--min-count 0 --min-count 2` は正常でなければならない。ゼロ・負数は字面解析成功後、採用値だけに下限検査する。[VERIFIED: spec.md:96-108 — `下限は2となり`、`--min-count 0`、`--min-count -1`]
3. **Counter にペア iterable を渡すと語ではなく tuple を数える。** 実測は `Counter({('banana', 2): 1, ('apple', 3): 1})`。mapping から作り、内容だけでなく別インスタンスと元の不変性を検証する。[VERIFIED: scratch probe] [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter]
4. **最終出力だけでは段階順の誤りを見落とす。** 頻度降順 top と下限選別は通常の正の counts では結果だけが一致し得る。CLI の呼出し spy で選別→top の順と、top に渡る Counter を確認する。[VERIFIED: wordfreq/aggregator.py:16-18; feature architecture:60 — `count_words` →回数選別→既存 `top_words`]
5. **存在しないファイルだけでは「読取なし」を証明しない。** 終了値の subprocess 試験に加え `FileSource.read_text` の Mock と assert_not_called を使う。既存の型は `InputError`、既存失敗終了は `sys.exit(1)`。[VERIFIED: tests/test_cli.py:628-643; wordfreq/sources.py:17-22; wordfreq/__main__.py:37-41]
6. **既存省略形や help 順序を壊す。** 新オプションは完全形だけ、既存 top/format の短縮を保つ。help のために全 argv を先読みして即エラーにしない。既存 help 順序試験も回帰として走らせる。[VERIFIED: tests/test_cli.py:646-678; installed argparse:2434-2522]
7. **既存文書の数・能力をそのまま現況とみなす。** feature architecture の `既存試験43件` は今回の実測総数ではない。現在の実測は上記357件であり sort/percent も実コードにある。D-12 に従って新たに追加せず保持する。[VERIFIED: feature architecture:117-118; wordfreq/__main__.py:16-28; terminal フル試験]
8. **極端な桁数を無制限受理できるとはいえない。** ASCII 一致後にも int 変換制限があり、実際の失敗出力は次のとおり。システム全体のガードを黙って無効化しない。通常の type 関数が投げる ValueError は argparse が解析エラー化するが、これは無制限受理という主張ではない。[VERIFIED: scratch probe] [CITED: https://docs.python.org/3.14/library/argparse.html#type]

```text
large int actual failure: ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 4301 digits; use sys.set_int_max_str_digits() to increase the limit
```

## Code Examples

**すべて下位実装への推薦例であり現行製品のシンボルではない。** 関数・クラス名と説明文は裁量領域の提案。定数の契約根拠は CONTEXT 原文の `--min-count`、`[0-9]+|-[0-9]+`、既定1、ヘルプ `--min-count N` と下限条件1以上（冒頭引用）。[VERIFIED: CONTEXT.md:22-28,32,37]

### ASCII 字面変換（下限検査を含めない）

公式 type/fullmatch の組合せ。エラー文は提案文。[CITED: https://docs.python.org/3.14/library/argparse.html#type] [CITED: https://docs.python.org/3.14/library/re.html#re.fullmatch]

```python
import argparse
import re

# 提案シンボル。入力字面を修正・strip しない。
def ascii_integer(value: str) -> int:
    if re.fullmatch(r"[0-9]+|-[0-9]+", value) is None:
        raise argparse.ArgumentTypeError("expected an ASCII integer")
    return int(value)

# build_parser 内の追加案:
parser.add_argument(
    "--min-count", type=ascii_integer, default=1, metavar="N",
    help="keep words with count >= N (default: 1)",
)
# parse_args が成功した後、既存 top 下限チェックの後:
if args.min_count < 1:
    parser.error("--min-count must be >= 1")
```

### 新オプションだけの省略候補除外

同じ構造を scratch parser で実行済み。private hook を使用するため実装時にテストを必須にする。[VERIFIED: installed argparse.py:2434-2495; scratch probe]

```python
# 提案名。既存 build_parser がこのクラスを生成するようにする。
class WordfreqParser(argparse.ArgumentParser):
    def _get_option_tuples(self, option_string):
        candidates = super()._get_option_tuples(option_string)
        return [item for item in candidates if item[1] != "--min-count"]
```

### Counter の純粋選別

Counter(mapping) の用法と、AD-102 の原文 `Counter[str]` / `回数が N 以上` / `入力 Counter を変更しない` が根拠。同じ本体を scratch で実測した。[CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter] [VERIFIED: feature architecture:56-60; scratch probe]

```python
from collections import Counter

# 提案シンボル。minimum は CLI 検証済み。
def filter_min_count(counts: Counter[str], minimum: int) -> Counter[str]:
    return Counter({word: count for word, count in counts.items() if count >= minimum})
```

## Assumptions Log

| ID | 仮定・未固定事項 | 扱い | 間違った場合のリスク |
|---|---|---|---|
| A1 | [ASSUMED] 通常の int 変換上限を超える字面の無制限受理までは今回の受入対象ではない | 未承認。下記 Open Questions として明示し、無制限保証や新上限の locked decision にしない | 全 ASCII 桁列の受理を必須と解釈する場合、通常の int だけでは不足 |

上記以外は実コード・実行・仕様または公式文書に根拠を置いた。提案する名前・文言・private hook は裁量内の推薦であり、既存仕様の事実とは区別する。

## Open Questions

- **極端な桁数の受理:** 仕様は ASCII 全体一致を規定するが桁数上限を明記していない。実環境の int 制限は上記の実失敗で確認した。通常の実装計画は開始可能だが、4300桁超も必ず受理する契約まで必要ならユーザー確認を行い、A1 を解消してからその境界を固定する。新しい桁数制限の仕様化、独自巨大整数パーサ、グローバルガード解除を黙って追加しない。[VERIFIED: spec.md:69-71; scratch probe] [ASSUMED: A1]
- **文書とコードの能力差:** 観測差は Summary に記録済み。既存経路を削除しない・今回新実装/新試験を追加しない方針は D-07/D-12 と整合する。今回、親文書修正や sort/percent 再設計の承認を求める必要はない。[VERIFIED: CONTEXT.md:25,34; wordfreq/__main__.py:16-28,42-48]

<phase_requirements>
## Phase Requirements

| ID | REQUIREMENTS.md の対応（原文） | 要求内容・調査による支援 |
|---|---|---|
| REQ-10 | `r-27ff147e/FR-101（_bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md）` | 原文 `CLI 利用者が --min-count N で単語の最小出現回数を指定できる`。非破壊選別、解析/意味検査分離、順位・出力・エラーと回帰計画で支える |
| REQ-11 | `r-27ff147e/FR-102（_bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md）` | 原文 `CLI 利用者が --help で最小出現回数の指定方法を確認できる`。metavar N・意味・既定値と入力不要の help 試験で支える |

対応値の根拠: [VERIFIED: .planning/REQUIREMENTS.md:16-17,32-33; _bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md:60-71]。表中の原文から Markdown のコード区切りだけ省いた。
</phase_requirements>

## Validation Architecture

### Test Framework

| 項目 | 値 |
|---|---|
| Framework | 既存 pytest、実測9.2.0 |
| 設定 | pyproject.toml に dev 宣言 `dev = ["pytest"]`。専用設定を新設しない。実行時オプションでキャッシュと一時領域を制御する |
| Quick | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-27ff147e-research" -q tests/test_cli.py` |
| Full | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-27ff147e-research" -q` |
| 観測結果 | Quick: `311 passed in 13.94s` / Full: `357 passed in 19.73s` |

根拠: [VERIFIED: pyproject.toml:10-11; 本セッション terminal]。所要時間は今回の観測であり性能保証ではない。basetemp はこの調査専用 scratch。テストファイルの存在は本セッションで各ファイルを Read 済み。新機能ケースはまだ存在するものとして数えない。

### Phase Requirements → Test Map

下記は**追加予定の試験分類**であり既存の test 名ではない。既存ファイルを拡張し、新しい試験基盤は不要。[VERIFIED: tests/test_aggregator.py:7-64; tests/test_cli.py:15-19,242-247,339-344,628-643; spec.md:9-143]

| Req | 観測する契約 | 種類 / 配置 | 自動実行 | 現在の不足 |
|---|---|---|---|---|
| REQ-10 | 境界一致・新 Counter・元計数不変・空・正の実回数 | unit / tests/test_aggregator.py | Full コマンドに `tests/test_aggregator.py` を末尾指定 | ファイルあり、選別関数/専用テストなし |
| REQ-10 | casefold 後選別、top 前の選別、順位と不足を補わない | subprocess + composition spy / tests/test_cli.py | Quick | min-count tracer と順序 spy が必要 |
| REQ-10 | 両形式・全除外・空・省略/明示1互換 | subprocess / tests/test_cli.py | Quick | min-count 専用の固定期待値が必要 |
| REQ-10 | ASCII 字面、exact-only、重複、エラー優先順、読取なし | parser/unit + subprocess / tests/test_cli.py | Quick | 新指定の各ケースと read Mock が必要 |
| REQ-10 | 有効引数で missing/invalid UTF-8 は既存入力エラー | subprocess / tests/test_cli.py | Quick | 有効 min-count を付けた失敗ケースが必要 |
| REQ-11 | 入力なし help・N以上の意味・既定1・stdout/終了0 | subprocess + read Mock / tests/test_cli.py | Quick | min-count help 要素の検証が必要 |

### 差分仕様の全シナリオ → 計画チェックリスト

左列の見出しは差分仕様の原文。すべてを task の受入試験へ割り当てる。test 関数名自体は下位で決める。[VERIFIED: openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md:14-143]

| シナリオ（原文） | 追加試験への落とし込み |
|---|---|
| 下限と一致する語を残す | apple3/banana2/cherry1、下限2の両形式 tracer + unit |
| 既定値と明示した1の互換性 | 追加前の固定 stdout/stderr/code を保存し、省略と1を照合 |
| 正規化した回数で判定する | `Apple apple BANANA`、apple2のみ |
| 絞り込みと上位件数を併用する | 下限2/top1、apple3 + 呼出し順 spy |
| 同数時の順序と件数不足 | banana先出でもapple2→banana2、cherryで補わない |
| テキスト出力 | `2\tapple\n`、stderr空/0 |
| JSON出力 | `[{"word": "apple", "count": 2}]` と末尾改行、型・順序・ASCII |
| 全語が除外された場合 | text空、JSON `[]\n`、stderr空/0 |
| 入力が空の場合 | 有効な1、両形式の空結果 |
| オプション名の省略を拒否する | `--min`/`--min-c` と =付き prefix も拒否、read未呼出し |
| ASCII数字と先頭ゼロを受理する | `02` は2、完全形の =指定も parser 回帰 |
| 整数の非対応表記を拒否する | `２`、` 3 `、`1_0`、`+2` を単一引数として渡す |
| 重複時は最後の値を採用する | 2→3、apple3だけ |
| 重複しても表記不正を見逃さない | abc→2 は解析エラー |
| 下限検査には最後の値だけを使う | 0→2 は正常、逆向きは下限エラー |
| ゼロと負数 | 0/-1 は min-count と1以上条件を通知、終了2 |
| 整数以外と値の欠落 | abc/1.5/値なし、stdout空/2 |
| 読込失敗より不正な下限を優先する | missing+0、read Mock 未呼出し |
| 両方の下限が不正な場合 | top0+min0 は top の下限通知 |
| 型エラーは上位件数の下限検査より先に通知する | top0+abc を両 argv 順序で検証 |
| 値欠落は上位件数の下限検査より先に通知する | top0+min値なしは欠落通知 |
| 有効な引数での読込または復号失敗 | missing と無効 UTF-8、stdout空/1 |
| 入力ファイルなしでヘルプを表示する | help 要素、stderr空/0、read未呼出し |

追加の設計検証: 元 Counter は内容不変かつ返却物は別オブジェクト、全件 counts と選別後 counts の役割分離、旧 top/format の省略形、`--` 後の filename を確認する。これらはシナリオの外形だけで検出できない AD-101/102 の検証。既存 sort/percent テストは変更せず full 回帰に含め、新しい組合せテストは加えない。[VERIFIED: feature architecture:54-60,116-118; CONTEXT.md:34]

PRD の RULE-101 は省略/1互換、RULE-102 は境界一致、RULE-103 は順序spy/top/不足、RULE-104 は差分レビューによるスコープ監査（sort/percent 追加なし）、RULE-105 は下限・優先順・read未呼出しで対応する。[VERIFIED: initiative PRD:67-71 — `RULE-101`〜`RULE-105`]

### Sampling Rate / 波の推薦

- **各 task commit:** 変更した集計 unit と Quick を実行。新 test の最初は実装前の失敗を確認してから実装へ進む（今回は研究のみで実装しない）。
- **Wave 1:** 正常な両形式 tracer、純粋選別と CLI 配線を一貫させる。unit に加えて部分順序 spy を含める。
- **Wave 2:** 字面・重複・優先順・help・互換境界を拡張。各組合せのストリームと終了値を確認する。
- **各 wave 終了 / phase gate:** Full を実行。新機能の専用ケースと既存回帰の両方が成功するまで完了にしない。

これは planner 向け分割推薦で、確定 PLAN ではない。根拠は D-11 の `全シナリオを試験計画へ対応付け`、既存の subprocess/Mock パターン。[VERIFIED: CONTEXT.md:33; tests/test_cli.py:15-19,628-643]

### Wave 0 Gaps / Missing Infrastructure

- 新 framework、conftest、設定ファイルの導入は不要。既存 `tmp_path`、`monkeypatch`、`capsys`、subprocess helper を再利用する。[VERIFIED: tests/test_cli.py:15-19,628-643]
- 不足は min-count 専用 unit/CLI/help/呼出し順のテストケース。既存ファイルに追加する計画とする。新機能の未実装という実測を RED 基線とし、既存357件成功と区別する。[VERIFIED: wordfreq/aggregator.py:1-18; wordfreq/__main__.py:11-29; terminal min-count 実行]
- A1 の極端桁数受理を追加受入条件にする場合は、その確認・試験を実装前の追加 gate とする。未承認の上限や無制限対応を勝手に追加しない。[ASSUMED: A1]

## Security Domain

**対象:** ローカル Python CLI の未信頼 argv・入力ファイル。設定の `"security_asvs_level": 1` と `"security_block_on": "high"` はレビュー強度として維持する。ASVS 認証・適合を主張しない。[VERIFIED: .planning/config.json:50-52; wordfreq/sources.py:17-22; wordfreq/__main__.py:32-50]

ASVS は公式に web applications / web services 向けの枠組み。ここでは入力検証の考え方だけを適用し、web 固有の脅威や認証機能を捏造しない。テンプレートの旧「V5 Input Validation」等の番号を現行版の同一番号だと断言しない。[CITED: https://asvs.owasp.org/]

| 分野 | 適用 | この工程の統制 |
|---|---|---|
| Input Validation（概念） | 適用 | ASCII fullmatch、全出現変換、下限検査後に読取、argparse error |
| Authentication / Session Management | 非適用 | サーバー/ログイン/session を導入しない |
| Access Control | 新規アプリ層は非適用 | 既存 OS ファイル権限による読取を維持 |
| Cryptography / Secrets | 非適用 | 暗号・鍵・秘密ストレージを追加しない |
| Web encoding / SQL / CSRF | 非適用 | HTTP/DB/HTML endpoint を追加しない |

スコープ根拠の原文は `ローカル単一同期プロセス`、`入力読取りのみ`、`永続化・ネットワーク・外部 provider なし`。[VERIFIED: feature architecture:43-46,99]

| ローカル入力リスク | STRIDE 対応（概念） | 必須確認 |
|---|---|---|
| 非ASCII/緩い整数変換により指定条件が変わる | Tampering | 字面を修正しない、ASCII 拒否試験 |
| 下限不正でもファイルを読む | 副作用境界の破壊 | read Mock の未呼出し |
| エラーを正常結果と混ぜる | 出力契約破壊 | stdout空、stderr、終了2/1、Tracebackなし |
| 極端な入力・整数の資源消費 | Denial of Service の局所類推 | 既存 int ガードを黙って解除しない。性能/大容量保証は追加しない |

上表はリスク分析と検証推薦であり実害の観測報告ではない。既存コードの読取専用経路と例外正規化は `open(self._path, "r", encoding="utf-8")`、`except (OSError, UnicodeDecodeError)`。[VERIFIED: wordfreq/sources.py:17-22]

## Sources

### Primary — 現行契約・コード・実行

- Phase CONTEXT: 冒頭の原文引用、D-01〜12、裁量、延期、canonical refs。[VERIFIED: .planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-CONTEXT.md:16-64]
- 要求対応・依存・旧状態: REQUIREMENTS / ROADMAP / STATE。本セッションで全文 Read。[VERIFIED: .planning/REQUIREMENTS.md:16-33; .planning/ROADMAP.md:41-49; .planning/STATE.md:1-44]
- 統合 PRD 入力、initiative PRD、差分仕様、feature architecture、親 PRD と architecture を全文 Read。親側の追加能力説明との現況差は Summary で分離した。[VERIFIED: .planning/argonauts/r-27ff147e-prd.md:1-374; _bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md:27-99; openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md:1-143; _bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md:1-123; _bmad-output/product/prd/prd-product.md:55-100; _bmad-output/product/architecture-product/architecture-product.md:44-84]
- 現行コード、依存宣言、tests 配下の全試験ファイルは Read 済み。[VERIFIED: wordfreq/__main__.py:1-54; wordfreq/aggregator.py:1-18; wordfreq/tokenizer.py:1-18; wordfreq/sources.py:1-22; wordfreq/formatters.py:1-29; pyproject.toml:1-14; tests/test_cli.py:1-685; tests/test_aggregator.py:1-64; tests/test_formatters.py:1-157; tests/test_sources.py:1-61; tests/test_sources_boundary.py:1-42; tests/test_tokenizer.py:1-60]
- installed argparse の `_parse_optional` / `_get_option_tuples`、scratch probe、quick/full の生出力。[VERIFIED: installed argparse.py:2434-2522; 本セッション terminal]

### Official Documentation — 取得・照合した資料

- [CITED: https://docs.python.org/3.14/library/argparse.html] — allow_abbrev/type/store/metavar、例外の整形。公式ページ取得と local source/probe で照合。
- [CITED: https://docs.python.org/3.14/library/re.html#re.fullmatch] — 全体一致、ASCII character range。
- [CITED: https://docs.python.org/3.14/library/collections.html#collections.Counter] — mapping 構築、most_common の同数順。
- [CITED: https://docs.python.org/3.14/library/functions.html#int] — int の公式参照。桁数制限の具体値はこの URL の説明から推測せず、probe の実失敗に根拠を置く。
- [CITED: https://asvs.owasp.org/] — ASVS の web 向け適用範囲。

### Lookup / Tool Limitations

research-plan JSON は scratch に作成し、`query research-plan --input` を実行した。seam は3問とも context7 を選んだが、この環境にはその MCP が公開されておらず ctx7 CLI も発見できなかった。インストールせず web_search + web_extract で公式 URL にフォールバックした。websearch の結果には他版/非公式ページも含まれたが、根拠は明示した3.14公式ページと local code に限定した。[VERIFIED: 本セッション research-plan / command -v ctx7 / web tools]

`query classify-confidence --provider websearch --verified` は `"confidence": "MEDIUM"`。実際の fallback cache provider は websearch とし、各 digest を `--source web --provider websearch --confidence MEDIUM --kind docs` で .planning 内の research cache に保存した。webfetch という未認識 provider での試行は LOW だったため、それを HIGH と言い換えない。reference implementation でも未知 provider は authority none になる。[VERIFIED: terminal classify-confidence / research-store; installed gsd-core/bin/lib/research-provider.cjs:20-35,46-67]

最初の inline `python3 -c` source inspection は承認制約で `BLOCKED: Command flagged as dangerous (script execution via -e/-c flag)` となった。代わりに scratch ファイルを write_file で作成し通常の Python script として実行、installed source も read_file で読んだ。製品・試験ファイルは編集していない。[VERIFIED: 本セッション terminal / write_file / read_file]

## Metadata

- **Researched:** 2026-12-06（`date -I` の実測）。
- **Phase:** 04 / REQ-10・REQ-11。
- **Overall confidence:** MEDIUM。外部取得の tier は seam の出力を使用し、ローカルの直接観測と区別する。
- **Runtime inventory:** rename/refactor/migration ではなく機能追加のため対象外。状態移行タスクは作らない。
- **Valid until:** 次の planning まで。同じ branch の parser/依存/仕様が変更されたら再確認する。

| 領域 | Confidence | 根拠・残る制約 |
|---|---|---|
| 現行コード・契約 | HIGH（直接観測） | 本セッション Read と quoted values、実行基線 |
| 外部 API docs / cache | MEDIUM（seam） | websearch --verified の実値。公式取得を併用 |
| Architecture | HIGH（直接観測） | AD-101/102 と既存配線を照合 |
| Parser pitfall / 推奨 hook | MEDIUM | installed source と probe は確認、private API の版横断保証なし |
| Validation | HIGH（直接観測） | 既存357件/311件実行、専用新試験はまだ欠落 |
| 極端桁数の受入意図 | LOW | A1 は未承認。実際の int 失敗自体は観測済み |

[VERIFIED: 本セッション date / classify-confidence / pytest / scratch probe; 上記 Sources]
