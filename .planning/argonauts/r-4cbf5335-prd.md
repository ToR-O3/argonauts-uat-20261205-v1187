# r-4cbf5335

## _bmad-output/initiative-r-4cbf5335/prd/prd-r-4cbf5335.md

---
title: "wordfreq 最小単語長の指定"
template: prd
version: 1.1.0
status: final
created: "2026-12-06"
updated: "2026-12-06"
---

# wordfreq 最小単語長の指定

## Table of Contents

- [Document purpose](#document-purpose) — 用途と入力
- [Vision](#vision) — 短い語を除いた頻出語の確認
- [Users and journeys](#users-and-journeys) — CLI 利用者の必要
- [Glossary](#glossary) — 最小単語長と対象の語
- [Features and requirements](#features-and-requirements) — FR-101〜FR-102
- [Rules](#rules) — RULE-101〜RULE-106
- [Non-goals](#non-goals) — 追加しないもの
- [MVP scope](#mvp-scope) — 今回の範囲
- [Success metrics](#success-metrics) — 動作検証と利用者成果の区別
- [Change boundary](#change-boundary) — 変更点と維持する動作
- [Assumptions](#assumptions) — レビューによる補足の前提
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証の担当者が、`wordfreq` に最小単語長の指定を追加するための機能層の要求文書である。根拠は `.argonauts-line/inputs.json` が指定する依頼文 `.argonauts-line/request.md` と、親文書 `_bmad-output/product/prd/prd-product.md`。`.argonauts-line/learnings.json` は空であり、追加の知見はない。

親文書の FR-1、FR-2、FR-3 によるファイル入力・集計・結果出力を前提とする。依頼文は今回の機能追加を明示しており、親文書の初回「既存機能のみ」という範囲に対する今回の追加範囲として扱う。親文書そのものは変更しない。依頼文が指定した境界条件は Rules に保持し、詳細仕様と試験方法の設計は次工程に委ねる。

## Vision

ローカルのテキストを調べる CLI 利用者が、短い語を結果から除き、指定した長さ以上の頻出語を確認できるようにする。長さを指定しない利用者の結果は変えない。追加する選択肢は `--min-length N` であり、既存の `--top` と併用できる。依頼にある `--sort`・`--percent` は現行製品にはなく、今回追加しない。

## Users and journeys

利用者は親文書と同じ、ローカルのテキストを調べる CLI 利用者である。今回の必要は、最小単語長を指定して集計結果を読み、必要ならヘルプでその使い方を確認すること（FR-101、FR-102）。単一の CLI 機能追加であり、実在人物の体験談や新しい利用者像は作らない。

## Glossary

| 用語 | 意味 |
|---|---|
| 単語 | 親文書の定義と RULE-1 に従い、現行の字句抽出と casefold による大文字小文字の正規化で得る集計単位 |
| 最小単語長 N | 結果に残す単語の文字数の下限。字句抽出後に casefold した単語の Unicode 符号位置の数を文字数とする。書記素数やバイト数ではない |
| 上位選択 | 長さによる除外の後、既存の `--top` に従って出力対象を選ぶこと |
| 表示順 | 現行では親文書の RULE-2 による順序。`--sort` が別途導入済みの場合のみ、上位選択後にその指定を適用する |
| 全単語数 | 長さによる除外前に数えた、出現回数としての全単語の数。異なり語数ではない。`--percent` が別途導入済みの場合の分母としてのみ参照する |

## Features and requirements

| ID | 機能要求 | 確認できる結果 |
|---|---|---|
| FR-101 | CLI 利用者が `--min-length N` で、結果に残す単語の最小文字数を指定できる | 結果に含まれる単語が、正規化後に N 文字以上のものに限定される |
| FR-102 | CLI 利用者が `--help` で最小単語長の指定方法を確認できる | ヘルプに `--min-length N` の説明が表示される |

## Rules

- RULE-101: FR-101 の長さ判定は、現行の字句抽出で得た token に対する `len(token.casefold())`、すなわち Unicode 符号位置の数を用いる。N 未満の単語を除き、ちょうど N 文字の単語は残す。親文書の RULE-1 に従い NFC 正規化は行わず、字句抽出の規則も変えない。
- RULE-102: `--min-length` の既定値は 1 とし、指定を省略した場合の結果は現行と同じにする。
- RULE-103: N が 1 より小さい場合は、既存の `--top` と同様に、利用者が理由を理解できる文で通知し、終了コード 2 で終了する。整数でない値（`abc`、`2.5`）や値の欠落も、既存の `--top` の整数引数と同様に argparse の引数エラーとして終了コード 2 で終了する。文面の詳細は次工程で定める。
- RULE-104: `--top` と併用する場合は、`--min-length` による除外を先に行い、その後に既存の規則で上位を選ぶ。
- RULE-105: `--sort` が別途導入済みの場合のみ、上位選択後の並べ替えとして働き、長さによる除外の追加でその規則を変えない。未実装の現行製品では適用せず、親文書の RULE-2 の順序を保つ。`--sort` の追加は本件に含めない。
- RULE-106: `--percent` が別途導入済みの場合のみ、割合の分母は長さによる除外前の全単語数とし、除外後の数を分母にしない。未実装の現行製品では適用せず、割合表示や `--percent` の追加は本件に含めない。

## Non-goals

字句抽出、正規化、上位選択や表示順の既存規則は変更しない。文字数の判定は今回追加するが、書記素の認識や NFC 正規化は追加しない。`--sort`・`--percent`、新しい入力経路、出力形式、GUI、ネットワーク機能は加えない。RULE-103 以外の異常入力や空結果などの細かな扱いは、次工程の仕様で既存動作と照合する。

## MVP scope

今回の範囲は FR-101、FR-102 と RULE-101〜RULE-106、それらを確かめる試験の追加である。依頼文が求める一つの機能追加としてすべてを含め、分割による先送りはしない。後続版の機能や期日は設定しない。本工程の成果物は要求文書とその作成・検証記録であり、製品コードや試験コードの変更は後続工程で行う。

## Success metrics

機能としての確認は、FR-101、FR-102 と適用される Rules を満たす試験の追加・実行で行う。省略時の結果、正規化後の文字数の境界、不正な引数、既存の `--top` との組合せを確認する。RULE-105、RULE-106 の併用試験は各選択肢が別途導入済みの場合のみ行い、未実装の現行製品では非適用と記録する。試験はまだ実行しておらず、本書の検査合格は機能実装の合格を意味しない。

親文書で範囲外とされた利用者成果の数値化を再開しない。作業完了率や誤集計の見逃し率の現状値・目標値は設定せず、利用者が価値を得たかは引き続き未検証とする。依頼者が別途求めた時点でのみ再検討する。

## Change boundary

追加する公開 CLI 選択肢は `--min-length N` とそのヘルプ説明である。長さによる除外を上位選択の前に追加し、既定値による従来結果の維持と不正な下限値への通知を要求する。

親文書の FR-1〜FR-3 および RULE-1〜RULE-3 を再定義しない。既存の入力・出力形式、字句抽出、正規化、エラー処理を保ち、`--top` との関係を追加する。現行の `wordfreq/__main__.py` は filename・`--top`・`--format` のみを受け付け、`formatters.py` に割合表示はない。依頼文の `--sort`・`--percent` を既存機能とした前版の記述を訂正し、RULE-105、RULE-106 は条件付きで保持する。本件を成立させるために両選択肢を新規実装したり、別件の先行実装を必須としたりしない。実装構造、データモデル、試験ケースの具体的なデータはここでは指定しない。

## Assumptions

- 文字数の解釈（RULE-101）: 「正規化後の文字数」を Unicode 符号位置の数と解釈した。現行の casefold と NFC を行わない規則、およびレビューの推奨に基づく補足で、依頼者による単位の明示承認ではない。
- 不正引数の扱い（RULE-103）: 非整数・値欠落を既存の `--top` と同じ引数エラーにそろえる。レビュー推奨と現行の引数処理に基づく補足であり、依頼者の追加指定ではない。
- RULE-105、RULE-106: 未実装の選択肢は追加せず、導入済みの場合のみ規則を適用する。レビューが提示した条件付き解釈を採用した前提であり、依頼者の範囲変更の回答ではない。設計・実装担当が着手時に現行コードと照合し、いずれかの前提を維持できないと判明した場合は、依頼者に確認して本書を更新する。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べる CLI 利用者が、短い語を除いた頻出語を確認するため、結果に残す単語の最小文字数を指定できるようにする。指定を省略した場合は、従来の集計結果と出力を維持する。

## ADDED Requirements

### Requirement: 正規化後の最小単語長

システムは `--min-length N` により、現行の字句抽出後に casefold した単語の Unicode 符号位置数が N 以上の語だけを結果候補に残さなければならない（MUST）。ちょうど N 文字の語は残す。字句抽出規則を変えず、NFC 正規化、書記素数・バイト数による判定は追加しない。
出典：r-4cbf5335/FR-101

#### Scenario: 下限と一致する語は残る
- **WHEN** 入力 `a bb ccc bb` に `--min-length 2` を指定する
- **THEN** 結果は順に `bb` の回数 2、`ccc` の回数 1 となり、`a` は含まれない

#### Scenario: casefold による文字数の変化
- **WHEN** 入力 `ß s SS` に `--min-length 2` を指定する
- **THEN** `ß` と `SS` は正規化後の `ss` として回数 2 で残り、`s` は除外される

#### Scenario: 現行の字句境界と NFC 非適用を維持する
- **WHEN** 入力の符号列が `é e\u0301`（後者は U+0065 と U+0301）で `--min-length 1` を指定する
- **THEN** 現行の字句抽出により `é` と `e` を各 1 回として別々に数え、結合文字を合成して同じ語にしない

### Requirement: 最小長省略時の互換性

システムは `--min-length` の既定値を 1 とし、同じ入力と既存の有効なオプションに対し、省略時および明示的な `--min-length 1` の結果・出力形式・終了コードを従来と同じにしなければならない（MUST）。
出典：r-4cbf5335/FR-101

#### Scenario: 省略と明示指定の結果
- **WHEN** 入力 `A a bb` を `--min-length` 省略時と `--min-length 1` 指定時に、それぞれ既存の text・JSON 形式で集計する
- **THEN** 各形式の出力は従来と同じで、`a` が 2 回、`bb` が 1 回の順となり、終了コードは 0 となる

### Requirement: 上位選択前の除外と出力形式の維持

システムは長さによる除外を `--top` の上位選択より先に適用しなければならない（MUST）。残った語は頻度降順、同頻度なら正規化後の語の Unicode 符号位置昇順で選ぶ。text は回数・タブ・語・改行、JSON は順序を保った word/count オブジェクトの配列と末尾改行とし、入力処理と既存エラー処理も維持する。
出典：r-4cbf5335/FR-101

#### Scenario: 短い高頻度語が上位枠を消費しない
- **WHEN** 入力 `a a a bb bb ccc` に `--min-length 2 --top 2` を指定する
- **THEN** 結果は `bb` が 2 回、`ccc` が 1 回の順となる

#### Scenario: 同頻度の語の順序
- **WHEN** 入力 `cc bb a` に `--min-length 2 --top 1` を指定する
- **THEN** 結果は `bb` が 1 回のみとなる

#### Scenario: 空結果の text 出力
- **WHEN** 空入力、または全語が N 未満の入力を text 形式で集計する
- **THEN** 標準出力は空文字列、標準エラーは空、終了コードは 0 となる

#### Scenario: 空結果の JSON 出力
- **WHEN** 空入力、または全語が N 未満の入力を `--format json` で集計する
- **THEN** 標準出力は `[]` と末尾改行、標準エラーは空、終了コードは 0 となる

#### Scenario: 入力の読み込み失敗
- **WHEN** 有効な `--min-length 2` と存在しない入力ファイルを指定する
- **THEN** 正常な集計結果を標準出力に出さず、既存の入力エラーを標準エラーに通知し終了コード 1 で終了する

### Requirement: 最小長の不正引数の通知

システムは有効値 N が 1 未満の場合、標準エラーに `--min-length must be >= 1` を含む引数エラーを通知し、終了コード 2 で終了しなければならない（MUST）。重複時の有効値は後述の最後の値とする。非整数・値欠落も既存の整数引数と同じ引数エラーとする。いずれも正常結果を出力せず、入力ファイル読み込みより先に検出する。既存引数との複合エラーでは通知の優先順は規定しない。
出典：r-4cbf5335/FR-101

#### Scenario: 1 未満の値
- **WHEN** `--min-length 0` または `--min-length -1` を指定する
- **THEN** 標準出力は空、標準エラーに `--min-length must be >= 1` が含まれ、終了コードは 2 となる

#### Scenario: 非整数の値
- **WHEN** `--min-length abc` または `--min-length 2.5` を指定する
- **THEN** 標準出力は空、標準エラーに `--min-length` の整数引数エラーが出て、終了コードは 2 となる

#### Scenario: 引数値の欠落
- **WHEN** ファイル名を指定したコマンドの末尾に値なしで `--min-length` を指定する
- **THEN** 標準出力は空、標準エラーに `--min-length` の値欠落エラーが出て、終了コードは 2 となる

#### Scenario: 不正な最小長と存在しないファイル
- **WHEN** 存在しないファイル名と `--min-length 0` を指定する
- **THEN** ファイルエラーではなく最小長の引数エラーを通知し、終了コード 2 で終了する

### Requirement: 長いオプション名の前方一致

システムは既存 CLI と同じく、登録済みの長いオプション名に一意に前方一致する省略形を受理しなければならない（MUST）。本件のみを適用した環境では `--min` と `--min-l` は `--min-length` と同じ意味とする。他機能の導入後に複数名へ一致する省略形は曖昧な引数として終了コード 2 とする。将来も一意性を保証するのは完全名 `--min-length` であり、省略形の永続的互換性は保証しない。
出典：r-4cbf5335/FR-101

#### Scenario: 一意な省略形
- **GIVEN** 本件のみを適用し、`--min` に一致する長いオプションは `--min-length` だけである
- **WHEN** 入力 `a bb` に `--min 2` または `--min-l 2` を指定する
- **THEN** `--min-length 2` と同じく `bb` が 1 回のみとなり、終了コードは 0 となる

#### Scenario: 他機能追加後の曖昧な省略形
- **GIVEN** 別途 `--min-count` が導入済みである（本件では追加しない）
- **WHEN** `--min 2` を指定する
- **THEN** 標準出力は空、標準エラーに曖昧なオプションの引数エラーが出て、終了コードは 2 となる

### Requirement: 整数値の表記と重複指定

システムは N の表記を既存の整数引数と同じ Python の十進整数変換規則で受理しなければならない（MUST）。Unicode の十進数字、前後の空白、先頭の符号、数字間の単一の `_` を許し、小数点・指数表記・十六進接頭辞は拒否する。重複指定では各値を整数へ変換し、すべて変換できた場合は最後の値だけを有効値として 1 以上か検査する。途中に変換不能な値や値欠落があれば後の指定で救済せず、標準出力を空にし、標準エラーへ引数エラーを出して終了コード 2 とする。
出典：r-4cbf5335/FR-101

#### Scenario: 全角数字と空白付き整数
- **WHEN** 入力 `a bb` に `--min-length ２` または単一の引数として `--min-length ' 2'` を指定する
- **THEN** いずれも有効値は 2 となり、`bb` が 1 回のみで終了コードは 0 となる

#### Scenario: 符号と区切りを含む整数
- **WHEN** 入力 `a bb` に `--min-length +2` または `--min-length 0_2` を指定する
- **THEN** いずれも有効値は 2 となり、`bb` が 1 回のみで終了コードは 0 となる

#### Scenario: 整数表記ではない数値
- **WHEN** `--min-length 2e0` または `--min-length 0x2` を指定する
- **THEN** 標準出力は空、標準エラーに整数引数エラーが出て、終了コードは 2 となる

#### Scenario: 最後の値で下限を判定する
- **WHEN** 入力 `a bb ccc` に `--min-length 0 --min-length 3` を指定する
- **THEN** 有効値は 3 となり、`ccc` が 1 回のみで終了コードは 0 となる

#### Scenario: 最後の値が不正な下限
- **WHEN** `--min-length 3 --min-length 0` を指定する
- **THEN** 標準出力は空、標準エラーに `--min-length must be >= 1` が含まれ、終了コードは 2 となる

#### Scenario: 途中の変換不能値は救済しない
- **WHEN** `--min-length abc --min-length 3` を指定する
- **THEN** 標準出力は空、標準エラーに整数引数エラーが出て、終了コードは 2 となる

### Requirement: ヘルプによる指定方法の確認

システムは `--help` で `--min-length N` の用途、1 以上の整数であること、既定値 1、casefold 後の Unicode 符号位置数で判定することを説明しなければならない（MUST）。ファイル名を要求せず、標準出力にヘルプを表示し終了コード 0 で終了する。
出典：r-4cbf5335/FR-102

#### Scenario: ファイル名なしのヘルプ
- **WHEN** ファイル名なしで `--help` を指定する
- **THEN** 標準出力に `--min-length N` と上記の説明が表示され、標準エラーは空、終了コードは 0 となる

### Requirement: 別途導入済み機能との条件付き併用

システムは `--sort` が別途導入済みの場合のみ上位選択後にその並べ替え規則を適用し、`--percent` が別途導入済みの場合のみ長さ除外前の全単語出現数を割合の分母として維持しなければならない（MUST）。本件では両オプションを追加せず、現行製品で両条件は非適用とする。各オプションが未導入の場合だけ未対応引数のシナリオを適用し、導入済みの場合はそのオプションの併用シナリオだけを適用する。
出典：r-4cbf5335/FR-101

#### Scenario: 現行の未実装オプションは追加しない
- **GIVEN** 指定する `--sort` または `--percent` が未導入である
- **WHEN** `--min-length 2` とともにその未導入オプションを指定する
- **THEN** 既存どおり未対応引数のエラーとなり、終了コード 2 で終了する

#### Scenario: sort が別途導入された環境
- **GIVEN** `--sort` が別途導入済みである
- **WHEN** 最小長と上位件数と並べ替えを併用する
- **THEN** 長さ除外、上位選択、指定された表示順の順で適用し、並べ替えによって上位選択対象を変更しない

#### Scenario: percent が別途導入された環境
- **GIVEN** `--percent` が別途導入済みである
- **WHEN** 入力 `a a bb bb ccc` に `--min-length 2 --top 1 --percent` を指定する
- **THEN** 選択される `bb` の割合は除外前の全 5 語を分母とした 2/5 とし、表記は導入済み機能の規則を維持する

## _bmad-output/initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md

---
name: wordfreq-minimum-word-length
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-102、RULE-101〜RULE-106 の機能間整合
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, RULE-101, RULE-102, RULE-103, RULE-104, RULE-105, RULE-106]
sources:
  - ../prd/prd-r-4cbf5335.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 最小単語長

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を親から継承する。CLI が配線・引数・副作用を所有し、長さによる選別は aggregator の純粋処理とする。今回の追加は `--min-length N` とその説明のみ。親の初回範囲を本機能要求に限って追加し、親の不変条件は変更しない。

## Inherited Invariants

親: `_bmad-output/product/architecture-product/architecture-product.md`。元の番号をそのまま継承し、以下は読取り専用の拘束とする。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 配線と計算責務の単独所有 | CLI が配線。sources は取得、tokenizer は抽出・casefold、aggregator は計数・選別・順位、formatters は整形。葉から CLI・葉同士への依存なし |
| AD-2 | 集計キーと順位の共通契約 | 正規化済み str、NFC なし、頻度降順・同頻度は語昇順、共通 `list[tuple[str, int]]`。formatter は再選別しない |
| AD-3 | 入力失敗と正常出力の分離 | InputError を CLI が通知・失敗終了し正常結果を出さない。終了と標準ストリーム操作は CLI のみ |
| AD-4 | ローカル実行単位と状態の寿命 | 単一同期プロセス、呼出し単位の状態、入力読取りのみ、DB・ネットワーク・外部 provider 追加なし |

依存許可方向は次のとおり。今回も新しい層や葉間依存を加えない。

```mermaid
flowchart TD
    CLI[__main__ / arguments and composition] --> SRC[sources / read]
    CLI --> TOK[tokenizer / extract and casefold]
    CLI --> AGG[aggregator / count filter and top]
    CLI --> FMT[formatters / serialize]
```

## Invariants & Rules

### AD-101 — CLI 引数契約の単独所有 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-102、RULE-103、OpenSpec の引数・ヘルプ要件。
- **Prevents:** 独自整数規則、重複指定の解釈差、入力取得後の引数エラー、部品ごとの終了方針。
- **Rule:** CLI は既存 argparse に `--min-length` を `type=int`、`default=1`、`metavar="N"` の通常の store 引数として登録する。一意な前方一致は既存設定のまま受理し、曖昧なら引数エラーとする。整数表記は Python の十進 `int` 変換に従い、Unicode 十進数字・前後空白・符号・数字間の単一 `_` を受理し、小数・指数・十六進接頭辞を拒否する。重複時は各指定を変換し、変換不能や欠落は救済せず、最後の値のみ下限検査する。parse 完了後、ファイル取得前に有効値が 1 未満なら `parser.error("--min-length must be >= 1")` とする。不正な引数は stdout 空、stderr 通知、終了 2。既存引数との複合エラーの優先順は固定しない。ファイル名なしの `--help` は用途・1 以上・既定値 1・casefold 後の Unicode 符号位置数を stdout に説明し、stderr 空、終了 0 とする。

### AD-102 — 全計数を保持した純粋選別

- **Binds:** FR-101、RULE-101、RULE-102、RULE-104、親の集計・整形契約。
- **Prevents:** 正規化前の長さ判定、上位選択後の除外による枠不足、全計数の破壊、形式間での結果差。
- **Rule:** aggregator が `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` を所有する。入力は `count_words(iter_tokens(text))` が返す正規化済みキーの全計数、下限は CLI で検証済みの 1 以上の整数とする。`len(word) >= min_length` のキーと元の回数を新しい Counter に残し、入力 Counter は変更しない。再正規化・再トークン化はせず Unicode 符号位置数を使う。CLI は全計数→この選別→既存 `top_words` の順に一度ずつ配線する。既存 `count_words` と `top_words` の公開契約を変更しない。既定値 1 では全語が残る。formatter へは既存順序の共通ペアだけを渡し、text/JSON の語・回数・順序・書式を変えない。空結果も既存どおり text は空文字列、JSON は `[]` と末尾改行、stderr 空、終了 0。

### AD-103 — 未導入機能との境界 [ADOPTED]

- **Binds:** RULE-105、RULE-106、別途導入される表示機能との接点。
- **Prevents:** 本件への sort/percent の混入、表示順による上位集合変更、長さ除外後の数を割合分母にすること。
- **Rule:** 現行コードに `--sort`・`--percent` はなく、本件では追加せず未対応引数の終了 2 を保つ。両機能の先行導入を本件の前提にしない。別途導入済みの環境でだけ、sort は長さ選別・上位選択後に適用し、percent の分母は全計数の出現回数合計（異なり語数ではない）を CLI が選別前に保持してその機能へ渡す。既存の表示規則を変えず、共通ペア形の拡張をこの文書から要求しない。他機能との同時統合で親契約の変更が必要なら、その機能の契約として解決してから統合する。

## Stack

現行実物の seed であり、新規採用版や対応環境の保証ではない。

| Name | Version |
| --- | --- |
| Python（実行環境） | 3.14.9 |
| wordfreq（現行製品） | 0.1.0 |

実行時依存は標準ライブラリのみ。既存のビルド・開発依存宣言を変更しない。[Python 公式 argparse](https://docs.python.org/3/library/argparse.html) と [組込み型](https://docs.python.org/3/library/stdtypes.html#str.casefold) の存在・用途を確認した。`/3` の文書追従版を実行環境の版と同一視しない。casefold・引数処理の現行利用箇所は tokenizer と CLI で確認済み。

## Structural Seed

```mermaid
flowchart LR
    ARG[CLI parse and validate] --> READ[Read UTF-8]
    READ --> TOK[Extract and casefold]
    TOK --> COUNT[Count all tokens]
    COUNT --> FILTER[Filter normalized keys by length]
    FILTER --> TOP[Select top pairs]
    TOP --> FMT[Text or JSON]
    FMT --> OUT[stdout]
```

現行の `wordfreq/aggregator.py` に選別関数、`wordfreq/__main__.py` に引数・検査・配線を加える seed。tokenizer・sources・formatters の契約は不変。配備は既存ローカル Python パッケージのまま `python3 -m wordfreq` で実行し、環境別サービス、永続状態、認証、監視基盤は増やさない。状態更新は一回の実行内のローカル計数と新しい選別 Counter の生成に限る。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 / RULE-101 正規化後の文字数 | tokenizer → aggregator | AD-102、親の集計キー契約 |
| RULE-102 省略時互換 | CLI、aggregator、formatters | AD-101、AD-102 |
| RULE-103 / 引数表記・重複・前方一致 | CLI | AD-101 |
| RULE-104 上位選択前の除外 | CLI、aggregator | AD-102 |
| RULE-105 / RULE-106 条件付き併用 | CLI、導入済みの場合のみ表示処理 | AD-103 |
| FR-102 ヘルプ | CLI | AD-101 |
| 空結果・二形式・入力失敗の維持 | formatters、sources、CLI | AD-102、継承した入力失敗分離 |
| 実行・状態・運用・セキュリティ | ローカル実行境界 | 継承したローカル状態寿命 |

## Deferred

- **試験データの配置とテスト関数の分割:** 実装工程で決める。境界値、`ß` の casefold、NFC 非適用、省略/1、top 前選別、text/JSON、空結果、各引数エラー、重複、前方一致、ヘルプ、入力失敗は上記契約と差分仕様に従い、意味を各試験で再定義しない。
- **部品の不正な直接呼出し:** 選別関数の下限 1 以上という前提を破る利用の追加保証は今回不要。公開 API として広げる要求が生じた時点で検証責務を再検討する。CLI の利用者向け検査は延期しない。
- **他機能の内部 API:** sort/percent の未導入環境に足場コードを追加しない。導入時は AD-103 と親の整形契約を照合して統合する。既存の全計数は本件で保持する。
- **運用・環境・性能の拡張:** 配布対象 Python/OS、インストール・リリース方法、大容量・ストリーミング保証は親の Deferred を継承する。今回新しい環境や外部基盤を要求しないため実装間の選択を残さない。範囲変更が承認された時点で再検討する。

## Open Questions

新たな仮定、依頼者判断を要する未決、親の不変条件との衝突はない。PRD の採用済み補足前提を維持する。骨格の検査合格は最小単語長機能の実装・試験合格を意味しない。
