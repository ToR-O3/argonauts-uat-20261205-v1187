# 更新後 Technology Reality Lens — 独立検査

## 判定

**合格。現実性レンズで修正を要求する所見なし。**

対象：`_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md`。

公式 gate の technology reality lens（`bmad-architecture/customize.toml` の `finalize_reviewers` 第1項）に従い、採用済みの決定を現物コードまたは取得した公式文書に照合した。今回は当該レンズのみを担当し、spine・製品・依存宣言・memlog は編集していない。

## 上位所見

- Python **3.14.9** は今回の独立実行でも確認できた。`wordfreq 0.1.0` は `pyproject.toml:5-8` に一致する。Stack は観測 seed と明記されており、最新版・対応下限・将来互換性の保証に拡張されていない。
- 更新された負数形境界は、標準 argparse の既定挙動と同じだという仮定ではない。現物 parser の一時拡張では既定判定が `-1e3`・`-1_000`・`-0x5`・`-1.`・`-５` を受理したが、CLI parser 内の明示判定を試作すると AD-101 の境界を再現できた。版差を吸収するという決定には現実上の根拠がある。
- help のトークン内非分割は、textwrap の既定値では保証されないことを公式文書と実行環境の双方で確認した。CLI 所有 formatter の小規模試作は `COLUMNS=20/40/80` の全条件で2語例と等号形式例を保持した。新規外部依存は必要ない。
- `normalize_exclusions`・`exclude_counts` は追加予定 API、`--sort`・`--percent` は未導入の条件付き接合点として正しく区別されている。実装済み機能や今回の受入合格という虚偽の前提はない。

## 決定別の根拠

| 決定・領域 | 照合根拠 | 評価 |
| --- | --- | --- |
| パラダイム・親 AD-1〜AD-4 | `wordfreq/__main__.py:5-31`、各葉モジュール、親 spine の AD-1〜AD-4 | CLI が配線、葉が取得・正規化・集計・整形を所有する既存構造と整合する。入力読取り・単一同期呼出し・永続化なしという境界も現物で裏付く。 |
| AD-101：append・省略・引数エラー | `wordfreq/__main__.py:11-28`、公式 argparse、現物 `build_parser()` のメモリ上一時拡張 | `append/default=[]/metavar=WORD` と `--e/--ex`、既存 `--t/--f` の併用を実行確認。解析と top 検証を入力取得前に置く判断は現物どおり。負数形の明示判定も下記の試作で成立を確認した。 |
| AD-101：help 非分割 | 公式 textwrap、実行環境の `TextWrapper`、CLI formatter 試作 | `break_long_words=True` と `break_on_hyphens=True` が既定。両方を False とした `_split_lines` の試作で、指定された全幅の例を保持できた。既定任せにしない判断は妥当。 |
| AD-102 | `wordfreq/tokenizer.py:6-18`、casefold と Unicode 境界の実測 | 本文は `\\w+` 抽出後に casefold。指定値全体を casefold して frozenset にする追加契約は既存処理と両立し、追加正規化・trim・分割を要求しない。 |
| AD-103 | `wordfreq/aggregator.py:6-13`、`wordfreq/formatters.py:5-13`、非破壊 Counter 試作 | Counter の除外を上位選択前に接続できる。元 Counter を保持した補充と同数順位を実測。空 text・JSON は既存 formatter 自身が保証する。 |
| AD-104 | 現物 CLI、親 AD-2、PRD FR-103・RULE-102、差分仕様の条件付き要求 | 存在しないオプションを前提にしない。割合の分母は仕様上の要求であり、外部ライブラリの能力を未確認で主張するものではない。sort 導入時の親承認も明示される。 |
| Stack・Structural Seed・Deferred | `pyproject.toml`、`wordfreq/sources.py:17-22`、全モジュールの import と処理 | 標準ライブラリのみ、実行依存追加なし。UTF-8 読取りと取得／復号失敗の `InputError` 化は現物どおり。配布、全対応環境、大容量、出力失敗を未検証の保証にしていない。 |

要求照合として、親 spine、確定 PRD、`openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` も読んだ。将来機能の分母・表示順・分母0、今回の負数境界・help 幅条件は、これらからの契約を明示したものだった。

## 今回の独立実行

実行コマンド：

```text
PYTHONDONTWRITEBYTECODE=1 python3 <profile scratch>/reality_update_probe.py
```

製品ファイルを変更せず、現物 parser に `--exclude` をメモリ上で追加した。負数の明示判定の試作では parser の `_negative_number_matcher` を指定正規表現の終端固定版に差し替えた。これは現環境での成立性確認であり、非公開属性の永続利用や他版互換性を推奨・保証するものではない。spine は具体的な非公開 API の採用を拘束していない。

実際の出力の要点：

```text
runtime 3.14.9 (main, Oct 21 2026, 17:48:02) [Clang 23.1.3 ]
defaults True True
help width 20 PASS
help width 40 PASS
help width 80 PASS
normalization nonmutation ranking empty output PASS
```

負数形の結果：

| 値 | 既定 parser | CLI 内明示判定の試作 | 等号形式（両 parser） |
| --- | --- | --- | --- |
| `-5`, `-0`, `-12`, `-.5`, `-0.5` | 受理 | 受理 | 受理 |
| `-1e3`, `-1_000`, `-0x5`, `-1.`, `-５` | 受理 | 終了2 | 受理 |
| `-inf` | 終了2 | 終了2 | 受理 |

追加アサーション：

- `--e APPLE --ex pear --t 1 --f json` は解析でき、除外値は指定順に保持される。
- `iter_tokens('Straße cafe\u0301 café')` は `['strasse', 'cafe', 'café']`。NFD と NFC の追加同一化はしない。
- `a a a b b c c d` を集計し `A/a` を casefold 集合で除外した後の上位2語は `[('b', 2), ('c', 2)]`。元 Counter の `a` は3のまま。
- `format_text([]) == ''`、`format_json([]) == '[]\n'`。

プローブは終了コード0で完了した。後続完成 CLI の受入試験ではなく、今回更新された技術選択が実現できることを確認した結果である。既存テスト全体の再実行は行っていない。

## 公式文書の取得と版の扱い

今回取得した URL：

- https://docs.python.org/3.14/library/argparse.html — 返却表題は Python **3.14.10 documentation**。基本 CLI 用途、ArgumentParser、add_argument、parse_args、help・エラー生成、`allow_abbrev=True` を確認。
- https://docs.python.org/3.14/library/textwrap.html — 返却表題は Python **3.14.3 documentation**。取得本文の `wrap` / `fill` シグネチャで両 break フラグの既定 True を確認。
- https://docs.python.org/3.14/library/stdtypes.html#str.casefold — 返却表題は Python **3.14.10 documentation**。取得抜粋は組込み型文書の先頭であり、casefold 節全文の読了とは扱わない。重要な casefold の用途・Unicode 境界は現物実装と今回の実測を根拠にした。
- https://docs.python.org/3/library/textwrap.html — 返却表題は Python **3.15.2 documentation**。同じ既定値を確認。

これらはツールが返した文書表題であり、公開最新版の独立な証明ではない。`/3.14` でも実行版の patch と同一ではなく、`/3` は今回の取得で3.15追従だった。spine は実測版と文書追従先を区別しているため、未検証の最新版を拘束したり、全 Python 版への適合を実証済みとしたりしていない。実行環境についての判断は **Python 3.14.9** の実測を優先した。

## 所見と限界

修正要求はない。追加 API と help 全文の実装、完成 CLI の全境界試験、将来の割合書式・データ受渡しは後続工程であり、今回の合格には含めない。技術の存在・用途、既存製品との接続、版の扱いについて、未検証の仮定を既成事実として拘束する記述は見つからなかった。

プローブにツール失敗はなかった。作成物は本レビューと profile scratch のプローブのみである。
