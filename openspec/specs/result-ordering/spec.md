# result-ordering Specification

## Purpose

ローカルのテキストを調べる CLI 利用者が、頻度で選んだ同じ上位結果を頻度順または単語順で確認できるようにする。選択される語と回数、既存のテキスト・JSON 出力構造を保ったまま、表示順だけを選択できる契約を定める。

## Requirements

### Requirement: 既定と count の表示順
システムは `--reverse` 未指定の場合、`--sort` 省略時および `--sort count` 指定時、従来と同じ頻度降順・同頻度なら casefold 後の単語の Unicode 符号位置の昇順で結果を出力しなければならない（SHALL）。同じ入力と他の引数に対し、選択される語、回数、出力形式、終了動作を変更してはならない（MUST NOT）。`--reverse` 指定時はこの表示順を適用後、最後に反転しなければならない（SHALL）。
出典：r-eb5d076e/FR-101、r-53a5f190/FR-401

#### Scenario: 既定値と明示 count の一致
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha alpha` である
- **WHEN** `--top 3` を指定し、`--sort` 省略と `--sort count` のそれぞれで実行する
- **THEN** 両者とも `(zebra,3),(alpha,2),(beta,2)` の順で成功終了し、同じ出力形式では従来と同じ出力を得る

#### Scenario: 既定順と count の最終反転
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha alpha` である
- **WHEN** `--top 3 --reverse` を指定し、sort省略と `--sort count` を両形式で実行する
- **THEN** いずれも `(beta,2),(alpha,2),(zebra,3)` の順となり、同頻度の語も含めて列全体を反転する

### Requirement: 選択済み結果の単語順表示
システムは `--sort word` 指定時、上位選択済みの単語と回数の組だけを、casefold 後の単語の Unicode 符号位置の昇順に並べなければならない（SHALL）。ロケール照合、追加の Unicode 正規化を適用してはならない（MUST NOT）。`--reverse` 未指定時は逆順にせず、指定時はこの単語順を適用後、最後に反転しなければならない（SHALL）。
出典：r-eb5d076e/FR-102、r-53a5f190/FR-401

#### Scenario: 選択済みの語を昇順表示
- **GIVEN** 入力が `Zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 3 --sort word` で実行する
- **THEN** `(alpha,1),(beta,2),(zebra,3)` の順で表示し、語と回数を維持する

#### Scenario: 非 ASCII 文字も符号位置順に並ぶ
- **GIVEN** 入力が `éclair zebra ångström Alpha` である
- **WHEN** `--sort word` で実行する
- **THEN** `alpha,zebra,ångström,éclair` の順で各回数1を表示し、ロケールに基づく並べ替えを行わない

#### Scenario: 単語順の反転と上位選択の分離
- **GIVEN** 入力が `zebra zebra zebra beta beta alpha` である
- **WHEN** `--top 2 --sort word --reverse` を両形式で実行する
- **THEN** `(zebra,3),(beta,2)` の順に表示し、低頻度のalphaを選ばない

#### Scenario: 非 ASCII の逆順
- **WHEN** 入力 `éclair zebra ångström Alpha` に `--sort word --reverse` を指定する
- **THEN** `éclair,ångström,zebra,alpha` の順に各回数1を表示する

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

### Requirement: 値なし完全名の逆順指定
CLI は値なし・既定無効の `--reverse` の完全名だけを受け付けなければならない（MUST）。複数回指定しても有効化は1回と同じで、反転を重ねて元へ戻してはならない（MUST NOT）。等号で値を付けた指定（空値を含む）は引数解析中のエラーとし、先行helpで終了した場合を除き、標準出力なし・標準エラー通知・終了コード2で入力取得前に終了しなければならない（MUST）。
出典：r-53a5f190/FR-401

#### Scenario: 反復は一度の指定と同じ
- **WHEN** 入力 `z z a` に `--reverse --reverse` と `--reverse` を各別に指定する
- **THEN** 両方とも `(a,1),(z,2)` の順で標準エラーなし・終了コード0となる

#### Scenario: 等号形式の値を拒否
- **WHEN** 存在しないファイル名と `--reverse=1` または `--reverse=` を指定する
- **THEN** reverseが値を取らない旨の引数エラーを標準エラーへ通知し、標準出力なし・終了コード2となり、入力を取得しない

#### Scenario: 値付き指定とhelpは処理順による
- **WHEN** ファイル名なしで `--reverse=1 --help` と `--help --reverse=1` を各別に指定する（空値の `--reverse=` も同様）
- **THEN** 前者はreverseの値付き指定エラー・標準出力なし・終了コード2、後者はhelpを標準出力へ表示・標準エラーなし・終了コード0となり、いずれも入力を取得しない

### Requirement: 逆順短縮形の拒否と既存解析の優先順
CLI は `--r`・`--rev` 等の完全名より短い前方一致名を未認識引数として扱わなければならない（MUST）。拒否を全引数の事前検査にせず、既存のhelpおよび型・選択肢・値欠落エラーの優先順を維持しなければならない（MUST）。それらによる終了がなく必須引数を満たす場合は、未認識引数を解析後の数値下限検査より先に標準エラーへ通知し、標準出力なし・終了コード2で入力取得前に終了しなければならない（MUST）。
出典：r-53a5f190/FR-401

#### Scenario: 一意な短縮形も拒否
- **WHEN** 存在しないファイル名と `--r`、`--rev`、`--revers`、`--rev=1` を各別に指定する
- **THEN** 各指定を未認識引数として通知し、標準出力なし・終了コード2となり、入力を取得しない

#### Scenario: 短縮形があってもhelpは終了できる
- **WHEN** ファイル名なしで `--rev --help` または `--help --rev` を指定する
- **THEN** helpを標準出力へ表示し、標準エラーなし・終了コード0で入力取得前に終了する。短縮形を逆順指定として受理したとは扱わない

#### Scenario: 選択肢エラーが短縮形より優先
- **WHEN** ファイル名と `--rev --sort bad` または `--sort bad --rev` を指定する
- **THEN** sortの不正値を標準エラーへ通知し、標準出力なし・終了コード2となる

#### Scenario: 短縮形とファイル名欠落
- **WHEN** ファイル名なしで `--rev` または `--rev --top 0` を指定する（help・型・選択肢・値欠落エラーなし）
- **THEN** `the following arguments are required: filename` を標準エラーへ通知し、未認識の `--rev` やtopの下限診断を通知せず、標準出力なし・終了コード2で入力取得前に終了する

#### Scenario: 短縮形が数値下限より優先
- **WHEN** ファイル名と `--rev --top 0` または `--top 0 --rev` を指定する
- **THEN** topの下限診断でなく未認識の `--rev` を標準エラーへ通知し、標準出力なし・終了コード2となる

### Requirement: 絞り込みと上位選択後だけを反転する
CLI は指定語除外、回数上下限・長さ上下限の絞り込み、頻度によるtop選択、sortの表示順適用を終えた結果だけを反転しなければならない（MUST）。選択集合・実回数・既定10件・選択境界の同頻度解決を変えず、全候補から低頻度語を選び直してはならない（MUST NOT）。
出典：r-53a5f190/FR-401

#### Scenario: 全絞り込みとの共通部分を先に選ぶ
- **WHEN** 入力 `a a bb bb cc cc ddd ddd eeee eeee ff ff ff` に `--exclude BB --min-count 2 --max-count 2 --min-length 2 --max-length 3 --top 2 --reverse` を指定する
- **THEN** `(ddd,2),(cc,2)` の順に表示し、除外した語・条件外の語を補充しない

#### Scenario: 同頻度の選択境界を変えない
- **WHEN** 入力 `zebra zebra beta alpha` に `--top 2 --reverse` を指定する
- **THEN** `(alpha,1),(zebra,2)` を表示し、betaを選ばない

#### Scenario: 既定件数で選んだ列だけを反転
- **GIVEN** 入力にaが1回、bからkが各2回現れる
- **WHEN** topを省略し `--reverse` を指定する
- **THEN** kからbの10語を各回数2で表示し、aを含めない

### Requirement: 逆順の両形式と割合と空結果
CLI はtextの行順とjsonの配列要素順だけを反転し、語・回数・既存構造・改行・文字エスケープを変えてはならない（MUST NOT）。percentの分母は指定語除外後、回数・長さの絞り込みとtop前の総回数を維持し、値・丸め・表現を変更してはならない（MUST NOT）。空結果と1件結果は不変とし、空結果はtextが空文字、jsonが `[]\n`、標準エラーなし・終了コード0でなければならない（MUST）。
出典：r-53a5f190/FR-401

#### Scenario: 両形式の具体出力
- **WHEN** 入力 `zebra zebra zebra beta beta alpha` に `--top 2 --reverse` を指定する
- **THEN** textは `2\tbeta\n3\tzebra\n`、jsonは `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]` と末尾改行を出し、標準エラーなし・終了コード0となる

#### Scenario: 割合は絞り込みや反転で変わらない
- **WHEN** 入力 `the the long long long bb bb cc cc a` に `--exclude THE --min-count 2 --max-count 2 --min-length 2 --max-length 2 --top 2 --sort word --percent --reverse` を指定する
- **THEN** 分母は8のままで、textは `2\tcc\t25.00%\n2\tbb\t25.00%\n`、jsonは `[{"word": "cc", "count": 2, "percent": "25.00"}, {"word": "bb", "count": 2, "percent": "25.00"}]` と末尾改行になり、標準エラーなし・終了コード0となる

#### Scenario: 空結果を変えない
- **WHEN** 空入力・記号のみ・全語除外・全語が条件外・有効な上下限逆転のそれぞれを、reverse指定で両形式・percentありなしで実行する
- **THEN** 各形式の空結果を正常に返し、仮行・NaN・ゼロ除算を発生させない

#### Scenario: 1件結果を変えない
- **WHEN** 入力 `z z a` に `--top 1 --reverse` を両形式で指定する
- **THEN** zの2回だけを表示し、反転なしと同じ出力になる

### Requirement: 逆順省略時と既存引数の互換性
CLI はreverse省略時の出力を従来と同じにしなければならない（MUST）。help・usageの追加記載以外、既存引数・省略形・完全名限定・引数終端・入力失敗の終了動作を変更してはならない（MUST NOT）。有効なreverse指定時も入力取得・UTF-8復号失敗は標準出力なし・標準エラー通知・終了コード1でなければならない（MUST）。
出典：r-53a5f190/FR-401

#### Scenario: 省略時の回帰照合
- **WHEN** reverseを省略し、各形式・percentありなし・sort省略/count/word・除外・回数と長さの上下限・topの組合せを変更前後で実行する
- **THEN** 標準出力・標準エラー・終了コードが一致する（追加help・usage記載のみ例外）

#### Scenario: 既存省略形と完全名限定
- **WHEN** 入力 `z z a` に `--t 2 --f json --so word --p --e absent --ex missing --reverse` を指定し、別途 `--min-c 1`・`--max-c 2`・`--min-l 1`・`--max-l 2` を各別に試す
- **THEN** 有効指定はz、aの順でそれぞれ2回・66.67と1回・33.33を既存json構造で返し、短縮した上下限指定は従来どおり引数エラー・標準出力なし・終了コード2となる

#### Scenario: 値の位置の逆順指定は値欠落
- **WHEN** 存在しないファイル名と `--exclude --reverse`、`--max-length --reverse`、`--exclude --rev` を各別に指定する
- **THEN** `--reverse` や `--rev` を値として消費せず、前のオプションに対応する `argument --exclude: expected one argument` または `argument --max-length: expected one argument` を標準エラーへ通知し、標準出力なし・終了コード2で入力取得前に終了する

#### Scenario: 逆順名と同じ除外値は等号で渡す
- **WHEN** 入力 `reverse reverse pear` に `--exclude=--reverse` を指定する
- **THEN** `--reverse` を除外値として受理し、逆順を有効化せず、`2\treverse\n1\tpear\n` を標準出力へ出し、標準エラーなし・終了コード0となる

#### Scenario: 引数終端後はファイル名
- **WHEN** 内容 `pear` の `--reverse` という名前のファイルを `-- --reverse` で指定する
- **THEN** オプションでなくファイル名として読み、`1\tpear\n` を出して正常終了する

#### Scenario: 入力失敗を空結果で隠さない
- **WHEN** 存在しないファイルまたは不正UTF-8のファイルに `--reverse --min-length 3 --max-length 2` を両形式で指定する
- **THEN** 入力エラーを標準エラーへ通知し、標準出力なし・終了コード1となる

### Requirement: ヘルプで逆順の契約を説明する
CLI はhelpに `--reverse` が値なし・既定無効・完全名限定であり、絞り込みとtop選択とsort表示順の後に最後に反転し、両形式に効き、percentの値と分母を変えないことを説明しなければならない（MUST）。既存説明とhelpの終了優先順を維持しなければならない（MUST）。
出典：r-53a5f190/FR-402

#### Scenario: 入力なしで逆順の用途を読む
- **WHEN** ファイル名なしで `--help` または `--reverse --help` を指定する
- **THEN** 上記説明と既存選択肢の説明を標準出力へ表示し、標準エラーなし・終了コード0で入力取得前に終了する

### Requirement: 逆順と互換性の自動試験
開発担当者が実行できる自動試験を追加し、本差分の全契約を具体的期待値と照合しなければならない（MUST）。両形式、既定/count/word、同頻度・top境界、全絞り込み、percent、空・1件、省略互換、反復、値付き指定、短縮形、helpとの順序、既存省略形、終了動作を検証しなければならない（MUST）。出力の存在だけを合格根拠にしてはならない（MUST NOT）。
出典：r-53a5f190/FR-403

#### Scenario: 既存help互換比較の限定保守
- **GIVEN** `tests/test_cli.py` の `test_max_length_compatibility[help-columns-*]` は既存の `--max-length` 追加ブロックを除いて旧版と説明を比較する
- **WHEN** `--reverse` 追加後のhelpを各既存表示幅で旧版と比較する
- **THEN** 新版に `--reverse` ブロックがあることと本差分の説明契約を検証し、その追加ブロックだけも比較対象から除外する。`--max-length` の既存検証と、残る既存説明すべての正規化後の完全一致を維持する
- **AND** `cli-parser-test-compatibility` の「試験保守の変更範囲を守る」は過去の保守工程の範囲であり、今回の機能追加とこのhelp比較保守を禁止しない。既存試験の削除・スキップ・他の期待値の弱化、target対応表・変異注入・証拠検査の変更は許可しない

#### Scenario: 具体的な期待値で誤りを検出
- **WHEN** 追加試験と既存の回帰試験を実行する
- **THEN** 語・回数・順序・割合・改行、標準エラー・終了コードを照合し、top前反転、sort前反転、反復で元に戻る動作、分母変更、短縮形受理、一律早期拒否によるhelp優先順破壊、既存省略形拒否を検出する
