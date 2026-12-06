# 公式 finalize reviewer 2 — Adversarial review

## 判定

**PASS — 製品 spine の確定を妨げる、根拠のある契約欠落は見つからなかった。**

対象は `_bmad-output/product/architecture-product/architecture-product.md`。全 AD-1〜AD-8 を字義通りに守り、参照先として指定された現行コード・採用済み OpenSpec も守る条件で、互換でない二つの下位ユニットを構成できるか検討した。内部実装の違う二案は構成できるが、指定された共有境界に不互換を生む二案は成立しなかった。以下は不互換候補と、それを排除する契約の記録であり、架空の不具合一覧ではない。

この PASS は文書の横断契約に対する判定であり、人の受入、利用者成果、他環境、性能の保証ではない。

## 範囲・根拠・優先順位

- 製品 spine：AD-1〜AD-8、Structural Seed、Deferred、受入境界。
- 現製品 PRD：FR-1〜FR-6、RULE-1〜RULE-5、Change boundary。
- 現行コード：`wordfreq/__main__.py`、`aggregator.py`、`formatters.py`、`tokenizer.py`、`sources.py`。
- 下位契約：最小出現回数 feature spine、採用済み `minimum-word-count`、`result-ordering`、`word-frequency-percentage` の各 OpenSpec。
- 試験：`tests/test_aggregator.py` を直接読み、既存の全試験を実行した。
- 古い最小出現回数 feature の「sort / percent 未実装」は、製品 spine 37・157・161行、製品 PRD 69・106行に従い来歴として扱った。両機能の削除・再導入や分母未決の根拠にはしなかった。
- 共有 API の細部は spine 116・165行が現コードを根拠に固定している。AD の短文だけを切り離して参照先の拘束を無視する読み方は採らなかった。

## 二つの下位ユニットの構成試行

### ユニット A：現行の集計実装

```text
count_words(tokens) -> Counter[str]
total_words(full_counts) -> int
filter_min_count(full_counts, minimum) -> 新しい Counter[str]
top_words(filtered_counts, n) -> list[tuple[str, int]]
```

選別は辞書内包から新 Counter を作り、上位選択は `(-count, word)` による全件ソート後のスライス。CLI は全件計数から必要な総数を取得し、選別、上位選択、必要時のみ表示整列、共通 formatter 呼出しを行う。

### ユニット B：独立実装可能な代替集計ユニット（概念構成）

同じ関数名・引数・戻り値を持ち、選別は空の Counter に適格項目をループで追加し、上位選択は同じ `(-count, word)` キーによるヒープ選択後の順位確定を用いる。元 Counter を変更せず、同じ正の実回数のペア列を返す。CLI と formatter の境界は A と同一にする。

A と B の内部計算法は異なるが、公開結果を不互換にはできない。B の返却型を iterator にする、タプルを回数先頭にする、同頻度を初出順にする、選別済み総数を返す、といった変更を加えると不互換になるものの、それぞれ AD-2・AD-5・AD-8 または明示参照された現行 API に違反する。したがって「両者とも全契約を守るが接続不能」という反例にはならない。

B はレビュー上の概念構成であり、製品への実装・差し替えは行っていない。後述の追加実行プローブもブロックされたため、A/B の実行同値性を実証したとは主張しない。

## 不互換候補の攻撃記録

### 1. 共有ペアの形を下位ごとに変える

- **location:** AD-2（59行）、AD-5（77行）。
- **trigger_condition:** A が `(word, count)`、B が `(count, word)`、辞書、割合付き三要素、または generator を返す。
- **guard_snippet:** `list[tuple[str, int]]`、語・正の実回数、空リスト、pairs を拡張しないことが既に明記されている。
- **potential_consequence:** formatter との接続や値の意味が壊れるが、その B は契約不適合である。
- **結論:** 穴ではない。

### 2. 最小出現回数の型境界を Counter 以外にする

- **location:** AD-8（95行）、Structural Seed（116行）。
- **trigger_condition:** B が `dict` やペア列を返す、N を文字列のまま受け取る、N=1 だけ元 Counter を返す。
- **guard_snippet:** 正規化・合算済み `Counter[str]` と検証済み整数 N を受け、新しい `Counter[str]` を返すと固定されている。
- **potential_consequence:** 下位接続または独立した状態所有が崩れるが、全 AD を満たさない。
- **結論:** 穴ではない。`tests/test_aggregator.py:11-39` は型・別オブジェクト・内容・元不変も検査する。

### 3. 選別で全件状態を破壊する

- **location:** AD-4（71行）、AD-5（77行）、AD-8（95行）。
- **trigger_condition:** B が元 Counter から低頻度語を削除し、その後に総数を計算する。
- **guard_snippet:** 元 counts の非変更、新 Counter、全件総数の選別非依存を明記済み。
- **potential_consequence:** 分母減少と後段利用時の状態差が生じるが、明示禁止に該当する。
- **結論:** 穴ではない。

### 4. 総数を選別結果または上位ペアから取る

- **location:** AD-5（77行）、AD-8（95行）、製品 PRD RULE-4（78行）。
- **trigger_condition:** 同じ表示ペアに対し、A は元全件総数、B は残った語の総数を使う。
- **guard_snippet:** 元全件 counts から一度の計数に基づく総和を得ること、回数選別・上位選択の双方から独立させることが固定されている。
- **potential_consequence:** 両形式の割合が実際の入力全体に対する割合でなくなる。
- **結論:** B は明確に不適合で、分母の自由選択は残っていない。

### 5. 表示順を選択順位に混ぜる

- **location:** AD-2（59行）、AD-7（89行）、AD-8（95行）。
- **trigger_condition:** B が全語の word ソートから top 件を選ぶ、上位選択 API に sort を渡す、formatter が再ソートする。
- **guard_snippet:** 選別→頻度順位による上位選択→CLI 一か所の表示整列。word のみ新列を作り、formatter は同順序を保存する。
- **potential_consequence:** 低頻度だが辞書順で早い語が上位語を押し出す、形式間で順位が変わる。
- **結論:** 各経路とも明示的に禁止されている。

### 6. 同頻度・Unicode・正規化の規則を変える

- **location:** AD-2（59行）、AD-7（89行）。
- **trigger_condition:** B が初出順、ロケール順、lower、NFC、元綴りで同順位を解決する。
- **guard_snippet:** casefold 後の文字列を唯一のキーとし、Unicode 符号位置順を使い、追加正規化・元綴り復元を禁止する。
- **potential_consequence:** 選択境界の語と両形式の表示順が変わる。
- **結論:** 順序とキーの共有契約は閉じている。

### 7. 下限一致を落とす、または除外語で補充する

- **location:** AD-8（95行）、製品 PRD RULE-5（79行）。
- **trigger_condition:** B が `count > N` を使う、綴り別に判定する、候補不足時に除外語を戻す。
- **guard_snippet:** 正規化・合算後に `N 以上`、実回数不変、除外語で補わないことを明記済み。
- **potential_consequence:** 境界一致、casefold 合算、候補不足の結果が不一致になる。
- **結論:** 解釈の余地ではなく契約違反になる。

### 8. 空結果で総数ゼロまたは非ゼロを異なる意味にする

- **location:** AD-5（77行）、AD-8（95行）、minimum-word-count OpenSpec の空結果要件。
- **trigger_condition:** A が空入力、B が全除外で、formatter が後者に割合行を出すかゼロ除算する。
- **guard_snippet:** 空 pairs では割合を計算せず従来の空出力。全除外・空とも正常終了。採用済み仕様は text 空文字・json `[]\n` を固定する。
- **potential_consequence:** 空結果の表現または終了状態が分岐する。
- **結論:** 総数が非ゼロの全除外も AD-8 に含まれ、穴ではない。

### 9. 形式ごとに割合・丸め・入力変更を持つ

- **location:** AD-2（59行）、AD-5（77行）、AD-6（83行）。
- **trigger_condition:** B の formatter が偶数丸めや float を使う、percent を数値にする、pairs を並べ替えてから出力する。
- **guard_snippet:** 単一の純粋 helper、正確な整数演算、half-up、ASCII 固定二桁、json の文字列、順序保存を明記済み。現 formatter も pairs を読み取るだけである。
- **potential_consequence:** 文字列互換、共有ペア、両形式の割合が崩れる。
- **結論:** 入力 list の一般的な可変性だけから、許可された破壊的実装という反例は導けない。

### 10. 引数・エラー順・終了所有を独立決定する

- **location:** AD-1（53行）、AD-3（65行）、AD-8（95行）。
- **trigger_condition:** B が aggregator 内で終了する、入力を先に読む、重複した N の最初だけ採用する、既存オプションの省略形まで禁止する。
- **guard_snippet:** CLI 単独所有に加え、最小出現回数 AD-101 と採用済み OpenSpec を明示参照。解析→top 下限→採用 N 下限→入力、全指定の表記検査、既存文法維持を下位が固定する。
- **potential_consequence:** 同じ argv に対して終了コード・stderr・入力アクセスの有無が変わる。
- **結論:** 本文内の省略は参照先で解決されており、独立判断にはならない。

### 11. 呼出し間で状態を保持する

- **location:** AD-4（71行）。
- **trigger_condition:** B が前回の counts をモジュール変数・共有キャッシュに残し、次回へ合算する。
- **guard_snippet:** 集計状態は一回の呼出しのみ。共有キャッシュ・永続化を導入しない。
- **potential_consequence:** 同じ入力の結果が呼出し履歴に依存する。
- **結論:** 状態寿命の穴ではなく明示禁止である。

### 12. 関数名・キーワード名の不一致で接続を壊す

- **location:** AD-5（77行）、Structural Seed（116行）、Deferred（165行）。
- **trigger_condition:** B が formatter の `total_count` を位置専用にする、集計 API を勝手に改名する。
- **guard_snippet:** formatter は共通の keyword-only `total_count: int | None = None` と一引数互換を持つ。構造詳細は現コードが正であり、本更新では既存動作を変更しない。
- **potential_consequence:** CLI が実行時に接続できなくなる。
- **結論:** 文書が既存コードを規範参照しているため、改名を許す空白とは読めない。

## 実行確認と制約

実行したコマンド：

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider
```

実出力の要約：

```text
460 passed, 7 subtests passed in 17.85s
```

追加で、現行集計と概念上の代替集計をメモリ上で比較する `python3 -c` プローブを試みたが、実行環境の承認ポリシーが script execution via -e/-c として実行前にブロックした。そのプローブの比較回数・一致結果・例示値は取得していない。ポリシーを変更せず、他ファイルへのスクリプト書込みも行わなかった。上記の既存試験成功と、概念構成の契約追跡を区別する。

既存試験成功だけで将来の任意実装の同値性を証明したとは扱わない。今回の判定根拠は、共有型・所有・状態変更・順序・分母の各不互換候補がどの明文契約に反するかを特定できたことである。

## Findings と受入境界

- **確定阻害 findings:** なし。
- **要修正とする製品契約の穴:** なし。
- **修正要求:** なし。反例が成立しないのに件数目的で AD の重複追加や将来保証を要求しない。
- **人の受入:** 未実施のまま。英語 help・エラーの明瞭性、機能試験を利用者成果・人の受入と誤称していないかは本レビューで承認しない。
- **既存状態:** 作業開始時点で製品文書等の変更・削除・未追跡ファイルが存在した。本レビューでは変更・復旧しない。
- **作成先:** 本レビュー文書のみ。製品 spine、PRD、コード、依存関係、骨格、他のレビュー記録は編集しない。
