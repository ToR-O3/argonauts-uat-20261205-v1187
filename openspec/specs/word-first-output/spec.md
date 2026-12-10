# word-first-output Specification

## Purpose

ローカルのテキストを調べるCLI利用者が、集計結果を変えずにtextの各行を単語から読めるようにする。列順の選択、既定出力とJSONの互換性、引数・help・自動試験の確認契約を定める。

## Requirements

### Requirement: 値なしの単語先頭指定
CLIは値を取らない `--word-first` を提供し、既定では無効にしなければならない（MUST）。反復指定は1回と同じ結果にし、等号で値を付けた指定は入力取得前の引数エラーとして標準エラーへ通知し、標準出力なし・終了コード2にしなければならない（MUST）。先行するhelpによる終了はhelpの優先規則に従う。
出典：r-4fa701dc/FR-401

#### Scenario: 完全名と反復指定
- **WHEN** 入力 `apple apple banana` に `--word-first` または `--word-first --word-first` を指定し、形式省略または `--format text` で実行する
- **THEN** 標準出力は `apple\t2\nbanana\t1\n`、標準エラーは空、終了コード0となる

#### Scenario: 値付き指定を拒否する
- **WHEN** 存在しないファイルと `--word-first=true`、`--word-first=false`、`--word-first=` の各指定で、両形式を実行する
- **THEN** 標準エラーにそれぞれ `argument --word-first: ignored explicit argument 'true'`、`argument --word-first: ignored explicit argument 'false'`、`argument --word-first: ignored explicit argument ''` を含み、入力を取得せず、標準出力なし・終了コード2となる。JSONでも引数不正を無視しない

#### Scenario: 後続の位置引数を値として消費しない
- **GIVEN** `input.txt` の内容が `apple apple` である
- **WHEN** `--word-first input.txt` を指定する
- **THEN** input.txtを入力ファイルとして読み、`apple\t2\n`、標準エラーなし・終了コード0となる

### Requirement: 完全名限定と既存の引数互換性
CLIは `--word-first` の完全名のみ受け付け、helpによる先行終了がなければ短縮形を入力取得前の未認識引数エラーにしなければならない（MUST）。回数・長さ上下限の完全名限定、他の既存選択肢とその一意な省略形、引数終端の解釈を維持しなければならない（MUST）。
出典：r-4fa701dc/FR-401、r-4fa701dc/FR-405

#### Scenario: 一意な短縮形も拒否する
- **WHEN** ファイル名と `--w`、`--word`、`--word-f` の各指定を実行する
- **THEN** 入力読込前に短縮したオプションの誤りを標準エラーへ通知し、標準出力は空、終了コード2となる。診断全文や完全名の案内は必須にしない

#### Scenario: 既存省略形を維持する
- **WHEN** 入力 `a a b` に `--t 1 --f text --p --s word --e absent --word-first` を指定する
- **THEN** `a\t2\t66.67%\n`、標準エラーなし・終了コード0となる

#### Scenario: 既存の完全名限定を維持する
- **WHEN** 入力ファイルと `--word-first` に加え `--min-c 2`、`--max-c 2`、`--min-l 2`、`--max-l 2` を各別に指定する
- **THEN** 各実行は入力取得前の引数エラー、標準出力なし・終了コード2となる

#### Scenario: 引数終端以降はファイル名
- **GIVEN** `-filename` の内容が `pear` である
- **WHEN** `--word-first -- -filename` で実行する
- **THEN** `pear\t1\n`、標準エラーなし・終了コード0となる

### Requirement: textの列順だけを交換する
CLIはtextで単語先頭指定時、各行を `単語\t回数\n`、percent併用時は `単語\t回数\t割合%\n` としなければならない（MUST）。正規化後の単語と回数、行順、割合の値と2桁表記、タブ、改行を維持し、列名・集計行を追加してはならない（MUST NOT）。
出典：r-4fa701dc/FR-401、r-4fa701dc/FR-402

#### Scenario: 割合ありとなしの正確な列順
- **WHEN** 入力 `apple apple banana cherry` を `--word-first --top 1` で、percentあり・なしで処理する
- **THEN** ありは `apple\t2\t50.00%\n`、なしは `apple\t2\n` と一致し、いずれも標準エラーなし・終了コード0となる

### Requirement: 選択と表示順と割合の意味を維持する
CLIは単語先頭指定によって抽出・casefold・集計・指定語除外・回数と長さの上下限・上位選択・行の表示順を変えてはならない（MUST NOT）。割合の分母は指定語除外後、回数・長さ条件と上位選択前の総回数とし、既存の中間値を大きい側にする小数点以下2桁の丸めを維持しなければならない（MUST）。
出典：r-4fa701dc/FR-401、r-4fa701dc/FR-402、r-4fa701dc/FR-405

#### Scenario: 上位選択と単語順を混同しない
- **WHEN** 入力 `Zebra zebra zebra beta beta alpha` に `--word-first --top 2 --sort word` を指定する
- **THEN** `beta\t2\nzebra\t3\n` と一致し、alphaは選ばず、標準エラーなし・終了コード0となる

#### Scenario: 全条件を併用しても除外後の分母を維持する
- **WHEN** 入力 `the the long long long bb bb a` に `--word-first --exclude THE --min-count 2 --max-count 2 --min-length 2 --max-length 2 --top 1 --sort word --percent` を指定する
- **THEN** 標準出力は `bb\t2\t33.33%\n`、標準エラーは空、終了コード0となる。longとaは表示しないが分母から除かない

#### Scenario: 丸めは列交換で変わらない
- **GIVEN** 入力が `apple` 1語と `z` 31語である
- **WHEN** `--word-first --percent --max-count 1` を指定する
- **THEN** 標準出力は `apple\t1\t3.13%\n` と一致し、標準エラーなし・終了コード0となる。偶数丸めや桁省略をしない

### Requirement: JSONと未指定時の文字列互換性
CLIはjsonで `--word-first` の有無によって標準出力の文字列を変えてはならない（MUST NOT）。percentの有無それぞれで項目の型・順序・値、配列順、ASCIIエスケープ、空白と末尾改行を維持する。word-first未指定時は両形式の従来出力・終了動作を維持しなければならない（MUST）。help・usageの追加記載は除く。
出典：r-4fa701dc/FR-401、r-4fa701dc/FR-403

#### Scenario: JSONは割合の有無それぞれで同一
- **WHEN** 入力 `apple apple banana` を `--format json --top 1` で、word-firstとpercentの有無を組み合わせて実行する
- **THEN** percentなしは `[{"word": "apple", "count": 2}]\n`、ありは `[{"word": "apple", "count": 2, "percent": "66.67"}]\n` と一致し、word-firstの有無では変わらない

#### Scenario: 未指定textも従来どおり
- **WHEN** 入力 `apple apple banana` をword-firstなしでtext表示し、percentの有無を変える
- **THEN** なしは `2\tapple\n1\tbanana\n`、ありは `2\tapple\t66.67%\n1\tbanana\t33.33%\n` と一致する

#### Scenario: 非ASCII語のJSON表現を維持する
- **WHEN** 入力 `é é` をjsonでword-firstあり・なしで実行する
- **THEN** 両方とも `[{"word": "\u00e9", "count": 2}]\n` と一致する

### Requirement: 空結果と失敗の契約を維持する
CLIは単語先頭指定時も空結果をtextでは空文字列、jsonでは `[]\n`、標準エラーなし・終了コード0にしなければならない（MUST）。有効引数での入力取得・UTF-8復号失敗は標準出力なし・標準エラー通知・終了コード1とし、既存の引数エラーは入力取得前に標準出力なし・終了コード2にしなければならない（MUST）。
出典：r-4fa701dc/FR-401、r-4fa701dc/FR-403、r-4fa701dc/FR-405

#### Scenario: 空になる理由と割合
- **WHEN** 空入力、記号のみ、全語除外、全語が回数または長さ条件外、有効な回数上下限逆転、有効な長さ上下限逆転をword-firstと両形式・percentありなしで処理する
- **THEN** 各形式の正常な空結果となり、仮の行・NaN・ゼロ除算を生じない

#### Scenario: 空になる条件でも入力失敗を隠さない
- **WHEN** 存在しないファイルまたは不正UTF-8を `--word-first --min-length 3 --max-length 2` と両形式で処理する
- **THEN** 空結果として成功せず、入力エラーを標準エラーへ通知し、標準出力なし・終了コード1となる

#### Scenario: 既存の引数エラーを維持する
- **WHEN** 存在しないファイルとword-firstに `--top 0` または `--format xml` を指定する
- **THEN** 入力を取得せず、標準出力なし・終了コード2となり、それぞれ `--top must be >= 1` または `invalid choice: 'xml'` を診断に含む

### Requirement: helpで列順と制約を説明する
CLIはhelpで `--word-first` の値なし・既定無効・完全名限定、textの2列順、percent併用時の3列順、json不変を説明し、既存の説明を保持しなければならない（MUST）。値付き指定エラーとhelpは左から先に処理されたものに従って入力取得前に終了しなければならない（MUST）。
短縮形の未認識エラーはhelpによる終了より優先してはならず（MUST NOT）、両順序でhelpを表示する。
出典：r-4fa701dc/FR-404

#### Scenario: 入力なしでhelpを表示する
- **WHEN** ファイル名なしで `--help` を指定する
- **THEN** 上記説明を標準出力に表示し、標準エラーなし・終了コード0となる

#### Scenario: helpが値付き指定より先
- **WHEN** ファイル名なしで `--help --word-first=true` を指定する
- **THEN** 通常のhelpを標準出力へ表示し、標準エラーなし・終了コード0となり、入力を取得しない

#### Scenario: 値付き指定がhelpより先
- **WHEN** ファイル名なしで `--word-first=true --help` を指定する
- **THEN** 標準エラーに `argument --word-first: ignored explicit argument 'true'` を含み、helpを表示せず、標準出力なし・終了コード2となり、入力を取得しない

#### Scenario: 短縮形とhelpは両順序でhelpを表示する
- **WHEN** ファイル名なしで `--word-f --help` または `--help --word-f` を指定する
- **THEN** 両方とも通常のhelpを標準出力に表示し、標準エラーなし・終了コード0となり、入力を取得しない。短縮形の未認識引数エラーはhelpによる終了の後には発生しない

### Requirement: 自動試験で列交換と互換性を確認する
開発担当者が実行可能な自動試験を追加し、本仕様と変更した既存仕様の各シナリオを具体的な期待値で照合しなければならない（MUST）。両形式・percent・指定有無、反復・不正引数・短縮形・既存省略形・絞り込み・選択・行順・空結果・失敗・helpを含み、出力の存在だけで合格としてはならない（MUST NOT）。
出典：r-4fa701dc/FR-405

#### Scenario: 交換しない誤実装を検出する
- **WHEN** 単語と回数の文字列が異なる `apple apple banana` 等の固定入力で追加試験を実行する
- **THEN** 単語列と回数列を交換しない誤り、割合列の移動、行順や選択集合の変更、JSON変更、未指定時の変更を検出する。数字語と同じ文字列の回数だけを列順判定の根拠にしない

#### Scenario: 引数とhelpの互換性も確認する
- **WHEN** 開発担当者が追加試験と既存の互換性試験を実行する
- **THEN** 正確な標準出力・標準エラーの期待条件・終了コード、入力取得の有無、helpと値付き指定・短縮形の各両順序を確認し、未実装という旧条件付き記述を理由に対象を省略しない。既存help試験4件の期待更新はcli-parser-test-compatibilityの変更後の保守範囲に従い、既存説明の比較を弱化しない
