# r-eb5d076e

## _bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md

---
title: "wordfreq の結果表示順を選ぶ"
template: prd
version: 1.1.0
status: final
created: "2026-12-05"
updated: "2026-12-05"
---

# wordfreq の結果表示順を選ぶ

## Table of Contents

- [Document purpose](#document-purpose) — 用途と入力
- [Vision](#vision) — 頻出語を語順でも読めるようにする
- [Users and journeys](#users-and-journeys) — CLI 利用者の作業
- [Glossary](#glossary) — 上位選択と表示順
- [Features and requirements](#features-and-requirements) — FR-101〜FR-105
- [Non-goals](#non-goals) — 変えない範囲
- [MVP scope](#mvp-scope) — 一括で届ける範囲
- [Success metrics](#success-metrics) — 機能の検証と成果の区別
- [Change boundary](#change-boundary) — 親規則との関係
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証担当者に向けた、`wordfreq` の `--sort` 追加に関する feature 層の要求である。入力は `.argonauts-line/request.md` と `_bmad-output/product/prd/prd-product.md`。番号割当は `.argonauts-line/inputs.json` に従う。`.argonauts-line/learnings.json` に追加の学習事項はない。

現行動作は `wordfreq/__main__.py` と `wordfreq/aggregator.py` でも確認した。本書は要求のみを定め、コードを変更しない。境界条件と失敗時の詳細、実装方法、具体的な試験手順は次工程の仕様で定める。

## Vision

ローカルのテキストから頻出語を確認する CLI 利用者が、同じ上位結果を頻度順だけでなく単語の辞書順でも読めるようにする。依頼どおり `count` を既定とし、指定しない利用者の結果を変えない。導入期限や事業成果の数値は入力にないため設定しない。

## Users and journeys

対象は、親PRDが定めるローカルのテキストを調べる CLI 利用者である。利用者はファイルを指定し、必要に応じて `--top` と `--sort` を指定して、選ばれた上位語と回数を希望する順序で読む。この作業を FR-101〜FR-103 が支える。選び方は FR-104 のヘルプで確認できる。

単一利用者の CLI への小さな追加なので、架空の人物や実体験のジャーニーは作らない。

## Glossary

| 用語 | 意味 |
|---|---|
| 単語 | 親PRDの定義による、現行の字句抽出と casefold による正規化後の集計単位 |
| 上位選択 | 現行と同じく、出現頻度の降順、同頻度なら正規化後の単語の Unicode 符号位置の昇順で、`--top` の件数（省略時は既定の10件）まで選ぶこと |
| 表示順 | 上位選択で得た単語と回数の組を出力する際の順序 |
| `count` | 現行と同じ、頻度降順・同頻度なら単語昇順の表示順。`--sort` の既定値 |
| `word` | 選ばれた単語を辞書順に並べる表示順。本書の辞書順は、親PRDの RULE-2 が用いる正規化後の文字列の Unicode 符号位置の昇順を指す |

## Features and requirements

各要求は親PRDの FR-2（上位結果を得る）と FR-3（選んだ形式で出力する）を拡張する。上位結果を違う順序で読む必要に対応し、集計する語や回数は変えない。既存のテキスト形式と JSON 形式のどちらにも、選んだ表示順を適用する。

| ID | 要求 | 確認できる結果 |
|---|---|---|
| FR-101 | CLI 利用者が `--sort` を省略するか `--sort count` を指定して、従来の順序で結果を受け取れる | 同じ入力・他の引数に対し、従来と同じ順序の結果が出る |
| FR-102 | CLI 利用者が `--sort word` を指定して、結果を単語の辞書順で受け取れる | 上位選択された語と回数の組が単語の昇順で出る。`--top` 省略時も頻度順で既定の10件までを選んだ後に並べ替え、全語の辞書順にはしない |
| FR-103 | CLI 利用者が `--top` と `--sort` を併用して、従来と同じ上位語を選んだ後で表示順を選べる | 表示順を変えても、選ばれる語とその回数は変わらない |
| FR-104 | CLI 利用者が `--help` で `--sort` の使い方を確認できる | ヘルプに `count`・`word` の意味、既定値、上位選択後に並べ替える関係と、`word` は Unicode 符号位置の昇順でロケール照合ではない旨の説明がある |
| FR-105 | CLI 利用者が `--sort` に `count`・`word` 以外を渡したとき、argparse による不正値の通知を受け取れる | コマンドが argparse の引数エラーとして終了コード 2 で終了する |

FR-105 は依頼者が明示した不正値の要求を記録する例外であり、その他の失敗時の細かい動作はここでは追加しない。

レビューで挙がった `--sort` の値欠落・複数回指定の扱いは、仕様担当が次工程の仕様・試験設計時に argparse の既存動作との整合を確認する。本書では終了コードや値の採用規則を追加確定しない。

## Non-goals

単語の抽出・正規化・集計、上位の選び方、同頻度の扱いを変更しない。辞書順で全語を並べてから先頭を選ぶ機能にはしない。ロケール別の照合順、逆順、第三のソート値、GUI、入力方式の追加は含めない。

出力形式の追加や構造の変更も含めない。

## MVP scope

FR-101〜FR-105 と、それらを検証する試験の追加を今回の一つの変更として扱う。ヘルプと試験は依頼に明記されており、省略しない。既存試験による回帰確認も行う。具体的な試験ケースは次工程で定める。

追加のリリースや将来機能は計画しない。仕様・実装後に得た知見は、このPRDの更新で反映する。

## Success metrics

今回の確認は、FR-101〜FR-105 を検証する試験が成功し、既存試験で回帰がないことで行う。これは機能の受入確認であり、利用者の作業効率などの成果を実証するものではない。

親PRDの方針どおり、実際の利用者による作業完了率と誤集計の見逃し率は未検証で、現状値・目標値・測定条件を新たに設定しない。依頼者が別途成果測定を求めた場合に再検討する。

## Change boundary

親PRDの RULE-2 は従来の順序を記録している。今回の明示依頼を表示順の拡張として扱い、`count` と既定時には RULE-2 の順序を維持し、`word` のときだけ選択済み結果の表示順を変える。上位選択自体は RULE-2 の順序を維持する。

親PRDの RULE-1（正規化）と RULE-3（入力失敗の扱い）、既存の引数、入力の読み込み、語の回数、出力形式は変更しない。実装では `--sort`、そのヘルプと試験のみを追加対象とする。外部API・データ保存・配備・移行・AI動作の新しい判断を必要としないため、それらの専用節やストーリー分割は設けず、技術設計と試験の詳細を次工程に委ねる。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-eb5d076e/specs/result-ordering/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べる CLI 利用者が、頻度で選んだ同じ上位結果を頻度順または単語順で確認できるようにする。選択される語と回数、既存のテキスト・JSON 出力構造を保ったまま、表示順だけを選択できる契約を定める。

## ADDED Requirements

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

## _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md

---
name: wordfreq-result-ordering
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-105、上位選択後の表示順
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-101, FR-102, FR-103, FR-104, FR-105]
sources:
  - ../prd/prd-r-eb5d076e.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-eb5d076e/specs/result-ordering/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/aggregator.py
  - ../../../wordfreq/formatters.py
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 結果表示順

## Design Paradigm

親の **Pipes-and-filters + functional core / imperative shell** を継承する。変更対象は CLI の表示順選択とヘルプ、対応する試験のみ。追加の人向け文書は作らない。

**承認済みの限定改訂:** `.argonauts-line/answers.json` の Q-1=1 と注記により、親 AD-2 の formatter 入力順の条項を、この feature の `--sort word` に限り精緻化する。頻度上位選択後、CLI が選択済みペアを単語順にして formatter へ渡す。既定/count の順序、上位選択、正規化、語と回数、共通ペア形、formatter の非ソート契約は変更しない。親文書そのものは読取り専用とし、本書が承認済みの限定差分を記録する。その他の親規則は引き続き拘束する。

## Inherited Invariants

出典は `../../product/architecture-product/architecture-product.md`。親文書は読取り専用とし、ID を振り直さない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 配線と計算責務の単独所有 | CLI が配線し、sources/tokenizer/aggregator/formatters の葉同士を依存させない |
| AD-2 | 集計キーと順位の共通契約 | casefold キー、頻度上位選択、共通 `list[tuple[str, int]]`、formatter 非ソートを維持。既定/count は頻度順のまま。word 時の formatter 入力順のみ Q-1 で承認された AD-101 の限定改訂を適用 |
| AD-3 | 入力失敗と正常出力の分離 | 入力失敗時は正常結果なし。通知・終了の所有は CLI |
| AD-4 | ローカル実行単位と状態の寿命 | 一回のローカル同期実行、入力読取りのみ、永続化・ネットワークなし |

## Invariants & Rules

### AD-101 — 上位選択と表示順の単独所有

- **Binds:** FR-101、FR-102、FR-103、CLI と両 formatter。
- **Prevents:** 辞書順から上位語を選ぶ実装、形式ごとの別ソート、語や回数の変化。
- **Rule:** aggregator の既存 `top_words(count_words(iter_tokens(text)), args.top)` による頻度降順・同頻度なら正規化語の Unicode 符号位置昇順の選択を維持する。CLI はその選択済みペア列に対し、形式分岐より前の一か所だけで表示順を決める。省略と `count` は列の順序を維持する。`word` のときだけ、選択済みペアのみを語の Unicode 符号位置昇順にした新しい列を作る。再正規化・再集計・追加の件数制限・ロケール照合はしない。両 formatter は同じ表示用ペア列を受け取り、既存書式のまま順序を保存する。選択用 API に表示順を渡さず、formatter にも sort 引数を追加しない。空リストは空のまま扱う。

依存許可方向は親と同じ。表示順処理は CLI 内に置き、新モジュール・葉間依存を作らない。

```mermaid
flowchart TD
    CLI[CLI: parse and compose and presentation order] --> SRC[sources]
    CLI --> TOK[tokenizer]
    CLI --> AGG[aggregator: count and select]
    CLI --> FMT[formatters: serialize ordered pairs]
```

### AD-102 — 引数と失敗順序は既存 CLI で一元化

- **Binds:** FR-104、FR-105、`build_parser` と `main`。
- **Prevents:** 独自の引数事前走査によるヘルプ優先順位の変化、入力取得後の引数検査、書式ごとの異なる既定値。
- **Rule:** `build_parser` の argparse に `--sort` を `choices=["count", "word"]`、`default="count"`、通常の単一値 store として追加する。既存 `parse_args` と省略形許可を維持する。全指定値を解析時に検証し、有効な重複は最後を採用する。解析成功→既存の `top < 1` 検査→入力取得の順を維持する。等号形式・値欠落・前方省略・help と型/選択肢エラーの順序は `result-ordering/spec.md` の契約に従い argparse に任せ、独自の先読みやエラー集約をしない。引数エラーは stderr/終了2、help は stdout/終了0 で入力未取得。入力失敗は既存の stderr/終了1・stdout 空を維持する。ヘルプには許容値、既定 count、両順序の意味、既定10件を選択後に並べ替える関係、Unicode 符号位置順でロケール照合ではない点を含める。

## Structural Seed

既存 `wordfreq` 0.1.0 と標準ライブラリの argparse のみを利用し、依存・ビルド宣言を変更しない。バージョン採用の新判断はない。既存 API と試験を実読し、[公式 argparse 文書](https://docs.python.org/3/library/argparse.html)で機能の実在と用途を確認した。文書の追従版を対応 Python の保証にしない。

```mermaid
flowchart LR
    PARSE[CLI argument validation] --> READ[Read and tokenize]
    READ --> TOP[Count and select frequency top N]
    TOP --> ORDER[CLI: count unchanged / word ascending]
    ORDER --> TEXT[format_text]
    ORDER --> JSON[format_json]
    TEXT --> OUT[CLI stdout]
    JSON --> OUT
```

配備・環境・運用・セキュリティは親 AD-4 のローカル単一プロセスを維持する。外部 provider、サーバー、保存先、移行、認証、秘密管理、監視基盤を追加しない。集計状態は一回の呼出し内のみ。性能・対応環境保証を新設しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 既定/count の互換性 | CLI、既存 formatter | AD-101、親 AD-2 |
| FR-102 単語順・両出力形式・空結果 | CLI の選択後処理、formatter は順序保存 | AD-101 |
| FR-103 top と表示順の分離 | 既存 aggregator + CLI | AD-101、親 AD-1、AD-2 |
| FR-104 ヘルプ | build_parser | AD-102 |
| FR-105 不正値と境界引数 | build_parser/main | AD-102、親 AD-3 |
| 入力失敗・ローカル状態 | 既存 sources と CLI | 親 AD-3、AD-4 |

## Deferred

- **実装・試験の局所詳細:** 関数内の変数名、ヘルプ文章の折返し、試験ファイルの分割は実装者が決める。意味・責務・ペア形・順序は上記で固定済み。受入ケースは既存 `tests/test_cli.py` と `result-ordering/spec.md` を根拠に追加し、両形式、選択境界、既定10件、非 ASCII、空、入力失敗、引数優先順、既存回帰を検証する。
- **配布・環境・容量:** 新しい配布や容量保証の要求が出た時点で親の Deferred とともに扱う。今回はローカル CLI の既存境界から出ない。
- **成果計測・追加機能:** PRD の Non-goals と Success metrics に従い、逆順・ロケール順・入力方式追加・利用者成果の数値測定は対象外。別依頼時に再検討する。

## Open Questions

未決・未解消の仮定・既存決定との未解消の衝突はない。Q-1 は依頼者の明示回答で解決済み。親 AD-2 との差分は冒頭と AD-101 に記録した承認済みの限定改訂だけであり、親の他条項を弱めない。以後の別機能へ一般化しない。
