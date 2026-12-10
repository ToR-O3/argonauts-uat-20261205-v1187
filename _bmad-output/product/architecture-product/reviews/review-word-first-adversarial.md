# 単語先頭表示 — 独立 adversarial spine review

## 判定

**PASS（本レビューの骨格整合性に限定）。新規の骨格欠陥なし。**

直下一段の独立unitを二つ組み合わせ、両者が製品の全ADと明示的に固定された下位契約を守ったまま、共有データ形状・所有権・状態更新経路で非互換になれるかを試した。下記の各対では、非互換を成立させるために少なくとも片方が既存契約に違反する必要がある。新規AD追加・既存ADの強化を必須とする反例は構成できなかった。

これは製品の全試験成功、人の受入、旧監査完了、Python 3.14検証済み、利用者成果の実証を意味しない。既存の未確認・未受容事項はそのまま保持する。

## レビュー条件と方法

公式 finalize_reviewers2 の指示をそのまま判定基準とした。

> Attack the spine as an adversary: construct two units one level down that each obey every AD to the letter yet still build incompatibly — clashing shared-data shapes, two owners of one entity, conflicting state-mutation paths. Every pair you find is a hole to close with a new or tightened AD.

- 対象は製品architecture spine。下位unitは、CLI、sources、tokenizer、aggregator、formatters、およびその境界を実装するfeature単位として構成した。
- 「片方だけADを守る」「ADの一文だけ守り他の禁止を破る」「固定済みの参照契約を未決と扱う」反例は採用しない。
- 主眼はAD-14の単語先頭表示とAD-1〜13の接続。文書ごとのAD-401〜403を、別featureの同番号と混同しない。
- 一般adversarial lensの件数目安を満たすために架空の欠陥を作らず、具体的な攻撃対と棄却理由を全件記録した。他reviewの判定・所見は入力にしていない。
- uv、pytest、kanban操作、製品コード変更、仕様変更、骨格本文変更は行っていない。設定解決のuv実行は依頼の禁止に従い行わず、review skillの既定設定を直接読み、プロジェクトのcustomディレクトリにreview overrideがないことを確認した。依頼で指定された公式指示と出力形式を優先した。

## 主な所見

1. **列順と共有データ形状は分離済み。** AD-2の `(語, 正の回数)` とAD-14のkeyword-only `word_first` により、CLIが `(回数, 語)` へ変更してformatterが別解釈する合法な対は成立しない。
2. **行順と列順の二重所有は遮断済み。** topはaggregator、選択後sortと最終reverseはCLI、各行の列交換はformat_textに限定され、同じentityを別unitが再選択・再整列する余地を残していない。
3. **総数・選別Counter・表示pairsの更新経路は分離済み。** 分母は除外後・全選別/top前、各選別は非破壊、reverseも新listであり、単語先頭表示を理由に分母や上流状態を変更する対は不適合となる。
4. **JSON境界と引数検査境界は両立する。** JSONでもCLIがフラグ構文を検査する一方、format_jsonへフラグを渡さず、生文字列表現を保持する契約が固定されている。入力検査を省く「無視」と直列化の不変性は同じ意味ではない。

## 独立unitの不整合対の構成と反証

### A01 — pairの要素順を二者が別解釈する

- **位置:** 製品AD-2（107〜111行）、AD-14（179〜183行）。
- **unit A / B:** AはCLI側の単語先頭feature、Bはtext formatter側の単語先頭feature。
- **攻撃:** Aは単語先頭をデータ変更と解釈して `(回数, 語)` を渡し、Bは共有契約どおり `(語, 回数)` として直接整形する。
- **想定結果:** 型・意味の取り違え、割合計算の不成立、誤列。
- **全AD適合性:** 不成立。AD-2は共有値を `list[tuple[str, int]]` に固定し、AD-14はpairs・語・実回数を変更しないと明記する。Aが違反する。
- **既存guard:** pairsはそのまま渡し、列順はformat_textの `word_first=True` だけで選ぶ。
- **追加AD:** 不要。

### A02 — textとJSONで異なる選択集合を構築する

- **位置:** 製品AD-1、AD-2、AD-7、AD-14。
- **unit A / B:** Aはtext feature、BはJSON feature。
- **攻撃:** Aは全語を単語順にしてからtopを取り、Bは頻度topを取る。両者とも各形式内では順序を保存する。
- **想定結果:** 同一入力・同一topで異なる語が出る。
- **全AD適合性:** 不成立。CLIだけが共通経路を配線し、頻度上位選択の後に表示整列する。formatterによる再選別も禁止されている。AはAD-1・AD-2・AD-7に違反する。
- **既存guard:** 形式分岐前の同じ最終pairsを両formatterが使用する。
- **追加AD:** 不要。

### A03 — reverseと単語先頭の両unitが行順を所有する

- **位置:** 製品AD-7、AD-13、AD-14。
- **unit A / B:** Aは逆順featureのCLI処理、Bは単語先頭featureのformatter処理。
- **攻撃:** Aが選択・sort後に反転し、Bが読みやすさのため単語順に並べ直す、または再反転する。
- **想定結果:** textのみreverseが相殺され、JSONと行順が違う。
- **全AD適合性:** 不成立。AD-13が最終反転をCLIの一か所に固定し、formatterのreverse引数・独自反転を禁止する。AD-2・AD-14も受取順の保存と行順不変を要求する。
- **既存guard:** CLI所有の最終列に対し、formatterはpair単位の直列化のみ。
- **追加AD:** 不要。

### A04 — 共有列を破壊的反転し別unitの基準を変える

- **位置:** 製品AD-5、AD-7、AD-13、AD-14。
- **unit A / B:** Aは逆順feature、Bは既存の共通データを受ける割合/text feature。
- **攻撃:** Aが元の選択listをin-placeで反転し、Bが同じlistを旧順序の値として保持している。
- **想定結果:** 前段の選択結果に意図しない状態変更が波及する。
- **全AD適合性:** 不成立。AD-13は新しいlistの生成と元Counter・選択列・表示整列列の不変を明記する。AD-14もpairsの変更を認めない。
- **既存guard:** 最終反転は新list、列交換は入力データ無変更。
- **追加AD:** 不要。

### A05 — 選別unitの破壊的変更で分母が縮む

- **位置:** 製品AD-5、AD-8〜12。
- **unit A / B:** Aは回数・長さ選別feature、Bは割合feature。
- **攻撃:** Aが除外後Counterを直接削減し、Bがその後のCounterから総数を算出する。
- **想定結果:** 同じ語・回数でも割合が全体に対する値でなくなる。
- **全AD適合性:** 不成立。AD-5は除外後・全選別/top前の総和取得を固定し、元countsと除外後Counterの変更を禁止する。各選別ADも新Counterと元回数不変を要求する。
- **既存guard:** 総数取得と非破壊の選別結果を別経路で保持する。
- **追加AD:** 不要。

### A06 — textとJSONが丸め方式を独立所有する

- **位置:** 製品AD-5、AD-6、AD-14。
- **unit A / B:** Aはtext割合出力、BはJSON割合出力。
- **攻撃:** Aはfloatの偶数丸め、Bは整数half-upを使い、列交換時にAだけ新計算法を採用する。
- **想定結果:** 境界値で割合文字列が一致しない。
- **全AD適合性:** 不成立。AD-6はformatters内の単一純粋helper・整数演算・half-up・固定2桁を要求し、AD-14はその同じhelper値の第3列配置を要求する。
- **既存guard:** 両形式で同一helperを使用し、textだけ `%` を付ける。
- **追加AD:** 不要。

### A07 — JSONの無視責務をformatterへ移す

- **位置:** 製品AD-14、Deferred「単語先頭の下位契約」。
- **unit A / B:** AはCLIの共通formatter dispatcher、Bは従来JSON formatter。
- **攻撃:** Aは両形式に `word_first=False` を常に渡す。Bは従来署名を保持し、余分な引数を受けない。
- **想定結果:** JSON時にTypeErrorとなる。
- **全AD適合性:** 不成立。AD-14はJSONへの新引数・独自の無視処理追加を禁止し、全JSONの従来呼出し形を保持する。Aは違反する。
- **既存guard:** textかつ指定ありの分岐だけでword_firstを渡す。
- **追加AD:** 不要。

### A08 — 「JSON不変」を理由にJSON時の構文検査を省く

- **位置:** 製品AD-14、Deferred「単語先頭の下位契約」、単語先頭feature AD-402。
- **unit A / B:** AはJSON用CLI経路、Bはtext用CLI経路。
- **攻撃:** AはJSONなら `--word-first=true` を無視して入力を読み、Bは入力前に終了2とする。
- **想定結果:** 同じ不正構文で入力取得の有無・終了コードが形式依存になる。
- **全AD適合性:** 不成立。製品の下位契約は両形式でtrue/false/空の値付き指定を入力前終了2に固定している。JSON不変は正常時の直列化契約であり、構文検査省略を許可しない。
- **既存guard:** 形式分岐前の既存parserで検査し、JSONへフラグを渡さない。
- **追加AD:** 不要。

### A09 — 完全名限定を実装する二つのparser拡張が衝突する

- **位置:** 製品Deferred「単語先頭の下位契約」「逆順の下位契約」、各feature AD-402。
- **unit A / B:** Aは単語先頭feature、Bは逆順feature。
- **攻撃:** Aは全体のallow_abbrevを無効化して完全名制約を達成し、Bは既存の `--t`・`--f` 等を保持する。
- **想定結果:** 新機能は動くが既存省略形が失われる。
- **全AD適合性:** 不成立。両featureの固定契約と製品Deferredが全体allow_abbrev無効化を禁止し、既存省略形の保持を要求する。
- **既存guard:** 既存parser内の候補絞り込みへ完全名限定の名前だけを追加する。
- **追加AD:** 不要。

### A10 — argv先走査がhelpの終了所有を奪う

- **位置:** 製品Deferred「単語先頭の下位契約」、単語先頭feature AD-402。
- **unit A / B:** Aは不正word-first拒否unit、Bは既存help処理unit。
- **攻撃:** Aはargv全体を事前走査して値付き指定を拒否し、Bは先行helpがあれば終了0とする。
- **想定結果:** `--help --word-first=true` で終了方針が衝突する。
- **全AD適合性:** 不成立。argv先走査は禁止、先行helpと先行値付き指定の優先関係、短縮形とhelpの両順序も明示されている。
- **既存guard:** parserのaction処理時点に従い、先に処理されたhelpまたは値付きエラーで終了する。
- **追加AD:** 不要。

### A11 — 出力文字列の後加工がpair直接整形と食い違う

- **位置:** 製品AD-14、単語先頭feature AD-401。
- **unit A / B:** Aは従来text formatter、BはCLI側の列交換adapter。
- **攻撃:** Aが整形済み文字列を返し、Bがタブ・改行で分割して列を交換する。直接formatter呼出しで語内にタブ・改行があるとBの行分割が崩れる。
- **想定結果:** pairの語を保持できず、行数・列数が変わる。
- **全AD適合性:** 不成立。AD-14はformat_textだけに列順所有を限定し、各pairから直接整形すること、分割・再結合しないことを要求する。CLIの後加工は認められない。
- **既存guard:** 文字列化前のpairを元に列を選ぶ。新しいエスケープ規則も導入しない。
- **追加AD:** 不要。

### A12 — 上下限逆転で入力失敗より先に空結果を確定する

- **位置:** 製品AD-3、AD-11〜14、採用word-first-output「空結果と失敗の契約を維持する」。
- **unit A / B:** Aは回数/長さ条件の最適化unit、BはsourcesとCLIの入力失敗unit。
- **攻撃:** Aは有効な上下限逆転なら入力未取得で空textを返し、Bは読込み失敗をInputErrorとしてCLIへ渡す設計にする。
- **想定結果:** 不在ファイル・不正UTF-8が正常空結果に隠れる。
- **全AD適合性:** 不成立。AD-11・AD-12は逆転時も入力取得・復号を要求し、AD-13も空結果で入力失敗を隠すことを禁止する。AD-14はこの経路を変更しない。
- **既存guard:** 引数検証後に入力を取得し、その後に選別・整形する。
- **追加AD:** 不要。

## 現コードとの静的照合

- CLIの171〜194行は、除外正規化・読込み・一度の計数・除外後総数・四選別・top・sort・reverse・形式分岐の順。単語先頭指定はtext分岐のformat_text呼出しにだけ追加されている。
- formattersの13〜31行は、keyword-only word_firstをformat_textだけに持ち、pairから直接2列を生成し、割合は同一helperで第3列へ追加する。format_jsonの署名にword_firstはなく、word/count/percentの既存順でJSON化する。
- aggregatorの11〜45行は、除外・四選別を新Counterとして返し、topは頻度降順・同頻度語昇順のlistを返す。
- tokenizerの9〜23行は、除外値全体のcasefoldと本文トークンのcasefoldを所有する。sourcesの17〜22行はUTF-8読込み失敗をInputErrorへ変換する。

この照合は静的な読取りであり、本レビューでコードを実行した結果ではない。

## 保持する受入・証拠境界

- Phase15 I1の旧監査skipを監査成功・リスク受容へ変換しない。旧監査は未完了・未検証のままとし、再質問・修復要求を新規所見にしない。
- Python 3.14未検証を維持する。pytest導入や版別実行は行っていない。
- 既知の旧reverse参照先不在の失敗、WR-01、T-15-06 medium OPEN、先行risk、人確認待ち、未分類・禁止flag、Nyquist/source-scope/UI保留を解除しない。
- 製品本文に記録された過去の試験件数・失敗件数は今回の実行結果として再掲・成功化しない。
- 一般の不正total_countへのAPI防御、配布・性能・ストリーミング・出力書込み失敗保証は明示的なDeferredであり、通常経路の不整合対とは扱わない。
- 逆順featureと単語先頭featureのAD-401〜403は文書で識別される。AD-14と各リンク・Deferredが役割を分けており、同じID文字列であるだけでは所有権衝突と判定しない。

## 参照した実体（絶対path）

- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/_bmad-output/product/architecture-product/architecture-product.md
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/_bmad-output/product/prd/prd-product.md
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/_bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/openspec/specs/word-first-output/spec.md
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/wordfreq/__main__.py
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/wordfreq/formatters.py
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/wordfreq/aggregator.py
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/wordfreq/tokenizer.py
- /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work/wordfreq/sources.py

## 結論と変更範囲

両unitがすべてのADを守ったまま非互換になる具体例は得られなかった。したがって本レビューから新規AD・AD強化の必須提案はない。製品骨格の整合性のみPASSとし、受入flagsを保持する。

作成したのはこのreviewファイルだけ。製品骨格AD-1〜14、下位feature AD-401〜403、PRD、採用仕様、コード、試験、他reviewは変更していない。
