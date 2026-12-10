# Spec Delta

## MODIFIED Requirements

### Requirement: 両出力形式の順序と構造の維持
システムは選択した表示順をテキスト出力の行順と JSON 出力の配列要素順の両方へ適用しなければならない（SHALL）。テキストは `--word-first` 未指定時の回数・タブ・単語・改行を維持し、指定時だけ単語と回数の列位置を交換しなければならない（SHALL）。割合列がある場合は第3列のまま維持する。JSON の `word` と `count` を持つオブジェクトの配列と末尾改行という既存構造、および空結果の表現を変更してはならない（MUST NOT）。
出典：r-eb5d076e/FR-101、r-eb5d076e/FR-102、r-eb5d076e/FR-103、r-4fa701dc/FR-401、r-4fa701dc/FR-402、r-4fa701dc/FR-403

#### Scenario: テキストと JSON で同じ語と順序を得る
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 2 --sort word` をテキストと JSON の各形式で実行する
- **THEN** テキストは `2\tbeta\n3\tzebra\n`、JSON は `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]` と末尾改行を出力する

#### Scenario: 空結果の互換性
- **GIVEN** 入力ファイルが空である
- **WHEN** `--sort` 省略、`count`、`word` の各指定で各出力形式を実行する
- **THEN** テキストは空文字列、JSON は `[]\n` を出力し、いずれも終了コード0となる

#### Scenario: 単語先頭でも行順とJSONは維持する
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha` である
- **WHEN** `--word-first --top 2 --sort word` を両形式で実行する
- **THEN** テキストは `beta\t2\nzebra\t3\n`、JSONは `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]\n` と一致し、標準エラーなし・終了コード0となる

#### Scenario: 単語先頭でも空結果を維持する
- **WHEN** 空入力を `--word-first` と両形式、sort省略・count・word、percentありなしで実行する
- **THEN** テキストは空文字列、JSONは `[]\n`、標準エラーなし・終了コード0となる
