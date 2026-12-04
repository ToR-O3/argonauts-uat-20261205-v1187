# result-ordering Specification

## Purpose

ローカルのテキストを調べる CLI 利用者が、頻度で選んだ同じ上位結果を頻度順または単語順で確認できるようにする。選択される語と回数、既存のテキスト・JSON 出力構造を保ったまま、表示順だけを選択できる契約を定める。

## Requirements

### Requirement: 既定と count の表示順
システムは `--sort` 省略時および `--sort count` 指定時、従来と同じ頻度降順・同頻度なら casefold 後の単語の Unicode 符号位置の昇順で結果を出力しなければならない（SHALL）。同じ入力と他の引数に対し、選択される語、回数、出力形式、終了動作を変更してはならない（MUST NOT）。
出典：r-eb5d076e/FR-101

#### Scenario: 既定値と明示 count の一致
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha alpha` である
- **WHEN** `--top 3` を指定し、`--sort` 省略と `--sort count` のそれぞれで実行する
- **THEN** 両者とも `(zebra,3),(alpha,2),(beta,2)` の順で成功終了し、同じ出力形式では従来と同じ出力を得る

### Requirement: 選択済み結果の単語順表示
システムは `--sort word` 指定時、上位選択済みの単語と回数の組だけを、casefold 後の単語の Unicode 符号位置の昇順に並べなければならない（SHALL）。ロケール照合、追加の Unicode 正規化、逆順を適用してはならない（MUST NOT）。
出典：r-eb5d076e/FR-102

#### Scenario: 選択済みの語を昇順表示
- **GIVEN** 入力が `Zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 3 --sort word` で実行する
- **THEN** `(alpha,1),(beta,2),(zebra,3)` の順で表示し、語と回数を維持する

#### Scenario: 非 ASCII 文字も符号位置順に並ぶ
- **GIVEN** 入力が `éclair zebra ångström Alpha` である
- **WHEN** `--sort word` で実行する
- **THEN** `alpha,zebra,ångström,éclair` の順で各回数1を表示し、ロケールに基づく並べ替えを行わない

### Requirement: 上位選択と表示順の分離
システムは表示順にかかわらず、頻度降順・同頻度なら正規化後の単語の Unicode 符号位置の昇順で、`--top` 件までを先に選択しなければならない（SHALL）。`--top` 省略時は10件までとし、選択後に表示順を適用しなければならない（SHALL）。全語を単語順にしてから件数を制限してはならない（MUST NOT）。
出典：r-eb5d076e/FR-102、r-eb5d076e/FR-103

#### Scenario: 辞書順で早い低頻度語は選ばない
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 2 --sort word` で実行する
- **THEN** `(beta,2),(zebra,3)` を表示し、`alpha` は選ばない

#### Scenario: 選択境界の同頻度を従来どおり解決
- **GIVEN** 入力が `zebra zebra beta alpha` である
- **WHEN** `--top 2 --sort word` で実行する
- **THEN** `(alpha,1),(zebra,2)` を表示し、`beta` は選ばない

#### Scenario: 既定10件を選んでから並べ替える
- **GIVEN** 入力に `a` が1回、`b,c,d,e,f,g,h,i,j,k` がそれぞれ2回現れる
- **WHEN** `--top` を省略し `--sort word` で実行する
- **THEN** `b` から `k` の10語を各回数2で表示し、`a` を含めない

#### Scenario: 件数が全語数より多い
- **GIVEN** 入力が `zebra zebra alpha` である
- **WHEN** `--top 20 --sort word` で実行する
- **THEN** `(alpha,1),(zebra,2)` だけを表示し、補充や重複をしない

### Requirement: 両出力形式の順序と構造の維持
システムは選択した表示順をテキスト出力の行順と JSON 出力の配列要素順の両方へ適用しなければならない（SHALL）。テキストの回数・タブ・単語・改行、JSON の `word` と `count` を持つオブジェクトの配列と末尾改行という既存構造、および空結果の表現を変更してはならない（MUST NOT）。
出典：r-eb5d076e/FR-101、r-eb5d076e/FR-102、r-eb5d076e/FR-103

#### Scenario: テキストと JSON で同じ語と順序を得る
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 2 --sort word` をテキストと JSON の各形式で実行する
- **THEN** テキストは `2\tbeta\n3\tzebra\n`、JSON は `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]` と末尾改行を出力する

#### Scenario: 空結果の互換性
- **GIVEN** 入力ファイルが空である
- **WHEN** `--sort` 省略、`count`、`word` の各指定で各出力形式を実行する
- **THEN** テキストは空文字列、JSON は `[]\n` を出力し、いずれも終了コード0となる

### Requirement: 単語順でも入力失敗を維持
システムは `--sort word` 指定時も、入力取得・UTF-8 復号に失敗した場合、入力エラーを標準エラーへ通知し、標準出力を空として終了コード1で終了しなければならない（SHALL）。親PRDの RULE-3 の失敗動作を変更してはならない（MUST NOT）。
出典：r-eb5d076e/FR-102

#### Scenario: 単語順で存在しないファイルを指定
- **WHEN** 存在しないファイルを指定し、`--sort word` をテキストと JSON の各形式で実行する
- **THEN** 入力エラーを標準エラーへ通知し、標準出力は空、終了コードは1となる

#### Scenario: 単語順で UTF-8 復号に失敗
- **GIVEN** 入力ファイルが不正な UTF-8 バイト列を含む
- **WHEN** `--sort word` をテキストと JSON の各形式で実行する
- **THEN** 入力エラーを標準エラーへ通知し、標準出力は空、終了コードは1となる

### Requirement: ヘルプで表示順を説明
システムは `--help` で `--sort` の許容値 `count`・`word`、各意味、既定値 `count`、`--top` 省略時の10件、上位選択後に並べ替える関係を説明しなければならない（SHALL）。`word` が正規化後の文字列の Unicode 符号位置の昇順であり、ロケール照合ではないことも明示しなければならない（SHALL）。
出典：r-eb5d076e/FR-104

#### Scenario: ヘルプだけで順序と選択を区別できる
- **WHEN** 入力ファイルを指定せず `--help` で実行する
- **THEN** 終了コード0でヘルプを表示し、許容値、頻度順と単語順の意味、既定値、既定10件、選択後の並べ替え、非ロケール照合を確認できる

### Requirement: sort 引数の検証と複数回指定
システムは `--sort` の値として小文字の `count` と `word` のみを許可し、不正値または値欠落を引数エラーとして標準エラーへ通知し、終了コード2で終了しなければならない（SHALL）。この場合入力を取得せず、標準出力へ出してはならない（MUST NOT）。複数回指定では全指定値を検証し、全て有効な場合は最後の値を採用しなければならない（SHALL）。ただし先に現れる `--help` による終了は後述の優先規則に従う。
出典：r-eb5d076e/FR-101、r-eb5d076e/FR-102、r-eb5d076e/FR-105

#### Scenario: 不正値を入力取得前に拒否
- **GIVEN** ファイル引数に存在しないパスを指定する
- **WHEN** `--sort name` または `--sort COUNT` を指定して実行する
- **THEN** 入力取得のエラーではなく引数エラーを標準エラーへ出し、標準出力は空、終了コードは2となる

#### Scenario: 値の欠落
- **WHEN** ファイル引数の後ろに値を伴わない `--sort` を指定する
- **THEN** 値が必要である旨の引数エラーを標準エラーへ出し、標準出力は空、終了コードは2となる

#### Scenario: ファイル名を sort の値として消費
- **WHEN** 引数列を `--sort input.txt` とする
- **THEN** `input.txt` を不正な sort 値として標準エラーへ通知し、入力を取得せず、標準出力は空、終了コードは2となる

#### Scenario: 許容値と同名のファイル名を消費
- **WHEN** 引数列を `--sort word` または `--sort count` とし、別のファイル引数を渡さない
- **THEN** sort 値は有効だが必須のファイル引数が欠けている旨を標準エラーへ通知し、入力を取得せず、標準出力は空、終了コードは2となる

#### Scenario: 最後の有効な値を採用
- **GIVEN** 入力が `zebra zebra alpha` である
- **WHEN** `--sort word --sort count` で実行する
- **THEN** `(zebra,2),(alpha,1)` の順に表示する
- **AND** `--sort count --sort word` の場合は `(alpha,1),(zebra,2)` の順に表示する

#### Scenario: 後続の有効値で不正値を隠さない
- **WHEN** `--sort bad --sort word` で実行する
- **THEN** `bad` を不正値として拒否し、標準出力は空、終了コードは2となる

### Requirement: sort の引数表記
システムは空白区切りと等号区切りの `--sort` 指定、および他のオプションと一意に区別できる長いオプション名の前方省略形を受理しなければならない（SHALL）。等号の後ろが空の場合は空文字列の不正値として拒否しなければならない（SHALL）。
出典：r-eb5d076e/FR-101、r-eb5d076e/FR-102、r-eb5d076e/FR-105

#### Scenario: 等号形式の有効値
- **GIVEN** 入力が `zebra zebra alpha` である
- **WHEN** `--sort=word` または `--sort=count` で実行する
- **THEN** 前者は `(alpha,1),(zebra,2)`、後者は `(zebra,2),(alpha,1)` の順で成功終了する

#### Scenario: 等号形式の空値
- **WHEN** ファイル引数と `--sort=` を指定する
- **THEN** 空文字列を不正値として標準エラーへ通知し、入力を取得せず、標準出力は空、終了コードは2となる

#### Scenario: 一意な省略形
- **GIVEN** 入力が `zebra zebra alpha` である
- **WHEN** `--so word` で実行する
- **THEN** `--sort word` と同じく `(alpha,1),(zebra,2)` の順で成功終了する

### Requirement: ヘルプと引数エラーの優先順
システムは引数列の順にヘルプと型・選択肢エラーを処理し、先に到達したものに従って終了しなければならない（SHALL）。`--top` が1未満かの検査は引数解析成功後に行い、不正な sort 値がある場合は sort エラーを優先しなければならない（SHALL）。ヘルプと引数エラーによる終了では入力を取得してはならない（MUST NOT）。
出典：r-eb5d076e/FR-104、r-eb5d076e/FR-105

#### Scenario: ヘルプが不正な sort より先
- **WHEN** 入力ファイルなしで `--help --sort bad` を指定する
- **THEN** 標準出力へヘルプを表示し、標準エラーは空、終了コードは0となる

#### Scenario: 不正な sort がヘルプより先
- **WHEN** 入力ファイルなしで `--sort bad --help` を指定する
- **THEN** sort の不正値を標準エラーへ通知し、標準出力は空、終了コードは2となる

#### Scenario: 不正な sort と1未満の top
- **WHEN** ファイル引数と `--sort bad --top 0` または `--top 0 --sort bad` を指定する
- **THEN** top の範囲エラーでなく sort の不正値を標準エラーへ通知し、標準出力は空、終了コードは2となる

#### Scenario: 不正な sort と整数でない top
- **WHEN** ファイル引数と `--sort bad --top x` または `--top x --sort bad` を指定する
- **THEN** 前者は sort の不正値、後者は top の整数変換エラーを標準エラーへ通知し、標準出力は空、終了コードは2となる
