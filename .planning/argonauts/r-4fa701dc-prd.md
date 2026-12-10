# r-4fa701dc

## _bmad-output/initiative-r-4fa701dc/prd/prd-r-4fa701dc.md

---
title: "wordfreq 単語先頭表示の追加要求"
template: prd
version: 1.1.0
status: final
created: "2026-12-09"
updated: "2026-12-09"
---

# wordfreq 単語先頭表示の追加要求

## Table of Contents

- [Document purpose](#document-purpose) — 目的と入力
- [Vision](#vision) — 列順だけを選べる追加機能
- [Users and journeys](#users-and-journeys) — CLI利用者の必要
- [Glossary](#glossary) — 列順と表示順の区別
- [Features and requirements](#features-and-requirements) — FR-401〜FR-405
- [Rules](#rules) — RULE-401〜RULE-403と親規則
- [Non-goals](#non-goals) — 変更しない範囲
- [MVP scope](#mvp-scope) — 今回の一括範囲
- [Success metrics](#success-metrics) — 成果測定と技術確認の区別
- [Change boundary](#change-boundary) — 既存契約との境界
- [API contract and versioning](#api-contract-and-versioning) — CLI互換性
- [Developer experience](#developer-experience) — helpと試験の確認範囲
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・受入担当に、`--word-first` の追加範囲と維持する契約を伝える、機能単位のPRD。詳細な引数境界や失敗時の動き、実装方式は後続仕様で決める。本書の作成は機能の実装・検証完了を意味しない。

根拠は `.argonauts-line/request.md`。親文書は `_bmad-output/product/prd/prd-product.md`。`.argonauts-line/inputs.json` が指定する既存仕様8件を互換性の根拠として参照し、`.argonauts-line/learnings.json` は空である。

## Vision

ローカルのテキストを調べるCLI利用者が、text形式で単語を先頭に読めるようにする。集計結果や行の並びではなく、行内の列順だけを任意に切り替える。指定しない利用者とJSON利用者の既存出力を守る。

## Users and journeys

対象は親文書のCLI利用者。入力ファイルと既存の条件を指定し、必要なときだけ `--word-first` を付けて結果を読む。割合が必要なら `--percent` を併用する。この必要をFR-401〜FR-403が実現し、操作の確認をFR-404、検証をFR-405が支える。実在する人物の利用談は入力にないため追加しない。

## Glossary

| 用語 | 意味 |
|---|---|
| 列順 | text形式の各行内で単語・回数・任意の割合を置く順序 |
| 表示順 | 選択済み結果の行の並び。列順とは別で、既存の `--sort` が指定する |
| 単語先頭表示 | `--word-first` による、単語を各行の第1列とする表示 |
| 割合 | 親文書のRULE-4による百分率。分母・丸め・表記の意味は変更しない |
| TAB | 列を区切るタブ文字 |

## Features and requirements

各要求の根拠は今回の依頼。FRは利用者の能力と確認できる結果を示し、端の場合のシナリオは後続仕様へ渡す。

| ID | 要求 | 確認できる結果 |
|---|---|---|
| FR-401 | CLI利用者は、text形式で値を取らない `--word-first` を指定して単語先頭表示を選べる。 | 各行が「単語<TAB>回数」の列順になる。 |
| FR-402 | CLI利用者は、text形式で `--word-first` と `--percent` を併用して割合も読める。 | 各行が「単語<TAB>回数<TAB>割合%」の列順になる。 |
| FR-403 | CLI利用者は、json形式では `--word-first` の有無によらず従来の出力を得られる。 | 同じ入力と他の選択肢に対し、JSON出力が指定の有無で一致する。 |
| FR-404 | CLI利用者は、`--help` で単語先頭表示の指定方法を確認できる。 | helpに `--word-first` の説明が追加される。 |
| FR-405 | 開発担当者は、追加した自動試験で単語先頭表示と既存互換性を検証できる。 | FR-401〜FR-404と本書の規則に対し、具体的な期待結果との照合結果を得られる。 |

## Rules

- RULE-401: `--word-first` は既定で無効。未指定時の両形式の出力は従来どおりとする。help・usageへの追加記載はこの出力維持の対象外。
- RULE-402: `--word-first` は `--min-count`・`--max-count`・`--min-length`・`--max-length` と同じく完全名のみを受け付け、短縮形を受け付けない。他の既存選択肢とその短縮形の動作を変えない。
- RULE-403: 単語先頭表示によって、単語の選び方、行の表示順、回数、割合の値を変えない。変更はtextの単語列と回数列の位置に限定し、その他の出力表現を維持する。

親文書のRULE-1〜RULE-9を再定義しない。とくにRULE-2の選択と表示順、RULE-4の割合、RULE-7の除外、回数・長さの上下限を維持する。

## Non-goals

新しい絞り込み、行の並べ替え方式、割合計算法、JSONの列順変更、第三の出力形式、短縮形の新設は対象外。既存の入力取得・正規化・エラー契約や、他の選択肢の短縮形を一括変更しない。先行工程の人確認待ちを、本機能の試験合格で解消済みにしない。

## MVP scope

今回の範囲はFR-401〜FR-405とRULE-401〜RULE-403を一括で満たす追加。依頼は列順の小さな変更に限定されており、分割・後送りを追加しない。本工程はこのPRDと付随する記録のみを作成し、製品コード・試験・既存仕様・親文書は変更しない。

## Success metrics

親文書の方針を維持し、利用者成果の現状値・数値目標・測定条件を新設しない。作業完了率や誤集計の見逃し率の成果測定は今回も範囲外・未検証とする。後続の技術受入はFR-405の試験結果と要求への適合で判断し、それを利用者成果の実証や人の承認とは扱わない。

## Change boundary

追加するのは値なし・既定無効の `--word-first`、指定時のtext列順、help説明、自動試験。jsonは指定しても現行と同じであり、割合の有無それぞれで既存の構造・値・順序・表現を保持する。未指定時にはtextも従来の「回数<TAB>単語」、割合ありなら「回数<TAB>単語<TAB>割合%」を維持する。

既存の割合表示仕様と表示順仕様が定めるtext列順に対しては、今回の指定時だけ単語列と回数列を交換する追加契約となる。最小単語長仕様に残る旧省略形の記述は今回の互換性基準に戻さず、親文書と最大単語長仕様の完全名限定を維持する。既存の未実装という条件付き記述も、新たな未対応理由にはしない。

## API contract and versioning

公開面はCLIの選択肢と標準出力。既存利用者の移行は要求しない。本依頼を超える将来の互換性保証、版付け・廃止方針は追加しない。パーサーの実装方式は後続設計に委ね、全体の省略形を無効にしてRULE-402を満たしたことにはしない。

## Developer experience

FR-404のhelp説明は、値なし、既定無効、完全名限定、textの単語先頭列順、割合併用時の列順、json不変を確認できるものとする。FR-405は指定あり・なし、割合あり・なし、両形式、既存の選択・表示順・絞り込みとの併用、完全名限定と既存短縮形の維持を検証対象とする。

`.argonauts-line/review.json` の4件は、後続の仕様・試験担当が次の観点を具体化する際の入力とする。依頼者の新たな方針選択ではなく、既存契約と照合する技術上の確認事項であり、本PRDでは詳細シナリオを確定しない。

- FR-401・RULE-401：値付き指定と反復指定の扱いを明記し、値なしという契約と照合する。
- FR-404：helpと不正な値付き指定の併用を両方の引数順で確認し、既存のhelp処理順との互換性をシナリオで固定する。
- FR-405・RULE-403：列順の試験には単語と回数の文字列が異なる入力を用い、列を交換しない誤実装を検出する。同じ文字列になる数字語だけを列順判定の根拠にしない。
- RULE-402：短縮形を拒否する診断の確認観点を、最大出現回数仕様の短縮形シナリオと揃える。完全名の案内を必須とする新たな契約は追加しない。

具体的な境界入力・失敗時の終了コードや診断・helpとの優先関係は後続仕様で定める。ここでは自動試験を追加・実行したとは主張しない。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md

# Spec Delta

## MODIFIED Requirements

### Requirement: 試験保守の変更範囲を守る

後続の変更は対象境界試験の値と、target対応表の `runtime-exclusion` を `test_exclude_parser_tracer` から `test_exclude_parser` に変える1行だけに限定しなければならない（MUST）。ただし単語先頭表示の追加では、新機能の製品コード・追加試験と、下記の既存help試験4件の期待更新を許可する。それ以外の2行、検出先の試験・tracer・変異注入・証拠検査・他の試験・依存関係を変更してはならない（MUST NOT）。試験の削除・スキップ・期待の弱化や版別の製品分岐で合格させてはならない（MUST NOT）。既存製品契約と先行工程の人確認待ちを維持する。

出典：r-90a78ef7/FR-201、r-90a78ef7/FR-202、r-4fa701dc/FR-404、r-4fa701dc/FR-405

#### Scenario: 差分で保守範囲を確認する
- **WHEN** 後続の修正差分と全試験の結果を確認する
- **THEN** 先行の境界保守は `tests/test_cli.py` の対象境界値とtarget対応表の `runtime-exclusion` 1行だけとし、今回の新機能と下記help期待更新以外に変更がない。`global-negative` は `test_exclude_legacy_parser_boundaries`、`help-hyphens` は `test_exclude_help` の現行値を保ち、変異注入と証拠検査、無関係な試験と製品機能も保持されている。JUnitの境界照合と修正前後の失敗一覧比較は試験コード外の検証記録で行い、既存文書差分や人確認待ちを解消済みと扱わない

#### Scenario: 3幅のhelp比較は追加ブロックだけを免除する
- **GIVEN** 既存のhelp-columns試験が表示幅20・40・80で既存説明の完全なブロックを比較する
- **WHEN** 単語先頭表示の追加に伴い、この3件の期待条件を更新する
- **THEN** 既存の `--max-length` 追加ブロックの検証を残し、比較先だけにある `--word-first` ブロックを新たに免除する。その存在と値なし・既定無効・完全名限定・text列順・percent列順・json不変を別途検証し、既存の各選択肢の説明全体の一致比較と必須キー検査を維持する。新ブロック以外の相違を許容しない

#### Scenario: 割合helpの記号数検査を既存説明に限定する
- **GIVEN** 既存の `test_percent_help_contract` はhelp全体の `%` が2個であることを検査している
- **WHEN** 単語先頭表示の列順説明にも `%` が追加される
- **THEN** 新しい `--word-first` ブロックだけを除いたhelpに対して `%` が2個という既存期待を維持する。既存の説明要素・`[--percent]`・値なしの検査を残し、help全体の `%%` 禁止も維持する。新ブロックの列順はword-first-outputのhelp契約で別途検証する。help全体の記号数を理由なく増やす、記号数検査を削除する、既存説明の変化を許す更新は認めない

## openspec/changes/r-4fa701dc/specs/result-ordering/spec.md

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

## openspec/changes/r-4fa701dc/specs/word-first-output/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べるCLI利用者が、集計結果を変えずにtextの各行を単語から読めるようにする。列順の選択、既定出力とJSONの互換性、引数・help・自動試験の確認契約を定める。

## ADDED Requirements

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

## openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md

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

## _bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md

---
name: wordfreq-word-first
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-401〜FR-405 と RULE-401〜RULE-403 の単語先頭表示
status: final
created: '2026-12-09'
updated: '2026-12-09'
binds: [FR-401, FR-402, FR-403, FR-404, FR-405, RULE-401, RULE-402, RULE-403]
sources:
  - ../prd/prd-r-4fa701dc.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-4fa701dc/specs/word-first-output/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/result-ordering/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/formatters.py
  - ../../../wordfreq/aggregator.py
  - ../../../tests/test_cli.py
  - ../../../tests/test_formatters.py
  - ../../../pyproject.toml
---

# Architecture Spine — 単語先頭表示

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**を継承する。列順をtextの直列化だけに閉じ込める。既存の選択・表示整列・割合経路は増やさない。これは実装前の整合契約であり、機能実装や人の受入の完了記録ではない。

## Inherited Invariants

親は[製品spine](../../product/architecture-product/architecture-product.md)。以下はread-onlyで継承し、親IDを変更しない。既存text列順の規定には、今回の仕様差分が指定時だけの交換を追加する。親の文字列化責務・共通データ契約を変更しない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品spine | CLIのみ配線。葉間依存禁止、formattersが文字列化を所有 |
| AD-2 | 製品spine | 正規化済み語・回数の共通pairs、formatterは順序保存 |
| AD-3 | 製品spine | 入力失敗の通知・終了と正常stdoutの分離 |
| AD-4 | 製品spine | ローカル同期呼出し、入力読取りのみ、永続・外部基盤なし |
| AD-5 | 製品spine | 除外後・全選別/top前総数の別渡し、一引数互換 |
| AD-6 | 製品spine | 共通整数half-up・小数2桁と既存表現 |
| AD-7 | 製品spine | top後の表示整列をCLIのみ所有 |
| AD-8 | 製品spine | 最小回数選別、非破壊・既存検査順 |
| AD-9 | 製品spine | casefold後符号位置数の最小長選別 |
| AD-10 | 製品spine | 値全体casefold完全一致除外・残存全件分母 |
| AD-11 | 製品spine | 最大回数の包含上限・逆転時にも入力取得 |
| AD-12 | 製品spine | 最大長の包含上限・逆転時にも入力取得 |

## Invariants & Rules

```mermaid
flowchart TD
    CLI[CLI: parse and compose] --> SRC[sources: read only]
    CLI --> TOK[tokenizer: extract and normalize]
    CLI --> AGG[aggregator: counts and selection]
    CLI --> FMT[formatters: serialization and shared percent]
    FMT --> TEXT[text: optional column exchange]
    FMT --> JSON[JSON: unchanged]
```

図の矢印は依存許可方向。TEXT/JSONはformatters内の責務で、別の集計経路ではない。

### AD-401 — 列順はtext直列化の引数に限定する

- **Binds:** FR-401、FR-402、FR-403、RULE-401、RULE-403、CLIとformatters。
- **Prevents:** pairsの組順交換、JSONへの引数漏出、文字列後加工、形式別の再集計・再ソート。
- **Rule:** `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str` にだけkeyword-onlyの真偽値を追加する。CLIはtextかつ指定ありの時だけ `word_first=True` を渡す。未指定textと全JSONは既存の呼出し形（割合なしは一引数、ありは `total_count` の別渡し）を維持する。`format_json` の署名・実装に新フラグを追加しない。両形式へ同じ意味・順序のpairsと同じ総数を渡し、それらを変更しない。textは各ペアを直接整形し、Falseなら `回数\t単語\n`、Trueなら `単語\t回数\n`。割合ありは共通helperによる `\t割合%` を第3列に追加する。列名・集計行なし、タブ・末尾改行・正規化語・実回数を維持する。空textは0バイト。JSONは割合有無それぞれで既存の型・キー順・配列順・ASCIIエスケープ・空白・改行を保持する。出力済み文字列の分割・再結合では交換しない。

### AD-402 — 完全名制約とhelp優先順を既存parser内に閉じ込める [ADOPTED]

- **Binds:** FR-401、FR-404、RULE-401、RULE-402、CLIと引数試験。
- **Prevents:** 全オプションの短縮形無効化、argv先走査によるhelp優先順の変化、JSON時の引数検査省略。
- **Rule:** `WordfreqParser` の既存構成を維持し、`--word-first` は `action="store_true"`・既定False。反復は一回と同じで位置引数を消費しない。既存の候補絞り込みの完全名限定集合にこの名前を加え、全体の `allow_abbrev` は無効化しない。値付き指定はparserのaction処理時に拒否し、`true`/`false`/空の診断は差分仕様の `argument --word-first: ignored explicit argument '値'` を含む。短縮形は未認識引数とし、helpなしではstdout空・終了2・入力取得前に通知する。先行helpは値付き指定より優先し、先行値付き指定は後続helpより優先する。短縮形とhelpの併用は両順序でhelp・stderr空・終了0とする。先走り拒否を追加しない。既存短縮形、回数・長さの完全名限定、`--`、既存の解析→top→min-count→min-length→指定max-count→指定max-length→入力の順と入力失敗終了1を維持する。helpは値なし・既定無効・完全名限定・textの2列/割合3列・JSON不変を示し、既存説明を保持する。

### AD-403 — 追加証拠と既存help互換の境界を固定する [ADOPTED]

- **Binds:** FR-405、FR-401〜FR-404、RULE-401〜RULE-403、追加試験と既存回帰。
- **Prevents:** 同一文字列の語と回数による誤合格、JSON構造比較だけでの表現変更見逃し、既存検出器の弱化。
- **Rule:** [word-first-output仕様](../../../openspec/changes/r-4fa701dc/specs/word-first-output/spec.md)と残る3仕様差分の全シナリオを、固定期待stdout・stderr条件・終了コード・入力取得有無で照合する。formatter単体ではFalse/True・総数None/正整数/空総数0、非破壊と意図的な非頻度順pairsを確認する。CLIでは両形式・割合有無・指定有無・全絞り込みとtop→sortの接続・空・逆転・入力失敗・反復・値付き・短縮形・既存省略形・help両順序を検証する。`apple apple banana`のように語と回数の文字列が異なる入力を使う。丸めは仕様のapple1語/z31語による `3.13%` を固定期待とする。JSONは生文字列でも照合し、追加前の未指定出力を互換基準とする。既存help期待の更新は[試験保守差分](../../../openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md)の4件だけ。幅20/40/80の3件は既存max-length追加検証を残し、新word-firstブロックだけを比較免除して別途内容検証する。割合help1件は同ブロック除外後の既存 `%` 2個検査を維持し、help全体の `%%` 禁止も残す。既存説明全体比較・必須キー・tracer・変異注入・target対応・証拠検査・他試験・依存を変えず、削除・skip・期待弱化・製品の版別分岐で通さない。実装・検証担当は、試験保守仕様のJUnit境界照合と修正前後の失敗一覧比較を試験コード外の検証記録へ保存し、使用interpreter・コマンド・出力ファイルを明示する。先行保守の証拠を今回の実行結果と混同しない。

## Stack

観測seedであり対応版の保証・新しい版固定ではない。新依存なし、実行時は既存の標準ライブラリのみ。

| Name | Version |
| --- | --- |
| Python（本設計の実測） | 3.14.9 |
| wordfreq（既存宣言） | 0.1.0 |

既存開発依存は版未固定のpytest。本interpreterには未導入であり、本工程で製品試験を実行したとはしない。2026-12-09に[Python 3.14 argparse公式文書](https://docs.python.org/3.14/library/argparse.html)を確認し、store_true・help・省略形の用途を既存コードと照合した。公式文書の表示版3.14.10は実測版と区別する。

## Structural Seed

既存の `python3 -m wordfreq` を起点に、CLIの解析/形式分岐とformat_textを拡張し、formatter単体・CLIの追加試験を置く。CLIが所有する選択済みpairsと割合総数は従来どおり。新設定・共有状態・データ移行なし。

配備・環境・運用は親AD-4を維持する。単一のローカル同期プロセスで読み取り、stdout/stderrへ出力する。サーバー、外部provider、永続DB、ネットワーク、認証・秘密・監視基盤を追加しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-401 単語先頭指定 | CLI、format_text | AD-401、AD-402、親AD-1・AD-2 |
| FR-402 割合との併用 | CLI、formatters | AD-401、親AD-5・AD-6 |
| FR-403 JSON不変 | CLI、format_json | AD-401、AD-403、親AD-2 |
| FR-404 help説明 | parser、help試験 | AD-402、AD-403 |
| FR-405 自動試験 | tests | AD-403 |
| RULE-401 既定無効 | CLI、format_text | AD-401、AD-402 |
| RULE-402 完全名限定と既存短縮形 | WordfreqParser | AD-402 |
| RULE-403 列以外を不変 | CLI、aggregator、formatters | AD-401、AD-403、親AD-2・AD-5〜AD-12 |

## Deferred

- helperの局所変数・追加試験のファイル名や分割はコード所有。署名・共有データ・処理順・シナリオの意味は委譲し直さない。
- 各引数の全具体例・診断条件・固定出力は4仕様差分が正。既存の採用仕様との追加接続であり、未実装という過去記述による省略は認めない。
- 配布・対応OS/Python・CI・リリース方式は配布要求承認時に親Deferredと共に見直す。今回のローカル文書検査で両指定Pythonの試験成功や全環境対応を主張しない。
- 性能・大容量・ストリーミング・出力書込み失敗保証は別要求時に見直す。新しい制限・保証は追加しない。
- 先行の `human_needed`、`unclassified/unresolved/null/flagged`、`unverified/flagged`、low security OPEN2、Nyquist/source-scope/UI hookの保留を継承する。先行文書のpass/completeや本書finalで解除せず、利用者成果の実証・人の承認に変換しない。成果測定の再開は依頼者が求めた時のみ。

## Open Questions

本設計の進行を止める新規未決・未解消仮定・親決定との衝突はない。先行の人確認待ちは維持する。
