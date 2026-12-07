# Reality / Version Lens — 試験互換性保守の製品骨格レビュー

## 判定

**PASS — Reality/version lens の重大・高優先度の修正要求なし。** 技術選択は既存実装または公式資料へ接続され、観測版・公式文書の表示版・保守対象の実行条件が区別されている。今回の文書更新を全試験の再実行、最新版への更新、人の受入、他環境への全面保証とは称していない。

対象: `_bmad-output/product/architecture-product/architecture-product.md`。公式 `bmad-architecture` と `references/reviewer-gate.md` の必須 reality lens を独立contextで実施。brownfieldとして文書の宣言だけでなく製品コード、試験、依存宣言、memlog、Phase08記録を突き合わせた。製品骨格や元の証拠は変更していない。

## 重大指摘

なし。中・低優先度を含め、本lensからの必須修正要求もなし。

## 重点確認結果

### 1. 観測版と現行公式文書・最新版採用の区別: 適合

- 製品骨格131〜148行は Stack を観測seedと明記し、対応下限・更新方針ではないと限定している。
- Python 3.12.15 / pytest 9.0.3 と Python 3.14.9 / pytest 9.2.0 は、`08-BASELINE.md:18–30` と既存の `312-environment.json` / `314-environment.json` の実行ファイル・import元・版に一致する。本レビューでも両JSONを直接読んだ。
- 公式文書の表示版3.12.16・3.14.10は親が確認済みの値として提供され、骨格は実行版との違いを明記している。本レビューでは版別argparseページの存在と内容を独立取得し、3.14の標準型・collections・組込み関数・jsonページが返すタイトルの3.14.10も確認した。argparse抽出本文だけから3.12のpatch版表示を独立再証明したとはしない。
- `wordfreq 0.1.0`、runtime `dependencies=[]`、開発用の版未固定 `pytest`、ビルドの `setuptools>=61` / `setuptools.build_meta` は `pyproject.toml:1–14` に一致する。ここでの61は既存の下限宣言であり、インストール済み版や最新安定版と取り違えていない。setuptools公式のbuild backend資料でも用途を確認したが、ビルド・インストール互換性試験を実施した意味ではない。
- `/3` や pytest `/stable` の追従先は実行環境の版と同一扱いしていない。公式latestのsetuptoolsページの表示版も本製品への採用版として持ち込んでいない。

### 2. 全コミット済み決定の現実照合: 適合

設計上の境界選択はライブラリ公式が承認するものではなく、brownfieldコード・既決契約との適合で検査した。APIの存在・意味は公式資料、契約の具体的配線はコードを根拠とする。

| 決定 | 現実照合の根拠 | 結果 |
| --- | --- | --- |
| AD-1 配線と責務 | `wordfreq/__main__.py:7–10,109–135` の一方向importと処理順、各葉moduleの実装 | CLIが配線と副作用を所有。葉からCLIへの依存なし。 |
| AD-2 キー・順位・共通pairs | `tokenizer.py:6–23`、`aggregator.py:6–8,31–33`、`__main__.py:129–133`、両formatter | casefold、頻度降順と語の昇順、選択後の表示整列が実装済み。追加Unicode正規化やformatterの再ソートなし。 |
| AD-3 入力失敗 | `sources.py:17–22`、`__main__.py:119–123` | UTF-8読込み、取得/復号例外の変換、stderrと終了をCLIが所有。出力書込み失敗まで保証を拡張していない。 |
| AD-4 実行と状態 | `wordfreq/` の全ソース、`pyproject.toml` | 一呼出し内のローカル同期処理。外部DB、通信、共有cache、サービス依存を追加していない。 |
| AD-5 総数の別渡し | `aggregator.py:11–18`、`__main__.py:124–133`、formatterのkeyword-only引数 | 除外後、両下限/top前の総数。一度の計数から共通pairsと別の総数を渡す。 |
| AD-6 共通百分率 | `formatters.py:5–10,13–29`、公式divmod/json | 整数の商余りを使う単一helper、half-up、両形式で共通文字列。空pairsではhelperを呼ばない。 |
| AD-7 top後の表示順 | `__main__.py:129–133`、公式sorted/argparse | top後に新列へword順整列。formatterやtop APIにsort責務を移していない。 |
| AD-8 非破壊の回数選別 | `aggregator.py:21–23`、`__main__.py:114–115,127–129`、公式Counter | 検証済み下限で新Counterを生成。元の回数・総数を破壊しない。 |
| AD-9 正規化後の長さ | `aggregator.py:26–28`、`__main__.py:61–63,116–117,128` | casefold後の文字列lenで選別。完全名限定の既決例外を現コードに合わせて保持。 |
| AD-10 値全体の除外 | `tokenizer.py:9–11`、`aggregator.py:11–13`、`__main__.py:118,124–128` | trim・分割・NFCなしのcasefold集合と完全一致による新Counter。除外後分母と後続順序が整合。 |

`.memlog.md:10–14,20–22,29–30,33–34,38–39,42–43,46–48` には各決定、観測版、公式資料の確認履歴がある。今回のr-90a78ef7で新しい製品ADやstarterを追加せず、既存AD-1〜10の現状を採録する判断はコード規模と変更範囲に適合する。外部サービスの比較や最新starter選定がないことをgreenfieldの研究不足とは扱わない。

### 3. 保守範囲と実装: 適合

- 骨格210行の二つの変更は現コードに一致する。`tests/test_cli.py:542–544` は `--min-length -10` と既存の `--top -５`、718〜720行は runtime→`test_exclude_parser` と既存global/help targetを保持する。
- `tests/test_cli.py:721–736` は `sys.executable` で同版の子を起動し、故障終了1・failureあり/errorなし・AssertionError・復元終了0を検査する。pytest不在や起動errorを故障検出成功へ変換していない。
- `WordfreqParser` は `_parse_optional`、`_parse_known_args` 等の内部hookを使う。公式argparseの存在確認だけではこれらの恒久安定性を保証できないが、骨格は保証していない。保守feature AD-201〜204、指定版での故障・復元記録、環境変更時の再確認、他Python/OS/CIの適用除外へ正しく限定している。
- 製品から試験記録への依存はない。JUnitの生成は既存試験harness、失敗名を網羅照合する責任は試験外検証という所有区分も保たれている。

### 4. 既存の実行証拠と今回の再実行の区別: 適合

- 骨格233行は両版各対象6件、全3437 passed・10 subtests、差集合なしを「既存の実行記録」と明記し、本更新自身の全suite再実行とは呼ばない。
- `08-01-SUMMARY.md:90–114` と `08-ACCEPTANCE.md:23–60` は版別の正式run、補助literal commandの成功、採取設定起因の初回15失敗を分離している。環境障害をknown-sixや製品回帰へ混ぜていない。
- `08-VERIFICATION.md:107–158` は独立検証者が新規に実行した名前付き境界/変異試験と、既存の全suite証拠の照合を区別し、full suiteを再実行していないと明記する。
- runtimeの指定Unicode3名とglobalの全角top診断不一致、復元結果の意味を骨格が保持している。3.14のruntime故障には他の失敗もあるが、指定3名の代用として扱っていない。
- 本レビューは上記文書とコード・既存環境JSONの読取り、および公式資料取得による独立検査である。pytest、uv、install、全suite、変異試験、元のmanifest検算を今回実行したとは主張しない。既存JUnit原本すべてを本lensで再解析したわけでもない。

### 5. 全面保証と人の受入への誤変換: なし

骨格210・223・227〜235行は、他Python/OS・将来互換・性能・配布の未保証、REQ-17/18の未分類flag、先行人確認、禁止条件、Phase06 low security OPEN2を保持する。Phase08本文の `human_needed` を優先し、frontmatter passed、UAT pass/complete、文書final、技術truth6/6を人の承認や利用者成果へ変換していない。235行の「文書確定を止める未決なし」は、同段落および233行で既存の未分類・人受入待ちを解除しないと明示されており、新しい設計方針の未決と区別できる。

## 独立取得した公式資料

以下は存在と本件での用途をweb取得で確認した。追従文書の取得を実環境への更新・同版再実行の証拠とはしない。

- Python 3.12 argparse: https://docs.python.org/3.12/library/argparse.html
- Python 3.14 argparse: https://docs.python.org/3.14/library/argparse.html
- Python 3.14 casefold: https://docs.python.org/3.14/library/stdtypes.html#str.casefold （取得時はbuiltins配下へ転送）
- Python 3.14 Counter: https://docs.python.org/3.14/library/collections.html#collections.Counter
- Python 3.14 divmod / sorted: https://docs.python.org/3.14/library/functions.html （取得時はbuiltins配下へ転送）
- Python 3.14 json: https://docs.python.org/3.14/library/json.html#json.dumps
- pytest 出力/JUnit: https://docs.pytest.org/en/stable/how-to/output.html
- setuptools build backend: https://setuptools.pypa.io/en/latest/build_meta.html

## 操作境界

書込みはこのレビューだけ。元spine、memlog、コード、試験、依存宣言、Phase08証拠を変更していない。uv/pytest/install、kanban遷移、commitは行っていない。公式gateのlint実行や他lensの結論を代行せず、本結果は指定されたReality/version lensの判定に限る。
