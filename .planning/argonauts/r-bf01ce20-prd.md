# r-bf01ce20

## _bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md

---
title: "wordfreq 割合表示の追加"
template: prd
version: 1.1.0
status: final
created: "2026-12-05"
updated: "2026-12-05"
---

# wordfreq 割合表示の追加

## Table of Contents

- [Document purpose](#document-purpose) — 根拠と文書の用途
- [Vision](#vision) — 追加の目的
- [Users and journeys](#users-and-journeys) — 利用者の作業
- [Glossary](#glossary) — 回数と割合
- [Features and requirements](#features-and-requirements) — FR-101〜FR-104
- [Rules](#rules) — RULE-101 と親の規則
- [Non-goals](#non-goals) — 追加しないもの
- [MVP scope](#mvp-scope) — 今回の範囲
- [Success metrics](#success-metrics) — 成果指標の扱い
- [Change boundary](#change-boundary) — 保持する既存動作
- [Downstream decisions](#downstream-decisions) — 後続仕様への引継ぎ
- [決定の記録](#決定の記録)
- [Open questions](#open-questions) — 未決なし

## Document purpose

割合表示を追加し、未指定時の出力は維持する。回答により、分母は数えた全単語の数、小数点以下は2桁と確定した。設計・実装・試験担当向けの feature 層PRDである。依頼は `.argonauts-line/request.md`、親は `_bmad-output/product/prd/prd-product.md`、入力一覧と番号割当は `.argonauts-line/inputs.json` を参照する。

現状は `wordfreq/__main__.py`、`aggregator.py`、`formatters.py` で確認した。割合表示の選択肢はなく、両形式は単語と回数を出力する。本書は既存機能への追加範囲を定め、親の「初回は既存機能のみ」を過去にさかのぼって変更しない。実装・詳細仕様は後続工程で扱う。

## Vision

ローカルのテキストを調べるCLI利用者が、頻出語の回数に加えて割合を読めるようにする。依頼者は text と json の両形式への追加、未指定時の出力維持、`--help` の説明と試験の追加を求めている。回答に従い、数えた全単語の数を分母とし、小数点以下2桁で割合を示す。

## Users and journeys

利用者は親で定めたローカルのテキストを調べるCLI利用者。割合表示を選択して集計し、既存の単語・回数とともに各単語の割合を読む。text と json の双方を含む。必要な能力は FR-101・FR-102、使い方の確認は FR-103 に対応する。

## Glossary

| 用語 | 意味 |
|---|---|
| 回数 | 親の出現頻度。正規化後の同じ単語が現れた回数 |
| 表示対象 | 既存の上位結果として選ばれ、出力に含まれる単語 |
| 割合 | 各表示対象の回数を、数えた全単語の数に対して表した値。小数点以下は2桁とする。確定根拠は OQ-101・OQ-102 の回答 |
| 数えた全単語の数 | 上位結果への絞込み前に集計した回数の総和 |

## Features and requirements

割合を知りたいという依頼上の必要に対応する。各要求は能力と確認結果を一つずつ示し、端の場合や失敗時の細かな動きは後続仕様で決める。

| ID | 要求 | 確認できる結果 |
|---|---|---|
| FR-101 | CLI利用者が、text 形式で割合表示を選択できる | 出力の各表示対象に、既存の単語・回数に加えて、数えた全単語の数を分母とする小数点以下2桁の割合が現れる |
| FR-102 | CLI利用者が、json 形式で割合表示を選択できる | 出力の各表示対象に、既存の単語・回数に加えて、数えた全単語の数を分母とする小数点以下2桁の割合が現れる |
| FR-103 | CLI利用者が、`--help` で割合表示の使い方を確認できる | ヘルプに追加する選択肢と割合の意味の説明が含まれる |
| FR-104 | 開発担当者が、追加した試験で割合表示と既存出力の互換性を確認できる | 両形式の割合を検証し、未指定時の出力が現行と同一であることを検証する試験が実行できる |

## Rules

- RULE-101: 割合表示を指定しない時は、text・json とも現行と同じ出力を保つ。

親の RULE-1（単語の正規化）、RULE-2（並び順）、RULE-3（入力取得・復号の失敗）を参照し、それらの変更を今回の割合表示追加に含めない。text と json の割合は同じ意味とし、形式ごとに異なる分母を採用しない。

## Non-goals

単語の抽出・正規化、回数の集計、上位結果の選択や順序、入力元の拡張、別の出力形式を今回の追加範囲にしない。分母や桁数を実行時に切り替える追加の選択肢も、今回の依頼では求められていないため加えない。将来版の予定は定めない。

## MVP scope

今回の範囲は FR-101〜FR-104 と RULE-101。依頼にある両形式、未指定時の互換性、ヘルプ、試験を削らない。分母・桁数は `.argonauts-line/answers.json` の OQ-101 選択肢1・OQ-102 選択肢3により確定した。上位の表示件数を変えても、同じ入力の同じ単語の割合の分母は変わらない。

## Success metrics

親の決定に従い、利用者の作業完了率などの成果指標による受入判定は今回の範囲外であり、実績値・数値目標は設定しない。機能の確認には FR-101〜FR-104 と RULE-101 を用いるが、試験合格を利用者の成果の実証とみなさない。

## Change boundary

変更するのは割合表示を選ぶ能力、指定時の両形式の出力、ヘルプと試験。親の FR-1〜FR-3 を置き換えず、既存能力へ追加する。未指定時は出力項目だけでなく文字列表現も現行のままとし、既存の集計結果と終了動作を変えない。

## Downstream decisions

追加するCLI選択肢の綴り、割合を比率と百分率のどちらで表すかの明示、text の列構成、json の項目名・型、丸め方、小数桁数の表現、空結果の扱いは、確定した分母と小数点以下2桁に整合する形で後続の仕様担当が決める。分母と桁数の値そのものは変更しない。

後続仕様では、採用した表現単位と数値表現で小数点以下2桁の期待値を定められることを確認する。満たせない場合は仕様担当が要求整理担当へ差し戻し、要求整理担当が依頼者に再確認する。仕様上の都合で回答済みの分母や桁数を無断変更しない。

端の場合や失敗時の動き、データ構造や関数設計も後続工程の責務である。

ストーリー分割は後続工程へ委ねる。未承認の仕様上の仮定は本文へ採用していない。実装で得た学びは本書の更新時に反映する。

## 決定の記録

| 未決の番号 | 問い | 選んだ選択肢 | 補足 | 日付 |
|---|---|---|---|---|
| OQ-101 | 各単語の割合の分母をどちらにするか？ | 1) 数えた全単語の数 |  | 2026-12-04 |
| OQ-102 | 割合は小数点以下を何桁まで出すか？ | 3) 2桁 |  | 2026-12-04 |

## Open questions

OQ-101・OQ-102 は回答済みであり再質問しない。本文へ反映済みで、要求の確定を阻害する未決はない。表現単位などの後続仕様事項は Downstream decisions に記録した。

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md

# Spec Delta

## Purpose

ローカルのテキストを調べるCLI利用者が、頻出語の回数に加えて入力全体に対する百分率を確認できるようにする。text と json で同じ意味と精度を保ち、割合を選択しない既存利用者の出力を変えない。

## ADDED Requirements

### Requirement: 割合表示を選択する
CLI は値を取らない `--percent` を提供し、指定時のみ text・json の結果に百分率を追加しなければならない（SHALL）。省略時は無効とし、繰り返し指定しても1回と同じ結果とする。一意な省略形（`--perc`・`--p`を含む）は同じ選択肢として受け付けなければならない（SHALL）。`--percent=値` は先行するヘルプで終了していない限り引数エラーとして標準エラー出力に通知し、標準出力を空にして終了コード2で終了しなければならない（SHALL）。
出典：r-bf01ce20/FR-101、r-bf01ce20/FR-102

#### Scenario: 両形式で有効にする
- **WHEN** 有効な入力に `--percent` を指定し、`--format text` または `--format json` で実行する
- **THEN** 各表示対象に選択形式の百分率が追加され、終了コード0となる

#### Scenario: 繰り返し指定
- **WHEN** 同じ入力・形式で `--percent --percent` と指定する
- **THEN** `--percent` 1回だけの指定と同じ出力となる

#### Scenario: 値の指定は拒否する
- **WHEN** `--percent=true` を指定する
- **THEN** 入力を取得せず、標準出力は空、標準エラー出力に引数エラーが現れ、終了コード2となる

#### Scenario: 一意な省略形を受け付ける
- **WHEN** 同じ有効な入力を両形式で `--perc` または `--p` を指定して処理する
- **THEN** `--percent` を指定した場合と同じ出力・終了コード0となる

### Requirement: 全単語を分母として2桁に丸める
百分率は上位結果への絞込み前に数えた全単語の回数の総和を分母とし、各表示対象の回数を分子として100倍した値でなければならない（SHALL）。正確な値を小数点以下2桁に四捨五入し、ちょうど中間の場合は大きい側に丸めなければならない（SHALL）。表示件数で分母を変えず、丸めた合計を100に調整しない。
出典：r-bf01ce20/FR-101、r-bf01ce20/FR-102

#### Scenario: 表示件数を変えても分母は同じ
- **WHEN** `apple apple banana cherry` に `--percent` と `--top 1` または `--top 3` を指定する
- **THEN** いずれも apple の百分率は `50.00` で、3件の場合 banana と cherry は各 `25.00` となる

#### Scenario: 丸めと末尾ゼロ
- **WHEN** 全単語数が32で表示対象の回数が1、または全単語数が3で表示対象の回数が1である
- **THEN** 百分率はそれぞれ `3.13`、`33.33` となる

#### Scenario: 合計補正をしない
- **WHEN** 各1回の異なる3語をすべて表示する
- **THEN** 各語は `33.33` となり、合計を100にするために1語を増減しない

#### Scenario: 十進の中間値を正確に丸める
- **WHEN** 全単語数20000、表示対象の回数201の入力を割合指定で両形式で処理する
- **THEN** 正確な百分率 `1.005` は `1.01` となり、text は `1.01%`、json の percent は文字列 `1.01` となる
- **AND** 二進浮動小数点の誤差や偶数丸めによる `1.00` を出力しない

### Requirement: text に百分率列を追加する
text 形式で割合表示を指定したとき、各行を `回数\t単語\t百分率%\n` としなければならない（SHALL）。百分率はASCIIの数字と小数点で小数点以下2桁を固定し、列名や集計行を追加してはならない（SHALL NOT）。既存の回数と正規化後の単語、並び順を維持する。
出典：r-bf01ce20/FR-101

#### Scenario: text の正確な表現
- **WHEN** `apple apple banana cherry` を `--percent --top 1`、形式省略または `--format text` で処理する
- **THEN** 標準出力は `2\tapple\t50.00%\n` と一致する

#### Scenario: 単一語の全体割合
- **WHEN** `apple apple` を `--percent --format text` で処理する
- **THEN** 標準出力は `2\tapple\t100.00%\n` と一致する

### Requirement: json に2桁固定の文字列を追加する
json 形式で割合表示を指定したとき、既存の配列の各オブジェクトに `percent` を `word`、`count` の後に追加しなければならない（SHALL）。値は百分率を小数点以下2桁固定で表すASCII文字列とし、%記号を含めない。既存の単語・回数の型、配列順、ASCIIエスケープと末尾改行を維持しなければならない（SHALL）。
出典：r-bf01ce20/FR-102

#### Scenario: json の正確な表現
- **WHEN** `apple apple banana cherry` を `--percent --format json --top 1` で処理する
- **THEN** 標準出力は `[{"word": "apple", "count": 2, "percent": "50.00"}]\n` と一致する
- **AND** JSON復号後の count は整数、percent は文字列である

### Requirement: 空結果と既存出力を保持する
割合未指定時は、両形式の出力を既存版と文字列単位で一致させなければならない（SHALL）。指定の有無によらず単語抽出・正規化・集計・上位件数・並び順・入力失敗の終了動作を変えてはならない（SHALL NOT）。既存引数のエラーは入力取得前に標準エラー出力へ通知し、標準出力を空、終了コード2としなければならない（SHALL）。空結果は text が空文字列、json が `[]\n`、終了コード0とし、ゼロ除算や仮の割合行を発生させない。
出典：r-bf01ce20/FR-101、r-bf01ce20/FR-102、r-bf01ce20/FR-104

#### Scenario: 未指定の通常出力
- **WHEN** `apple apple banana` を割合未指定で処理する
- **THEN** text は `2\tapple\n1\tbanana\n`、json は `[{"word": "apple", "count": 2}, {"word": "banana", "count": 1}]\n` と一致し、追加列・項目がない

#### Scenario: 空ファイルと単語を含まない入力
- **WHEN** 空ファイルまたは `!!!` のみの入力を、両形式で割合指定あり・なしで処理する
- **THEN** text は空文字列、json は `[]\n`、標準エラー出力は空、終了コード0となる

#### Scenario: 同頻度と正規化を維持する
- **WHEN** `Banana APPLE apple banana cherry` を `--percent --top 2` で処理する
- **THEN** apple、banana の順で各回数2、百分率 `40.00` を表示し、cherry は表示しない

#### Scenario: 入力失敗は割合の有無で変えない
- **WHEN** 存在しないファイルまたは不正なUTF-8のファイルを割合指定あり・なしで処理する
- **THEN** 標準出力は空、標準エラー出力に入力エラーが現れ、終了コード1となる

#### Scenario: 既存引数エラーを入力取得前に通知する
- **WHEN** 存在しないファイルを指定し、`--top 0` または `--format xml` を割合指定あり・なしで実行する
- **THEN** いずれも入力を取得せず、標準出力は空、終了コード2となる
- **AND** 標準エラー出力の診断は割合未指定時と同じで、それぞれ `--top must be >= 1` または `invalid choice: 'xml'` を含む（usageへの追加選択肢の記載は除く）

### Requirement: ヘルプで割合の契約を説明する
`--help` は `--percent` が値なし・既定無効であること、全単語の回数の総和を分母とする百分率、小数点以下2桁の四捨五入、text の%付き追加列、json の%なし文字列 `percent` を説明しなければならない（SHALL）。`--percent=値` と併用する場合は左から処理し、先行する引数エラーまたはヘルプで入力取得前に終了しなければならない（SHALL）。
出典：r-bf01ce20/FR-103

#### Scenario: 入力なしでヘルプを見る
- **WHEN** ファイル名なしで `--help` を実行する
- **THEN** 標準出力に選択肢と上記の説明が現れ、標準エラー出力は空、終了コード0となる

#### Scenario: 不正な値がヘルプより先にある
- **WHEN** ファイル名なしで `--percent=true --help` を実行する
- **THEN** 入力を取得せず、標準出力は空、標準エラー出力に値を取らない選択肢への値指定エラーが現れ、終了コード2となる

#### Scenario: ヘルプが不正な値より先にある
- **WHEN** ファイル名なしで `--help --percent=true` を実行する
- **THEN** 入力を取得せず、標準出力に通常のヘルプが現れ、標準エラー出力は空、終了コード0となる

### Requirement: 割合と互換性を自動試験で確認する
開発担当者が実行できる自動試験を追加し、両形式の割合、全単語の分母、2桁固定・丸め、表示件数、空結果、ヘルプ、未指定時の文字列互換性を検証しなければならない（SHALL）。試験は手計算で確定できる期待値・既存出力と照合し、出力の存在だけで合格としてはならない（SHALL NOT）。
出典：r-bf01ce20/FR-104

#### Scenario: 自動試験の検証範囲
- **WHEN** 開発担当者が追加した自動試験を実行する
- **THEN** 本仕様の正常・丸め境界・空入力・エラー・ヘルプのシナリオと、両形式の指定あり・なしの出力が検証される
- **AND** 分母を表示対象の回数合計に変更する誤り、桁不足、未指定時の項目追加を試験が検出する

## _bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md

---
name: wordfreq-percent
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-104 と RULE-101 の割合表示追加
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-101, FR-102, FR-103, FR-104, RULE-101]
sources:
  - ../prd/prd-r-bf01ce20.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — wordfreq 割合表示

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。既存の計数・順位経路を保ち、全件の総数だけを上位結果と別に整形へ渡す。詳細な外部動作の正は上記 OpenSpec とし、本書は別々に実装する部品間の契約を固定する。

```mermaid
flowchart TD
    CLI[__main__ / composition and effects] --> SRC[sources / input]
    CLI --> TOK[tokenizer / normalization]
    CLI --> AGG[aggregator / counts, total, ranking]
    CLI --> FMT[formatters / shared percent and serialization]
```

依存許可方向は上図のみ。葉同士や葉から CLI への依存を追加しない。百分率 helper は formatters 内部に置く。

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。元の番号を維持し、読み取り専用の制約として継承する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 spine | CLI が配線・I/O・終了を所有。aggregator が計数と順位、formatters が文字列化を所有 |
| AD-2 | 親 spine | casefold キー、頻度降順・同頻度は語昇順の共通 `list[tuple[str, int]]`。formatter は再集計・再選別・再ソートしない |
| AD-3 | 親 spine | 入力失敗は CLI で stderr と失敗終了へ分離し、正常出力を生成しない |
| AD-4 | 親 spine | ローカル単一同期プロセス、一呼出しの状態。入力読取りのみ、DB・共有キャッシュ・ネットワーク・外部 provider なし |

## Invariants & Rules

### AD-101 — 全件総数を選択済みペアと分離して渡す

- **Binds:** FR-101、FR-102、RULE-101、CLI・aggregator・両 formatter。
- **Prevents:** 上位件数から分母を復元する誤り、二度のトークン化、共通ペアの拡張による親契約の破壊、形式ごとの引数不一致。
- **Rule:** aggregator は `total_words(counts: Counter[str]) -> int` を提供し、一度計数した全件 counts の回数総和（空なら0）を変更せず返す。同じ counts から既存の上位 pairs を選ぶ。counts は総数取得と上位選択の間で変更しない。CLI は割合指定時だけ、この総数を両 formatter へ渡す。共通入口は `format_text(pairs, *, total_count: int | None = None) -> str` と `format_json(pairs, *, total_count: int | None = None) -> str` とし、第一引数の語・回数・順序と既存の一引数呼出しを維持する。`None` は割合なし、非負整数は割合あり。非空 pairs では総数は正かつ各回数以上とし、上位 pairs の回数合計を分母にしない。CLI がこの条件を満たす値を配線し、formatter は入力の再取得・再集計をしない。空 pairs は総数0でも百分率計算せず従来の空出力を返す。

### AD-102 — 両形式が同じ正確な百分率文字列を使う [ADOPTED]

- **Binds:** FR-101、FR-102、FR-104、RULE-101、formatters。
- **Prevents:** 形式ごとの丸め差、二進誤差・偶数丸め、JSON の末尾ゼロ消失、割合未指定時の書式変更。
- **Rule:** 百分率の計算と2桁固定文字列化は formatters 内の単一の純粋 helper が所有する。正の総数 `t` と回数 `c` から整数 `q, r = divmod(c * 10000, t)` を求め、`2*r >= t` なら `q` を1増やし、`q//100` と `q%100` を使いASCIIの `整数部.小数2桁` にする。float を介さず、語間の合計補正をしない。text はこの値に `%` を付けた第3列、json は `%` なしの文字列 `percent` を `word`・`count` の後に追加する。`total_count is None` の経路では両形式とも従来の文字列表現・項目・順序・エスケープ・改行をそのまま維持する。具体的な出力例と空出力は OpenSpec に従う。

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| CLI とエラー | `--percent` は argparse の値なし `store_true`、既定無効。重複、一意な省略形、等号値の拒否、ヘルプとエラーの優先順は OpenSpec を採用。既存引数の検証と入力取得前の終了を維持 |
| ヘルプ | 全単語分母、百分率、2桁四捨五入、text の追加列と json の文字列型を説明する。詳細は OpenSpec のヘルプ要求 |
| 状態・失敗 | 追加の永続状態なし。入力失敗は既存終了コード1、引数エラーは2、正常・ヘルプは0。出力・終了は CLI のみ |

## Stack

観測 seed。依存追加や対応環境の変更はない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（検証環境、開発用） | 9.2.0 |

実行時は標準ライブラリのみ。既存の依存宣言を維持する。公式文書で [argparse](https://docs.python.org/3/library/argparse.html#action)、[整数演算](https://docs.python.org/3/library/functions.html#divmod)、[json](https://docs.python.org/3/library/json.html#json.dumps) の存在・用途を確認し、採用動作はローカル環境でも検証する。`/3` の文書版を実行環境と同一視しない。

## Structural Seed

既存入口は `python3 -m wordfreq`。追加実装では CLI が全件 counts を保持し、aggregator の総数取得と既存上位選択を配線する。新しいデータモデル・パッケージ・外部依存は導入しない。総数取得の公開入口は AD-101 の `total_words`、内部実装はコード側で定める。

```mermaid
flowchart LR
    TOK[Normalized tokens] --> COUNT[Full counts]
    COUNT --> TOTAL[Total count before selection]
    COUNT --> TOP[Existing ordered top pairs]
    TOTAL --> ROUTE[CLI optional total_count]
    TOP --> FORMAT[Text or JSON formatter]
    ROUTE --> FORMAT
    FORMAT --> OUT[CLI stdout]
```

配備・実行環境は親と同じローカル Python パッケージ、一回の同期呼出し。クラウド・外部 provider・認証・監視・秘密管理を増やさない。総数の取得で入力を再走査しないが、既存の全入力保持・全件ソートの資源特性は変更も保証もしない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 text の割合 | CLI、aggregator、formatters | AD-101、AD-102、OpenSpec text 要求 |
| FR-102 json の割合 | CLI、aggregator、formatters | AD-101、AD-102、OpenSpec json 要求 |
| FR-103 ヘルプ | CLI | CLI とエラー・ヘルプ規約、OpenSpec ヘルプ要求 |
| FR-104 自動試験 | tests | AD-101、AD-102、下記検証契約 |
| RULE-101 未指定互換性 | CLI、formatters、tests | AD-101、AD-102、親 AD-2・AD-3 |

検証は既存試験を残し、OpenSpec の全シナリオを両形式の厳密な期待値で確認する。特に top に依存しない分母、`1/32 → 3.13`、`201/20000 → 1.01`、`1/3 → 33.33`、末尾ゼロ・型・合計非補正・空結果、重複・省略形・等号値・ヘルプ順、既存の引数／入力失敗、未指定の文字列互換性を含める。単体試験で総数・共通百分率を、サブプロセス試験で stdout/stderr/終了コードを確認する。本工程は設計のみで、機能実装完了を意味しない。

## Deferred

- 総数 helper 内部の局所変数、試験の配置・パラメータ化は実装側で定める。総数の意味・公開入口・formatter 入口・百分率演算は上記から変更しない。
- CLI から渡らない不整合な内部値への防御方法は公開 API 要求が生じた時点で決める。通常経路は AD-101 の事前条件を必ず満たす。
- 配布、対応 Python/OS の保証、更新・運用手順は親の Deferred を継承し、配布要求発生時に検討する。外部サービス導入や非同期化は今回行わない。
- 大容量・ストリーミング・出力書込み失敗の追加保証は親の範囲外を維持する。要求変更時に親契約から見直す。

## Open Questions

依頼者だけが決められる未決、未解消の仮定、親決定との衝突はない。回答済みの分母・桁数は再質問しない。


## 依頼者の計画への指示（2026-12-05）

a a b の入力（a が2回、b が1回）で、--format text と --format json の両方に、a が 66.67、b が 33.33 と出る事を確かめる試験を足してください（2/3 の切り上げの例）。
