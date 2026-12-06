# minimum-word-count Specification

## Purpose

ローカルのテキストを調べる CLI 利用者が、単語の最小出現回数で結果を絞り、頻出語を確認できるようにする。指定を省略した場合の既存動作を維持し、上位選択・出力・引数エラー・ヘルプとの関係を定める。

## Requirements

### Requirement: 最小出現回数による絞り込み

CLI は `--min-count N` で整数の最小出現回数を指定できなければならない（MUST）。単語抽出と casefold による正規化・合算を変更せず、合算した回数が N 以上の語のみを結果候補に残さなければならない（MUST）。既定値は 1 とし、省略時は従来と同じ結果を返さなければならない（MUST）。
出典：r-27ff147e/FR-101

#### Scenario: 下限と一致する語を残す
- **GIVEN** 入力が `apple apple apple banana banana cherry` である
- **WHEN** `--min-count 2` で集計する
- **THEN** 候補は apple の3回と banana の2回のみであり、cherry は含まれない

#### Scenario: 既定値と明示した1の互換性
- **GIVEN** 同一の入力ファイルと既存オプションを使う
- **WHEN** `--min-count` を省略した場合と `--min-count 1` の場合を実行する
- **THEN** 両方の標準出力・標準エラー出力・終了コードは本機能追加前と同じである

#### Scenario: 正規化した回数で判定する
- **GIVEN** 入力が `Apple apple BANANA` である
- **WHEN** `--min-count 2` で集計する
- **THEN** apple の2回のみが残り、正規化前の綴り別に判定しない

### Requirement: 絞り込み後の上位選択と順序

CLI は最小出現回数による絞り込み後に `--top` の件数まで選択しなければならない（MUST）。件数の既定値10と、出現回数の降順・同数時は casefold 後の語の Unicode 符号位置の昇順を維持し、条件を満たす語が指定件数より少なくても除外した語で補ってはならない（MUST NOT）。
出典：r-27ff147e/FR-101

#### Scenario: 絞り込みと上位件数を併用する
- **GIVEN** 入力が `apple apple apple banana banana cherry` である
- **WHEN** `--min-count 2 --top 1` で集計する
- **THEN** 出力対象は apple の3回のみである

#### Scenario: 同数時の順序と件数不足
- **GIVEN** 入力が `banana banana apple apple cherry` である
- **WHEN** `--min-count 2 --top 10` で集計する
- **THEN** 出力対象は apple の2回、banana の2回の順であり、cherry で補わない

### Requirement: 出力形式と空結果の互換性

CLI は絞り込み後の結果について既存の text/json 形式を維持しなければならない（MUST）。text は回数・タブ・語・改行、json は順序付きの word/count オブジェクト配列と末尾改行とする。空結果は text では空文字、json では `[]` と改行を出力し、正常終了コード0・標準エラー出力なしとしなければならない（MUST）。
出典：r-27ff147e/FR-101

#### Scenario: テキスト出力
- **GIVEN** 入力が `apple apple banana` である
- **WHEN** `--min-count 2` を指定し形式を省略する
- **THEN** 標準出力は `2\tapple\n` で、終了コードは0、標準エラー出力は空である

#### Scenario: JSON出力
- **GIVEN** 入力が `apple apple banana` である
- **WHEN** `--min-count 2 --format json` を指定する
- **THEN** 標準出力は `[{"word": "apple", "count": 2}]` と末尾改行で、終了コードは0、標準エラー出力は空である

#### Scenario: 全語が除外された場合
- **GIVEN** 入力が `apple banana` である
- **WHEN** `--min-count 2` で text と json の各形式を実行する
- **THEN** text の標準出力は空で、json は `[]\n` となり、いずれも終了コード0・標準エラー出力なしである

#### Scenario: 入力が空の場合
- **GIVEN** 入力ファイルが空である
- **WHEN** 有効な `--min-count 1` で集計する
- **THEN** 各形式の空結果を正常終了で返す

### Requirement: 最小出現回数の指定形式と重複

CLI は新オプション名を `--min-count` の完全形でのみ受理し、その前方一致による省略形を引数エラーとしなければならない（MUST）。N の表記は ASCII の `[0-9]+|-[0-9]+` への文字列全体一致のみとし、先頭のゼロは許すが、`+`、空白、非ASCII数字、下線は許してはならない（MUST NOT）。重複時は各値の表記を検査し、全指定が解析できた場合は最後の整数値を採用して下限を検査しなければならない（MUST）。既存オプションの指定形式は変更しない。
出典：r-27ff147e/FR-101

#### Scenario: オプション名の省略を拒否する
- **WHEN** `--min 2` または `--min-c 2` を指定する
- **THEN** 未知のオプションとして入力読込前に標準エラー出力へ通知し、標準出力なし・終了コード2で終了する

#### Scenario: ASCII数字と先頭ゼロを受理する
- **GIVEN** 入力が `apple apple banana` である
- **WHEN** `--min-count 02` を指定する
- **THEN** 下限は2となり、apple の2回のみを正常出力する

#### Scenario: 整数の非対応表記を拒否する
- **WHEN** `--min-count` の値として `２`、` 3 `、`1_0`、`+2` のいずれかを単一引数で渡す
- **THEN** `--min-count` の表記不正を入力読込前に標準エラー出力へ通知し、標準出力なし・終了コード2で終了する

#### Scenario: 重複時は最後の値を採用する
- **GIVEN** 入力が `apple apple apple banana banana` である
- **WHEN** `--min-count 2 --min-count 3` を指定する
- **THEN** 下限は3となり、apple の3回のみを正常出力する

#### Scenario: 重複しても表記不正を見逃さない
- **WHEN** `--min-count abc --min-count 2` を指定する
- **THEN** 最初の値の表記不正で標準出力なし・終了コード2となる

#### Scenario: 下限検査には最後の値だけを使う
- **GIVEN** 入力が `apple apple banana` である
- **WHEN** `--min-count 0 --min-count 2` を指定する
- **THEN** 下限は2となり、apple の2回のみを正常出力する

### Requirement: 最小出現回数の引数検査

CLI は N が1未満・表記不正・値欠落の場合、入力読込前に標準エラー出力へ引数エラーを通知し、標準出力なし・終了コード2としなければならない（MUST）。表記不正・値欠落は引数解析時に通知し、`--top` の下限検査より優先しなければならない（MUST）。全引数の解析成功後は `--top`、採用した N の順に1以上かを検査しなければならない（MUST）。N が1未満の場合は `--min-count` と1以上という条件を示す。
出典：r-27ff147e/FR-101

#### Scenario: ゼロと負数
- **WHEN** `--min-count 0` または `--min-count -1` を指定する
- **THEN** `--min-count` が1以上であるべき旨を標準エラー出力へ通知し、標準出力なし・終了コード2で終了する

#### Scenario: 整数以外と値の欠落
- **WHEN** `--min-count abc`、`--min-count 1.5`、または値なしの `--min-count` を指定する
- **THEN** 当該引数の誤りを標準エラー出力へ通知し、標準出力なし・終了コード2で終了する

#### Scenario: 読込失敗より不正な下限を優先する
- **GIVEN** 存在しない入力ファイルを指定する
- **WHEN** `--min-count 0` で実行する
- **THEN** 入力の読込エラーではなく最小出現回数の引数エラーで終了コード2となる

#### Scenario: 両方の下限が不正な場合
- **WHEN** `--top 0 --min-count 0` を指定する
- **THEN** `--top` の誤りを通知し、標準出力なし・終了コード2で終了する

#### Scenario: 型エラーは上位件数の下限検査より先に通知する
- **WHEN** `--top 0 --min-count abc` または `--min-count abc --top 0` を指定する
- **THEN** `--top` の下限エラーではなく `--min-count` の表記不正を標準エラー出力へ通知し、入力読込なし・標準出力なし・終了コード2となる

#### Scenario: 値欠落は上位件数の下限検査より先に通知する
- **WHEN** `--top 0 --min-count` を指定する
- **THEN** `--top` の下限エラーではなく `--min-count` の値欠落を標準エラー出力へ通知し、入力読込なし・標準出力なし・終了コード2となる

#### Scenario: 有効な引数での読込または復号失敗
- **GIVEN** 入力ファイルが存在しない、または UTF-8 として復号できない
- **WHEN** 有効な最小出現回数と既存オプションで実行する
- **THEN** 従来どおり入力エラーを標準エラー出力へ通知し、標準出力なし・終了コード1で終了する

### Requirement: ヘルプでの指定方法の説明

CLI は `--help` に `--min-count N` の指定方法、出現回数が N 以上の語を残す意味、既定値が1であることを示さなければならない（MUST）。ヘルプ表示は入力ファイルを要求せず、標準出力へ表示して終了コード0としなければならない（MUST）。
出典：r-27ff147e/FR-102

#### Scenario: 入力ファイルなしでヘルプを表示する
- **WHEN** 入力ファイルを指定せず `--help` を実行する
- **THEN** 標準出力に `--min-count N` と意味と既定値1を含むヘルプが表示され、標準エラー出力なし・終了コード0で終了する
