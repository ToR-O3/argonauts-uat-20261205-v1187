# r-b97b2e06

## _bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md

---
title: "wordfreq 除外語指定の要求"
template: prd
version: 1.1.0
status: final
created: "2026-12-06"
updated: "2026-12-06"
---

# wordfreq 除外語指定の要求

## Table of Contents

- [Document purpose](#document-purpose) — 用途と入力
- [Vision](#vision) — 除外した頻出語の確認
- [Users and journeys](#users-and-journeys) — CLI 利用者の作業
- [Glossary](#glossary) — 除外語と割合の分母
- [Features and requirements](#features-and-requirements) — FR-101〜FR-103
- [Rules](#rules) — RULE-101〜RULE-103
- [Non-goals](#non-goals) — 今回追加しないもの
- [MVP scope](#mvp-scope) — 必須範囲と導入依存の境界
- [Success metrics](#success-metrics) — 動作検証と成果の区別
- [Change boundary](#change-boundary) — 維持する振る舞い
- [Developer experience](#developer-experience) — help と試験
- [決定の記録](#決定の記録)
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証の担当者が、`wordfreq` の `--exclude WORD` 追加範囲と後続機能への依存を区別するための、feature 層の要求文書である。詳細な境界条件・失敗時の動きは次工程の仕様で定める。

根拠は `.argonauts-line/inputs.json` が指定する依頼 `.argonauts-line/request.md` と親文書 `_bmad-output/product/prd/prd-product.md`。`.argonauts-line/learnings.json` に追加の知見はない。要求番号は本依頼の割当範囲を使用し、親文書の番号は参照に限る。

`.argonauts-line/answers.json` の OQ-101 に対する選択肢1の回答を反映し、割合の分母は除外後の語の総出現回数と確定した。この回答は `--percent` 自体の新規実装の承認を意味しない。

親文書は FR-1〜FR-3 と RULE-1〜RULE-3 を記録している。レビューを受け `wordfreq/__main__.py` を確認したところ、依頼が既存として扱う `--sort`・`--percent` は存在しない。本書では両オプションを実装済みの互換対象から外し、併用要求を将来の導入に依存する条件付き要求として保持する。両オプション自体の新規実装は今回に追加しない。

## Vision

ローカルのテキストを調べる CLI 利用者が、結果に含めたくない語を指定し、残る語の頻度を確認できるようにする。入力ファイル自体を編集することは求めない。期限・事業上の数値目標は依頼にないため設定しない。

## Users and journeys

対象は親文書が定めるローカルのテキストを調べる CLI 利用者である。利用者は入力ファイルと除外語を指定し、除外後の上位結果を読む。複数の語を外したい場合は同じオプションを繰り返す。この作業を FR-101 が実現し、指定方法を FR-102 で確認できる。割合表示との併用は FR-103 に対応する。

これは依頼から整理した操作の流れであり、実在人物の観察記録ではない。単独 CLI 機能のため、架空の人物を置いたジャーニーは作らない。

## Glossary

| 用語 | 意味 |
|---|---|
| 単語 | 親文書の定義を引き継ぐ、既存の字句抽出と大文字小文字の正規化で集計単位となる文字列 |
| 除外語 | `--exclude WORD` で指定する、結果から取り除く単語。複数の指定を認める |
| 除外後の結果 | 正規化後に除外語と一致する単語を含まない集計結果 |
| 上位選択 | `--top` により、頻度に基づいて出力対象を選ぶこと |
| 表示順 | 結果の並び順。依頼の `--sort` による上位選択後の並べ替えは、同オプション導入後の併用条件 |
| 割合の分母 | `--percent` 導入後の割合算出に使う、除外後の語の総出現回数。除外語の出現回数を含めない（OQ-101 の回答） |

## Features and requirements

| ID | 要求 | 確認できる結果 |
|---|---|---|
| FR-101 | CLI 利用者が `--exclude WORD` を繰り返し指定して、複数の指定語を結果から外せる | 指定語と正規化後に一致する単語が出力結果に含まれない |
| FR-102 | CLI 利用者が `--help` で除外語の指定方法を確認できる | help に `--exclude WORD`、繰り返し指定、大文字小文字を区別しない比較の説明があり、`--exclude` の説明に2つの単語を外す例 `--exclude the --exclude a` が1つ載っている |
| FR-103 | CLI 利用者が `--percent` 導入後に除外語指定と併用して、残る語の割合を確認できる | 除外後の語の総出現回数を分母とする割合が得られる |

FR-103 の分母は OQ-101 の回答で確定した。実装・併用試験・受入には別途 `--percent` の導入が必要となる。FR-101・FR-102 は独立に仕様化でき、未実装の `--sort`・`--percent` を実行できることを受入条件にしない。

## Rules

- RULE-101: 除外語の照合は親文書 RULE-1 の既存の正規化にそろえ、単語と除外語の双方に Unicode casefold を適用して比較する。大文字小文字を区別しないために別の語分割や Unicode 正規化方式は導入しない。
- RULE-102: `--top` 併用時は除外を先に適用してから上位を選ぶ。`--sort` 導入後の併用では、依頼どおり `--sort` を上位選択後の表示順にだけ適用する。
- RULE-103: `--exclude` を指定しない場合の結果は従来と同じとする。既存の `--top`・`--format` を使う呼び出しも維持対象とし、未実装の `--sort`・`--percent` は含めない。

## Non-goals

除外語リストのファイル読み込み、部分一致・正規表現・意味による除外、既定の除外語一覧、語分割方式の変更は今回の依頼範囲に含めない。既存の出力形式や上位選択・表示順の仕様を再設計しない。

引数の不正値、空結果、出力失敗などの細かな動きや、内部 API・データ構造・処理配置は次工程の仕様に委ねる。レビューが示した境界条件は Developer experience に引き継ぎ、具体的な挙動を依頼者の承認なしに追加しない。

## MVP scope

今回の対象は FR-101・FR-102、RULE-101〜RULE-103 の現行機能に適用できる部分と対応試験である。FR-103 と `--sort` 併用は条件付きで保持し、両オプションの導入を担当する後続工程で再確認する。導入の依頼番号・担当・期限は未指定であり、先行実装の完了や予定は約束しない。

## Success metrics

親文書の Success metrics にある「実利用者の成果は未検証、成功の目安と成果指標による受入判定は今回の範囲外」という判断を維持し、数値目標や新しい成果指標は補わない。

動作検証では、除外結果を FR-101 と RULE-101・RULE-102、help を FR-102、指定なしの結果を RULE-103 に照らして確認する。表示順の併用は `--sort` 導入後、割合は `--percent` 導入後に FR-103 の確定した分母で検証する。試験合格を利用者の成果の実証とはしない。

## Change boundary

追加する公開 CLI オプションは `--exclude WORD`。既存のファイル入力、語の数え方、出力形式、上位選択、表示順、エラー通知は、除外に必要な変更を除き維持する。省略形（`--e`・`--ex`）を公開契約として受理するかは仕様担当が FR-101 の仕様化時に確認し、既存オプションの省略形への影響も評価する。本書では受理・拒否を確定しない。親文書 FR-1〜FR-3 と RULE-1〜RULE-3 を再定義しない。本書による成果物は要求文書と作成・検証記録のみであり、実装を含まない。

## Developer experience

後続実装で FR-102 の help と、除外語・繰り返し・正規化・上位選択前の除外・指定なしの互換性の試験を追加する。表示順の併用試験は `--sort` 導入後、割合の併用試験は `--percent` 導入後に行う。

仕様担当は FR-101・FR-102 の仕様化時に、次を定めて両出力形式の試験と help に反映する。ここではレビューの例を確定仕様として採用しない。

- `tokenizer.py` の字句抽出は `\w+`。空白・記号を含む指定や空文字が単語と一致しない場合の扱いを定める。`don't` を句や部分一致として除外する機能は追加しない。
- FR-102 の2語を外す例は、端末幅で help が折り返される場合も検証する。折り返しを許すか、例を1行に保つかと、幅によらず安定して確認できる試験条件を仕様担当が定める。formatter の種類や端末幅の固定方法は本書では指定しない。
- RULE-101 の casefold 後に同じになる重複指定（`--exclude The --exclude the`）について、エラーの有無と除外結果への影響を仕様担当が定める。入力に出現しない除外語についても、通知の有無と終了状態を FR-101 の仕様化時に定める。本書では無通知・警告・エラーのいずれも追加承認しない。
- 全語除外時の text・JSON の表現と終了状態を定める。現行 `formatters.py` は空リストを text では空文字、JSON では `[]` と改行にし、CLI は正常終了する。これを除外後にも維持するか仕様で確認する。
- 先頭が `-` の値について、引数としての受け取り方と説明を確認する。`--exclude=-word` は構文候補であり、その値が単語として一致する保証とは別に扱う。

FR-103 の仕様担当は `--percent` 導入時に、確定した除外後の分母を用い、全語除外で分母が0になる場合を含め、0除算・NaN を生じさせない空結果の扱いと期待値を定める。

## 決定の記録

| 未決の番号 | 問い | 選んだ選択肢 | 補足 | 日付 |
|---|---|---|---|---|
| OQ-101 | 除外語を指定したとき、`--percent` の分母に除外語の出現回数を含めますか？ | 1) 含めない（除外後の語の総出現回数を分母にする） |  | 2026-12-06 |

## Open questions

OQ-101 は回答済みであり、未決はない。FR-103 の導入依存と次工程の仕様確認事項は、それぞれ MVP scope と Developer experience に残す。

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べる CLI 利用者が、入力ファイルを編集せずに指定した語を頻度結果から除外できるようにする。除外語の比較、上位選択との関係、空結果と互換性を定め、将来の表示機能との併用条件を保持する。

## ADDED Requirements

### Requirement: 繰り返し指定と正規化後の完全一致

CLI は `--exclude WORD` を繰り返し受け付け、抽出された単語と指定値の双方を Unicode casefold した後、完全一致する語の全出現を除外しなければならない（MUST）。指定値を語分割・空白除去せず、NFC 等の追加正規化、部分一致、正規表現は導入してはならない（MUST NOT）。重複指定によって結果を変えてはならない（MUST NOT）。casefold 後に同一となる重複指定と入力に一致しない除外語は警告・エラーにせず、標準エラーを空として終了コード0で処理しなければならない（MUST）。ただし入力・引数に別のエラーがある場合は各エラー契約に従う。

出典：r-b97b2e06/FR-101

#### Scenario: 複数語と重複指定
- **WHEN** 内容 `Apple apple banana pear` に `--exclude APPLE --exclude banana --exclude apple --format json` を指定する
- **THEN** 標準出力は `[{"word": "pear", "count": 1}]` と末尾改行だけになり、終了コードは0となる

#### Scenario: Unicode casefold による一致
- **WHEN** 内容 `Straße STRASSE pear` に `--exclude STRASSE` を指定する
- **THEN** 標準出力は `1\tpear\n` となり、終了コードは0となる

#### Scenario: 正規化後の重複と不一致語は無通知
- **WHEN** 内容 `The the pear` に `--exclude The --exclude the --exclude absent` を指定し、text と JSON の各形式で実行する
- **THEN** text は `1\tpear\n`、JSON は `[{"word": "pear", "count": 1}]` と末尾改行になり、重複を除いた指定と同じ結果で、いずれも標準エラーは空、終了コードは0となる

#### Scenario: 不一致語だけの指定は結果を変えない
- **WHEN** 内容 `apple pear` に `--exclude absent` を指定し、text と JSON の各形式で実行する
- **THEN** text は `1\tapple\n1\tpear\n`、JSON は `[{"word": "apple", "count": 1}, {"word": "pear", "count": 1}]` と末尾改行になり、いずれも指定なしと同じ結果で、標準エラーは空、終了コードは0となる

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

CLI は `--help` に `--exclude WORD`、繰り返し、casefold による完全一致、値を分割しないこと、NFC/NFD を同一視せず結合文字が既存の語分割で区切られることを説明しなければならない（MUST）。先頭が `-` の値は `--exclude=VALUE` 形式で受け付け、その形式と、受理と語への一致は別であることを説明しなければならない（MUST）。空白区切りで受理する先頭 `-` の値は、ASCII 数字による整数または小数（全体が `-(?:[0-9]+|[0-9]*\.[0-9]+)` に一致）に限定し、Python の版によらず同じ扱いとしなければならない（MUST）。help はこの範囲と、`-word` は値欠落エラー、`-5` は受理する違いを説明しなければならない（MUST）。値の欠落は標準エラーへ通知し、標準出力を空として終了コード2としなければならない（MUST）。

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

#### Scenario: 空白区切りで受理する負数形の境界
- **WHEN** 内容 `5 pear` に `--exclude` と値 `-0`、`-12`、`-.5`、`-0.5` をそれぞれ空白区切りで指定する
- **THEN** いずれも値として受理され、抽出語には一致せず、標準出力は `1\t5\n1\tpear\n`、標準エラーは空、終了コードは0となる

#### Scenario: 負数形の範囲外は等号形式で指定する
- **WHEN** 内容 `5 pear` に、値 `-1e3`、`-1_000`、`-0x5`、`-inf`、`-1.`、`-５` をそれぞれ `--exclude VALUE` と `--exclude=VALUE` の形式で指定する
- **THEN** 空白区切りは標準出力が空、標準エラーに引数エラーが通知され、終了コード2となる。等号形式はいずれも受理され、抽出語には一致せず、標準出力は `1\t5\n1\tpear\n`、標準エラーは空、終了コード0となる

### Requirement: help の2語除外例と折返し

CLI は `--help` の `--exclude` の説明に、2つの単語を外す例 `--exclude the --exclude a` を1つ載せなければならない（MUST）。この例と等号形式の例 `--exclude=-word` は、端末幅による空白位置での改行と字下げを許容するが、各トークン自体をハイフン位置も含め分割してはならない（MUST NOT）。検証では説明欄の連続する空白・改行・字下げを単一の空白に正規化して、両方の例を確認しなければならない（MUST）。

出典：r-b97b2e06/FR-102

#### Scenario: 幅によらず両方の除外例を確認する
- **WHEN** 呼出元の環境変数を引き継ぎ、子プロセスの環境変数 `COLUMNS` だけを `20`、`40`、`80` にそれぞれ上書きして、入力ファイルなしで `--help` を実行する
- **THEN** 各条件で標準出力の `--exclude` 説明欄は折返しの有無を問わず、空白正規化後に `--exclude the --exclude a` を例として1つ含み、`--exclude=-word` も分断されず含む。標準エラーは空、終了コードは0となる

### Requirement: 一意な長いオプション省略形の互換性

CLI は既存の前方一致による長いオプションの省略を維持し、`--exclude` を一意に識別する `--ex`・`--e` を同じ意味で受理しなければならない（MUST）。一意に識別できない省略形は標準エラーに曖昧さを通知して終了コード2としなければならない（MUST）。help は省略形を受理することと、将来オプションが増えると曖昧になり得るため完全形 `--exclude` を推奨することを説明しなければならない（MUST）。

出典：r-b97b2e06/FR-101、r-b97b2e06/FR-102

#### Scenario: 一意な省略形の受理
- **WHEN** 内容 `apple pear` に `--ex apple` または `--e apple` を指定する
- **THEN** どちらも完全形と同じく標準出力は `1\tpear\n`、終了コードは0となる

#### Scenario: help で完全形を推奨する
- **WHEN** `--help` を指定する
- **THEN** 一意な前方一致の省略形を受理することと将来の曖昧化を避ける完全形の推奨を標準出力で確認でき、終了コードは0となる

#### Scenario: 既存オプションの省略形を維持する
- **WHEN** 内容 `a a b` に `--t 1 --f json` を指定し、`--exclude` なしと `--e absent` 付きの各条件で実行する
- **THEN** どちらも完全形 `--top 1 --format json` と同じ標準出力 `[{"word": "a", "count": 2}]` と末尾改行になり、標準エラーは空、終了コードは0となる

### Requirement: 将来の表示順指定との条件付き併用

別途 `--sort` が導入された場合、除外との併用時も除外後に頻度で上位選択し、その後の表示順にのみ `--sort` を適用しなければならない（MUST）。本要求は同機能の導入後に検証する条件付き契約であり、今回 `--sort` 自体を追加したり、その実行を今回の受入条件にしたりしてはならない（MUST NOT）。

出典：r-b97b2e06/FR-101

#### Scenario: 表示順で上位の集合を変えない
- **GIVEN** `--sort` が別途導入されている
- **WHEN** 内容 `a a a z z z z b b c` から `a` を除外し、上位2件と語の昇順表示を指定する
- **THEN** 選択される語は `z`（4回）と `b`（2回）であり、表示だけが `b`、`z` の順になる

### Requirement: 将来の割合表示との条件付き併用

別途 `--percent` が導入された場合、割合の分母は除外後かつ上位選択前の語の総出現回数としなければならない（MUST）。全語除外・空入力・語を含まない入力など、理由によらず分母0の時は空結果とし、0除算や NaN を出してはならない（MUST NOT）。本要求の実装・併用試験・受入は同機能の導入に依存し、今回 `--percent` 自体を追加してはならない（MUST NOT）。

出典：r-b97b2e06/FR-103

#### Scenario: 除外後の分母を上位選択で減らさない
- **GIVEN** `--percent` が別途導入されている
- **WHEN** 内容 `a a a b b c` に `--exclude a --top 1 --percent` を指定する
- **THEN** 出力対象は `b` のみ、割合の計算値は `2 / 3 * 100` となり、除外前の6回や上位だけの2回を分母にしない。表示書式と丸めは `--percent` の導入仕様に従う

#### Scenario: 割合の分母が0になる
- **GIVEN** `--percent` が別途導入されている
- **WHEN** 内容 `a a` に `--exclude a --percent` を指定する
- **THEN** text は空、JSON は `[]` と改行の空結果となり、終了コード0で、0除算エラーや NaN は生じない

#### Scenario: 空入力と語のない入力の割合
- **GIVEN** `--percent` が別途導入されている
- **WHEN** 空ファイルまたは空白・記号だけの内容 `   !!!` に `--exclude a --percent` を指定し、text と JSON の各形式で実行する
- **THEN** 分母は0で、text の標準出力は0バイト、JSON は `[]\n` となり、標準エラーは空、終了コードは0となる。0除算エラーや NaN は生じない

## _bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md

---
name: wordfreq-word-exclusion
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: 除外語指定 FR-101〜FR-103 と RULE-101〜RULE-103
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, FR-103, RULE-101, RULE-102, RULE-103, AD-1, AD-2, AD-3, AD-4]
sources:
  - ../prd/prd-r-b97b2e06.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 除外語指定

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を親から継承する。CLI が一つの経路を配線し、除外は純粋な集計変換とする。今回の成果は設計文書であり、以下の追加 API は後続実装の契約であって実装済みではない。

依存許可方向は次のとおり。葉同士および葉から CLI への依存を追加しない。

```mermaid
flowchart TD
    CLI[__main__ / parse and compose] --> SRC[sources / input]
    CLI --> TOK[tokenizer / tokens and exclusion normalization]
    CLI --> AGG[aggregator / count exclude rank]
    CLI --> FMT[formatters / serialize]
```

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。次の番号・規則は読み取り専用で継承し、ローカルな番号に置き換えない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 spine / 配線と計算責務 | CLI のみが配線・副作用を所有し、入力・正規化・集計・整形の単独所有を維持 |
| AD-2 | 親 spine / 集計キーと順位 | casefold キー、追加 Unicode 正規化なし、頻度降順・同数語昇順、共通 `list[tuple[str, int]]`、formatter の再選別禁止 |
| AD-3 | 親 spine / 失敗と出力 | sources の `InputError`、CLI の通知・終了、失敗時に正常 stdout なし |
| AD-4 | 親 spine / 実行と状態 | ローカル単一同期プロセス、一回の呼出し内の状態、入力は読取りのみ、DB・共有キャッシュ・ネットワーク・provider 追加なし |

## Invariants & Rules

### AD-101 — 引数境界を既存 CLI に一本化 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-103、CLI と help。
- **Prevents:** 独自 argv 解釈や別 parser による繰り返し・省略形・失敗優先順の不一致。
- **Rule:** `build_parser` の既存 argparse に `--exclude` を一値の `append`、既定値 `[]`、表示名 `WORD` として追加する。既存の一意な長いオプション前方一致を維持し、`--e`・`--ex` を受理する。曖昧な省略形は引数エラーとする。解析と既存 `--top >= 1` 検証を入力取得より先に行う。値欠落は stderr・終了2・空 stdout、取得／復号失敗は既存の stderr・終了1・空 stdout を維持する。先頭ハイフンの値は `--exclude=VALUE` で受ける。空白区切りで先頭 `-` の値を受理する範囲は ASCII 数字の整数・小数、すなわち `-(?:[0-9]+|[0-9]*\.[0-9]+)` の全体一致だけとし、CLI 解析器が所有する明示的な判定で Python 版による argparse の負数判定の差を吸収する。独立した argv 書換え経路は作らない。`-word` は値欠落エラー、`-5`・`-0`・`-12`・`-.5`・`-0.5` は受理し、`-1e3`・`-1_000`・`-0x5`・`-inf`・`-1.`・`-５` は空白区切りでは引数エラー、等号形式では受理する。`--exclude in.txt` は値を消費した後の filename 欠落である。help はファイル不要で終了0とし、完全形推奨、一意省略、繰り返し、casefold 完全一致、値の非分割、NFC/NFD 非同一視・結合文字の語境界、ハイフン値の構文と受理／一致の違いを差分仕様どおり説明する。

help の `--exclude` 説明欄に2語を外す例 `--exclude the --exclude a` を1つ載せ、等号形式の例 `--exclude=-word` も載せる。CLI 所有の help formatter は両例を空白位置で折り返してよいが、ハイフン位置を含めトークン内では分割しない。既定の折返し設定任せにしない。help は stderr 空・終了0。既存 `--t`・`--f` は `--exclude` の有無によらず従来の意味で受理する。

### AD-102 — 除外値の正規化を tokenizer が所有

- **Binds:** FR-101、RULE-101、tokenizer と CLI の境界。
- **Prevents:** 指定値の語分割・trim・NFC 化や、CLI と集計層による異なる正規化。
- **Rule:** tokenizer に純粋関数 `normalize_exclusions(values: Iterable[str]) -> frozenset[str]` を置き、各指定値全体を `str.casefold()` した集合を返す。CLI は解析後に一度だけこれを呼び、集合を aggregator に渡す。指定値を `iter_tokens` に通さず、空白除去・語分割・追加 Unicode 正規化を行わない。本文の既存 `iter_tokens` と `\w+` の抽出は変更しない。重複値は集合上で同一となり、空文字・記号・空白を含む値も拒否や分割をせず完全一致だけで照合する。

### AD-103 — 計数後・上位選択前の非破壊除外

- **Binds:** FR-101、RULE-102、RULE-103、aggregator と両出力形式。
- **Prevents:** 上位選択後に除外して枠を失うこと、形式ごとの除外、共有集計の破壊。
- **Rule:** aggregator に純粋関数 `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]` を置く。正規化済みのキーを集合と完全一致で照合し、一致しないキーと元の回数だけを新しい Counter に移す。引数は変更しない。CLI の共通経路は `iter_tokens → count_words → exclude_counts → top_words → formatter` とし、除外を一度だけ行う。除外値なしは空集合で同じ経路を通し、既存の結果・順位・回数を維持する。`top_words` と両 formatter の既存入出力契約は変えない。全語除外は空ペア列となり、text は0バイト、JSON は `[]\n`、stderr は空、終了0とする。

casefold 後に同じになる重複指定と、入力に一致しない除外語は、両形式とも警告・エラーにせず stderr 空・終了0とする。ただし別の入力・引数エラーがある場合は AD-101 のエラー契約に従う。重複は除外結果に影響せず、不一致値だけなら指定なしと同じ結果となる。

### AD-104 — 将来表示機能との接合点だけを固定 [ADOPTED]

- **Binds:** FR-103、RULE-102、将来の `--sort`・`--percent` との条件付き併用。
- **Prevents:** 除外前／上位だけの分母、表示順で上位集合を変えること、未承認オプションの先行実装。
- **Rule:** 今回 `--sort`・`--percent` 自体を追加せず、実行可能性を今回の受入条件にしない。別途導入時、割合の分母は `exclude_counts` が返す全件の出現回数合計であり、`--top` で縮めない。分母0は全語除外・空入力・語を含まない入力など理由によらず空結果（text は0バイト、JSON は `[]\n`、stderr 空、終了0）で、0除算・NaN を生じさせない。表示順の指定は頻度に基づく上位選択後だけに適用する。今回の整数ペアと既存 formatter は変更しない。割合の表示書式・丸め・追加データの受け渡しは割合導入時に親契約との整合を決める。`--sort` の導入も親 AD-2 の固定表示順と整合する親契約の変更・承認を前提とし、本書は親の順序規則を上書きしない。現在は親の順序を維持し、将来機能の導入工程でこの接合条件を解決する。

## Stack

観測 seed。新しい依存や対応バージョンの保証は追加しない。

| Name | Version |
| --- | --- |
| Python（実測環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |

実行時は既存の標準ライブラリのみ。既存 `pyproject.toml` を変更しない。argparse の適合は現物 parser の一時拡張で確認し、[公式 argparse 文書](https://docs.python.org/3/library/argparse.html)と [casefold 文書](https://docs.python.org/3/library/stdtypes.html#str.casefold)の存在・用途を2026-12-06に確認した。`/3` の追従版を実測版と同一視しない。

help の非分割折返しは既存標準ライブラリの [textwrap 公式文書](https://docs.python.org/3/library/textwrap.html)で `break_long_words` と `break_on_hyphens` の既定が真であることを2026-12-06に確認した。標準設定のままでは仕様を保証しないため、CLI の formatter がこの境界を所有する。新たな外部依存は不要。

## Structural Seed

```mermaid
flowchart LR
    FILE[UTF-8 file] --> READ[sources read]
    READ --> TOK[extract and casefold]
    TOK --> COUNT[count all tokens]
    ARGS[exclude values] --> NORM[casefold to frozenset]
    COUNT --> FILTER[exclude matching keys]
    NORM --> FILTER
    FILTER --> TOP[select top pairs]
    TOP --> FMT[text or JSON]
    FMT --> OUT[stdout via CLI]
```

配備・環境・運用は親 AD-4 のローカル実行を継承する。単一パッケージ・単一呼出しのまま、除外集合も集計状態も呼出しごとに新規作成する。設定ファイル・秘密・外部 provider・保存・常駐サービス・監視基盤は不要で追加しない。将来割合の分母は図の FILTER の直後に接続し、TOP の出力から再計算しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 繰り返し除外・空結果 | CLI、tokenizer、aggregator、既存 formatter | AD-101〜AD-103、親 AD-1〜AD-3 |
| FR-102 help | CLI / build_parser | AD-101 |
| FR-103 割合の条件付き併用 | 将来の CLI 配線・割合機能 | AD-104、親 AD-2 |
| RULE-101 casefold と完全一致 | tokenizer、aggregator | AD-102、AD-103、親 AD-2 |
| RULE-102 除外・上位・表示の順序 | CLI、aggregator | AD-103、AD-104 |
| RULE-103 指定なしの互換性 | 共通 CLI 経路・既存 formatter | AD-101、AD-103、親 AD-3 |
| ローカル・状態・入力権限 | 一回の CLI 呼出し | 親 AD-4 |

## Deferred

- **試験配置・細部:** 後続実装で新しい純粋関数の単体試験と CLI subprocess 試験を先に追加する。期待値は `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` を正とし、繰り返し・Unicode/NFD・非分割値・引数の境界・上位の補充・両形式の空結果・指定なし・入力失敗・help を覆う。検査の意味は固定済みなのでファイル名や fixture の選択は下位でよい。
- **将来機能の実装:** `--sort` 導入時に上位後の表示を、`--percent` 導入時に分母・空結果・書式・丸め・受け渡しを再確認する。今回の条件付き契約を実装の予定・完了保証にしない。
- **配布・非機能・出力失敗:** 対応 OS/Python の保証、配布・更新、大容量・ストリーミング、stdout 書込み失敗への追加保証は親 Deferred の再開条件に従う。本機能で新しい環境・セキュリティ・運用基盤を選ばない。
- **利用者成果の計測:** 親 PRD の判断を継承し、今回は成果指標による受入範囲外。設計検査や後続試験の合格を利用者成果の実証にしない。

help 試験は呼出元の環境を引き継ぎ、子プロセスの `COLUMNS` だけを `20`・`40`・`80` に上書きする。各幅で `--exclude` 説明欄の連続空白・改行・字下げを単一空白に正規化し、2語例が1つと等号例が分断なく含まれること、stderr 空・終了0を確認する。負数形は上記の受理／拒否境界と等号形式、重複・不一致語は両形式の無通知正常終了、既存省略形は除外有無を検証する。将来割合は全語除外・空入力・語なしの各分母0も導入時に検証する。

## Open Questions

依頼者の判断を要する未決、未解消の仮定、親決定との衝突はない。割合の分母に関する OQ-101 は回答済みで再質問しない。
