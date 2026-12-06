# 公式 Reviewer Gate — 除外語反映の Adversarial Review

## Verdict

**PASS（製品 architecture spine の今回の契約整合レビューに限る）。採用 findings はなし。**

AD-1〜AD-10 と明示的に継承された下位契約をすべて守ったまま、除外との接続に関して相互運用不能になる二つの下位 unit は構成できなかった。共有形、owner、mutation、分母と順序について、相互運用不能にする具体的な変更はいずれも既決の制約に抵触する。

これは実装・試験の新規実行による合格、人の受入、マージ許可、利用者成果の実証ではない。先行 Phase 01/02/04/06 と Phase 07 の `human_needed`、未分類仮定、禁止条件の未検証状態は解除しない。

## レビューの設定と対象

- 対象：`_bmad-output/product/architecture-product/architecture-product.md`、全218行。
- 種別：動作を定義する文書（docs）。
- Lens：明示指定の **configured adversarial** のみ。edge-case-hunter・verification-gap・editorial lenses は実施していない。
- 設定解決：プロジェクトの `resolve_customization.py` を `python3 -B` で実行。`uv` は使用していない。解決された adversarial instruction は `references/lens-adversarial.md` の読込み。追加 review guidance・activation steps・on_complete は空。
- 方法：読解、所有境界の照合、反例構成。コード修正、試験実行、CLI製品実行、board操作、受入状態変更は行っていない。
- 書込み範囲：本レポートのみ。

### 判定規則

単に「別の設計にできる」ことではなく、同じ入力・有効なオプションについて、両側が適用される全契約を守っているのに、受渡しが成立しない、または観測結果が異なることを穴の成立条件とした。内部helperの名前・局所変数・試験配置の違いは不互換と数えない。明示的に下位仕様・現コードへ委任された事項も、契約がないものとして扱わない。

Adversarial reference の「少なくとも十件」の要求に沿って、下記の十二の独立した攻撃候補を検討した。ただし、既存規則で拒否される候補を修正必須findingに水増ししない。再点検しても成立したfindingはなかった。

## 参照した根拠と適用優先

| 根拠 | 今回確認した内容 |
|---|---|
| 製品PRD `.../product/prd/prd-product.md`、44〜85・110〜122行 | 正規化語、除外と両下限・top・表示順、除外後分母、文書変更境界、人受入の保持 |
| 除外feature spine `.../initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md`、50〜76行 | argparse所有、値全体casefold、frozenset、新Counter、既存pairs契約、旧条件付き表示機能 |
| `openspec/specs/word-exclusion/spec.md`、9〜173行 | 非分割・非trim、NFD境界、補充、空、引数・help・省略形、sort/percent接合 |
| `openspec/specs/word-frequency-percentage/spec.md`、29〜81行 | 正確なhalf-up、ASCII二桁、text/JSON型と書式、空結果 |
| Phase07 `07-CONTEXT.md`、40〜43行 | D-17〜19による導入条件成立、併用の今回対象化、除外後・両下限/top前分母、旧文書無訂正 |
| Phase07 `07-VERIFICATION.md`、30〜77・87〜110行 | 仮定・禁止条件・人確認待ちと技術検証の区別、既報の配線根拠 |
| `wordfreq/tokenizer.py`、6〜23行 | 本文抽出、casefold、除外値全体のfrozenset |
| `wordfreq/aggregator.py`、6〜33行 | count、非破壊除外、総和、両選別、頻度top |
| `wordfreq/__main__.py`、28〜63・109〜135行 | parser局所責務、検査後の正規化、一回の共通経路、word整列とformatterへの別渡し |
| `wordfreq/formatters.py`、5〜29行 | 整数half-up、keyword-only total_count、共通ペアの文字列化 |
| `wordfreq/sources.py`、5〜22行 | UTF-8読取り、InputError変換 |

D-17〜19は旧 D-13/14・旧domain/deferred・feature AD-104 の「今回併用を受入にしない」より優先させた。このため、旧文書との表面的な差を未解消衝突とはしていない。対象49・184・197行はこの適用関係を明記している。承認済み文書の訂正や分母の再質問も要求しない。

## 二つの下位 unit の構成と受渡し

### Unit A：tokenizer / aggregator 側

葉同士をimportせず、CLIから渡された値だけを処理する。

```text
normalize_exclusions(Iterable[str]) -> frozenset[str]
    値全体のcasefoldだけ。分割・trim・追加Unicode正規化なし。

count_words(casefold済み語のiterable) -> Counter[str]
exclude_counts(Counter[str], frozenset[str]) -> 新Counter[str]
    完全一致したキーを除き、非一致キーの実回数を維持。
total_words(除外後Counter) -> int
filter_min_count(除外後Counter, 検証済みN) -> 新Counter[str]
filter_by_length(回数選別後Counter, 検証済みN) -> 新Counter[str]
top_words(長さ選別後Counter, top) -> list[tuple[str, int]]
    頻度降順・同頻度は正規化文字列の符号位置昇順。
```

Counterの局所的な作り方やソートの実装を変える自由はあるが、元計数・元回数を変更する自由、返却形を変える自由、表示順を所有する自由はない。

### Unit B：CLI / formatters 側

```text
既存parserで解析 → top/min-count/min-length下限検査
→ normalize_exclusionsを一度呼ぶ
→ 入力取得 → tokens → count_words
→ remaining = exclude_counts(counts, excluded)
→ percent指定時だけ total = total_words(remaining)
→ filter_min_count(remaining) → filter_by_length → top_words
→ sort=word の場合だけ CLIで新しい表示列
→ formatter(pairs, total_count=total) または formatter(pairs)
→ CLIがstdout書込み・終了
```

formatterは同じ語・回数・順序を用い、選別・ソート・再計数をしない。総数はペアに埋め込まず、両形式とも `total_count: int | None = None` のkeyword-only引数を使う。

### 不互換化の試み

| A側の変更案 | B側で起きる不互換 | 全ADを守れるか |
|---|---|---|
| 除外結果をgeneratorで返す | BがCounterとして総数・選別へ渡せない | いいえ。AD-10は新Counterを要求 |
| pairsを`(count, word)`または割合付き三要素にする | formatterの語・回数解釈が崩れる | いいえ。AD-2の形とAD-5の別渡しに違反 |
| Bに渡す前にAが単語順topを選ぶ | 頻度上位集合が変わる | いいえ。AD-2・AD-7・AD-10に違反 |
| Bが選別後Counterから総数を得る | Aの残存全件総数と割合の意味が違う | いいえ。AD-5・AD-8・AD-9に違反 |
| Aが元Counterを破壊して結果を返す | Bの保持する全件状態が変わる | いいえ。AD-5・AD-8〜10に違反 |
| Bがformatter内で除外・単語順ソートを行う | 形式ごとに選択結果・表示順が分かれる | いいえ。AD-1・AD-2・AD-7・AD-10に違反 |

**構成結果：** 不互換な組合せ自体は書けるが、「両unitとも全ADを守る」という必要条件を満たさない。反例が構成できたとは報告しない。

## 攻撃候補の詳細

以下は成立したfindingsではなく、穴として提起する前に棄却した候補である。各項目にtrigger、既存guard、想定される帰結、棄却理由を記す。

### A-01 — 共有pairsの形を独立に決められるか

- **Location:** AD-2、AD-5（71・89行）。
- **Trigger condition:** 集計側が回数を先頭に置く、辞書へ変更する、または割合を三番目に追加する。
- **Guard snippet:** `list[tuple[str, int]]`（語、正の出現回数）。pairsは拡張せず総数をkeyword-onlyで別渡し。
- **Potential consequence:** 両形式間または集計/formatter間で語・型・回数の解釈が食い違う。
- **判定:** 不成立。共有形は明示済みで、変更案は契約違反。

### A-02 — 本文と除外値で異なる正規化ownerを持てるか

- **Location:** AD-1・AD-2・AD-10（65・71・119行）。
- **Trigger condition:** CLIでlower、aggregatorでcasefold、または除外値を本文tokenizerへ通してから比較する。
- **Guard snippet:** tokenizer所有の `normalize_exclusions(values: Iterable[str]) -> frozenset[str]`。値全体casefoldだけをCLIが一度呼ぶ。
- **Potential consequence:** `Straße` の照合差、空白や句読点を含む値の部分除外。
- **判定:** 不成立。owner・API・禁止変換が固定され、現コードも同じ境界。

### A-03 — Counterを共有したまま破壊してよいか

- **Location:** AD-5・AD-8・AD-9・AD-10（89・107・113・119行）。
- **Trigger condition:** 除外または下限選別が入力Counterを削除更新して返す。
- **Guard snippet:** 各変換は新Counter。元countsと除外後Counterは変更しない。
- **Potential consequence:** 分母の縮小、後続unitの入力状態の予期しない変更。
- **判定:** 不成立。「純粋」の形容だけでなく、非破壊対象と新返値が明記されている。

### A-04 — 除外前の計数を割合へ使えるか

- **Location:** AD-5・AD-10（89・119行）。
- **Trigger condition:** CLIが最初のcountsから総数を得て、除外後pairsへ添える。
- **Guard snippet:** AD-10の新しい除外後Counterから、割合指定時だけ総数を得る。
- **Potential consequence:** 除外語の出現が分母に残り、除外後の語に対する割合にならない。
- **判定:** 不成立。D-18の分母の意味が親ADへ反映済み。canonical例 `a a a b b c`、a除外、top1のbは採用済みの66.67であり、元全件分母は許可されない。

### A-05 — 両下限またはtop後の総数を渡せるか

- **Location:** AD-5・AD-8・AD-9、Structural Seed（89・107・113・155行）。
- **Trigger condition:** 候補Counterや表示pairsの回数和をtotal_countにする。
- **Guard snippet:** 除外後・回数選別/長さ選別/top前の全件総和。同じ残存Counterから総数と選別経路を分岐。
- **Potential consequence:** オプションで表示対象を減らすと残った語の割合まで増える。
- **判定:** 不成立。文・図・PRD RULE-4・D-18が同じ意味を固定している。

### A-06 — 表示整列を先にしてtopを選べるか

- **Location:** AD-2・AD-7・AD-10（71・101・119行）。
- **Trigger condition:** 単語順にした全候補の先頭から件数を選ぶ。
- **Guard snippet:** 頻度上位集合を確定した後、wordの場合だけCLIで新列を作る。
- **Potential consequence:** 表示方法の選択で頻出語の集合が変わる。
- **判定:** 不成立。除外仕様149〜152行のz/b例でも、選択はzとb、表示だけb/z。sortをtop APIへ渡す設計も禁止済み。

### A-07 — 形式ごとに除外や選別をやり直せるか

- **Location:** AD-1・AD-2・AD-7・AD-10（65・71・101・119行）。
- **Trigger condition:** textだけ除外、JSONだけ別の長さ選別、formatterが独自に単語順へ変更する。
- **Guard snippet:** CLI共通経路、同じpairsと総数、formatterの再正規化・再計数・再選別・再ソート禁止。
- **Potential consequence:** 同一実行条件でも出力形式によって語・件数・順序が変わる。
- **判定:** 不成立。ownerと共有値が固定されている。

### A-08 — 全除外時にゼロ除算し、または入力エラーを隠せるか

- **Location:** AD-3・AD-5・AD-10（77・89・119行）。
- **Trigger condition:** 空pairsでも百分率を先に計算する、または全除外指定ならファイル取得失敗を正常空結果へ変える。
- **Guard snippet:** 空では計算せずtext 0バイト/JSON `[]\n`。別の引数・入力エラーは既存失敗契約優先。
- **Potential consequence:** 0除算/NaN、または不存在・復号失敗の見逃し。
- **判定:** 不成立。正常空と失敗が区別され、現コードも入力取得の成功後に除外へ進む。

### A-09 — parser境界の委任で独自文法を導入できるか

- **Location:** AD-8・AD-9・AD-10、Deferred（107・113・119・197〜201行）。
- **Trigger condition:** 独立argv書換え、全オプションの負数判定変更、min系省略の再導入、exclude省略の廃止。
- **Guard snippet:** 除外feature AD-101〜103と採用仕様を継承。min系完全名限定と既存検査順を保持。
- **Potential consequence:** 除外の追加で既存オプションや欠落診断の互換性が崩れる。
- **判定:** 不成立。詳細を親へ複写していないだけで未決ではない。現parserのaction限定処理とも整合する。

### A-10 — 旧AD-104を理由にpercent/sort接続を省略できるか

- **Location:** Design Paradigm、Capability map、Deferred（49・184・197行）。
- **Trigger condition:** 「導入前・今回受入外」を最新規則として、除外との併用を下位unitから落とす。
- **Guard snippet:** Phase07 CONTEXT D-17〜19を適用優先し、既存機能本体の再設計はしない。
- **Potential consequence:** 導入済み機能に対する現在の接合契約が抜ける。
- **判定:** 不成立。優先根拠を明示しているため、旧記述を使った省略は契約遵守ではない。

### A-11 — 二形式で異なる丸め・型を選べるか

- **Location:** AD-5・AD-6（89・95行）。
- **Trigger condition:** textはhalf-up、JSONはfloat/偶数丸め、JSON percentを数値にする。
- **Guard snippet:** 単一の純粋helper、正確な整数演算、ASCII固定二桁、JSONは%なし文字列。
- **Potential consequence:** 同じ割合が異なる値になる、末尾ゼロと型の互換性が崩れる。
- **判定:** 不成立。具体書式も採用済み割合仕様へ固定されている。依存先を無視した自由選択はできない。

### A-12 — finalや既報試験成功で人受入を自動解除できるか

- **Location:** 受入境界、Open Questions（191〜193・212〜218行）。
- **Trigger condition:** 本書final、UAT pass/complete、既報技術truth成功を根拠にassumption/prohibitionを解消扱いする。
- **Guard snippet:** `human_needed`、`unclassified/unresolved/null/flagged`、`unverified/flagged`を保持。人確認はマージ工程の受入項目。
- **Potential consequence:** 技術整合の確認が、人の理解・禁止条件判断・利用者成果の承認へ誤変換される。
- **判定:** 不成立。対象214行は未分類状態を明示しており、218行の「今回の文書確定を止める」未決なしを製品全体の受入済みとは読まない。

## 採用 findings

```json
[]
```

共有形、所有者、非破壊変換、分母、選択と表示の順序について、契約を守る二unitが互換でなくなる具体例は得られなかった。従って、これらを新たな未決・再設計要求・承認済み下位文書の訂正要求にはしない。

## 検証限界と引継ぎ

- 本レビューの根拠は読んだ文書と現コード。試験はユーザー指示に従い実施していない。Phase07の試験成功は既存報告の内容であり、本レビューの実測ではない。
- 不正なpublic API呼出しへの追加防御、stdout書込み失敗、追加OS/Python、大容量性能は対象のDeferred境界を維持する。対象外保証の欠如を今回の穴として扱わない。
- 現helpの意味要素やコード上の純粋性から、人に説明が理解できること・未分類仮定の正当性・descriptor-less禁止条件の受入を推定しない。
- Phase07の人確認7項目と先行Phaseの人受入待ちは継続。本PASSでマージ・受入・flag解除を自動実行しない。
