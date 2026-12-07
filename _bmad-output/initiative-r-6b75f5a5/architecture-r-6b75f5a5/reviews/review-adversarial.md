# Reviewer Gate — configured lens 2: adversarial

## Verdict

**PASS（設計契約の静的レビュー範囲）。確定 findings: なし。**

親AD-1〜AD-10と本書AD-201〜AD-204、明示的に参照された差分仕様まで同時に守り、同じ有効入力・引数から非互換な公開結果を生む二つの下位実装は構成できなかった。これは実装済み・自動試験済み・人の受入済みという判定ではない。

adversarial lens の「少なくとも十件を探す」に対して、以下の十の攻撃を行った。契約違反の実装や意図して未保証の内部挙動を、数合わせの finding にはしていない。

## 対象・根拠

- 対象: `../architecture-r-6b75f5a5.md`。特に Inherited Invariants、AD-201〜AD-204、Deferred。
- 親: `_bmad-output/product/architecture-product/architecture-product.md` のAD-1〜AD-10。
- 差分仕様: `openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md`。
- 要求照合: `_bmad-output/initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md`。
- 現行境界の確認: `wordfreq/__main__.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`。

差分仕様は単なる参考ではなく、AD-203の「詳細シナリオは差分仕様を正」、AD-204の「全シナリオを追跡」によって下位を拘束するものとして読んだ。親の処理順に最大回数を挿入する点は、本書25・54・68行の限定追加を適用した。旧経路の文言を根拠に上限を禁止したり、旧仕様の短縮形受理を復活させたりしない。

## 二つの適合実装の構成

実装Aは、上限選別で入力Counterの `items()` を走査し、`maximum is None or count <= maximum` の項目を辞書経由で新Counterにする。実装Bは、Noneの場合は `counts.copy()`、整数の場合はキーを逆の挿入順で走査し、上限を超えないキーと実回数を新Counterにする。

両者ともCLIを唯一の配線所有者とし、計数→指定語除外→割合指定時だけ除外後総数の取得→最小回数→最大回数→最小長→頻度top→表示整列→formatterの順を守る。正規化、既存API、formatter、引数の受理集合・検査順序は同一契約に従う。状態は呼出し内に閉じ、入力Counterを変更しない。

A/BでCounterの内部挿入順は変えられる。しかし親AD-2のtop順位は回数降順・同頻度のUnicode符号位置昇順で固定され、親AD-7の表示順も固定される。そのため、この実装差は公開CLIの語・回数・順序・割合・終了動作の差にならない。Counterの中間挿入順を公開出力の契約へ追加する根拠もない。

## 十の攻撃と棄却理由

### 1. 上限未指定で入力オブジェクトをそのまま返す

- **location:** AD-201、62行; AD-204、96行。
- **trigger_condition:** AはNoneでも新Counterを返すが、Bは同じCounterへの参照を返す。後続担当が別オブジェクトとみなすと所有境界が崩れる。
- **成立可否:** Bは「全項目をコピー」「新Counter」「Noneの全件コピー」に違反する。空入力についても新しい空Counterが明記されている。
- **guard_snippet:** 追加の設計修正は不要。下位試験で値の一致だけでなく `result is not counts` と結果変更後の元入力不変を照合すると、この禁止を直接確認できる。
- **potential_consequence:** 禁止を破った場合だけ入力別名参照による破壊が起こる。全AD適合の二実装間の穴ではない。

### 2. 上限値で回数を切り詰める／境界一致語を除く

- **location:** AD-201、62行; 差分仕様「正規化後の最大出現回数」。
- **trigger_condition:** Bが `min(count, maximum)` に置き換える、または `< maximum` で選別する。
- **成立可否:** 「count <= maximum」「実回数を変更せず」に反する。上限一致を残す意味は差分仕様とAD-204の包含境界にもある。
- **guard_snippet:** 現契約のまま、一致・超過・未満を含む純粋関数試験を実装する。
- **potential_consequence:** 件数または語集合の差は作れるが、Bが明示契約違反になるためfindingにはしない。

### 3. casefold前の綴り別に上限を適用する

- **location:** 親AD-2; AD-201、62行; AD-202、68行。
- **trigger_condition:** Aは合算済みのappleを選別するが、BはAppleとappleを個別に判定してから合算する。
- **成立可否:** Bは正規化・合算済みCounterを入力とする契約と一度の計数経路に違反する。tokenizerへの再正規化移管も許されない。
- **guard_snippet:** 現契約で十分。差分仕様の `Apple apple BANANA` を用いた合算後判定を追跡する。
- **potential_consequence:** 頻出語のすり抜けは適合実装の自由度ではない。

### 4. 上限選別結果を割合分母として共有する

- **location:** 親AD-5; Inherited Invariants、54行; AD-202、68・81行。
- **trigger_condition:** Aは指定語除外後の全件Counterから総数を得るが、Bは最大回数選別後のCounterから総数を得る。
- **成立可否:** 本書は親の「両下限/top前」に最大回数選別前も含めると明示し、分岐元をEXに固定している。Bは違反になる。
- **guard_snippet:** 差分仕様「上限で割合の分母を減らさない」の具体値を両形式で照合する。追加の分母所有者は設けない。
- **potential_consequence:** 上限で除かれた語の回数が分母から消える誤りはすでに禁止されている。

### 5. 元Counterを破壊してから総数を取得する

- **location:** 親AD-5・AD-8〜AD-10; AD-201、62行; AD-202、68行。
- **trigger_condition:** Bが同一Counterからキーを削除し、外見上は指定順に総数・選別を呼び出す。
- **成立可否:** 上限だけでなく既存選別も別Counterによる非破壊処理であり、親は元countsと除外後Counterの不変を要求する。呼出し順だけ守っても適合にはならない。
- **guard_snippet:** 下位試験では元counts、除外後Counter、上限入力をそれぞれ保存して比較する。設計上の新たな状態所有ルールは不要。
- **potential_consequence:** 分母・後続選別・再利用の破壊は明示禁止の実装になる。

### 6. 上下限逆転をファイル読込み前の空結果に短絡する

- **location:** AD-202、68行; 親AD-3; 差分仕様「有効な上限でも入力エラーを隠さない」。
- **trigger_condition:** Aは存在しないファイルの読込み失敗を返すが、Bはmin-count > max-countだけを見て終了0の空出力を返す。
- **成立可否:** 「有効な入力を読んだうえで正常な空結果」と入力取得・復号失敗の終了1が両方明記されるため、Bは違反する。
- **guard_snippet:** 逆転条件と存在しない／不正UTF-8入力の組合せも下位で試すと、禁止された最適化を捕捉できる。現契約の変更は不要。
- **potential_consequence:** 入力失敗の隠蔽は許可された局所最適化ではない。

### 7. top後に上限を適用する／Counter挿入順で同順位を選ぶ

- **location:** AD-202、68・75〜79行; 親AD-2・AD-7。
- **trigger_condition:** Bがまず頻出語でtop枠を埋めてから上限超過語を除く、または同頻度を入力順で選ぶ。
- **成立可否:** 上限→最小長→頻度topの順とUnicode同順位規則に違反する。A/Bで中間Counter挿入順が異なっても、適合top実装は同じ列を返す。
- **guard_snippet:** 差分仕様の高頻度語が枠を消費しない例、同頻度例、top後word整列例をそのまま追跡する。
- **potential_consequence:** 候補不足・異なる選択語・表示順の差は、すでに禁止された経路からしか作れない。

### 8. 上限完全名のために全省略形を無効化する

- **location:** AD-203、90行; 現行 `wordfreq/__main__.py` のWordfreqParser。
- **trigger_condition:** Aはmax-countだけの前方一致を除外するが、Bは `allow_abbrev=False` により既存の `--e`、`--ex` 等まで拒否する。逆にBが一意な `--max` を受理する。
- **成立可否:** 本書は全体の省略形無効化を明示禁止し、既存短縮形・除外値解釈を保持する。max-countの完全名と等号形式も明示されるため、どちらのBも適合しない。
- **guard_snippet:** max短縮形拒否と既存短縮形受理を同時に試す。parser hook配置自体はDeferredのままでよい。
- **potential_consequence:** 部分的なparser実装だけを見れば生じる後方非互換だが、全ADを守った実装差ではない。

### 9. 重複の途中失敗を上書き救済する／範囲検査を解析中に行う

- **location:** AD-203、90行; 差分仕様「重複した最大回数の採用」「複合した引数エラーの優先順」。
- **trigger_condition:** Bが最後の文字列だけを整数化する、途中の0で即時失敗する、またはtopの範囲エラーをmax-countの解析失敗より先に出す。
- **成立可否:** 各重複値の表記・整数変換、最後の値だけの下限、全解析後のtop→min-count→min-length→max-countという段階が固定されている。ASCII全体一致・正負の桁数超過通知も明記される。
- **guard_snippet:** 差分仕様の途中不正、途中0、末尾0、正負の桁数超過、複合エラーを下位試験へ対応付ける。
- **potential_consequence:** 受理集合や通知優先順の差は、局所parser選択に委ねられていない。複数の解析失敗同士の細かな同時条件に、仕様以上の新しい固定順序を要求する根拠もない。

### 10. 形式別に再選別する／空割合でゼロ除算する／状態を次回へ残す

- **location:** 親AD-1・AD-2・AD-4〜AD-6; AD-202、68行; AD-204、96行。
- **trigger_condition:** BがJSON側だけ別の候補列を作る、空pairsでも割合を計算する、前回の集計をモジュール状態として再利用する。
- **成立可否:** 共通pairsと別渡しtotal_count、formatterへの上限引数・再選別禁止、空時の割合計算なし、一呼出し状態寿命がそれぞれ明記されている。
- **guard_snippet:** 両形式の具体値・空・全除外・既定互換に加え、純粋処理を連続呼出しして独立性を確認すればよい。共有キャッシュ等を追加する設計余地はない。
- **potential_consequence:** 形式差・ゼロ除算・前回結果混入は全AD適合では発生させられない。

## Findings

```json
[]
```

上の `guard_snippet` は既存契約を実装・検査する際の確認方法であり、十件の未解決欠陥を意味しない。非互換性を作るために明示契約を破る必要があった攻撃はfindingから除外した。

## 検証範囲・制約

文書と現行コードの読取りによる静的照合を実施した。A/BのCounter構築順を変えた十ケースの比較実行も試みたが、`python3 -c` が実行環境の承認制御により開始前にブロックされた。比較結果・試験成功は取得しておらず、実行確認済みとは主張しない。承認設定や対象コードを変更して回避していない。

現行コードにmax-countが未実装であることは、本書25行の「実装前の契約」と整合するため、設計findingにしない。変更したのはこのレビュー文書だけであり、spine、親文書、仕様、コード、試験、他profileは変更していない。
