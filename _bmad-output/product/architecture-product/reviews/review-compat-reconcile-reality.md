# Python 3.12・3.14試験互換性保守 — 製品spineと現実の独立照合

## 判定

**適合。指定入力との照合では、更新製品spineに訂正を要する誤称・不整合は見つからなかった。**

これは文書と現コード・依存宣言・試験構造・既存Phase08記録の整合判定である。試験再実行、対応環境全体の保証、人の受入、requirements完了、利用者成果の実証を意味しない。`human_needed`、REQ-17/18の未分類2件、継承受入、Phase06 low security OPEN2は残る。

## 対象と方法

- 対象全文：`_bmad-output/product/architecture-product/architecture-product.md`（以下spine）。
- 入力全文：`wordfreq/__main__.py`、`pyproject.toml`、`tests/test_cli.py`。
- 証拠文書全文：Phase08の`08-01-SUMMARY.md`、`08-ACCEPTANCE.md`、`08-VERIFICATION.md`。以下の短縮参照はすべて`.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/`内を指す。
- spineの叙述をそのまま証拠にせず、入口・検証・配線・変異・証拠保存・復元の経路と、記録が主張する実行範囲を別々に読んだ。
- 読取り専用の`git diff ad1fa5d2f636b64d3768c6ebceca6509ee49c4f5 -- wordfreq pyproject.toml tests`も実施。SUMMARYに記された保守開始点から現作業木までを比較した。
- `uv`、pytest、install、製品実行、変異注入、kanban遷移は実施していない。記録にある実行を今回の実行として扱わない。BMadレビューの設定読取りは行ったが、`uv`禁止に従って設定解決コマンドは実行していない。本依頼の入力照合に限定し、独立した整合・誤称検査として報告する。

## 現コード・依存・試験との照合

| 照合項目 | spine | 独立に読んだ根拠 | 判定 |
|---|---|---|---|
| 機能追加ではなく試験保守 | 57、189、210行 | 現diffは`tests/test_cli.py`の2置換のみ。`wordfreq/`・依存・他試験の差分は表示されなかった | 一致 |
| 固定値の保守 | 210行 | `tests/test_cli.py:542-544`は`--top -５`を保持し、`--min-length -10`で下限診断を要求。diffで旧値`-1_0`からの変更を確認 | 一致 |
| runtime targetの保守 | 210行 | `tests/test_cli.py:718-720`はruntimeを`test_exclude_parser`へ接続。diffで旧target`test_exclude_parser_tracer`からの変更を確認 | 一致 |
| global/help・検出先・tracerの維持 | 210行 | globalは`test_exclude_legacy_parser_boundaries`、helpは`test_exclude_help`。tracerは394-406行、検出先は453-473行に残り、この部分のdiffなし | 一致 |
| 同版子プロセスとJUnit証拠の維持 | 210行 | `run_cli`は43-47行で`sys.executable`使用。変異harnessも721-736行で同じ実行ファイル、子終了1、failureあり/errorなし、AssertionError、原文復元、復元終了0を検査 | 一致 |
| 未読・省略形・引数終端の維持 | 210行 | 533-554行は`--t/--f`の固定JSON、改行、空stderr、`--`と`-filename`、pear出力を保持。1666-1686行は同一processのMock未読と子process結果の一致を要求 | 一致 |
| 依存追加・版固定なし | 141、148行 | `pyproject.toml:1-14`は実行依存`[]`、開発依存`pytest`のみ、`setuptools>=61`、`setuptools.build_meta`、製品版0.1.0。比較diffにも変更なし | 一致 |
| CLIが検証と配線を所有 | AD-1、AD-3、AD-5、AD-7〜10、構造図 | `wordfreq/__main__.py:109-135`は解析→top→min-count→min-lengthの下限検査→除外値正規化→入力→計数→除外→任意総数→回数→長さ→top→任意word整列→formatter→stdout。InputErrorはstderr・終了1、正常は終了0 | 一致 |
| 既存引数文法を保守対象で変更しない | 210、212、214行 | parserの`--top`・`--min-length`は`int`、`--min-count`はASCII整数関数。完全名制約は61-63行、除外値の局所分類は31-59行。製品diffなし | 一致 |
| 両形式・除外後分母・非破壊の試験接続 | 204、227、229行 | `tests/test_cli.py:129-217`、2087-2190行のspy/identity/固定期待値と、各出力・空・互換・help・エラー試験を確認。現在の試験定義の存在・内容を確認したのであって、今回の合格とはしていない | 一致 |

保守開始点とのdiffは次の2点に尽きた。単にSUMMARYの自己申告を繰り返した判断ではない。

1. `test_exclude_legacy_parser_boundaries`の`("--min-length", "-1_0", ...)`を`("--min-length", "-10", ...)`へ変更。
2. `test_exclude_parser_mutations`のruntime targetを`test_exclude_parser_tracer`から`test_exclude_parser`へ変更。

この比較は製品・依存・試験の指定範囲についての現在の独立確認であり、作業木全体がcleanという意味ではない。開始時に他文書・OpenSpec等の既存変更が存在した。それらを復元・stage・訂正していない。

## Phase08証拠との照合

| spineの記述 | SUMMARY / ACCEPTANCE / VERIFICATIONの根拠 | 独立判定 |
|---|---|---|
| 両指定Pythonの対象各6件 | SUMMARY:97-106、ACCEPTANCE:8-15。VERIFICATION:67-70、113-120は独立検証時の境界4件とruntime/global各1件も別記 | 既存記録と一致。今回6件を実行したとはしない |
| 両版全3437 passed・10 subtests | SUMMARY:105-106、ACCEPTANCE:25-30、VERIFICATION:141-146 | 既存正式post-fullの結果として一致。3437件と10 subtestsは区別し、加算した総件数へ言い換えない |
| 新規失敗差集合なし | ACCEPTANCE:32-48、VERIFICATION:141-146。312 preは既知6失敗、314 preは空、両postは空、error/skip増加なし | 一致。312の既存失敗を開始時から成功だったとはしない |
| 独立技術truth 6/6 | VERIFICATION:44-46、65-74 | 一致。これは既存独立検証の技術得点であり、今回の再採点・再実行や人受入ではない |
| runtimeの指定Unicode3失敗名 | ACCEPTANCE:75-105、VERIFICATION:148-156 | 一致。312の全失敗は3件、314の全失敗は15件。その両方に指定3名が含まれるという意味であり、両版とも全失敗3件とは読まない |
| globalは全角top診断不一致で検出 | ACCEPTANCE:107-125、VERIFICATION:69、156 | 一致。両版のexclusion0〜3で、期待下限診断と実際の値欠落診断の差を確認した記録。別の最小長失敗で代用していない |
| 子終了1、failureあり/errorなし、復元終了0 | ACCEPTANCE:127-129、VERIFICATION:70、156、現harness:721-736 | 一致。終了値はXMLだけから推定せず、既存assertと外側GREENに基づく。復元72/4の記録とも整合 |
| 製品・依存・他試験の不変 | SUMMARY:75-78、ACCEPTANCE:131-138、VERIFICATION:160-168、今回の限定git diff | 一致。347 manifestは過去の証拠。後発VALIDATION・親trackingの差分があることもVERIFICATIONが分離しており、全リポジトリ不変へ拡張していない |
| 起動障害を誤修正検出としない | SUMMARY:134-137、ACCEPTANCE:50-60、VERIFICATION:126-135 | 一致。補助literal採取設定による15 failureと、正式8runの製品/試験結果を混ぜていない。元manifest検査の後発文書差による失敗も独立検証が隠していない |

### Unicode識別子の扱い

証拠文書に列挙された次のXML name属性は、ASCIIの単一backslashを含む識別子として保持されている。

```text
test_exclude_parser[-\uff15-space---exclude]
test_exclude_parser[-\uff15-space---e]
test_exclude_parser[-\uff15-space---ex]
```

spineは指定Unicode3失敗名の照合を要求しており、実U+FF15への置換、JSONエスケープの二重解釈、314の他12失敗による代用を認める叙述ではない。今回、生XMLの再解析は行っておらず、ACCEPTANCEと独立VERIFICATIONの一致を確認した。

## 受入・未分類・セキュリティ状態の照合

| 保持すべき境界 | spine | Phase08根拠 | 判定 |
|---|---|---|---|
| 本文の`human_needed` | 233行 | VERIFICATION:44、204-217 | 保持。frontmatterの`passed`と本文の人待ちを区別 |
| REQ-17/18の未分類2件 | 233行 | VERIFICATION:24-39、174-177、208-209、SUMMARY:145-147 | `unclassified/unresolved/verification=null/flagged`を保持 |
| requirements完了ではない | 233行の分類解消・人受入への転換禁止 | SUMMARY:34-35、128、VERIFICATION:177 | `requirements-completed: []`と整合 |
| 人確認4引継ぎ項目は未実施 | 233行 | VERIFICATION:206-211 | REQ-17、REQ-18、Phase06束、Phase07・先行受入束の4項目として一致 |
| Phase06の人確認3・禁止2 | 227、233行 | VERIFICATION:34-36、210、213 | 未実施・`unverified/flagged`の保持と一致 |
| Phase07の人確認7・禁止3・先行受入 | 229、233行 | VERIFICATION:37-39、211、213 | 継承保持。Phase01/02/04/06の人確認を自動GREENで解除しない |
| Phase06 low security OPEN2 | 233行 | VERIFICATION:200、SUMMARY:147 | 保持。Phase08の4 closed/open0を先行low2件のcloseに拡張していない |
| finalは文書状態のみ | 8、204、206、227、229、233-235行 | VERIFICATION:213、217 | 文書確定と人承認を混同していない |

235行の「今回の文書確定を止める未決・未解消の仮定…はない」は、233行の未分類2件を解消した記述とは判定しない。「文書確定を止める」という限定に加え、同段落でも分類不能flagを解消しないと明示しているためである。人待ちがない、または全受入済みという省略引用は不適切だが、本文全体にはその誤称はない。

## 指摘と結論

### 訂正要求

**なし。** 次の反証候補はいずれも、現入力により退けられた。

- 2か所以外の製品/依存/試験変更を保守として隠している：指定範囲の実diffは2か所のみ。
- runtimeが旧tracerのままでUnicode検出先へ接続していない：現targetは`test_exclude_parser`。
- 全試験結果・技術6/6を今回の再実行と誤称している：spine:233が既存記録と明示し、再実行を否定。
- 技術GREEN・UAT・finalで未分類/継承受入/low securityを解除している：spine:227-235に保持を明示。
- 両版成功を恒久互換性・他Python/OS保証に拡大している：spine:210、223が範囲外と明示。

### 確認範囲の限界

- Python/pytestの環境版はspineでは過去の観測seedであり、現在の環境を照会した結果ではない。今回、実行ファイルの版・公式サイト・外部文書は再確認していない。
- 既存Scratchの生ログ・XML・347 manifestは今回再解析していない。正式8run、3437/10、技術6/6、故障件数・復元件数は指定Phase08文書に基づく既存証拠である。
- aggregator/tokenizer/formatter内部を今回全面再検証したとはしない。指定CLIの実配線と指定試験の契約記述・アサーションを照合した。
- 残っている人判断・未分類・継承禁止条件・先行low securityは既存の受入境界であり、この整合レビューによる新規設計未決や解除には変換しない。

本レビューの作成対象は本ファイルのみ。spine、製品コード、依存、試験、Phase08記録、tracking、kanbanは変更していない。
