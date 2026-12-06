# Spec Delta

## Purpose

ローカルのテキストを調べる CLI 利用者が、入力ファイルを編集せずに指定した語を頻度結果から除外できるようにする。除外語の比較、上位選択との関係、空結果と互換性を定め、将来の表示機能との併用条件を保持する。

## ADDED Requirements

### Requirement: 繰り返し指定と正規化後の完全一致

CLI は `--exclude WORD` を繰り返し受け付け、抽出された単語と指定値の双方を Unicode casefold した後、完全一致する語の全出現を除外しなければならない（MUST）。指定値を語分割・空白除去せず、NFC 等の追加正規化、部分一致、正規表現は導入してはならない（MUST NOT）。重複指定によって結果を変えてはならない（MUST NOT）。

出典：r-b97b2e06/FR-101

#### Scenario: 複数語と重複指定
- **WHEN** 内容 `Apple apple banana pear` に `--exclude APPLE --exclude banana --exclude apple --format json` を指定する
- **THEN** 標準出力は `[{"word": "pear", "count": 1}]` と末尾改行だけになり、終了コードは0となる

#### Scenario: Unicode casefold による一致
- **WHEN** 内容 `Straße STRASSE pear` に `--exclude STRASSE` を指定する
- **THEN** 標準出力は `1\tpear\n` となり、終了コードは0となる

#### Scenario: 指定値を語分割しない
- **WHEN** 内容 `don't apple pear` に `--exclude "don't" --exclude "apple pear" --exclude "" --exclude " apple " --format json` を指定する
- **THEN** `don`、`t`、`apple`、`pear` はいずれも除外されず、既存の同頻度順で `apple`、`don`、`pear`、`t` が各1回として出力される

#### Scenario: NFD 入力と NFC 指定を同一視しない
- **WHEN** 内容が `cafe\u0301 pear`（`\u0301` は実際の結合アキュートアクセント U+0301）で、NFC の `--exclude café` を指定する
- **THEN** 既存の語分割で抽出される `cafe` は NFC の `café` と一致せず、標準出力は `1\tcafe\n1\tpear\n`、終了コードは0となる。NFD と NFC を追加正規化で同一視しない

### Requirement: 除外後の上位選択

CLI は除外された語を候補に含めずに `--top` の上位選択を行わなければならない（MUST）。残る語の回数を変更せず、頻度降順、同頻度では casefold 後の文字列の Unicode 符号位置昇順を維持しなければならない（MUST）。text・JSON の両形式に同じ除外結果を適用しなければならない（MUST）。

出典：r-b97b2e06/FR-101

#### Scenario: 除外で空いた順位を残る語で満たす
- **WHEN** 内容 `a a a b b c c d` に `--exclude a --top 2` を指定する
- **THEN** text は `2\tb\n2\tc\n`、JSON を選んだ場合は `[{"word": "b", "count": 2}, {"word": "c", "count": 2}]` と末尾改行になり、いずれも終了コードは0となる

### Requirement: 空結果と指定なしの互換性

CLI は全語除外時に text では標準出力を空に、JSON では `[]` と改行にし、正常終了しなければならない（MUST）。`--exclude` 指定なしでは既存の `--top`・`--format`、入力取得・復号エラーを含む振る舞いを維持しなければならない（MUST）。

出典：r-b97b2e06/FR-101

#### Scenario: 全語を除外する
- **WHEN** 内容 `a A` に `--exclude a` を指定し、text と JSON の各形式で実行する
- **THEN** text の標準出力は0バイト、JSON は `[]\n` となり、いずれも標準エラーは空で終了コードは0となる

#### Scenario: 除外指定なし
- **WHEN** 内容 `b a a` に `--top 2` を指定し `--exclude` を指定しない
- **THEN** text は `2\ta\n1\tb\n`、JSON を選んだ場合は `[{"word": "a", "count": 2}, {"word": "b", "count": 1}]` と末尾改行になり、既存と同じ終了コード0となる

### Requirement: 除外指定によらないエラー互換性

CLI は `--exclude` の有無によらず、入力取得・復号エラーを標準エラーに通知して終了コード1とし、`--top < 1` を引数エラーとして標準エラーに通知して終了コード2としなければならない（MUST）。いずれも標準出力は空とし、引数の検証は入力取得より先に行わなければならない（MUST）。

出典：r-b97b2e06/FR-101

#### Scenario: 入力取得と復号の失敗
- **WHEN** 存在しないファイルまたは UTF-8 として復号できないファイルを指定し、`--exclude apple` 付きと指定なしの両方で実行する
- **THEN** それぞれ標準出力は空、標準エラーに既存の入力取得または復号エラーが通知され、終了コードは1となる

#### Scenario: 不正な上位件数は入力取得より先に失敗する
- **WHEN** 存在しないファイルに `--top 0` または `--top -1` を指定し、`--exclude apple` 付きと指定なしの両方で実行する
- **THEN** 標準出力は空、標準エラーに `--top must be >= 1` を含む引数エラーが通知され、入力取得エラーではなく終了コード2となる

### Requirement: 引数の受け取りと help

CLI は `--help` に `--exclude WORD`、繰り返し、casefold による完全一致、値を分割しないこと、NFC/NFD を同一視せず結合文字が既存の語分割で区切られることを説明しなければならない（MUST）。先頭が `-` の値は `--exclude=VALUE` 形式で受け付け、その形式と、受理と語への一致は別であることを説明しなければならない（MUST）。空白区切りでは既存の引数解析に従い、`-word` は値欠落エラー、負数形の `-5` は値として受理する違いを help に説明しなければならない（MUST）。値の欠落は標準エラーへ通知し、標準出力を空として終了コード2としなければならない（MUST）。

出典：r-b97b2e06/FR-101、r-b97b2e06/FR-102

#### Scenario: help の確認
- **WHEN** `--help` を指定する
- **THEN** 指定方法、繰り返し、比較規則、分割しない値、NFC/NFD の非同一視と結合文字の語分割、`--exclude=-word` の例、空白区切りの `-word` と `-5` の違いを標準出力で確認でき、入力ファイルなしでも終了コード0となる

#### Scenario: 先頭がハイフンの値
- **WHEN** 内容 `word pear` に `--exclude=-word` を指定する
- **THEN** 引数は受理されるが `-word` は抽出語 `word` と一致せず、`pear` と `word` は各1回のまま出力される

#### Scenario: 除外語の欠落
- **WHEN** 入力ファイル名の後に値なしの `--exclude` を指定する
- **THEN** 標準出力は空、標準エラーに引数エラーが通知され、終了コードは2となる

#### Scenario: 空白区切りの先頭ハイフン値
- **WHEN** 入力ファイル名の後に `--exclude -word` を指定する
- **THEN** 標準出力は空、標準エラーに `--exclude` の値が必要である旨の引数エラーが通知され、終了コードは2となる

#### Scenario: 空白区切りの負数形の値
- **WHEN** 内容 `5 pear` に `--exclude -5` を指定する
- **THEN** 値 `-5` は受理されるが抽出語 `5` と一致せず、標準出力は `1\t5\n1\tpear\n`、終了コードは0となる

#### Scenario: ファイル名を除外語として消費する
- **WHEN** `wordfreq --exclude in.txt` を実行する
- **THEN** `in.txt` は除外語の値として消費され、標準出力は空、標準エラーには `--exclude` の値欠落ではなく必須の `filename` がない旨の引数エラーが通知され、終了コードは2となる

### Requirement: 一意な長いオプション省略形の互換性

CLI は既存の前方一致による長いオプションの省略を維持し、`--exclude` を一意に識別する `--ex`・`--e` を同じ意味で受理しなければならない（MUST）。一意に識別できない省略形は標準エラーに曖昧さを通知して終了コード2としなければならない（MUST）。help は省略形を受理することと、将来オプションが増えると曖昧になり得るため完全形 `--exclude` を推奨することを説明しなければならない（MUST）。

出典：r-b97b2e06/FR-101、r-b97b2e06/FR-102

#### Scenario: 一意な省略形の受理
- **WHEN** 内容 `apple pear` に `--ex apple` または `--e apple` を指定する
- **THEN** どちらも完全形と同じく標準出力は `1\tpear\n`、終了コードは0となる

#### Scenario: help で完全形を推奨する
- **WHEN** `--help` を指定する
- **THEN** 一意な前方一致の省略形を受理することと将来の曖昧化を避ける完全形の推奨を標準出力で確認でき、終了コードは0となる

### Requirement: 将来の表示順指定との条件付き併用

別途 `--sort` が導入された場合、除外との併用時も除外後に頻度で上位選択し、その後の表示順にのみ `--sort` を適用しなければならない（MUST）。本要求は同機能の導入後に検証する条件付き契約であり、今回 `--sort` 自体を追加したり、その実行を今回の受入条件にしたりしてはならない（MUST NOT）。

出典：r-b97b2e06/FR-101

#### Scenario: 表示順で上位の集合を変えない
- **GIVEN** `--sort` が別途導入されている
- **WHEN** 内容 `a a a z z z z b b c` から `a` を除外し、上位2件と語の昇順表示を指定する
- **THEN** 選択される語は `z`（4回）と `b`（2回）であり、表示だけが `b`、`z` の順になる

### Requirement: 将来の割合表示との条件付き併用

別途 `--percent` が導入された場合、割合の分母は除外後かつ上位選択前の語の総出現回数としなければならない（MUST）。全語除外時には空結果とし、0除算や NaN を出してはならない（MUST NOT）。本要求の実装・併用試験・受入は同機能の導入に依存し、今回 `--percent` 自体を追加してはならない（MUST NOT）。

出典：r-b97b2e06/FR-103

#### Scenario: 除外後の分母を上位選択で減らさない
- **GIVEN** `--percent` が別途導入されている
- **WHEN** 内容 `a a a b b c` に `--exclude a --top 1 --percent` を指定する
- **THEN** 出力対象は `b` のみ、割合の計算値は `2 / 3 * 100` となり、除外前の6回や上位だけの2回を分母にしない。表示書式と丸めは `--percent` の導入仕様に従う

#### Scenario: 割合の分母が0になる
- **GIVEN** `--percent` が別途導入されている
- **WHEN** 内容 `a a` に `--exclude a --percent` を指定する
- **THEN** text は空、JSON は `[]` と改行の空結果となり、終了コード0で、0除算エラーや NaN は生じない
