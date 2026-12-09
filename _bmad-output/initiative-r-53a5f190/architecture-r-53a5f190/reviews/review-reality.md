# Reviewer Gate — reality

## 判定

**PASS（設計の現実根拠について修正必須の指摘なし）。** AD-401〜403の決定は、現行コード・既存試験・今回の仕様差分、または公式Python文書で裏付けられる。実測Python 3.14.9と公式文書の表示版3.14.11の混同はない。これは設計レビューの判定であり、未実装のreverse機能の合格や既存全試験の再実行成功を意味しない。

## 対象・適用したlens

- 対象：`architecture-r-53a5f190.md` 全文、同階層 `.memlog.md` 全文。
- `bmad-architecture` の `references/reviewer-gate.md` と、公式resolverで取得した `workflow.finalize_reviewers` の第1項を適用。
- lens：確定した各決定がwebまたは既存プロジェクトの事実で確認されているか。named technologyの存在・版・用途を検査し、学習知識だけの断言を探す。
- brownfieldのためstarterの現行既定値検査は非該当。rubric/adversaryは他の独立レビューの責務とし、本報告では代行しない。
- 製品コード・spine・memlogは変更していない。

## 重要確認事項

### 1. 文書表示版とランタイムの区別は正しい

**箇所：** spine Stack（83〜90行）、memlog version（26〜27行）。

- `python3 --version` の再実測は `Python 3.14.9`。
- `pyproject.toml:5-11` は製品 `wordfreq` 版 `0.1.0`、実行依存 `[]`、開発用optional dependency `pytest`。
- `python3 -m pytest --version` は `No module named pytest`。spineはpytestの現行実測版を捏造せず、後続工程で実行環境の再確認を要求している。
- 下記公式2ページをcurlで直接取得し、どちらもHTML titleの `Python 3.14.11 documentation` を確認した。spineはこれを最新版ランタイム採用や対応版保証とは扱っていない。

**処置：** 現状維持。実装時にpytestを用意することは必要だが、未導入の事実は既に明記されており新規の設計欠陥ではない。

### 2. parserの局所拡張は実在コードに接続されている。ただし公開APIだけの保証ではない

**箇所：** AD-402、memlog decision（24行）。

- `wordfreq/__main__.py:38-89` に `WordfreqParser` が存在し、`_get_option_tuples` による特定オプションの省略形除外と、`_parse_optional` の除外値・最大長負数の局所分類が実装済み。
- 同ファイル138〜142行の既存 `--percent` は `action="store_true", default=False`。同じ機構でreverseを冪等な有効化フラグにする判断は、既存実装と公式argparse文書の双方に根拠がある。
- 公式argparse文書は `store_true` がTrueを格納し既定Falseであること、および `allow_abbrev` が通常Trueであることを説明している。全体の省略形を無効にせず局所的に拒否する判断は既存文法の保持に適合する。
- 既存CLIへの実行確認では、`--rev --help` はhelp表示、`--rev --sort bad` はsortの選択肢エラー、`unused --rev --top 0` は未認識 `--rev` の診断となった。これは新機能の試験ではなく既存のunknown/help/choices/下限検査の接続確認である。
- private hookの版をまたぐ安定性は公開文書だけでは保証できない。しかしspine Deferred（127行）は全Python版保証を明確に除外し、AD-403は今回必要な解析順の試験を要求している。この境界は適切。

**処置：** 現状維持。実装後にAD-403の解析順・値境界の固定期待値試験を実行する。現時点でreverse登録済みとは扱わない。

### 3. 最終反転と互換試験の設計は現行データ境界に適合する

**箇所：** AD-401・AD-403、memlog decision（23・25行）。

- `__main__.py:159-176` に除外後総数→回数上下限→長さ上下限→top→任意wordソート→formatterの既存経路がある。最終反転をsort後・形式分岐前に追加する位置は実在する。
- `aggregator.py:43-45` のtopは `list[tuple[str,int]]` を返し、頻度降順・同頻度語昇順。反転対象をこの選択後の列に限定すれば、選択集合を変える必要がない。
- `formatters.py:13-29` はpairsを受取順にtext行・JSON配列へ変換し、`total_count` はkeyword-only。割合helper（5〜10行）は語順に依存しない整数half-up計算である。
- 公式 `reversed` は逆順iteratorを返す。したがって新listの生成が必要というAD-401の契約は正しく、iteratorをそのまま共通list境界に置き換える断言はしていない。具体的構文の選定はDeferredであり、追加ライブラリの必要性はない。
- `tests/test_cli.py:14-29` に固定旧コミットから六つの製品ソースを復元する既存fixture、66〜117行に互換比較、87〜109行に幅20/40/80のhelpブロック正規化比較がある。AD-403の局所的なreverseブロック除外方針は、この実在する試験構造に直接接続する。
- 同試験120〜189行は変異試験でbaseline/fault/restored、同一node、AssertionError、skip/errorなしを検査する。これらを弱化しないという決定にも実在する対象がある。

**処置：** 現状維持。reverse用の変更直前基準の固定と追加Scenario試験は将来の実装義務であり、既に完成した証拠とは数えない。

## 決定・継承事項の根拠対応表

| 決定・記述 | 照合した事実 | 結果 |
| --- | --- | --- |
| paradigm・依存方向・CLI単独配線 | 全 `wordfreq/*.py` のimportsとCLI main | 整合。葉同士の製品依存なし |
| 親AD-1〜4の責務・エラー・状態境界 | 親spine AD-1〜4、`sources.py:13-22`、CLI main | 整合。UTF-8読取とInputError捕捉を確認 |
| 親AD-5〜6の分母・共通割合 | 親spine AD-5〜6、CLI 165〜176行、formatters全体 | 整合 |
| 親AD-7〜12のsort・非破壊選別・上限None | 親spine AD-7〜12、aggregator全体、tokenizer全体、CLI main | 整合 |
| 親の逆順Deferredから今回の追加対象への接続 | 親AD-2/7、今回のOpenSpec差分6・20・44〜102行 | 既存動作の保持と指定時のみの拡張として明示。既存実装済みの主張ではない |
| AD-401 | 実在するtop→sort→formatter接続、公式reversed | 根拠あり |
| AD-402 | 実在する局所parser拡張、公式store_true/allow_abbrev、既存CLI実行 | 根拠あり。新機能の全条件実行は後続 |
| AD-403 | 実在する固定旧版fixture、help比較、変異証拠検査 | 根拠あり。追加試験自体は未実装 |
| 新依存・基盤を追加しない | pyprojectの空runtime依存、標準ライブラリimports、sourcesのローカル入力 | 整合 |
| 配布・全OS/Python・性能を保証しない | DeferredとStructural Seedの明記 | 未測定の保証への拡張なし |

## web参照と取得上の注意

1. <https://docs.python.org/3.14/library/argparse.html> — 直接取得HTMLで3.14.11を確認。`#action` のstore_true/store_false説明、`#allow-abbrev`、引数・エラー説明を参照。
2. <https://docs.python.org/3.14/builtins/functions.html#reversed> — 直接取得HTMLで3.14.11と `id="reversed"` の逆順iterator/sequence protocol説明を確認。

初回のweb抽出ツールは両ページを3.14.10のタイトルで返し、builtins本文もreversed以前で打ち切られた。抽出結果だけを最新の事実とみなさず、curl直接取得へ切り替えたところ、依頼文と対象文書の3.14.11を再確認できた。したがって3.14.10との差は対象文書の誤記とは認定しない。

## 検証の限界・引継ぎ

- pytest未導入なので既存pytest一式は実行していない。AD-403は試験方針として現実的であると判定したのであり、既存全試験GREENの認定ではない。
- memlog末尾の「入力照合3件PASS」「解析8条件終了0」は本reviewer自身が全件再実行した記録ではない。本報告の根拠は上記の独立読取り・公式取得・限定CLI確認とし、そのeventを包括的な実証として流用しない。
- Pythonの短いインライン検査コマンドはheadless approval policyにより実行前にブロックされた。承認設定は変更せず、許可された `--version`、`-m`、curl、コード読取りで確認した。ブロックされた処理の出力を推定していない。
- 完全なreverse受入証拠、対応Python版の追加保証、親文書採録は今回の判定外。spine自体もこれらを完了扱いしていない。

## 修正指摘

**なし。** 未確認技術の採用、存在しないAPIへの依存、最新文書版と実測ランタイム版の混同、旧pytest版の無根拠な転記は認められなかった。
