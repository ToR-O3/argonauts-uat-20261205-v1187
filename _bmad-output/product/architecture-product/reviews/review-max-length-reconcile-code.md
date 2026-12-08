# 最大単語長 — 製品spineと実コード・Phase12記録の照合レビュー

## 判定

**指定入力との整合を確認。製品spineの必須修正は認めなかった。**

最大単語長の包含上限、casefold後の尺度、常時接続する非破壊選別、共通分母、引数と入力の優先順、既存機能との接続が実コードと一致している。Phase12の実装・検証記録は過去の実行として採録され、人受入や本更新自身の全suite成功に読み替えられていない。

これは文書と指定入力の照合判定であり、製品の人受入・要求完了・利用者成果の実証・未分類の解消・禁止条件の確認・リスク受容を意味しない。`human_needed`、未分類/禁止flag、継承low OPEN2はすべて保持する。

## 対象・方法・実施制限

- 対象：`_bmad-output/product/architecture-product/architecture-product.md`。以下の「製品spine」の行番号はレビュー時の同ファイルを指す。
- 実装入力：`wordfreq/` の全6 source、`tests/test_aggregator.py`、`tests/test_cli.py`、`pyproject.toml`。
- 記録入力：`.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/` の `12-01-SUMMARY.md`、`12-02-SUMMARY.md`、`12-03-SUMMARY.md`、`12-VERIFICATION.md`、`12-UAT.md`。
- 実コードの責務・データフロー・条件分岐、試験の固定期待値/identity/故障検出方式、記録の証拠帰属、受入保留を照合した。本文を変更できない依頼のため、構成・文体の書換えレビューは実施しない。指摘件数を満たすための架空の欠陥は列挙しない。
- `bmad-review` の設定は直接参照。禁止されたcustomization解決用`uv`は実行していない。追加の検証skill読込は現在のパートallow-listに拒否され、その内容を利用したとは扱わない。
- `uv`、install、全suite、変異試験の再実行、台帳やKanbanの更新、commit/push/PR/mergeは実施していない。編集は本レビューのみ。
- 過去のJUnit/JSON/scratch原本や固定Git objectを今回再監査したものではない。過去の両版実行数・全Scenario実行・故障検出成功は、指定された記録と現在の試験実装との一致を確認したもの。公式web文書の再取得も今回の作業には含めない。

## 1. 実コードとの対応

| 照合対象 | 製品spine | 実装・試験の根拠 | 判定 |
| --- | --- | --- | --- |
| 配線と責務 | AD-1、AD-4、依存図 | `wordfreq/__main__.py:7-10,146-178` が部品をimportし、入力・配線・stdout・終了を所有。各葉からCLIへの逆依存や製品の葉同士の相互importなし | 一致 |
| 最大長の公開API | AD-12 | `aggregator.py:37-40` の `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]`。`maximum is None or len(word) <= maximum` | 一致 |
| 包含境界・None・空・独立性 | AD-12 | 同APIは常に新Counterを生成。`tests/test_aggregator.py:10-32` は境界一致/超過、None、空、巨大整数、入力不変、返却値変更後の原本不変を検査 | 一致 |
| casefold後の符号位置数 | AD-2、AD-9、AD-12 | `tokenizer.py:14-23` の抽出→casefold後に `len(word)`。再トークン化・NFC・書記素計数なし。`test_cli.py:302-316` のß→ss、éと結合文字の固定例 | 一致 |
| 既存API維持 | AD-12 | `aggregator.py:6-8,32-34,43-45` のcount_words/filter_by_length/top_wordsは既存形のまま。最大長をformatterやtokenizerの製品APIに追加していない | 一致 |
| 共通の全処理順 | AD-1、AD-5、AD-8〜12、Structural Seed | `__main__.py:165-176` は計数→除外→割合時のみ総数→最小回数→最大回数→最小長→最大長→頻度top→表示sort→共通formatter | 一致 |
| 省略時も同経路 | AD-12 | 登録のdefault=Noneと `main:171` の無条件呼出し。`test_cli.py:576-682` はNone/明示2・両形式・割合有無で各段の新Counter/identity/不変を検査 | 一致 |
| 上位選択と表示順 | AD-2、AD-7、AD-12 | `aggregator.py:43-45` が頻度降順/同頻度語順で選択後、`main:173-174` のword時だけ表示整列。S20/S21・default-ten/no-refillの固定期待値あり | 一致 |
| 除外後・全選別前の分母 | AD-5、AD-6、AD-10、AD-12 | `main:166-167` の残存Counterから総数を取得。`test_cli.py:486-512` の分母6/33.33、:632-653のidentityと分母12、half-upの3.13が固定値 | 一致 |
| formatter契約 | AD-2、AD-5、AD-6、AD-12 | `formatters.py:5-29` はkeyword-only総数を別受領し整数half-up、入力順保存。最大長による再選別なし。割合なしでは従来の一引数呼出し | 一致 |
| 長さ上下限の逆転 | AD-12 | `main:159-171` は大小関係の補正/引数エラー/早期空終了なし。入力読込み後に通常の各選別。S19のread一回・S25の失敗優先が試験される | 一致 |
| 正常な空と割合 | AD-10〜12 | 空pairsはformatterの空反復により除算なし。text 0バイト/JSON `[]\n`。`test_cli.py:525-541` が空の5理由・両形式・割合有無を検査 | 一致 |
| 入力失敗 | AD-3、AD-12 | `sources.py:17-22` はOSError/UnicodeDecodeErrorをInputError化。`main:160-164` はstderrと終了1、正常出力なし。S25は逆転時の不存在/不正UTF8も確認 | 一致 |
| 依存と実行単位 | AD-4、Stack | `pyproject.toml:1-14` はruntime依存空、version 0.1.0、既存setuptools/pytest宣言。製品importは標準ライブラリと内部部品のみ。DB/ネットワーク/永続fieldを導入していない | 一致 |

事前条件はCLI検証済みの整数と正規化済み正回数Counterである。不正な直接helper呼出しの防御、stdout書込み失敗、大容量/全環境保証を、承認済み範囲に存在する必須要件へ拡張しない。

## 2. CLI・parser境界

製品spine:253の「最大長の下位契約」とAD-12を、実コードと次の試験へ照合した。

| 契約 | 実体 | 照合結果 |
| --- | --- | --- |
| 完全名、空白/等号形式、既存省略形保持 | `__main__.py:87-89,124-129`、S06/S07/S08 | 完全名限定集合へ最大長を追加するだけ。--max-l/--max-len/--maxを拒否し、既存--t/--f/--p/--s/--e等と終端を保持 |
| intの十進表記・None既定 | 登録type=int/default=None、S09 | 全角数字・空白・+2・0_2・02・巨大変換可能値の試験があり、最大回数のASCII限定文法と混同していない |
| 各反復値変換後、最後だけ下限検査 | parse_args後の `main:157-158`、S10〜S16 | 0や-1_0の後に2は有効、途中abcは後続値で救済されず、最後0/-1_0は下限違反 |
| 最大長限定の負数分類 | `WordfreqParser:41-85`、S12/S13 | 親分類後、最大長actionかつ等号なしの直後だけ負の十進整数を値として扱う。parse単位reset/finally復元あり。-1_0は-10として下限検査へ |
| 実option/曖昧候補/終端の保持 | 同hook、`test_cli.py:380-414` | 実option -1_0追加時の欠落、--e曖昧候補、parser再利用、等号後の状態漏れ、--終端の直接assertあり |
| 検査優先順と未読 | `main:148-161`、S15/S16/S17/S30 | 解析→top→min-count→min-length→指定時max-count→指定時max-length→入力。下限違反は `--max-length must be >= 1`、stdout空・終了2。既存の各下限と解析エラーが先行 |
| 桁数上限非解除 | type=int、S14の `test_cli.py:457-473` | 正負/両形式/反復で有限limitを維持し、整数変換失敗が最後の値や範囲検査で救済されない |
| helpの意味と優先順 | 登録help、`test_cli.py:236-299` | 用途・包含上限・整数1以上・casefold後符号位置数・省略上限なし・完全名限定を当該説明欄で検査。幅20/40/80、入力未読。help処理後は下限検査を行わず、先行変換失敗/値欠落は終了2 |

既存 `--min-length -1_0` の版差はS08で明示的に残され、最大長だけの調整を全parserに一般化していない。最大回数等の古い下位契約の局所記述は従来featureの来歴として保持され、現在の合成順はAD-12と最大長の下位契約で明示されている。

## 3. Phase12の各実装入力との照合

### 12-01-SUMMARY

- :75-78のAPI・常時配線・局所parser・検査順は上記コードと一致する。
- :91-95は有効REDと初回GREEN/不適切なRED根拠を区別する。製品spineはこれらを一括した受入成功へ変換していない。
- :119の両版4364 passed/10 subtestsは途中waveの記録。製品spine:280は最終waveの6413を採録しており、途中値との不整合ではない。
- :159-165の4番目の既存identity spy移行は `MinCountPipelineTests` の現行最大長段で確認できる。既存top直前Counterを飛び越す文書上の配線はない。

### 12-02-SUMMARY

- :74-78のhelp6意味、処理順、全AND、分母、逆転時read、空/失敗、8配線条件は `test_cli.py:236-299,476-682` と一致する。
- :112の両版4429は途中wave。:114の待時間例外とNyquist未達成、:139および:151-155の人判断保留も製品spineが引き継ぐ。
- 感度確認11故障はこのwaveのscratch記録であり、後続の恒久8故障と同一視しない。製品spineは12-03の8故障を下位試験契約として採録している。

### 12-03-SUMMARY

- :72-76の固定追加前比較は `test_cli.py:14-117` と一致する。固定commitは `01868c4398b998b50a87d174fffe99bd16ca996e`、許可6sourceのみを取得し、失敗はpytest.failでHEADへ代替しない。旧最大回数baselineは別commitのまま。
- S04の具体的両形式oracleはGit fixtureを要求しない遅延経路。S05は最大長を渡さず、同版/同argv/同絶対入力bytesで旧新を比較する実装になっている。
- :130-136の両版6413 passed/10 subtestsと、JUnit属性tests=6423との区別は製品spine:280の「既存記録」表現と整合する。全suite再実行・性能SLO達成とはしていない。
- :92のM6初回selector誤りは無効証拠として記録され、現試験では完全param IDへ訂正済み。製品spineはその初回失敗を製品故障検出成功として数えていない。

### Scenario全体の採録

| Phase12台帳ID | 現行の対応試験 | spineに取り込まれる契約 |
| --- | --- | --- |
| S01〜S03 | test_max_length_tracer、test_max_length_contract | 包含境界・casefold後尺度・既存字句境界 |
| S04〜S05 | test_max_length_compatibility | 省略上限なし・固定追加前互換 |
| S06〜S14 | test_max_length_parser、test_max_length_digit_limit | 完全名・既存文法・反復・局所負数・有限桁数 |
| S15〜S17、S30 | test_max_length_validation | 0/-1/-1_0、最後の値、既存優先順と入力未読 |
| S18〜S23 | test_max_length_composition、test_max_length_pipeline | 全AND・逆転・top前選別・top後表示順・分母・両形式 |
| S24〜S25 | test_max_length_empty、test_max_length_input_errors | 空の各理由・取得/復号失敗の優先 |
| S26〜S29 | test_max_length_help_contract、test_max_length_help_order | 説明要素・help/解析/下限の優先順 |
| S31 | test_max_length_mutations | 8故障の検出と同node復元 |

全31Scenarioの対応はSUMMARY:148-186とVERIFICATION:146-178の表、および現行param定義を照合したもの。変更/採用仕様自体の再レビューや全node/JUnitの今回の再認証とは称さない。S番号は元仕様のIDではなく研究台帳の順番であり、製品spineは別の要求IDへ改番していない。

## 4. 故障検出・旧試験接点

`test_cli.py:120-189` の新helperは隔離コピー、一意anchor、AST、baseline/fault/restoredの同command・同node集合、終了0/1/0、全故障対象のAssertionError、error/skipなし、実source/試験bytes不変を要求する。製品spine:253,280の「8故障検出/同一試験復元」と方式が一致する。

| 故障 | 現行注入・検出先（:192-233） | 記録との一致 |
| --- | --- | --- |
| M1 | <=を<へ、API/S01 | 包含境界を落とす故障 |
| M2 | 隔離tokenizerでcasefold前の長さ判定、S02 | 正規化前判定を検出。実tokenizer APIの変更ではない |
| M3 | 最大長をtop後へ、S20 | 高頻度長語が枠を消費する誤り |
| M4 | 全候補をword順選択、S21 | 表示順と選択順の混同 |
| M5 | 最大長後の分母、S22 | 分母縮小 |
| M6 | 0を正常空成功へ、S15-S30-0-space-valid | 下限エラー消失。値欠落や逆転を代用しない |
| M7 | 有限default=1、S04 | 省略上限なし違反 |
| M8 | 最大長自身のhelp説明を空へ、S26 | usageだけでは満たせない意味欠落 |

既存の最大回数mutation M2/M4は現在の最大長段/新top入力anchorへ接続済み（:821-838）。旧max-count/exclude/min-length/MinCountPipelineTestsのidentity接点にも最大長Noneの新Counter段がある（:993-1095、:1325-1416、:2790-2835、:3395-3435）。旧配線維持の採録と矛盾しない。ただし旧13故障と新8故障の今回の再実行は行っていない。

## 5. 独立検証・UATと未解除状態

| 入力状態 | 製品spineの扱い | 判定 |
| --- | --- | --- |
| VERIFICATION先頭 `status: passed`、13/13 | :280が先頭表示より本文 `human_needed` を優先。本文:68,245-247は人確認残を明示 | 過去表示を受入へ誤変換していない |
| 技術truth13/13 | VERIFICATION:84-100と一致。人確認7項目は技術truthの分母とは別 | 自動技術確認と人確認の区別を保持 |
| verifier自身の実行範囲 | VERIFICATION:189-197は3.12の196件・8故障・15配線、3.14や全suiteを新規再試験していないと明記 | spineの「既存記録」と矛盾なし |
| UAT complete・7 pass・pending0 | UAT:15のマージ時案内と:58の「人の合格記録ではなく未確認項目」が限定。spine:280も引継ぎ扱い | 現時点の人承認ではない |
| REQ-22/23/24 | 全SUMMARYとVERIFICATION:236の unclassified/unresolved、verification/resolution/reason=null、flagged=trueをspine:280が保持 | 分類解消なし |
| transparency禁止条件 | VERIFICATION:237、SUMMARYのunresolved/下流unverified/flaggedを保持 | 機能成功を受入・成果実証と表示しない |
| 先行人確認・未分類/禁止flags | Phase01/02/04/06/07/08/09をspine:280が継承 | 過去のUATやCompleteを代理承認にしない |
| T-06-04/T-06-07 low OPEN2 | VERIFICATION:235の未解消・未受容/No accepted risksを維持 | OPEN0や受容済みへ変更しない |
| Nyquist、source_scope、UI hook | VERIFICATION:231-234のnyquist_compliant:false/待時間WARNING、degraded、UI failed/onError:skipをspine:280が保持 | 準拠達成・scope解決・UI監査passへ変更しない |
| spine status:final、Open Questions | :286の文書確定と既存人確認・未分類保留を別扱い | finalを製品承認や未分類解消とはしない |

人確認7項目はhelp理解、通知理解、未分類3件、禁止1件、先行引継ぎというVERIFICATION frontmatterと一致する。人の実施記録を本レビューで追加せず、UAT回答を代行しない。

## 6. 今回の限定実行

実行したコマンド：

```text
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -B -m pytest -q -p no:cacheprovider tests/test_aggregator.py tests/test_cli.py::test_max_length_help_contract tests/test_cli.py::test_max_length_help_order
```

実tool出力：

```text
22 passed, 4 subtests passed in 1.05s
exit_code: 0
```

この実行はaggregator対象試験と最大長help説明/処理順だけの新規確認である。CLI入力・全併用・固定baseline直積・変異試験・両版6413件の今回の再検証ではない。bytecode/pytest cacheの書込みは無効化し、新しい入力fixtureやJUnitファイルをレビュー範囲外へ作成していない。

`git diff --check -- _bmad-output/product/architecture-product/architecture-product.md` は終了0。対象コード/試験/pyprojectとreviewsに対する作成前の `git status --short` は出力なしだった。作業開始時に他文書の既存変更とOpenSpecアーカイブ化に伴う削除/未追跡が存在したが、復元・編集・stageはしていない。

## 指摘一覧・残作業

- 実体照合上の必須修正：なし。
- 製品spine本文・コード・試験・依存・Phase12記録の変更：なし。
- 新規作成：本レビュー。
- 人確認と未分類/禁止flags、low OPEN2、Nyquist/source-scope/UIの留保：すべて従前どおり未解除。

既存VERIFICATION/UATの先頭表示と本文限定の差異は明記済みであり、このレビューから入力記録の訂正権限や受入解除を導かない。
