# Spec Delta

## MODIFIED Requirements

### Requirement: text に百分率列を追加する
text 形式で割合表示を指定したとき、`--word-first` 未指定なら各行を `回数\t単語\t百分率%\n`、指定時は `単語\t回数\t百分率%\n` としなければならない（SHALL）。百分率はASCIIの数字と小数点で小数点以下2桁を固定し、列名や集計行を追加してはならない（SHALL NOT）。既存の回数と正規化後の単語、並び順、百分率の値を維持する。
出典：r-bf01ce20/FR-101、r-4fa701dc/FR-402

#### Scenario: text の正確な表現
- **WHEN** `apple apple banana cherry` を `--percent --top 1`、形式省略または `--format text` で処理する
- **THEN** 標準出力は `2\tapple\t50.00%\n` と一致する

#### Scenario: 単一語の全体割合
- **WHEN** `apple apple` を `--percent --format text` で処理する
- **THEN** 標準出力は `2\tapple\t100.00%\n` と一致する

#### Scenario: 単語先頭時も割合は第3列
- **WHEN** `apple apple banana cherry` を `--word-first --percent --top 1`、形式省略または `--format text` で処理する
- **THEN** 標準出力は `apple\t2\t50.00%\n`、標準エラーなし・終了コード0となり、表示件数で割合を100に変えない

#### Scenario: 単語先頭の単一語
- **WHEN** `apple apple` を `--word-first --percent --format text` で処理する
- **THEN** 標準出力は `apple\t2\t100.00%\n`、標準エラーなし・終了コード0となる
