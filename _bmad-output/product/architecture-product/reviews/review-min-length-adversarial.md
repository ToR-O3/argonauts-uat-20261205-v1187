# Reviewer Gate — 最小単語長・Adversarial review

## 判定

**verdict: PASS（設計契約の静的レビューに限る）**

対象: `_bmad-output/product/architecture-product/architecture-product.md`。
レンズ: 公式 `bmad-review` の `adversarial`（`references/lens-adversarial.md`）。他レンズの判定は含めない。

各 AD を単独で守ったように見える異なる下位ユニットを対置し、接続時の不互換を試みた。しかし、親の他 AD・明示的な下位参照・G2/I1 の適用除外を含めて読むと、以下の攻撃はいずれも契約違反または明示的な範囲外になる。全適用契約を文字どおり守る二者間の、修正を要する不互換反例は確認できなかった。重要指摘なし。

これは実行結果・人の受入・利用者成果の判定ではない。`human_needed` および禁止条件の `unverified` / `flagged` は維持する。

## 方法・制約

- 文書と参照先コード・仕様・Phase06 CONTEXT / VERIFICATION を読取りで照合した。`uv`、試験、製品 CLI は実行していない。
- `uv run ...resolve_customization.py` は依頼の実行禁止に従って実行せず、インストール済み `bmad-review/customize.toml` を直接確認した。プロジェクトの `_bmad/custom/` に当該 review override は見当たらず、既定の adversarial レンズを用いた。要求されたレンズだけを適用した。
- 攻撃は共有形、所有権、計数と選別、全件分母、CLI、形式間整合を対象にした。レンズの「少なくとも十件」の探索方針に従って具体的な攻撃候補を展開したが、不成立の候補を修正事項に水増ししない。
- 過去の検証本文にある成功記録は来歴であり、このレビューによる再実行・再確認とは記載しない。
- 既決事項: min 系は完全名限定、旧仕様は無訂正、sort / percent は導入済み。これらを再質問・未決・改訂要求にしない。
- 変更範囲は本レビュー報告のみ。対象設計、下位設計、仕様、コード、試験、受入記録は変更していない。

## 反例構築と棄却根拠

以下の A / B は意図的に作った下位ユニット案であり、実装に存在する不具合の断定ではない。`guard_snippet` は現在の拘束を示すもので、追加修正要求ではない。

### A01 — 共通ペアの形を別々に解釈する

- **location:** AD-2、AD-5（対象64、82行）。
- **trigger_condition:** 集計側 A は `(word, count, percent)` を返し、formatter 側 B は `(count, word)` または辞書を期待する。
- **不互換の構築:** A は「共通値」を割合拡張可能と読み、B は text の列順を内部表現にも適用する。
- **guard_snippet:** AD-2 は `list[tuple[str, int]]` の「語、正の出現回数」を固定し、AD-5 は pairs を拡張しないことと総数の別渡しを固定する。
- **potential_consequence:** 形が自由なら unpack 失敗や語・回数の逆転を起こす。
- **判定:** 不成立。A / B とも明示された共通形に違反する。実コードも `aggregator.py:26–28`、`formatters.py:13–29` で同形を使用する。

### A02 — 配線の所有者と表示順の所有者を分裂させる

- **location:** AD-1、AD-7（58、94行）、依存図。
- **trigger_condition:** aggregator 側 A は表示順まで決め、JSON formatter 側 B は CLI を import して sort 指定を参照する。
- **不互換の構築:** A は順位を所有するため word 表示まで担当できるとし、B は JSON 独自の順序補正を行う。
- **guard_snippet:** AD-1 は上位選択順位と選択後の表示順を別所有にし、AD-7 は形式分岐前の CLI 一か所だけに表示整列を置く。葉同士・葉から CLI への依存も禁止される。
- **potential_consequence:** 表示順が形式ごとに変わり、循環依存や二重ソートが生じる。
- **判定:** 不成立。AD-1 または AD-7 に違反する。`__main__.py:75–79` は top→表示整列→形式分岐の一経路である。

### A03 — casefold 前後の長さ判定を混在させる

- **location:** AD-2、AD-9（64、106行）。
- **trigger_condition:** tokenizer 側 A は `ß` を `ss` として供給し、選別側 B は原文の一文字として最小長2から除外する。
- **不互換の構築:** B は表示語とは別に原文長を保存してフィルタに使用する。
- **guard_snippet:** AD-9 は casefold 済みキーの `len(word) >= N` とし、再トークン化・再正規化を禁止する。AD-2 は唯一の集計キーを正規化文字列とする。
- **potential_consequence:** 同じ正規化キーの回数・候補集合が選別実装によって変わる。
- **判定:** 不成立。原文長を使う B は AD-9 違反。採用 minimum-word-length 仕様の casefold 成長例とも一致しない。

### A04 — 符号位置数をバイト数・書記素数に読み替える

- **location:** AD-2、AD-9、下位詳細（64、106、182行）。
- **trigger_condition:** 選別側 A は Python `len`、選別側 B は NFC 後の長さまたは UTF-8 バイト数を使う。
- **不互換の構築:** B は「文字数」の自然言語解釈を優先し、tokenizer が分離した結合文字を再構成する。
- **guard_snippet:** AD-9 は Unicode 符号位置数を明示し NFC・書記素・バイト数を排除する。字句境界は既存コードへの委譲であり、変更の自由ではない。
- **potential_consequence:** 非 ASCII 語の包含境界と集計キーが食い違う。
- **判定:** 不成立。B は明示的な禁止に抵触する。`tokenizer.py:6–18` と `aggregator.py:21–23` に別の単位変換はない。

### A05 — 全計数を長さ選別へ直接渡して回数選別を落とす

- **location:** AD-5、AD-8、AD-9（82、100、106行）。
- **trigger_condition:** 回数選別ユニット A は新 Counter を返すが、CLI ユニット B は「入力キーは tokenizer の casefold 済み文字列」を全件 Counter 直結の要求だと読む。
- **不互換の構築:** B は A の戻り値を捨て、全件 counts→長さ選別→top を接続する。
- **guard_snippet:** AD-8 は別 Counter の回数選別結果を AD-9 へ渡すこと、AD-9 は回数選別→長さ選別→top を明記する。「入力キー」は文字列の由来・正規化状態であり直前段の省略許可ではない。
- **potential_consequence:** min-count を満たさない長い語が復活する。
- **判定:** 不成立。B は順序と両下限の拘束に違反する。`__main__.py:73–75` の引渡しも一意である。

### A06 — 新 Counter の意味を弱めて元 counts を破壊する

- **location:** AD-5、AD-8、AD-9（82、100、106行）。
- **trigger_condition:** 回数選別側 A は入力 Counter から除外項目を削除してからコピーし、総数側 B はその入力を全件とみなす。
- **不互換の構築:** A は戻り値が新 Counter である点だけを満たし、破壊後の入力から別オブジェクトを作る。
- **guard_snippet:** 両選別に元 counts・実回数の変更禁止があり、AD-5 も総数取得から選択の間に元 counts を変更しないと定める。
- **potential_consequence:** 下位の集計は局所的に正しくても、割合分母と次の選別入力を破壊する。
- **判定:** 不成立。新オブジェクト要件だけでは足りず、非破壊要件にも従う必要がある。`aggregator.py:16–23` は別 Counter を構成して返す。

### A07 — top の後で長さを落とし、空いた枠を補う

- **location:** AD-1、AD-8、AD-9（58、100、106行）。
- **trigger_condition:** 上位選択側 A は全件の top を返し、長さ選別側 B はその列を後処理し、または除外語で枠を補う。
- **不互換の構築:** B は「除外語で枠を補わず」を、長さ条件を満たす低頻度語も取得しない意味に広げる。
- **guard_snippet:** 両条件を満たす候補から top を選ぶ順序が固定される。禁止される補充は条件を満たさない除外語の再投入であり、適格候補から通常の top 件数まで選ぶことではない。
- **potential_consequence:** 短い高頻度語が枠を消費し、仕様上残る `bb` / `ccc` が不足する。
- **判定:** 不成立。入力 `a a a bb bb ccc`、最小長2・top2の採用シナリオでも解釈が固定される。

### A08 — 全件分母を異なり語数・選別後総数に置き換える

- **location:** AD-5、AD-8、AD-9（82、100、106行）。
- **trigger_condition:** aggregator 側 A は元 counts の回数総和を返し、CLI 側 B は `len(counts)`、選別後総和、pairs の総和を渡す。
- **不互換の構築:** B は formatter の「各回数以上」という局所的前提だけを満たす別分母を選ぶ。
- **guard_snippet:** AD-5 の事前条件は正かつ各回数以上だけでなく、全件 counts の回数総和であることまで要求する。両選別・top に非依存であることも明示する。
- **potential_consequence:** 同じ語の割合が min-count、min-length、top で変わる。
- **判定:** 不成立。B はより強い分母条件を満たさない。`__main__.py:71–75` は一度計数した元 counts から総数を取り、採用仕様にも選別前分母の併用例がある。

### A09 — 割合有無の伝達を形式別に変える

- **location:** AD-5、AD-6（82、88行）。
- **trigger_condition:** text 側 A は `None` を割合なしとし、JSON 側 B は `0` と `None` を同一視する、または割合を位置引数で要求する。
- **不互換の構築:** B は `if total_count` で有効化し、既存の一引数呼出しを壊す。
- **guard_snippet:** 共通の keyword-only `total_count: int | None = None`、一引数互換、`None` と非負整数の意味、空 pairs 時の非計算を固定する。
- **potential_consequence:** 形式ごとに割合の有無が変わる、または空入力・旧呼出しで失敗する。
- **判定:** 不成立。宣言形・意味・空経路に従う実装間の差にはならない。不整合な総数を直接渡す防御は183行で明示的に範囲外であり、そこを追加要求にしない。

### A10 — 共通 helper の外で丸め・型・書式を変える

- **location:** AD-6（88行）と採用 percentage 仕様。
- **trigger_condition:** text 側 A は整数 half-up の文字列を使い、JSON 側 B は float または数値型に変換する。
- **不互換の構築:** B は共通 helper を一応呼ぶが、その後の変換で末尾ゼロを落とすか偶数丸めを再適用する。
- **guard_snippet:** 単一 helper の ASCII 固定二桁文字列を、text は `%` 付き列、JSON は `%` なし文字列 `percent` として同じ値で使う。float 非経由と未指定互換も明示される。
- **potential_consequence:** 丸め境界、末尾ゼロ、JSON 型が形式間で不一致になる。
- **判定:** 不成立。B は同じ値・文字列型の要件に違反する。採用仕様に exact text / JSON と十進中間値の例があるため、表現差を下位の自由とはできない。

### A11 — word 表示を上位選択へ逆流させる

- **location:** AD-2、AD-7、AD-9（64、94、106行）。
- **trigger_condition:** top 側 A は頻度順位で選び、CLI 側 B は単語順にした全候補の先頭を選ぶ。
- **不互換の構築:** B は表示順 word を上位選択 API に渡す、または形式ごとに別の表示列を作る。
- **guard_snippet:** AD-7 は top 後・形式分岐前に新しい表示列を作り、選択語と回数を変えず、上位選択 API に表示順を渡さないと固定する。
- **potential_consequence:** 低頻度だが辞書順の早い語が高頻度語を押し出す。
- **判定:** 不成立。採用 ordering 仕様の `zebra zebra zebra beta beta alpha`、top2・word の選択例も B を排除する。

### A12 — CLI の整数文法・重複・検査順を統一してしまう

- **location:** AD-8、AD-9、Deferred（100、106、176–178行）。
- **trigger_condition:** min-count 側 A は ASCII 制限、min-length 側 B は Python 十進 int 文法を使う一方、統合 CLI は共通パーサに統一する。
- **不互換の構築:** min-length の `+2` / 全角数字を拒否するか、min-count で受理する。重複時の途中変換失敗を最後の値で救済する、または下限より入力読込を先行する。
- **guard_snippet:** 各 feature / 採用仕様への委譲と既存文法不変更が明記される。各値の変換後に最後の有効値を下限検査する。min-count は解析→top 下限→N 下限→入力の順、min-length と他の不正下限の複合優先順は採用仕様で固定しない。
- **potential_consequence:** 正常系で一致しても、既存 CLI の受理集合と失敗経路を壊す。
- **判定:** 不成立。二種の整数文法は未整合ではなく既決の別契約。複合エラーで仕様が固定していない優先順の差は、要求上の不互換とはしない。`__main__.py:12–16,33–37,59–65` もこの区別を保持する。

### A13 — 旧下位記述から省略形受理・未導入機能を復活させる

- **location:** AD-9、Deferred（106、176行）、Design Paradigm（42行）。
- **trigger_condition:** 下位実装 A は旧 AD-101 / 仕様81–94行を直読して `--min-l` を受理し、下位実装 B は旧 AD-103 を根拠に sort / percent を拒否する。
- **不互換の構築:** 参照先を親の優先規則抜きで独立した現行正本として扱う。
- **guard_snippet:** 176行が G2/I1 の完全名限定・`unrecognized arguments`・終了2を優先し、旧仕様無訂正を維持する。同段落と42行は sort / percent の旧未導入記述を来歴とし、導入済み併用へ接続する。
- **potential_consequence:** 同じ参照文書を読む担当間で受理集合と併用が逆転する。
- **判定:** 不成立。親の明示的な優先規則を外した A / B は、現在の適用契約全体を守っていない。旧文書との字面差自体を未決や訂正要求にはしない。CONTEXT D-07 / I1 とコードの完全名選別も照合した。

### A14 — 入力失敗を正常空結果に変換する

- **location:** AD-3、AD-9、下位詳細（70、106、182行）。
- **trigger_condition:** sources 側 A は失敗で空文字列を返し、CLI 側 B は空 pairs を JSON の正常空出力にする。
- **不互換の構築:** 「空は正常」を入力未取得にも適用し、BOM だけの入力と不正 UTF-8 を同じ経路にする。
- **guard_snippet:** AD-3 は取得・復号失敗を `InputError` とし、CLI が捕捉して stderr / 失敗終了し、集計・整形・正常 stdout を行わない。BOM は保持して既定 tokenizer が単語に含めない正常入力として区別する。
- **potential_consequence:** 不存在・復号失敗が正常空結果に偽装される。
- **判定:** 不成立。A は AD-3 違反。`sources.py:17–22` と `__main__.py:66–71` で失敗の境界が分離される。出力書込み失敗の追加保証は明示的範囲外である。

### A15 — 呼出しをまたいで計数を再利用する

- **location:** AD-4（76行）、AD-5、AD-9。
- **trigger_condition:** 集計側 A は process 内の共有 Counter を再利用し、CLI 側 B は各 main 呼出しを独立した集計と考える。
- **不互換の構築:** 外部 DB もネットワークも使わないので許容されるとして、前回値を内部キャッシュに残す。
- **guard_snippet:** AD-4 は外部基盤禁止に加え、集計状態の寿命を一回の呼出しに限定する。AD-5 / AD-9 は一度の全件計数とその不変性を要求する。
- **potential_consequence:** 連続呼出しで回数・分母が増え、入力ごとの結果が再現しない。
- **判定:** 不成立。プロセス内でも呼出しを越える計数再利用は認められない。`count_words` の新 Counter 生成と main の局所変数構成を読取り確認した。

## AD 別の到達性

| AD | 対応する攻撃 | 結果 |
| --- | --- | --- |
| AD-1 | A02、A05、A07 | 配線・葉依存・所有の自由を用いた反例は拘束に抵触 |
| AD-2 | A01、A03、A04、A11 | 共通形・キー・選択順位は固定 |
| AD-3 | A14 | 入力失敗と正常空を区別 |
| AD-4 | A15 | 呼出し単位の状態寿命を固定 |
| AD-5 | A01、A06、A08、A09 | 全件分母・非破壊・別渡しを固定 |
| AD-6 | A09、A10 | 有無・丸め・型・形式間同値を固定 |
| AD-7 | A02、A11 | 選択後・形式分岐前の表示整列を固定 |
| AD-8 | A05、A06、A07、A08、A12 | 回数選別と CLI 旧契約の保持を固定 |
| AD-9 | A03〜A09、A11〜A14 | 正規化後長さと既存機能の接続を固定 |

## Findings

修正事項として成立した adversarial findings はない。canonical findings array:

```json
[]
```

## 留保と受入境界

- 合格は「このレビューで、全適用契約を満たす不互換反例を示せなかった」の意味であり、全将来実装の適合を証明するものではない。
- 形の詳細と既存書式は、対象127行・182行のとおり現コードと採用仕様を含めて拘束される。親だけを切り離した仮想の新規 API 設計を根拠に不備を作らない。
- Phase06 VERIFICATION は frontmatter の `passed` と本文44行の `human_needed` を分けている。対象189行も技術的成功を人の受入へ変換していない。
- help の明瞭性・符号位置の誤読防止、不正引数通知の明瞭性、成功と受入・利用者成果の区別について、人の確認は未実施のまま。禁止条件の `unverified` / `flagged` を解除しない。
- 試験実行禁止により今回の動的検証は未実施。既存検証本文の結果を今回の実行値として報告しない。
