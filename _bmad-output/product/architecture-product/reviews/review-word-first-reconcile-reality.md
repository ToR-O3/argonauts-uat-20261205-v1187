# 単語先頭表示 — 製品骨格と現実の入力照合レビュー

## 判定

**照合範囲内では事実誤認を検出しなかった。製品骨格の修正要求なし。**

単語先頭表示の責務・引数・既存経路との接続・依存宣言は現コードと一致する。Phase15の技術証拠と未完了事項も、最新のI1処遇を含めて区別されている。本判定は静的な入力照合であり、全suite成功、旧監査完了、Python 3.14試験成功、人受入、利用者成果の実証を意味しない。

## 対象・方法・制約

基準root：`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work`

対象：`_bmad-output/product/architecture-product/architecture-product.md`（以下「製品骨格」）。

指定された照合入力を全文読取した。

- `wordfreq/__main__.py`
- `wordfreq/formatters.py`
- `pyproject.toml`
- `openspec/specs/word-first-output/spec.md`
- `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-VERIFICATION.md`
- `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md`

方法は、製品骨格の検証可能な記述を、コードの分岐・関数署名・呼出し・宣言、およびPhase15記録の本文と最新追記へ対応付ける静的照合。レビューの焦点は現実との不一致であり、構成・文体の再設計や新しい設計判断は対象に含めない。BMad reviewの分岐追跡観点を適用した。`uv`禁止のためcustomization resolverは起動せず、skillの既定customize.tomlを直接参照した。

コードや試験を実行していない。`uv`・`pytest`・kanban操作なし。旧監査と3.14に関する再質問、修復、追加計画、依存導入は行っていない。本文の試験結果はすべて既存Phase15記録との照合であり、本レビューが新しく取得した実行結果ではない。

## 1. 現コードとの照合

| 論点 | 製品骨格の位置 | 入力根拠 | 所見 |
|---|---|---|---|
| 変更はtextの列順だけ | 89、179–183 | `__main__.py:177–194`、`formatters.py:13–31` | word-firstは集計・選別・top・sort・reverse完了後のtext分岐でのみ参照される。JSONにword_firstを渡さない。記述と一致。 |
| 値なし・既定無効・完全名限定 | 271、291 | `__main__.py:87–89,149–154` | `store_true`、`default=False`を明示。省略形候補からword-firstを局所除外し、既存parser全体のallow_abbrevは無効化しない。 |
| keyword-only追加と既存署名の保持 | 183、212 | `formatters.py:13–14,25` | format_textのword_firstはkeyword-onlyで既定False。format_jsonは従来のtotal_countのみ。 |
| 未指定textと全JSONの既存呼出し形 | 183 | `__main__.py:189–194` | text指定時だけword_first=True。その他は割合なし一引数、割合ありtotal_count別渡し。JSON側の「受け取って無視」方式ではない。 |
| pairsの組順と行順を変更しない | 111、177、183 | `__main__.py:184–194`、`formatters.py:17–22` | ペアはword/countのまま。formatterは受取順にループし、列を直接組み立てる。出力文字列のsplitによる交換なし。 |
| 既定textと単語先頭text | 183 | `formatters.py:18–22` | Falseは回数TAB単語、Trueは単語TAB回数。各行末に改行。列名・集計行を追加しない。 |
| 割合は同じhelper・同じ第3列 | 135、183 | `formatters.py:5–10,19–20,28–30` | 共通整数half-up helperを利用し、textでは%付き第3列。word-firstによる再計算方式の追加なし。 |
| 除外後・全選別/top前の分母 | 129、183、233–237 | `__main__.py:177–184` | 除外後Counterから割合指定時だけ総数を取得し、回数・長さ選別より前に保持。同じ値をformatterへ渡す。 |
| top→sort→reverse→整形 | 105、141、177、234–236 | `__main__.py:184–194` | top後にwordソート、その後に新listの最終反転、その後に形式/列順を選択。word-firstは選択や行順に介入しない。 |
| JSON生文字列表現 | 183 | `formatters.py:25–31`、`__main__.py:189–194` | word/countの項目順、任意percentの追加、ensure_ascii=True、既定json.dumpsの空白、末尾改行という現在の経路を保持。 |
| 空textと空JSON | 183、291 | `formatters.py:16–22,27–31` | 空pairsはtext空文字列、JSONは[]と改行。空では割合helper呼出しに入らない。 |
| 入力失敗を空条件で隠さない | 117、177、291 | `__main__.py:172–184` | 読込みとInputError処理は選別より前。入力失敗はstderr通知・終了1。上下限逆転を理由とする読込み省略なし。 |
| 既存下限検査の所有と順序 | 291、293 | `__main__.py:159–170` | parse_args後にtop、min-count、min-length、指定max-count、指定max-lengthを順次検査し、その後入力を取得。新しいword-first範囲検査なし。 |
| 依存・ビルド宣言 | 194、197、212 | `pyproject.toml:1–14` | 製品0.1.0、実行時依存空、setuptools>=61/setuptools.build_meta、開発依存pytest版未固定と一致。3.14へのpytest導入済みとは記していない。 |

反復指定とhelpの優先関係について、現コードは既存argparseのstore_true/action処理に委ねている。製品骨格は独自のargv先走査や全体の省略形無効化を導入したとは記しておらず、実コードと矛盾しない。具体的な実行時の優先関係は次節の仕様と保存検証記録にも裏付けがある。

## 2. 採用仕様との照合

| 仕様上の契約 | 正本の位置 | 製品骨格との対応・判定 |
|---|---|---|
| 完全名・反復同値・位置引数非消費・値付き拒否 | `spec.md:9–24` | 271、291で保持。textだけでなくJSONでも値付き指定は引数不正とする点を取り落としていない。 |
| 短縮形拒否・既存省略形・既存完全名限定・引数終端 | `spec.md:26–45` | 291で既存文法を維持するとし、局所候補除外に限定。全体allow_abbrev無効化と混同していない。 |
| text列交換、選択・行順・分母・丸め不変 | `spec.md:47–70` | AD-14とAD-5/6/13接続に一致。単語先頭表示を単語順ソートやpairsのタプル交換に読み替えていない。 |
| JSONと未指定出力の文字列互換 | `spec.md:72–86` | AD-14に一致。JSONの意味的同値だけでなく、型・キー順・配列順・escape・空白・末尾改行まで保持すると記述。 |
| 空・入力失敗・既存引数失敗 | `spec.md:88–102` | 291で空/失敗/read有無を下位固定契約として保持。空結果と入力失敗を区別。 |
| help六意味・値付き指定との左右優先・短縮形との両順help | `spec.md:104–123` | 291に正しく採録。先行値付きエラーと、help前に置かれた短縮形の未認識エラーを同一の即時失敗として扱っていない。 |
| 具体期待・非循環・既存help比較非弱化 | `spec.md:125–135` | 291で固定期待、JSON生文字列、六故障/同selector復元、旧help4件の限定更新と説明比較保持を参照。現行実装の存在だけで試験契約全体達成とはしていない。 |

製品骨格の「全34 Scenario」はword-first正本だけの見出し数を宣言したものとは読まない。Phase15 VERIFICATION:115,162とSUMMARY:145が示す、関連4仕様を含むPhase15全体の対応記録である。製品骨格:326もPhase15記録の要約として配置されており、指定された入力との矛盾はない。

## 3. Phase15の技術記録・未完了事項との照合

| 論点 | 記録上の根拠 | 製品骨格の所見 |
|---|---|---|
| 3.12全suiteは既知失敗を残す | VERIFICATION:160,165,209–217、SUMMARY:118–144 | 326の「12843 passed・既知1 failed・10 subtests passed」「新回帰0」「全試験成功でもない」は一致。本更新の再実行とは称していない。 |
| 既知失敗の原因と処遇 | VERIFICATION:217、SUMMARY:144 | 326で旧reverse仕様参照先不在とし、修復・再質問・試験skipをしない既決を保持。332の先行局所失敗も当時の記録として区別している。 |
| 固定省略互換4612件 | VERIFICATION:97,164、SUMMARY:110–114 | 291、326の固定6sourceと4612件は記録と一致。可変HEADや旧reverse pinをword-first基準と誤記していない。 |
| 六故障0/1/0、全34対応 | VERIFICATION:98,161–162、SUMMARY:143–145 | 291、326の保存証拠要約に一致。ここで新しく故障注入したとは述べていない。 |
| 独立検証本文とfrontmatterの区別 | VERIFICATION:4–5,66,258–260 | 328は本文human_needed / 15/17 / FAILED 0を採用し、frontmatter passedを受入完了へ昇格していない。FAILED 0をsuite失敗0とも混同していない。 |
| 旧監査の母集団・証拠不足・exit1 | VERIFICATION:48–50,100,163–165、SUMMARY:155–170 | 328の期待25対旧30+reverse7、pre/post各22 baseline不足、audit exit1、未完了・未検証は一致。 |
| I1第4回答の最終処遇 | VERIFICATION:74–75,238、SUMMARY:210–212 | 291、328はSkip (mark incomplete)を進行指示として保持し、成功・受容とはしていない。修復・追加計画・同じ問いの再提示も要求していない。 |
| I1第3回答の限定例外 | VERIFICATION:74,99、SUMMARY:147–153 | 291のreverse usage23/help3/M5の計27期待だけという例外は記録と一致。旧target/tracer/変異/証拠検査全体を変更してよいという一般認可に拡張していない。 |
| Python3.14の未検証 | VERIFICATION:51–53,88、SUMMARY:77–81,178 | 210、212、328で全試験未検証・pytest導入なしを明示。Stackの過去観測値を現在のpytest存在証明とはしていない。 |
| 人確認11項目と未分類・禁止flags | VERIFICATION:26–59,236–254 | 328に人確認11項目、REQ-30/31/32未分類、禁止2件の未確認状態を保持。技術成功を分類解消・人承認に変換していない。 |
| risk・Nyquist・証拠scope | VERIFICATION:57–59,196–207、SUMMARY:190–192 | 328はT-15-06 medium OPEN、先行WR-01等、No accepted risks、Nyquist PARTIAL/false、source-scope/UI保留を維持。新機能の成功とリスク受容を分離。 |

### 履歴の誤読を避ける確認

- SUMMARY冒頭・中盤のhalted/未回答記録は、同文書:210–212の最新I1追記で処遇が更新されている。製品骨格は最新処遇を採用しており、「まだ選択を質問すべき」とはしていない。
- 製品骨格:332の333 passed / 1 failed / 1159 deselectedは、:326が明示するとおり先行局所記録である。現在の全suiteの結果と置換していない。今回の指定入力だけでは、この先行局所runの秒数・実行生ログを独立検証したとはいえないが、Phase15の既知失敗原因とは整合している。
- 製品骨格のstatus:finalとADOPTEDは文書・設計採録の状態であり、:326–328が技術/受入の未完了を明示するため、全技術gate greenや人受入済みの宣言と解釈する根拠はない。

## 4. 指摘一覧

**訂正を要する事実誤認：なし。**

```json
[]
```

処理が明示されている空結果、引数不正、helpの優先関係、JSON分岐、割合、入力失敗について、新しい未処理分岐として報告すべき製品骨格と実入力の不一致はなかった。旧監査・3.14・既知1失敗・人受入は未解決のまま正しく記録されているため、新規の指摘や再質問事項として重複計上しない。

## 5. 保証しない範囲と引継ぎ

- 今回は保存されたPhase15記録と現コードの照合であり、JUnit原本・全試験・変異注入・旧監査を再実行/再集計していない。
- 指定入力に含まれない先行Phaseの実行結果、UAT本文、下位feature文書、各モジュールの全内部実装、公式文書の過去web確認を個別に再検証したとは主張しない。指定入力内で確認できる継承状態と矛盾しないことを確認した。
- 旧監査は未完了・未検証、Python3.14は未検証、旧reverse参照先不在の既知失敗は残存。I1の指示どおり、本レビューを理由とする修復・再質問・追加計画は不要。
- 人受入、未分類要求、禁止事項、先行risk等は未解除のまま。レビューcleanをそれらの承認へ変換しない。
- 作成・変更対象は本レビュー文書のみ。製品骨格・コード・仕様・Phase記録・依存宣言は変更していない。
