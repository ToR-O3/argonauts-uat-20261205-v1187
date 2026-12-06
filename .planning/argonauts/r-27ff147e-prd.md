# r-27ff147e

## _bmad-output/initiative-r-27ff147e/prd/prd-r-27ff147e.md

---
title: "wordfreq 最小出現回数による結果の絞り込み"
template: prd
version: 1.1.0
status: final
created: "2026-12-06"
updated: "2026-12-06"
---

# wordfreq 最小出現回数による結果の絞り込み

## Table of Contents

- [Document purpose](#document-purpose) — 入力と文書の用途
- [Vision](#vision) — 頻度で結果を絞る目的
- [Users and journeys](#users-and-journeys) — CLI 利用者の作業
- [Glossary](#glossary) — 最小出現回数と割合の分母
- [Features and requirements](#features-and-requirements) — FR-101〜FR-102
- [Rules](#rules) — RULE-101〜RULE-105
- [Non-goals](#non-goals) — 今回は変えない範囲
- [MVP scope](#mvp-scope) — 今回の追加範囲
- [Success metrics](#success-metrics) — 動作検証と利用成果の区別
- [Change boundary](#change-boundary) — 既存機能の維持
- [Developer experience](#developer-experience) — 説明と試験
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証の担当者に向けて、依頼 r-27ff147e の機能要求と変更境界を定める。

依頼が既存機能とする `--sort` と `--percent` は現行コードになく、OpenSpec の仕様も存在しない。今回のレビューの修正指示に従い、両オプションの追加は対象外とし、別の依頼で扱う。前回の更新で追加した範囲確認の未決は、この修正指示で解消する。

入力は `.argonauts-line/inputs.json`、同ファイルが指定する `.argonauts-line/request.md` と製品要求 `_bmad-output/product/prd/prd-product.md`、および `.argonauts-line/learnings.json`（追加知見なし）である。更新では `.argonauts-line/review.json` の4件を現行 `wordfreq/__main__.py` と `openspec/specs` に照合した。文書形式は指定の PRD と Open questions 拡張に従う。

製品要求の FR-2（上位結果の取得）と FR-3（結果の出力）に対する追加要求であり、親文書の番号や決定履歴は再定義しない。コマンドの詳細仕様や試験ケースの設計は次工程で扱う。本書作成は実装完了や動作確認済みを意味しない。

この文書作成の変更先は `_bmad-output/initiative-r-27ff147e/prd` のみとし、コードや親文書は変更しない。実装後に判明したことは本 PRD の更新で反映する。

## Vision

ローカルのテキストを調べる CLI 利用者が、指定した回数以上現れる単語に結果を絞り、頻出語を確認できるようにする。依頼された `--min-count N` を追加し、指定しない利用者の結果は変えない。期限や新たな事業目標は設定しない。

## Users and journeys

対象は製品要求が定めるローカルのテキストを調べる CLI 利用者である。入力ファイルと最小出現回数を指定し、条件を満たす語の結果を読む作業を支える（FR-101）。指定方法はヘルプで確認できる（FR-102）。これは要求に基づく作業の整理であり、実在人物の観察記録ではないため、人物や体験談は補わない。

## Glossary

| 用語 | 意味 |
|---|---|
| 単語・出現回数 | 親文書の定義と RULE-1 の正規化・合算に従う集計単位と回数 |
| 最小出現回数 | 結果に残す単語の出現回数の下限。`--min-count N` の N |
| 絞り込み | 出現回数が最小出現回数より少ない単語を結果の候補から除くこと |
| 上位選択 | 絞り込み後の候補から `--top` に従って上位を選ぶこと |
| 表示順 | 上位選択した結果の並び順。現行は RULE-2 に従い、`--sort` による追加の並べ替えは未実装 |
| 割合の分母 | 依頼が `--percent` 用に指定する、絞り込み前の全単語の出現回数の合計。異なる単語の種類数ではない。割合の出力は未実装で、今回は対象外 |

## Features and requirements

| ID | 利用者ができること | 確認できる結果 |
|---|---|---|
| FR-101 | CLI 利用者が `--min-count N` で単語の最小出現回数を指定できる | 出力される単語が、出現回数 N 以上のものに限られる |
| FR-102 | CLI 利用者が `--help` で最小出現回数の指定方法を確認できる | ヘルプに `--min-count N` の意味と既定値が示される |

## Rules

- RULE-101: 最小出現回数の既定値は 1 とし、`--min-count` を指定しない時の結果を従来と同じに保つ。
- RULE-102: 出現回数が N より少ない語を除き、ちょうど N 回の語は残す。
- RULE-103: `--top` 併用時は最小出現回数による絞り込みを先に行い、その後に上位選択する。`--sort` がない現行では、上位選択と表示順を親文書の RULE-2 に従わせる。上位選択後の並べ替えを指定する `--sort` の扱いは別の依頼で定める。
- RULE-104: `--percent` は未実装のため今回は対象外とする。別の依頼で追加する時は、元の依頼が指定する「絞り込み前の全単語の出現回数の合計を分母にする」という条件を引き継ぎ、その合計が0の時の出力も定める。今回は割合の出力やその試験を追加しない。
- RULE-105: N が 1 より小さい場合は、`--top` と同様に利用者に分かる文で誤りを伝え、終了コード 2 で終了する。検査は入力の読込より先に行い、読込失敗と重なっても終了コード 2 を優先する。`--top` と `--min-count` がともに1未満の場合は、現行の `--top` の検査を先に行い、`--top` の誤りを伝えて終了コード 2 とする。

## Non-goals

語の抽出・正規化、集計対象、出力形式、既存オプション自体の意味は変更しない。別の絞り込み条件や新たな入力方式、未実装の `--sort`・`--percent` は追加しない。整数以外の入力や空結果などの細かな扱い、内部処理の構成、エラー文の具体的な文言、個別の試験ケースは次工程の仕様で定める。検査順は RULE-105 に従い、妥当な引数で入力の読込・復号に失敗した場合は親文書の RULE-3 を維持する。

## MVP scope

今回の範囲は FR-101、FR-102 に対応する最小出現回数の指定・ヘルプ・試験と、RULE-101〜RULE-105 の条件である。`--sort` と `--percent` は追加せず、別の依頼で扱う。後続版の機能やリリース予定は定めない。

## Success metrics

今回の完了判断では、指定した下限による絞り込み、ヘルプの説明、既定動作の維持、既存オプションとの組合せ、N が 1 未満の場合のエラー通知を試験で確認する。これらは機能の検証であり、利用者の成果を示す実績値ではない。

親文書が範囲外とした利用者の作業完了率・誤集計の見逃し率の測定は再開しない。新たな目標値や実績値は設定せず、利用者成果は未検証として維持する。

## Change boundary

追加の中心は最小出現回数の選択肢とそのヘルプ・試験である。親文書の FR-1〜FR-3 と RULE-1〜RULE-3、および既存の `--top` の役割を維持する。`--sort` と `--percent` を既存機能の維持とは扱わず、今回のレビューの修正指示に従い、追加は別の依頼へ分離する。実装後の知見や別依頼で条件が変わった時は、本 PRD を更新する。

## Developer experience

FR-102 のヘルプ説明と、FR-101 および各規則を確かめる試験を追加する。具体的な実装・試験手順は次工程で定める。新たな性能保証やバージョン移行方針は、この依頼からは追加しない。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べる CLI 利用者が、単語の最小出現回数で結果を絞り、頻出語を確認できるようにする。指定を省略した場合の既存動作を維持し、上位選択・出力・引数エラー・ヘルプとの関係を定める。

## ADDED Requirements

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

## _bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md

---
name: wordfreq-minimum-word-count
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: r-27ff147e の最小出現回数指定と既存経路の整合
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, RULE-101, RULE-102, RULE-103, RULE-104, RULE-105, AD-1, AD-2, AD-3, AD-4]
sources:
  - ../prd/prd-r-27ff147e.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md
  - ../../../wordfreq/
  - ../../../tests/
  - ../../../pyproject.toml
---

# Architecture Spine — 最小出現回数

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。CLI が検証済みの下限を純粋な集計層へ渡し、正規化・合算後、上位選択前に絞り込む。本書は実装間の契約であり、機能の実装完了を示すものではない。

依存許可方向は以下のみ。葉同士および葉から CLI への依存を禁止する。

```mermaid
flowchart TD
    CLI[__main__: 配線・引数・副作用] --> SRC[sources: 入力]
    CLI --> TOK[tokenizer: 抽出・casefold]
    CLI --> AGG[aggregator: 計数・回数選別・上位選択]
    CLI --> FMT[formatters: 直列化]
```

## Inherited Invariants

親は [製品 spine](../../product/architecture-product/architecture-product.md)。以下は read-only の拘束で、番号も意味も変更しない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品 spine | CLI のみが配線・入出力・終了を所有。計数・選別・順位は aggregator、直列化は formatters が所有 |
| AD-2 | 製品 spine | casefold 済み文字列を合算し、頻度降順・同数時 Unicode 符号位置による語昇順。共通値は `list[tuple[str, int]]`。formatter の再選別・再ソート禁止 |
| AD-3 | 製品 spine | sources の `InputError` を CLI が stderr に通知し、正常出力と分離 |
| AD-4 | 製品 spine | ローカル単一同期プロセス、呼出し限りの状態、入力読取りのみ。永続化・ネットワーク・外部 provider なし |

## Invariants & Rules

### AD-101 — 引数契約と検査順の単独所有 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-101、RULE-105、minimum-word-count 差分仕様の指定形式・重複・引数検査・ヘルプ。
- **Prevents:** 字面の検査と下限検査の混同、既存引数文法の破壊、入力失敗による引数エラーの隠蔽。
- **Rule:** CLI のみが `--min-count N` を解析・検証し、既定値を1とする。新オプションは完全形のみ受け付け、前方一致の省略形を拒否するが、既存オプションの文法は変えない。N は ASCII の `[0-9]+|-[0-9]+` への全体一致のみ受理し、先頭ゼロを許す。重複時も各指定の表記を解析し、全解析成功時のみ最後の整数値を採用する。表記不正・値欠落等の解析エラーを先に処理し、全解析成功後は `--top` の1以上検査、採用 N の1以上検査、入力読込みの順とする。引数エラーは入力を読まず stdout なし・stderr 通知・終了2、N の下限エラーは `--min-count` と1以上の条件を示す。`--help` は入力ファイルなしで stdout に指定方法・N 以上を残す意味・既定値1を示し、stderr なし・終了0とする。

### AD-102 — 不変の全件計数から純粋に選別する

- **Binds:** FR-101、RULE-102、RULE-103、RULE-104、集計と CLI 配線の境界。
- **Prevents:** 正規化前の判定、上位選択後や出力形式別の判定、全件計数の破壊的変更。
- **Rule:** 回数選別は aggregator 所有の純粋な段階とし、全語を正規化・合算した `Counter[str]` と CLI 検証済み N を受け、回数が N 以上の項目のみからなる新しい `Counter[str]` を返す。入力 Counter を変更しない。CLI は `count_words` →回数選別→既存 `top_words` →既存 formatter の順に配線し、他の場所に回数選別を実装しない。上位選択は既定10件と親の順位規則を維持し、除外した語で不足を補わない。共通ペア列には実際の正の出現回数を保持し、formatter はその列をそのまま直列化する。

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| 未指定との互換 | N=1 と省略時は、同じ入力・既存オプションに対する追加前の stdout / stderr / 終了コードを維持する |
| 正常・空結果 | 既存 formatter を共用。text は回数・タブ・語・改行、空なら空文字。JSON は順序付き word/count 配列を既存の `ensure_ascii=True` で直列化し末尾改行、空なら `[]\n`。正常0・stderr なし |
| 入力失敗 | 有効な引数で読込み・UTF-8 復号に失敗した場合は既存 `InputError` 経路で stdout なし・stderr 通知・終了1。部品は終了を決めない |
| 状態と環境 | 元の計数も選別結果も一回のローカル呼出しに限定。配備単位、権限、入力・正規化・出力形式は親のまま |

## Stack

既存コードと実行環境を観測した seed。対応版の下限や最新版への更新を要求する表ではない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |

実行時は標準ライブラリのみ。新規依存・starter・基盤は導入しない。既存の `argparse` を維持する。[公式文書](https://docs.python.org/3/library/argparse.html) の `allow_abbrev`、`type`、`ArgumentTypeError` を確認した。`/3` の追従先は検証環境と同じ版とみなさない。既存 build / dev 依存の宣言も変更しない。

## Structural Seed

既存コードが形の正であり、以下の選別段階だけを追加する。矢印は実行順で、モジュール間の直接依存ではない。

```mermaid
flowchart LR
    ARGS[解析・下限検査] --> READ[UTF-8 入力]
    READ --> TOK[抽出・casefold]
    TOK --> COUNT[全語の合算]
    COUNT --> FILTER[N 以上を新しい Counter に選別]
    FILTER --> TOP[top_words]
    TOP --> FORMAT[text / JSON]
    FORMAT --> OUT[stdout・終了0]
    ARGS -->|引数エラー| E2[stderr・終了2]
    READ -->|InputError| E1[stderr・終了1]
```

実行は `python3 -m wordfreq`。ローカル Python パッケージのままで、環境別サービス、クラウド、DB、秘密管理、認証、監視サービスは追加しない。今回の変更による新たな性能・大容量保証は設けない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 最小出現回数指定 | CLI、aggregator | AD-101、AD-102、親 AD-1・AD-2 |
| FR-102 ヘルプ | CLI parser | AD-101 |
| RULE-101 既定1・既存互換 | CLI、共通出力経路 | AD-101、互換規約 |
| RULE-102 N と同数を残す | aggregator | AD-102 |
| RULE-103 絞り込み後に上位選択 | CLI、aggregator | AD-102、親 AD-2 |
| RULE-104 percent は対象外 | 本依頼の変更境界 | Deferred、親 AD-4 |
| RULE-105 検査・エラー優先順 | CLI | AD-101、親 AD-3 |
| 差分仕様の表記・重複・空結果・入力失敗 | CLI、aggregator、formatters、sources | AD-101、AD-102、共通規約 |

## Deferred

- **下位実装詳細:** 選別関数の名前、CLI で新オプションだけを完全形に制限する実装方法、具体的エラー文は下位で決める。入出力型・所有者・検査順・メッセージに必要な条件は上記で固定しており、独立した意味の選択は残さない。パーサ全体で既存の前方一致を禁止してはならない。
- **試験配置と説明文:** 具体的な試験関数名やヘルプの文面・配置は下位で決める。試験は差分仕様の境界一致、casefold 合算、順序・top、全除外・空入力、既定互換、表記・重複・エラー優先順、ヘルプを根拠にする。既存試験43件の成功は新機能の実装確認ではない。
- **未実装の sort / percent:** 本依頼では追加も試験追加もしない。別依頼で導入する時点で接続契約を確定する。percent の分母に関する依頼条件は「絞り込み前の全語の出現回数合計」として引き継ぎ、合計0の出力もその依頼で定める。今回の元計数保持を割合機能の実装済み保証にしない。
- **配布・運用・非機能:** 対応 OS / Python の保証範囲、リリース手順、出力書込み失敗、大容量・性能、利用者成果の測定は親の Deferred のまま。新しい要求が承認された時点で見直し、今回の下位実装で新設しない。

## Open Questions

今回の確定を止める未決・未解消の仮定・親決定との衝突はない。


## 依頼者の計画への指示（2026-12-06）

依頼文のとおり、--min-count で外しても --percent の割合の分母は外す前に数えた全単語の数のままである事を確かめる試験を1つ足してください（例：入力「a a a b b c」に --min-count 2 --percent で、a が 50.00、b が 33.33 で、c は出ない）。また --min-count と --sort word の組み合わせの試験も1つ足してください（例：入力「b b b a a c」に --min-count 2 --sort word で、a、b の順）。--sort と --percent の実装そのものは変えないでください。
