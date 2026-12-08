# r-637e51ee

## _bmad-output/initiative-r-637e51ee/prd/prd-r-637e51ee.md

---
title: "wordfreq 最大単語長の指定"
template: prd
version: 1.1.0
status: final
created: "2026-12-08"
updated: "2026-12-08"
---

# wordfreq 最大単語長の指定

## Table of Contents

- [Document purpose](#document-purpose) — 依頼と参照元
- [Vision](#vision) — 長すぎる語を除いた頻出語確認
- [Users and journeys](#users-and-journeys) — CLI利用者の利用の流れ
- [Glossary](#glossary) — 最大単語長の意味
- [Features and requirements](#features-and-requirements) — 追加能力 FR-301〜FR-303
- [Rules](#rules) — 既存機能との関係 RULE-301〜RULE-303
- [Non-goals](#non-goals) — 変更しない範囲
- [MVP scope](#mvp-scope) — 今回の一括範囲
- [Success metrics](#success-metrics) — 技術確認と利用成果の区別
- [Change boundary](#change-boundary) — 仕様への引継ぎと互換性
- [Open questions](#open-questions) — 未決なし

## Document purpose

依頼 r-637e51ee の最大単語長指定について、設計・実装・受入担当が使う追加要求を定める。機能単位の能力と境界を記し、引数処理・エラー時の動作・境界条件の詳細は次工程の仕様で定める。本工程ではコードや承認済み仕様を変更しない。

根拠は `.argonauts-line/request.md`。入力一覧・番号割当は `.argonauts-line/inputs.json`、学習入力は `.argonauts-line/learnings.json`（空）。既存製品の目的と契約は `_bmad-output/product/prd/prd-product.md`、詳細は `openspec/specs/` の `minimum-word-length`、`minimum-word-count`、`maximum-word-count`、`result-ordering`、`word-exclusion`、`word-frequency-percentage`、`cli-parser-test-compatibility` の各 `spec.md` を参照する。

## Vision

ローカルテキストを調べるCLI利用者が、長すぎる語を外して頻出語を確認できるようにする。入力ファイルを変えず、既存の絞り込み・上位選択・表示を組み合わせて使い、上限を指定しない利用者には従来の結果を保つ。

## Users and journeys

対象は製品PRDと同じローカルテキストを調べるCLI利用者。職種や実利用の物語は追加せず、依頼の操作を能力の利用順として整理する。利用者はファイルと最大単語長を指定して絞った結果を読み（FR-301）、必要に応じて指定方法をhelpで確認する（FR-302）。開発担当者は自動試験で追加機能と互換性を確かめる（FR-303）。

## Glossary

| 用語 | 意味 |
|---|---|
| 最大単語長 | 現行の字句抽出・casefold後の語について、Unicodeコードポイント数で測る長さの上限。書記素数・バイト数ではない |
| 候補語 | 指定語除外・回数・長さの各条件を満たし、上位選択の対象となる語 |
| 上位選択 | 候補語から既存の頻度順・同頻度時の語順で指定件数まで選ぶこと（親 RULE-2） |
| 割合の分母 | 指定語除外後、回数・長さの絞り込みと上位選択前の総出現回数（親 RULE-4） |

## Features and requirements

いずれも依頼本文を根拠とし、FR-301は既存のtext・JSON両形式に適用する。

| ID | 利用者ができること | 確かめられる結果 |
|---|---|---|
| FR-301 | CLI利用者は `--max-length N` で結果に残す単語の最大長を指定できる | casefold後の長さがN以下の候補語による頻出語結果を得る |
| FR-302 | CLI利用者は `--help` で最大単語長の指定方法を確認できる | 追加した選択肢の用途と指定条件を説明から確認できる |
| FR-303 | 開発担当者は最大単語長と既存機能の互換性を確認する自動試験を実行できる | 依頼の振る舞いを具体的な期待結果と照合した合否を得る |

## Rules

- RULE-301: 最大単語長は既存の最小単語長と同じ長さの尺度で判定し、字句抽出・casefold・残る語の実回数を変更しない（親 RULE-1・RULE-6）。
- RULE-302: 最大長も他の絞り込み条件とともに上位選択前に適用し、`--sort` は選択済み結果の表示順だけを変える（親 RULE-2）。
- RULE-303: `--percent` の分母を最大長による絞り込みで減らさない。指定語除外後の総回数を維持する（親 RULE-4・RULE-7）。

## Non-goals

書記素認識・追加のUnicode正規化・語分割変更、入力経路や出力形式の追加、既存引数の意味変更は行わない。最大単語長以外の新しい絞り込みも追加しない。既存仕様の歴史的記述を一括修正したり、先行工程の人確認を本依頼の技術試験で承認済みにしたりしない。

## MVP scope

FR-301〜FR-303とRULE-301〜RULE-303を今回の範囲とする。機能追加・help説明・自動試験は一体であり、切り分けて延期しない。後続版の機能・期限・性能目標は追加しない。

## Success metrics

本依頼の技術的な完了確認は、FR-303の試験で機能、既存機能との併用、最大単語長を指定しない場合の互換性を確認し、FR-302の説明を確かめること。試験合格は利用成果の実証ではない。親PRDで成果指標による受入は範囲外・未検証とされているため、新たな数値目標や実利用者の測定を追加しない。

## Change boundary

親PRDのNon-goalsにある「最大単語長」は本依頼で追加する対象となる。ただし、本工程では親PRD自体を更新せず、製品文書の更新工程へ引き継ぐ。親 FR-7・RULE-6の最小長、FR-6・FR-9の回数条件、FR-8の指定語除外を維持し、新しい最大長条件を併用する。

次工程の仕様・試験は、依頼で確定している次の条件を失わず具体化する。ここで新たな方針は選ばない。

- 長さがNと等しい語は残し、Nより長い語だけを外す。省略時は上限を設けず、今と同じ結果にする。
- Nが1未満なら `--min-length` と同じく条件が分かる文で通知し、終了コード2にする。この下限検査は、最大長が最小長未満の場合の空結果判定より先に行う。整数表記・反復指定・複合エラーなどの細部は、現行の最小長の契約と照合して仕様化する。
- `--min-length` と併用でき、有効な最大長が最小長未満でも引数エラー・自動補正にせず、空結果とする。`--max-length 0` を単独指定した場合は、既定の最小長1との比較による正常な空結果ではなく、下限違反で終了コード2になることを試験する（FR-301・FR-303）。
- FR-303のNが1未満の試験値は `0` と `-1` とし、Python 3.12・3.14の両方で下限違反の通知と終了コード2を確認する。`-1_0` のように版によって値欠落扱いになる表記を、下限検査の代用にしない（`cli-parser-test-compatibility/spec.md` の前例に従う）。
- 最大長で外してから `--top` の上位選択を行い、その後に `--sort` を適用する。割合の分母・書式は既存契約を保つ。
- `--max-length` は完全名のみを受け付け、短縮形を拒否する。`--min-count`・`--max-count`・`--min-length` および他の既存選択肢と省略形の現在の動作を変えない。
- helpに説明を追加し、長さがNと等しい場合、casefold後の長さ、最大単語長を指定しない場合の互換性、Nが1未満の場合、上下限併用、上位選択、表示順、割合の分母、完全名限定を自動試験で照合する。出力の存在だけを合格根拠にしない。

`minimum-word-length/spec.md` の旧省略形の受理や、旧仕様のsort・percent未導入という条件は、現行全体の記述ではない。製品PRDのChange boundaryと本依頼の「既存動作を変えない」を優先して差を仕様工程へ引き継ぎ、旧契約へ戻さない。

先行工程の `human_needed`・未分類仮定・禁止条件・未確認事項は製品PRDの記録を保持する。本書は実装済み・受入済みの宣言ではない。実装後には本書と製品PRDを再照合し、学びと変更を更新する。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md

# maximum-word-length Spec Delta

## Purpose

ローカルのテキストを調べるCLI利用者が、長すぎる語を除いた頻出語を確認できるようにする。最大長の境界と引数、既存の絞り込み・上位選択・表示との併用、省略時の互換性を定める。

## ADDED Requirements

### Requirement: 正規化後の最大単語長

CLI は `--max-length N` により、現行の字句抽出後にcasefoldした語のUnicodeコードポイント数がN以下の語だけを候補に残さなければならない（MUST）。Nと一致する語は残し、抽出・正規化・残る語の実回数を変えてはならない（MUST NOT）。NFC・書記素数・バイト数による判定を追加しない。
出典：r-637e51ee/FR-301

#### Scenario: 境界一致と超過
- **WHEN** 入力 `a bb ccc bb` に `--max-length 2` を指定する
- **THEN** bbの2回、aの1回の順に残り、cccは除かれる

#### Scenario: casefold後の長さを用いる
- **WHEN** 入力 `ß s SS` に `--max-length 1` を指定する
- **THEN** sの1回だけが残り、casefold後に長さ2となるssの合算2回は除かれる

#### Scenario: 既存の字句境界を維持する
- **WHEN** 入力が `é e\u0301`（後者はU+0065とU+0301）で `--max-length 1` を指定する
- **THEN** eとéを各1回としてこの順に残し、結合文字の合成や語の合流を行わない

### Requirement: 最大長省略時の互換性

CLI は最大長を省略した場合、有限の既定上限を設けず、同一入力と既存選択肢に対する語・回数・出力・終了動作を従来と同じにしなければならない（MUST）。help・usageへの追加以外は既存選択肢と省略形の動作を変えてはならない（MUST NOT）。
出典：r-637e51ee/FR-301

#### Scenario: 長い語も省略時には残る
- **WHEN** 入力 `longword longword a` を最大長なしで両形式で実行する
- **THEN** textは `2\tlongword\n1\ta\n`、JSONは `[{"word": "longword", "count": 2}, {"word": "a", "count": 1}]` と末尾改行で、標準エラーは空、終了コード0となる

#### Scenario: 既存の組合せを保持する
- **WHEN** 最大長を省略し、除外・回数上下限・最小長・top・sort・percentの有効な組合せを追加前後で実行する
- **THEN** 両形式の標準出力・標準エラー・終了コードが一致する

### Requirement: 最大長の完全名限定と既存省略形の維持

CLI は `--max-length` の完全名のみ受け付け、前方一致の短縮形を入力読込前の引数エラーにしなければならない（MUST）。既存の最小回数・最大回数・最小長も完全名限定を維持し、他の既存選択肢の省略形・引数終端の解釈を変えてはならない（MUST NOT）。
出典：r-637e51ee/FR-301

#### Scenario: 一意な短縮形も拒否する
- **WHEN** ファイル名と `--max-l 2`、`--max-len=2`、または `--max 2` を指定する
- **THEN** 標準出力は空、標準エラーに引数エラーを通知し、終了コード2となる

#### Scenario: 既存の省略形を保持する
- **WHEN** 入力 `a a b` に `--t 1 --f json --p --s word --e absent --max-length 1` を指定する
- **THEN** `[{"word": "a", "count": 2, "percent": "66.67"}]` と末尾改行を出し、標準エラーは空、終了コード0となる

#### Scenario: 既存の完全名限定と引数終端
- **WHEN** `--min-c 2`、`--max-c 2`、`--min-l 2` を各別に試す、または `--max-length 4 -- -filename` で内容 `pear` の同名ファイルを読む
- **THEN** 短縮形の各実行は標準出力なし・終了コード2となり、引数終端の実行は `1\tpear\n`、標準エラーなし・終了コード0となる

### Requirement: 最大長の整数表記と反復指定

CLI はNをPythonの十進整数変換規則で解析しなければならない（MUST）。Unicode十進数字・前後空白・符号・数字間の単一下線を許し、小数・指数・十六進表記は拒否する。`--max-length -1_0` と `--max-length=-1_0` はPython 3.12・3.14とも整数-10として受理し、値欠落にしてはならない（MUST NOT）。既存選択肢の値の解釈は変えない。helpで終了しない反復指定は各値を変換し、全値が変換可能なら最後の値だけを1以上か検査しなければならない（MUST）。途中の解析失敗は後続値で救済しない。製品固有の上限値は追加しない。
出典：r-637e51ee/FR-301

#### Scenario: 最小長と同じ整数表記
- **WHEN** 入力 `a bb ccc` に `--max-length ２`、`--max-length ' 2 '`、`--max-length +2`、`--max-length 0_2` を各別に指定する
- **THEN** いずれも上限2となり、a、bbが各1回でこの順に残る

#### Scenario: 最後の値を採用する
- **WHEN** 入力 `a bb ccc` に `--max-length 0 --max-length 2` を指定する
- **THEN** 上限2で正常終了し、a、bbが各1回でこの順に残る

#### Scenario: 途中の解析失敗は救済しない
- **WHEN** `--max-length abc --max-length 2`、`--max-length 2.5`、`--max-length 2e0`、`--max-length 0x2`、またはファイル名後に値なしの `--max-length` を指定する
- **THEN** 入力読込前に最大長の引数エラーを標準エラーへ通知し、標準出力なし・終了コード2となる

#### Scenario: 符号と下線を含む途中の値を両版で受理する
- **WHEN** Python 3.12・3.14の各版で、入力 `a bb ccc` に `--max-length -1_0 --max-length 2` または `--max-length=-1_0 --max-length 2` を指定する
- **THEN** 両版・両表記とも最後の上限2を採用し、標準出力は `1\ta\n1\tbb\n`、標準エラーは空、終了コード0となる

#### Scenario: 符号と下線を含む最後の値を両版で下限検査する
- **WHEN** Python 3.12・3.14の各版で、存在しないファイルに `--max-length -1_0` または `--max-length=-1_0` を指定する
- **THEN** 両版・両表記とも整数-10の下限違反として `--max-length must be >= 1` を標準エラーに含め、標準出力なし・終了コード2となり、入力を読まない

#### Scenario: 実行環境の整数変換上限
- **GIVEN** 実行環境に有限の十進整数変換桁数上限が設定されている
- **WHEN** 上限を超える数字列を `--max-length` に指定する
- **THEN** 最小長と同様に整数引数の変換エラーとして入力読込前に終了コード2となり、標準出力を出さず、未処理例外を起こさない

### Requirement: 下限検査を空結果より優先する

CLI はhelpで終了せず引数解析が成功し、採用した最大長が1未満の場合、入力読込・上下限比較による空結果判定より先に `--max-length must be >= 1` を標準エラーへ通知し、標準出力なし・終了コード2にしなければならない（MUST）。引数解析失敗は範囲検査より先とし、解析後の既存のtop・最小回数・最小長・最大回数の検査順を維持してから最大長を検査する。
出典：r-637e51ee/FR-301

#### Scenario: ゼロと負数は正常な空結果ではない
- **WHEN** 有効なファイルまたは存在しないファイルに `--max-length 0` または `--max-length -1` を単独指定する
- **THEN** 既定最小長1より小さくても空結果として成功せず、最大長の下限診断を出し、標準出力なし・終了コード2となる

#### Scenario: 最後の値が下限違反
- **WHEN** `--max-length 2 --max-length 0` を指定する
- **THEN** 最大長の下限診断を出し、標準出力なし・終了コード2となる

#### Scenario: 既存の複合エラー順を維持する
- **WHEN** `--max-count 0 --max-length 0` または `--top 0 --max-length abc` を指定する
- **THEN** 前者は最大回数の下限診断、後者は最大長の整数解析エラーだけを通知し、標準出力なし・終了コード2となる

### Requirement: 長さと回数と除外を併用する

CLI は指定語除外・最小回数・最大回数・最小長・最大長の全条件を満たす語だけを候補にしなければならない（MUST）。有効な最大長が最小長未満でも引数エラーや自動補正にせず、正常な空結果を返さなければならない（MUST）。
出典：r-637e51ee/FR-301

#### Scenario: 全条件の共通部分
- **WHEN** 入力 `a a bb bb cc cc ddd ddd eeee eeee ff ff ff` に `--exclude BB --min-count 2 --max-count 2 --min-length 2 --max-length 3` を指定する
- **THEN** ccの2回、dddの2回だけがこの順に残る

#### Scenario: 有効な長さの逆転
- **WHEN** 有効な入力に `--min-length 3 --max-length 2` を指定し、両形式で実行する
- **THEN** textは空文字、JSONは `[]\n`、標準エラーは空、終了コード0となる

### Requirement: 最大長の除外後に上位選択して表示順を適用する

CLI は長さ条件を含めて絞った候補から頻度降順・同頻度なら正規化後の語のUnicodeコードポイント昇順でtop件まで選び、その後だけsortを適用しなければならない（MUST）。既定件数10を維持し、条件外の語で不足を補ってはならない（MUST NOT）。
出典：r-637e51ee/FR-301

#### Scenario: 長い高頻度語が枠を消費しない
- **WHEN** 入力 `long long long z z b b a` に `--max-length 1 --top 2` を指定する
- **THEN** bの2回、zの2回をこの順に選び、longとaを出さない

#### Scenario: 表示順で選択対象を変えない
- **WHEN** 入力 `long long long long z z z b b a` に `--max-length 1 --top 2 --sort word` を指定する
- **THEN** bの2回、zの3回の順に表示し、aを選ばない

### Requirement: 最大長で割合の分母を減らさない

CLI はpercent併用時、指定語除外後、回数上下限・長さ上下限・上位選択前の全出現回数を分母にしなければならない（MUST）。小数点以下2桁の中間値を大きい側にする四捨五入、textの%付き列、JSONの%なし文字列と既存の構造・順序を維持しなければならない（MUST）。
出典：r-637e51ee/FR-301

#### Scenario: 長さで除いた語も分母に含める
- **WHEN** 入力 `the the long long long bb bb a` に `--exclude THE --min-count 2 --max-count 2 --min-length 2 --max-length 2 --top 1 --sort word --percent` を指定する
- **THEN** 分母は除外後の6で、textは `2\tbb\t33.33%\n`、JSONは `[{"word": "bb", "count": 2, "percent": "33.33"}]` と末尾改行になる

### Requirement: 両形式の空結果と入力失敗を維持する

CLI は最大長指定時も既存のtext・JSON構造を維持しなければならない（MUST）。空結果はtextが空文字、JSONが `[]\n`、標準エラーなし・終了コード0とし、割合の仮行・ゼロ除算を生じてはならない（MUST NOT）。有効引数での入力取得・UTF-8復号失敗は標準出力なし・標準エラー通知・終了コード1を維持する。
出典：r-637e51ee/FR-301

#### Scenario: 通常の両形式
- **WHEN** 入力 `a bb bb ccc` に `--max-length 2` を指定し、割合なしで両形式を実行する
- **THEN** textは `2\tbb\n1\ta\n`、JSONは `[{"word": "bb", "count": 2}, {"word": "a", "count": 1}]` と末尾改行になり、標準エラーなし・終了コード0となる

#### Scenario: 空結果の各理由
- **WHEN** 空入力、記号だけ、全語が最大長超過、全語が指定語除外、または有効な長さ上下限の逆転を両形式・割合ありなしで実行する
- **THEN** 各形式の空結果を標準エラーなし・終了コード0で返し、NaNや仮行を出さない

#### Scenario: 入力失敗を空結果で隠さない
- **WHEN** 存在しないファイルまたは不正UTF-8のファイルを `--min-length 3 --max-length 2` で両形式で処理する
- **THEN** 空結果の成功にせず、入力エラーを標準エラーに通知し、標準出力なし・終了コード1となる

### Requirement: ヘルプで最大長の指定を説明する

CLI はhelpに `--max-length N` の用途、1以上の整数、casefold後のUnicodeコードポイント数、Nと一致する語は残すこと、省略時は上限なし、完全名限定を説明しなければならない（MUST）。既存helpの契約を保持し、ファイル名なしで標準出力へ表示し、標準エラーなし・終了コード0にしなければならない（MUST）。解析中に `--help` が処理されれば、後続引数の整数変換・必須ファイル名検査・全引数の下限検査・入力読込を行わず終了しなければならない（MUST）。help処理より前に整数変換失敗・値欠落が起きれば、そのエラーで標準出力なし・終了コード2とし、helpを出さない。
出典：r-637e51ee/FR-302

#### Scenario: 入力なしで説明を見る
- **WHEN** ファイル名なしで `--help` を実行する
- **THEN** 最大長の指定方法と上記条件が表示され、既存選択肢の説明も保持され、標準エラーなし・終了コード0となる

#### Scenario: helpは下限違反より優先する
- **WHEN** Python 3.12・3.14の各版で、ファイル名なしで `--max-length 0 --help` または `--help --max-length 0` を指定する
- **THEN** 両順序ともhelpを標準出力に表示し、標準エラーなし・終了コード0となり、下限検査も入力読込も行わない

#### Scenario: helpと整数解析失敗は処理順による
- **WHEN** Python 3.12・3.14の各版で、ファイル名なしで `--help --max-length abc` と `--max-length abc --help` を各別に指定する
- **THEN** 前者はhelpを標準出力へ表示し標準エラーなし・終了コード0、後者は最大長の整数引数エラーを標準エラーへ通知し標準出力なし・終了コード2となる。いずれも入力を読まない

#### Scenario: helpと値欠落は処理順による
- **WHEN** Python 3.12・3.14の各版で、ファイル名なしで `--help --max-length` と `--max-length --help` を各別に指定する
- **THEN** 前者はhelpを標準出力へ表示し標準エラーなし・終了コード0、後者は最大長の値欠落エラーを標準エラーへ通知し標準出力なし・終了コード2となる。いずれも入力を読まない

### Requirement: 最大長と互換性の自動試験

開発担当者が実行可能な自動試験で本仕様の境界・casefold・省略互換・整数表記・反復・不正引数・完全名限定・既存省略形・上下限・除外と回数・上位選択・表示順・割合・空結果・入力失敗・helpを具体的な期待値と照合しなければならない（MUST）。符号と下線を含む整数の単独・反復指定、およびhelpと下限違反・整数解析失敗・値欠落の処理順は、Python 3.12・3.14の両版で本仕様の各シナリオと照合しなければならない（MUST）。出力の存在だけを合格根拠にしてはならない（MUST NOT）。
出典：r-637e51ee/FR-303

#### Scenario: 下限検査を両Python版で確認する
- **WHEN** Python 3.12・3.14の各版で `--max-length 0` と `--max-length -1` の下限試験を実行する
- **THEN** 各版で `--max-length must be >= 1`、標準出力なし・終了コード2を確認し、値欠落や整数変換失敗を下限検査の代用にしない。`-1_0` はこの検査値に使わない

#### Scenario: 振る舞いの誤りを検出する
- **WHEN** 開発担当者が追加試験と既存の互換性試験を実行する
- **THEN** 両形式の具体的な語・回数・順序・割合・改行、標準エラー、終了コードを照合する。境界一致の除外、casefold前の長さ判定、top後の除外、sortによる選択集合変更、最大長後の分母、ゼロを正常な空結果にする誤り、省略時の有限上限、help欠落を検出する

## _bmad-output/initiative-r-637e51ee/architecture-r-637e51ee/architecture-r-637e51ee.md

---
name: wordfreq-maximum-word-length
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: r-637e51ee FR-301〜FR-303 / RULE-301〜RULE-303
status: final
created: '2026-12-08'
updated: '2026-12-08'
binds: [FR-301, FR-302, FR-303, RULE-301, RULE-302, RULE-303]
sources:
  - ../prd/prd-r-637e51ee.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/aggregator.py
  - ../../../wordfreq/tokenizer.py
  - ../../../pyproject.toml
  - ../../../tests/test_cli.py
  - ../../../tests/test_aggregator.py
---

# Architecture Spine — 最大単語長

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**を継承する。CLIが副作用と配線、aggregatorが非破壊選別を単独所有する。新規最大長条件を既存の長さ選別とtopの間へ追加し、親の既存処理の相対順序を変えない。本書は実装前のfeature契約であり、製品コード・親文書・既存仕様を改訂しない。

## Inherited Invariants

出典は[製品spine](../../product/architecture-product/architecture-product.md)。全Ruleを原番号のまま読取専用で継承する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品spine | CLI配線、葉同士・葉からCLIへの依存禁止 |
| AD-2 | 製品spine | casefoldキー、共通pairs、頻度順位・形式間同一性 |
| AD-3 | 製品spine | 入力失敗をCLIで通知、正常stdoutとの分離 |
| AD-4 | 製品spine | ローカル同期単一プロセス、呼出し単位状態、入力読取りのみ |
| AD-5 | 製品spine | 指定語除外後・全選別/top前総数の別渡し |
| AD-6 | 製品spine | 共通half-up小数2桁、割合未指定互換 |
| AD-7 | 製品spine | top後だけCLIで表示整列 |
| AD-8 | 製品spine | 非破壊の最小回数選別 |
| AD-9 | 製品spine | 正規化後の符号位置数、最小長APIの維持 |
| AD-10 | 製品spine | 値全体casefold完全一致除外、除外後分母 |
| AD-11 | 製品spine | 最大回数の包含上限、既存選別順・逆転時の入力失敗保持 |

## Invariants & Rules

### AD-301 — 最大長の純粋な包含上限

- **Binds:** FR-301、RULE-301、aggregator、CLI。
- **Prevents:** casefold前の判定、有限の既定上限、元計数破壊、最小長APIの非互換変更。
- **Rule:** aggregatorに `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` を設ける。入力は正規化・合算済みキーと正の実回数、maximumはCLI検証済み1以上またはNone。Noneは全件を独立した新Counterへ、整数は `len(word) <= maximum` の項目と元回数だけを新Counterへ残す。空でも新Counterを返す。入力変更・再抽出・再正規化・NFC・書記素数・バイト数による判定は禁止。既存 `filter_by_length(counts, min_length)`、count_words、top_wordsの公開契約を変えない。

### AD-302 — 共通経路への一回の接続

- **Binds:** FR-301、RULE-302、RULE-303、CLI・aggregator・両formatter。
- **Prevents:** 形式別選別、top後除外、分母縮小、上下限逆転による入力失敗の隠蔽。
- **Rule:** CLIは計数→指定語除外→割合指定時のみ除外後全件総数取得→最小回数→最大回数→最小長→最大長→頻度top→表示整列→共通整形を一度ずつ接続する。最大長省略もNoneで同経路を通る。選別で枠を補わず、残る実回数を変えない。同じpairsと選別前総数を両形式へ渡し、formatterに最大長引数・独自選別を加えない。有効な最大長が最小長未満でも補正・引数エラー・早期空終了にせず、入力取得・復号を行う。有効入力はtext 0バイト／JSON `[]\n`、stderr空・終了0、割合の計算・仮行なし。入力失敗はstdout空・stderr通知・終了1とする。

```mermaid
flowchart LR
    CLI[CLI: composition and effects] --> SRC[sources: read only]
    CLI --> TOK[tokenizer: extract and casefold]
    CLI --> AGG[aggregator: counts and pure filters]
    CLI --> FMT[formatters: serialization only]
```

```mermaid
flowchart LR
    READ[Read UTF-8] --> TOK[Extract and casefold]
    TOK --> COUNT[Count once]
    COUNT --> EX[Exclude exact keys]
    EX --> MINC[Minimum count]
    MINC --> MAXC[Maximum count]
    MAXC --> MINL[Minimum length]
    MINL --> MAXL[Maximum length or None copy]
    MAXL --> TOP[Frequency top]
    TOP --> SORT[CLI display order]
    SORT --> FMT[Shared text or JSON]
    EX -->|percent only| TOTAL[Full remaining total]
    TOTAL --> FMT
```

### AD-303 — 最大長だけの引数境界

- **Binds:** FR-301、FR-302、CLI parser・help・終了制御。
- **Prevents:** 既存省略形や除外値の文法変更、Python版差による負数の値欠落、反復指定やhelpの優先順の分裂。
- **Rule:** CLIは `--max-length N`／`--max-length=N` の完全名のみを受け、既定Noneとする。十進int変換規則（Unicode十進数字、前後空白、符号、数字間の単一下線）を使い、各反復値を変換し、全値成功後の最後だけ下限検査する。小数・指数・十六進表記、変換桁数超過、値欠落は入力前の引数エラーとし、製品固有上限・桁数制限解除を加えない。空白区切り `--max-length -1_0` も等号形式同様に両Python版で整数-10として扱う。追加の値分類は最大長の値境界だけに限定し、既存の選択肢・未知引数・実オプション・引数終端の分類を変えない。全体のallow_abbrev無効化や負数判定の一括緩和はしない。既存の完全名限定、`--t`・`--f`・`--p`・`--s`・`--e`等を維持する。解析完了後はtop→min-count→min-length→指定時max-count→指定時max-lengthの順に下限検査し、その後のみ入力を読む。最大長が1未満なら `--max-length must be >= 1` をstderrへ通知しstdout空・終了2。help処理時点で終了0とし、その後の変換・必須ファイル名・全下限・入力を検査しない。ただしhelpより前の整数変換失敗・値欠落はstdout空・終了2を優先する。helpは入力なしで最大長の用途・包含境界・整数1以上・casefold後Unicodeコードポイント数・省略時上限なし・完全名限定を説明し、既存説明を保持する。細部と具体例は[変更仕様](../../../openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md)を正とする。

### AD-304 — 機能・版差・省略互換の独立照合

- **Binds:** FR-303、tests、FR-301・FR-302の検証。
- **Prevents:** 出力存在だけの合格、自己由来の期待値、最大長省略時の回帰、技術成功の人受入への誤変換。
- **Rule:** aggregator試験で包含境界・casefold済みキー・None独立コピー・空・入力不変と実回数保持を照合する。CLI試験は仕様の全シナリオを具体的な語・回数・順序・割合・改行・stdout/stderr・終了コードに結び付ける。除外・回数上下限・最小長との共通部分、選別前分母、top前選別・top後sort、入力失敗、逆転、完全名・既存省略形、helpを含める。追加前コードとの最大長省略の両形式比較を同一入力・既存引数で行い、help/usage追加以外の差を認めない。Python3.12・3.14で0と-1の下限診断、-1_0の単独/反復・両指定形式、helpと下限違反・解析失敗・値欠落の両順序を試験する。下限試験の代用に値欠落を使わない。既存の配線identity・呼出し順試験を最大長段階込みの経路へ移行し、旧配線文字列に依存する変異試験は注入点を更新して故障検出・同一試験での復元成功を維持する。試験削除・skip・期待値弱化で適合させない。既存全試験も実行し、境界一致除外、casefold前判定、top後除外、選択集合変更、最大長後分母、ゼロ正常扱い、省略時有限上限、help欠落を検出できる期待値を置く。先行のhuman_needed・未分類仮定・禁止flag・未確認事項は維持し、文書finalや試験成功を人の承認・利用者成果と呼ばない。

## Stack

実測seed。最新版採用や対応環境全体への保証ではない。新依存・版固定を追加しない。

| Name | Version |
| --- | --- |
| Python（本設計の観測環境） | 3.14.9 |
| pytest（開発用、観測環境） | 9.2.0 |
| wordfreq（既存製品） | 0.1.0 |

2026-12-08に公式の[Python3.14 argparse](https://docs.python.org/3.14/library/argparse.html)、[Python3.12 int](https://docs.python.org/3.12/library/functions.html#int)、[Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)の存在・用途をweb確認し、現コードのparser・新Counter方式・実行依存なしの宣言を照合した。3.12/3.14は後続試験の指定版であり、本工程で両版の新機能動作を確認した意味ではない。

## Structural Seed

既存CLI `python3 -m wordfreq`、`wordfreq/__main__.py`・`aggregator.py`と `tests/test_aggregator.py`・`tests/test_cli.py`を接点とする。実行時は標準ライブラリのみ。配備・状態・セキュリティは親AD-4を維持し、ローカルパッケージの同期実行以外にDB・ネットワーク・外部provider・保存・認証・監視サービスを追加しない。入力は実行ユーザーのOS権限で読取りのみ。依存宣言・ビルド方式・既存入力/出力形式は変更しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-301 最大単語長指定 | CLI、aggregator | AD-301、AD-302、AD-303 |
| FR-302 help | CLI parser | AD-303、AD-304 |
| FR-303 自動試験・互換性 | aggregator/CLI試験 | AD-304 |
| RULE-301 長さ尺度・正規化・実回数 | tokenizer、aggregator | 親AD-2・AD-9、AD-301 |
| RULE-302 top前選別・sort後置 | CLI、aggregator | 親AD-7、AD-302 |
| RULE-303 全選別前分母 | CLI、aggregator、formatters | 親AD-5・AD-6・AD-10、AD-302 |

## Deferred

- parser局所hook・内部変数・試験配置は実装へ委ねる。最大長の負数受理範囲、既存文法保存、反復/help順はAD-303と変更仕様で既決のため再選択しない。
- 配布・リリース・全Python/OS対応・CI基盤は親の範囲を維持し、別の配布要求時のみ見直す。今回の両指定版ローカル試験を他環境保証にしない。
- 大容量・ストリーミング・性能目標、書記素判定・追加Unicode正規化、他のフィルタ・入力経路・出力形式は本依頼外。追加要求が承認された場合だけ設計を見直す。
- stdout書込み失敗の追加保証・公開API防御は親のDeferredを維持する。先行の人確認・未分類・禁止条件はマージ時の受入へ引き継ぎ、ここでは解除しない。

## Open Questions

新規の設計未決、仮定、親決定との衝突はない。先行受入待ちは新しい製品方針の問いには変換しない。
