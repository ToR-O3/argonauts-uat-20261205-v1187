# 最大出現回数 — 製品spineと実体の照合レビュー

## 最終判定

**整合。更新後の製品spineに必須修正なし。**

指定された現行コード・試験・Phase09記録と照合した範囲で、最大回数の実装との実質的乖離、現時点の人受入の誤称、本更新自身による試験・証拠取得の誤称は認めなかった。これは文書の実体整合についての判定であり、製品の人受入、要件完了、分類不能flagの解消、禁止条件の確認完了、利用者成果の実証を意味しない。

## 対象・方法・制約

- 対象：`_bmad-output/product/architecture-product/architecture-product.md`（以下「製品spine」）。
- 実装入力：`wordfreq/` の全6 Python source、`tests/test_aggregator.py`、`tests/test_cli.py`、`pyproject.toml`。
- 記録入力：Phase09の `09-CONTEXT.md`、`09-03-SUMMARY.md`、`09-VERIFICATION.md`、`09-UAT.md`。
- 実体への反証と境界経路の追跡を実施。編集・構成の改善提案ではなく、実装契約・受入境界・証拠の帰属を照合した。必須修正を根拠なく増やしていない。
- `uv`、全suite再実行、変異試験再実行、Kanban lifecycle操作は実施していない。既存の受入・flags・入力文書は変更していない。
- 今回の新規実行は後述のaggregator対象試験だけ。Phase09の保存済み実行原本を今回再監査したとは主張しない。過去の全suite・両版実行・故障検出の数値は、指定記録の記載と製品spineの採録内容の一致を確認したもの。
- スキルのcustomization解決用`uv`コマンドはユーザーの禁止に従って実行せず、既定設定を直接参照した。

## 1. 実コードとの照合

| 確認項目 | 製品spine | 実体・記録の根拠 | 判定 |
| --- | --- | --- | --- |
| 責務・依存方向 | AD-1、AD-4、依存図 | `wordfreq/__main__.py:7-10,124-153` が配線・出力・終了を所有。aggregator、tokenizer、formatters、sourcesからCLIへの依存や葉同士の製品module依存なし | 一致 |
| 公開上限API | AD-11 | `wordfreq/aggregator.py:26-29` は `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]`。`None` または `count <= maximum` で新Counterを生成 | 一致 |
| 非破壊・空・独立コピー | AD-11 | 同内包表記は入力を更新しない。`tests/test_aggregator.py:10-32` が包含境界、巨大整数、None、空、別identity、結果変更後の入力不変を検査 | 一致 |
| casefold・合算後の判定 | AD-2、AD-11 | `tokenizer.py:19-23` → `aggregator.py:6-8` → `__main__.py:141-146`。`tests/test_cli.py:186-198` にApple/appleの合算後上限の固定例 | 一致 |
| 指定語除外と値正規化 | AD-5、AD-10、AD-11 | `tokenizer.py:9-11` は値全体casefoldのみ。`aggregator.py:11-13` は完全一致の非破壊除外。`__main__.py:135,141-145` は除外後に分母・回数選別へ接続 | 一致 |
| 上限を含む処理順 | AD-1、AD-5、AD-8〜11、Structural Seed | `__main__.py:141-151` は計数→除外→割合時のみ総数→min-count→max-count→min-length→頻度top→word時のみ表示整列→共通formatter | 一致 |
| 呼出し順とCounter identityの試験 | 末尾の最大回数整合段落 | `tests/test_cli.py:317-419` が省略/明示上限、両形式、割合有無、先行結果のidentity、新Counter、総数7、formatter一度を検査。既存pipeline試験にもmax段階が含まれる | 一致 |
| 頻度topと表示順の分離 | AD-2、AD-7、AD-11 | `aggregator.py:37-39` は頻度降順・同頻度語順。`__main__.py:147-149` は選択後だけword整列。`tests/test_cli.py:238-242` にtop前上限とtop後表示順の固定例 | 一致 |
| 割合分母 | AD-5、AD-6、AD-11 | `__main__.py:142-145` は除外後・全選別前総数。`formatters.py:5-10,13-29` は別引数と整数half-up。`tests/test_cli.py:246-250` が33.33/28.57の固定値を保持 | 一致 |
| 上下限逆転 | AD-11 | 引数の大小比較によるエラー化・補正・早期空returnなし。`__main__.py:137` で読込み後に通常選別。`tests/test_cli.py:267-274,298-313` が読込みと入力失敗の優先を検査 | 一致 |
| 空出力・割合ありの空 | AD-10、AD-11 | `formatters.py:13-29` の空反復は除算なし。textは空、JSONは `[]\n`。`tests/test_cli.py:278-293` が両形式・割合有無・空の各理由を検査 | 一致 |
| 入力失敗 | AD-3、AD-11 | `sources.py:17-22` は取得・復号失敗をInputError化。`__main__.py:136-140` はstderr通知・終了1。上限逆転でも取得を迂回しない | 一致 |
| 標準ライブラリ・依存不追加 | Stack、AD-4 | `pyproject.toml:1-14` はsetuptools既存宣言、version 0.1.0、runtime dependencies空、devは版未固定pytest。製品sourceも標準ライブラリのみ | 一致 |

AD-11はCLI検証済みの正回数Counter・上限を事前条件としている。helper単体の不正入力防御、stdout書込み失敗、大容量性能、全Python/OSの保証を新しい不足として要求しない。これらは指定されたCONTEXTの境界と製品spineのDeferredに明示されている。

## 2. CLI契約とCONTEXT D-01〜19の照合

| 決定 | 現行実体 | 製品spineへの反映 |
| --- | --- | --- |
| D-01、D-11：包含上限・None・実回数保持・新Counter | `aggregator.py:26-29`、`__main__.py:99,145` | AD-11に一致 |
| D-02：完全名・等号のみ、既存省略形は維持 | `__main__.py:71-73` がmin-count/min-length/max-countだけ候補から除外。`tests/test_cli.py:502-504` が上限の非完全prefixを両形式で拒否 | Deferred「最大回数の下位契約」に一致 |
| D-03：ASCII全体一致、先頭ゼロ、整数変換桁数制限非解除 | `__main__.py:20-27`、`tests/test_cli.py:441-474,479-481,495-501` | 同Deferredに一致。有限上限を追加していない |
| D-04：全出現解析・最後のみ範囲検査 | parserのtype処理後、`__main__.py:133-134` が採用値を検査。`tests/test_cli.py:482-484,506-511` が重複と途中失敗を検査 | 同Deferredに一致 |
| D-05：解析→top→min-count→min-length→max-count→入力 | `__main__.py:126-137`、`tests/test_cli.py:422-438,517-530` | 同Deferredに一致。単一診断・未読・終了2の試験がある |
| D-06、D-07：全条件・逆転は有効入力後に空・top10・選択後sort | `__main__.py:79,137-151`、composition/pipeline/input_errors | AD-1、AD-7〜11と図に一致 |
| D-08、D-09：分母・両形式・空・取得失敗 | 上記の分母・空・入力失敗の実経路 | AD-3、AD-5、AD-6、AD-11に一致 |
| D-10：入力不要helpと説明要素 | `__main__.py:98-102`、`tests/test_cli.py:201-225` は当該説明欄と幅20/40/80・未読を検査 | Deferredに一致。読み手の理解までは主張しない |
| D-12：CLI所有・formatter契約維持 | `__main__.py:150-152`、`formatters.py:13,23`、pipelineの選択formatter監視 | AD-1、AD-5、AD-11に一致 |
| D-13、D-14：実CLI・固定値・互換・7故障 | `tests/test_cli.py:14-530`、SUMMARYの全33対応表と故障表 | 下位試験契約として保持。今回の再実行や人受入へ読み替えていない |
| D-15〜18：固定受入例 | tracer、compatibility固定値、composition S21/S23/S24/S25/S27/S28 | 上位の処理順・分母と矛盾なし |
| D-19：x x yの単独JSON例 | `tests/test_cli.py:253,264-266` の `composition[D-19-json]` が厳密な1行、stderr空、終了0を検査 | Deferredに明示。33Scenarioへの水増しなし |

CONTEXT冒頭の「本工程では計画だけ」と旧差分仕様参照は作成時点の記録である。製品spine:66,233はその来歴と現行実装・採用仕様を区別しており、今の製品を未実装と誤称していない。

## 3. 試験証拠の帰属・数値・限界

- 製品spine:256の「両指定Python各4265 passed・10 subtests」は、`09-03-SUMMARY.md:118-119` および `09-VERIFICATION.md:191-198` のwave3保存実行記録と一致する。
- 同段落の「技術truth15/15」は `09-VERIFICATION.md:86-87,107-125` と一致する。T15は区別を記録する文書上のtruthであり、人受入完了ではないという元記録の限定を保持している。
- 独立VERIFICATION自身の新規全suite実行はPython3.12の1回（同:167-183）。3.14は保存原本の独立検査と明示されている（同:198）。製品spineは両版を同verifierの新規実行とは述べず、「既存実行記録」とし、本更新自身の全suite再実行ではないと明記している。
- 全33ScenarioはSUMMARY:155-195とVERIFICATION:206-227に対応表があり、現行試験のtarget/paramと照合できる。D-19は別枠。今回このレビューで保存JUnitを再解析して33件の実行を独立認証したわけではない。
- 7故障は `tests/test_cli.py:145-179` のM1〜M7と一致する。harness:89-142は隔離コピー、anchor一意性、構文検査、子終了1・指定targetのAssertionError、error/skipなし、同command/node集合で復元成功、実source不変を要求する。記録上の初期harness不備はSUMMARY:201-204に残されており、製品spineはそれを検出成功として採録していない。
- 省略互換は固定tracked commitの6sourceを旧版として取得するfixture（tests:14-29）と、旧新の同一argv/Pythonによる比較（同:56-86）。引数失敗時は新しいusageだけを除き最終診断を比較するため、製品spineの「追加help/usage以外」という限定と整合する。
- StackのPython/pytest版は指定された過去記録の観測値であり、今回の全対応版確認ではない。公式文書の存在を今回このレビューで再web確認したとも主張しない。

## 4. 人受入・flags・旧記録の状態表示

**既存状態の差異はあるが、更新後製品spineはその差異を隠さず、受入を誤称していない。**

| 入力記録の表示 | 原文の限定・製品spineの扱い | 判定 |
| --- | --- | --- |
| VERIFICATION frontmatter `status: passed`、技術15/15 | 本文:86,291-299は `human_needed`、人確認7項目は未確認。製品spine:256が本文と未解除状態を明示 | 旧表示を承認に読み替えていない |
| UAT `status: complete`、7件 `pass`、pending0 | UAT:15のマージ時確認案内と:58の引継ぎ・回答代行/受入完了なしを併記。製品spine:256はpass/completeを現在の承認ではなく引継ぎとして扱う | 人受入の誤称なし |
| REQ-19/20/21の分類不能 | VERIFICATION:43-46、SUMMARY:214の `unclassified/unresolved`、null、flaggedを製品spine:256が維持 | 解除なし |
| descriptor-less禁止条件 | VERIFICATION:47-52,282の `unverified / flagged=true / verification=null` を維持 | 非権威的LLM所見で解除していない |
| 先行Phase01/02/04/06/07/08とPhase06 low security OPEN2 | VERIFICATION:78-81,295、SUMMARY:214の継承を製品spine:256,260が保持 | 先行受入を閉じていない |
| 製品spine自体の `status: final` | :225,227,252,254,256,260,262で文書確定と人受入を分離 | finalを製品承認の代用品にしていない |

人確認7項目の内訳（help、通知、未分類3件、禁止1件、先行引継ぎ）は元VERIFICATIONの構造と一致する。「今回の文書確定を止める未決なし」（製品spine:262）は、上記の受入保留を明示した文脈で設計方針の新規未決がないという意味であり、既存の未分類・未確認を解消した宣言とは読まない。

## 5. 今回の実行確認

実行コマンド：

```text
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -B -m pytest -q -p no:cacheprovider tests/test_aggregator.py
```

実際のtool出力：

```text
10 passed, 4 subtests passed in 0.09s
exit_code: 0
```

これはaggregator単体の現行対象試験の成功だけであり、CLI全体・両版・全4265件・7故障の新規検証を意味しない。bytecodeとpytest cacheの書込みは無効化した。追加の環境確認用`python3 -c`は実行承認ポリシーによりブロックされたため、環境版確認の成功として数えていない。設定変更や承認回避は行っていない。

## 必須修正

**なし。**

- 実コードとの実質的乖離：必須修正なし。
- 現在の人受入・成果・分類解除の誤称：必須修正なし。
- 本更新の証拠・試験実行の誤称：必須修正なし。

旧VERIFICATIONのfrontmatterと本文、UATの機械的pass/completeと引継ぎの差異を今回の許可外編集対象へ広げない。人の明示確認がない状態は引き続き未解除とする。
