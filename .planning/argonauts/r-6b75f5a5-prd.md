# r-6b75f5a5

## _bmad-output/initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md

---
title: "wordfreq 最大出現回数の指定"
template: prd
version: 1.1.0
status: final
created: "2026-12-08"
updated: "2026-12-08"
---

# wordfreq 最大出現回数の指定

## Table of Contents

- [Document purpose](#document-purpose) — 依頼と参照元
- [Vision](#vision) — 頻度上限による絞り込み
- [Users and journeys](#users-and-journeys) — CLI 利用者の用途
- [Glossary](#glossary) — 最大出現回数と割合の分母
- [Features and requirements](#features-and-requirements) — FR-201〜FR-203
- [Rules](#rules) — RULE-201〜RULE-206
- [Non-goals](#non-goals) — 追加しない機能
- [MVP scope](#mvp-scope) — 今回の追加範囲
- [Success metrics](#success-metrics) — 成果指標の扱い
- [Change boundary](#change-boundary) — 維持する既存契約
- [Assumptions](#assumptions) — 推定と未検証の区別
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・受入担当向けの、`--max-count N` 追加の feature 層 PRD。根拠は `.argonauts-line/request.md`（依頼 r-6b75f5a5）。参照元は `_bmad-output/product/prd/prd-product.md`（親文書）と `.argonauts-line/inputs.json` に列挙された既存5仕様。本書は今回の差分だけを定める。

## Vision

ローカルのテキストを調べる CLI 利用者が、出現回数の多すぎる語を結果から外し、指定した上限以内の語を確認できるようにする。入力ファイルの編集や既存の集計・表示方法の変更は求めない。

## Users and journeys

対象は親文書の CLI 利用者。入力ファイルと上限を指定して結果を読み（FR-201）、ヘルプで使い方を確認する（FR-202）。開発担当者は追加試験で要求と互換性を確かめる（FR-203）。実在人物の体験談は未提示。

## Glossary

| 用語 | 意味 |
|---|---|
| 出現回数 | 現行の単語抽出と casefold による正規化・合算後の語ごとの回数。親文書 RULE-1 に従う |
| 最大出現回数 | 結果候補に残す語の出現回数の上限 N。`--max-count N` で指定する |
| 結果候補 | 指定語の除外と、指定された回数・長さの条件を満たした、上位選択前の語 |
| 上位結果 | 結果候補から既存の頻度順・同頻度時の規則で `--top` 件まで選んだ語と回数 |
| 割合の分母 | 指定語の除外後、最小出現回数・最大出現回数・最小単語長による絞り込みと上位選択の前の、語の総出現回数 |

## Features and requirements

| ID | 要求 | 確かめられる結果 |
|---|---|---|
| FR-201 | CLI 利用者が `--max-count N` で最大出現回数を指定できる | 出現回数が N 以下の語のみを候補とする上位結果を得られる |
| FR-202 | CLI 利用者が `--help` で最大出現回数の指定方法を確認できる | ヘルプに `--max-count N`、N 回を超える語を外す意味、省略時は上限なし（`default: none`）が表示される |
| FR-203 | 開発担当者が追加した自動試験で上限指定の動作を検証できる | 本書の上限条件と既存機能との互換性の誤りを検出できる |

根拠は依頼本文と `.argonauts-line/review.json` の補足。境界と組合せの方針は次節に、詳細シナリオは後続仕様に委ねる。

## Rules

- RULE-201: FR-201 の上限は正規化・合算後の出現回数に適用する。N 回を超える語を除外し、ちょうど N 回の語は残す。残る語の回数や字句抽出・正規化を変えない。
- RULE-202: `--max-count` を指定しないときは、同じ入力と既存オプションに対する従来の結果を維持する。既定の有限上限は追加しない。
- RULE-203: N は1以上とし、製品固有の数値上限は設けない。ただし実行環境の整数変換の桁数上限を超える値は、`--min-count` と同じく、利用者が原因を理解できるエラー文で終了コード2とする。1未満も条件を理解できるエラー文で終了コード2とする。`--max-count` は完全名だけを受け付け、短縮形は受け付けない。
- RULE-204: `--min-count` と併用できる。上限が下限より小さくても引数の組合せを誤りとはせず、空結果となる。最小単語長と指定語除外の既存条件も維持する。
- RULE-205: 上限による絞り込みは `--top` の上位選択前に行う。`--sort` は従来どおり上位選択後の表示順だけを変え、選ばれる語と回数を変えない。
- RULE-206: `--percent` の割合の分母を上限による絞り込みで減らさない。親文書 RULE-4 と同様、指定語の除外後、回数・長さの絞り込みと上位選択前の総出現回数を分母とし、既存の割合の書式・丸めを維持する。

FR-203 の試験は、上限一致・上限超過・省略時互換、1未満と整数変換の桁数上限超過の通知、完全名限定、上下限併用、上位選択前の絞り込み、選択後の表示順、割合の分母、省略時の上限なし表示を含むヘルプを検証対象とする。既存の text・JSON の両形式に適用する。

## Non-goals

最大単語長、新しい並べ替え方法、除外語の新しい照合方法、出力形式の追加、単語抽出や Unicode 正規化の変更、GUI・ネットワーク入力は追加しない。上限と下限の大小関係による自動補正やエラー化も行わない。

本工程ではコード・試験・既存仕様・親文書を変更せず、実装の配置、引数の数値表記・重複指定・複合エラーの優先順などの細部を新たな製品方針として決めない。後続仕様で既存契約と照合する。

## MVP scope

FR-201〜FR-203 と RULE-201〜RULE-206 を、既存オプションとの併用も含め今回の範囲とする。延期する機能はない。

## Success metrics

親文書に従い、実利用での成果指標による受入は範囲外、成果は未検証とする。数値目標は追加しない。FR-203 の試験合格を利用者成果や依頼者の受入の証明としない。

## Change boundary

公開 CLI に `--max-count N` とヘルプを追加する。上限で候補が減る点を除き、既存オプションの名前・意味、入力取得、両形式の出力構造、回数、割合の丸め、正常・失敗の契約を維持する。

親文書の FR-3〜FR-8、RULE-1〜RULE-7 を再定義しない。親文書 Non-goals の「両下限・指定語除外以外の絞り込み」の対象外方針には、今回の依頼による最大出現回数だけを追加する。他の絞り込みの承認にはしない。

既存の最小単語長仕様にある省略形受理と「sort・percent 未導入」の記述には、親文書 Change boundary が現状との差を記録している。本依頼では `--min-count`・`--min-length` と同じく完全名限定との明示に従い、過去の省略形を新機能へ持ち込まない。導入済みの `--sort`・`--percent` との併用は今回の範囲とし、既存文書の訂正や再実装は行わない。

親文書の先行工程の人確認待ち・未検証事項は解消しない。仕様化・実装後に親文書と再照合し、学びは Update で反映する。

## Assumptions

新規の推定による製品方針はない。実利用での成果や本機能の実装完了は確認していない。依頼者は未決なしと明示しているため、新たな承認待ちは設けない。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md

# maximum-word-count Spec Delta

## Purpose

ローカルのテキストを調べるCLI利用者が、出現回数の多すぎる語を結果から外せるようにする。最大出現回数の境界、既存の絞り込み・上位選択・表示との併用、エラーと省略時の互換性を定める。

## ADDED Requirements

### Requirement: 正規化後の最大出現回数

CLI は整数の `--max-count N` を提供し、現行の単語抽出と Unicode casefold による正規化・合算後の回数が N 以下の語だけを候補に残さなければならない（MUST）。N と等しい語は残し、残った語の実回数、抽出規則、正規化を変更してはならない（MUST NOT）。
出典：r-6b75f5a5/FR-201

#### Scenario: 上限一致と上限超過
- **WHEN** 入力 `apple apple apple banana banana cherry` に `--max-count 2` を指定する
- **THEN** banana の2回、cherry の1回だけが候補に残り、apple は含まれない

#### Scenario: 綴り別でなく合算後に判定する
- **WHEN** 入力 `Apple apple BANANA` に `--max-count 1` を指定する
- **THEN** apple は合算2回として除外され、banana の1回だけが残る

### Requirement: 上限省略時の互換性

CLI は `--max-count` を省略した場合、有限の既定上限を設けず、同一入力と既存オプションに対する集計結果・出力・終了動作を従来と同じにしなければならない（MUST）。追加したヘルプ・usage の記載を除き、既存引数の意味を変更してはならない（MUST NOT）。
出典：r-6b75f5a5/FR-201

#### Scenario: 省略時に頻出語を落とさない
- **WHEN** 入力 `b a a` を上限なしで text と JSON の各形式で実行する
- **THEN** text は `2\ta\n1\tb\n`、JSON は `[{"word": "a", "count": 2}, {"word": "b", "count": 1}]` と末尾改行となり、標準エラーは空、終了コードは0である

#### Scenario: 既存オプションの省略時互換性
- **GIVEN** 指定語除外・最小回数・最小長・上位件数・表示順・割合の有効な組合せと入力がある
- **WHEN** 上限を指定せず本機能追加前後で同じ条件を実行する
- **THEN** text・JSON とも標準出力・標準エラー・終了コードがそれぞれ一致する

### Requirement: 最大回数の完全名と整数引数

CLI は `--max-count` の完全名だけを受理し、前方一致の短縮形を引数エラーにしなければならない（MUST）。N の表記は `--min-count` と同じ ASCII の `[0-9]+|-[0-9]+` への文字列全体一致のみとし、先頭ゼロを許し、`+`・空白・非ASCII数字・下線を拒否しなければならない（MUST）。N は1以上で、製品固有の数値上限を設けてはならない（MUST NOT）。非整数・値欠落は引数エラーにしなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: 一意でも短縮形を拒否する
- **WHEN** 入力ファイルと `--max 2` または `--max-c 2` を指定する
- **THEN** 入力読込前に短縮したオプションの誤りを標準エラーへ通知し、標準出力は空、終了コードは2となる

#### Scenario: 製品固有の上限値で拒否しない
- **GIVEN** N は実行環境が整数変換可能な1以上の値で、入力中のどの語の回数よりも大きい
- **WHEN** `--max-count N` で実行する
- **THEN** N の大きさを理由に引数エラーとせず、上限省略時と同じ語と回数を返す

#### Scenario: 非整数と値欠落
- **WHEN** 入力ファイル名の後に `--max-count abc`、`--max-count 1.5`、または値なしの `--max-count` を指定する
- **THEN** 該当引数の誤りを入力読込前に標準エラーへ通知し、標準出力は空、終了コードは2となる

#### Scenario: ASCII数字と先頭ゼロ
- **WHEN** 入力 `apple apple banana` に `--max-count 02` を指定する
- **THEN** 上限は2となり、apple の2回と banana の1回を正常出力する

#### Scenario: 非対応の整数表記
- **WHEN** `--max-count` の値として `1_0`、`+2`、`２`、` 2`、`2 ` のいずれかを単一引数で渡す
- **THEN** 対象オプションの表記不正を入力読込前に標準エラーへ通知し、標準出力は空、終了コードは2となる

### Requirement: 重複した最大回数の採用

CLI は既存の最小回数指定と同様、重複した `--max-count` の各値の表記と整数変換を検査し、すべて解析できた場合は最後の整数値だけを採用して1以上か検査しなければならない（MUST）。途中の表記不正・値欠落・整数変換桁数超過を後の指定で救済してはならない（MUST NOT）。
出典：r-6b75f5a5/FR-201

#### Scenario: 重複時は最後の上限
- **WHEN** 入力 `a a a b b c` に `--max-count 2 --max-count 5` を指定する
- **THEN** 上限は5となり、a の3回、b の2回、c の1回を正常出力する

#### Scenario: 範囲検査は最後の値のみ
- **WHEN** 入力 `a a b` に `--max-count 0 --max-count 2` を指定する
- **THEN** 上限は2となり、a の2回と b の1回を正常出力する

#### Scenario: 最後の上限が不正
- **WHEN** `--max-count 2 --max-count 0` を指定する
- **THEN** 最大回数が1以上であるべき旨を標準エラーへ通知し、標準出力なし・終了コード2となる

#### Scenario: 途中の解析失敗は救済しない
- **GIVEN** X は `abc`、`1_0`、または実行環境の整数変換桁数上限を超える数字列である
- **WHEN** `--max-count X --max-count 2` を指定する、または末尾に値なしの `--max-count` を追加する
- **THEN** 解析失敗の原因を標準エラーへ通知し、入力読込なし・標準出力なし・終了コード2となる

### Requirement: 範囲と桁数超過の分かる通知

CLI は採用した N が1未満の場合、`--max-count` と1以上という条件を示して終了コード2にしなければならない（MUST）。実行環境の整数変換の桁数上限を超える値は、正負を問わず範囲検査より先に、対象オプションと桁数超過の原因を理解できる文で終了コード2にしなければならない（MUST）。いずれも入力読込前に標準エラーへ通知し、標準出力を空にしなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: ゼロと負数は入力失敗より先に通知
- **WHEN** 存在しない入力ファイルと `--max-count 0` または `--max-count -1` を指定する
- **THEN** 入力取得エラーではなく、最大出現回数が1以上であるべき旨を通知し、標準出力なし・終了コード2となる

#### Scenario: 実行環境の整数変換桁数上限を超える
- **GIVEN** 実行環境の十進整数変換に有限の桁数上限が設定されている
- **WHEN** その上限を超える桁数の正のASCII数字列を `--max-count` に渡す
- **THEN** 未処理例外や不明な内部型名だけの通知にせず、`--max-count` の整数変換の桁数上限を超えたと理解できる引数エラーを標準エラーへ出し、標準出力なし・終了コード2となる

#### Scenario: 負数でも桁数超過を先に通知する
- **GIVEN** 実行環境の十進整数変換に有限の桁数上限が設定されている
- **WHEN** `-` の後にその上限を超える桁数のASCII数字が続く値を `--max-count` に渡す
- **THEN** 1以上という範囲の通知ではなく、`--max-count` の整数変換の桁数上限超過を標準エラーへ通知し、入力読込なし・標準出力なし・終了コード2となる

### Requirement: 複合した引数エラーの優先順

CLI は表記不正・値欠落・整数変換桁数超過などの引数解析エラーを範囲検査より先に通知しなければならない（MUST）。解析成功後は既存の `--top`、`--min-count`、`--min-length` の順を維持し、最後に採用した `--max-count` の1以上条件を検査しなければならない（MUST）。最初に検出した1件だけを入力読込前に標準エラーへ通知し、標準出力なし・終了コード2としなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: 既存の範囲エラーを優先する
- **WHEN** `--top 0 --min-count 0 --min-length 0 --max-count 0` を指定する
- **THEN** `--top` の1以上条件だけを通知し、標準出力なし・終了コード2となる

#### Scenario: 最小回数と最小長を最大回数より先に検査する
- **WHEN** `--min-count 0 --min-length 0 --max-count 0` または `--min-length 0 --max-count 0` を指定する
- **THEN** 前者は `--min-count`、後者は `--min-length` の1以上条件だけを通知し、標準出力なし・終了コード2となる

#### Scenario: 最大回数の解析失敗は既存の範囲エラーより先
- **WHEN** `--top 0 --max-count abc`、`--max-count abc --top 0`、または `--top 0 --max-count` を指定する
- **THEN** `--top` の範囲エラーではなく最大回数の表記不正または値欠落だけを通知し、標準出力なし・終了コード2となる

#### Scenario: 既存引数の解析失敗も最大回数の範囲エラーより先
- **WHEN** `--max-count 0 --min-count abc` を指定する
- **THEN** 最大回数の範囲エラーではなく `--min-count` の表記不正だけを通知し、標準出力なし・終了コード2となる

### Requirement: 下限と指定語除外との併用

CLI は指定語除外・最小出現回数・最小単語長と上限を併用し、各条件をすべて満たす語だけを候補に残さなければならない（MUST）。上限が最小出現回数より小さくても組合せを引数エラーとせず、空結果を正常終了で返さなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: 回数の上下限を含む閉区間
- **WHEN** 入力 `a a a bb bb ccc` に `--min-count 2 --max-count 2` を指定する
- **THEN** bb の2回のみが残る

#### Scenario: 上限が下限より小さい
- **WHEN** 有効な入力に `--min-count 3 --max-count 2` を指定し、text と JSON の各形式で実行する
- **THEN** text は空文字、JSON は `[]\n` となり、標準エラーは空、終了コードは0となる

#### Scenario: 指定語と短い語も候補に戻さない
- **WHEN** 入力 `a a bb bb ccc ccc dddd` に `--exclude BB --min-length 2 --min-count 1 --max-count 2` を指定する
- **THEN** ccc の2回と dddd の1回だけが残り、bb と a は含まれない

### Requirement: 上限で絞ってから上位選択し表示順を適用する

CLI は上限を含む条件で絞った候補から頻度降順・同頻度では正規化後の語の Unicode 符号位置昇順で `--top` 件まで選択し、その後だけ `--sort` の表示順を適用しなければならない（MUST）。既定件数10を維持し、条件外の語で不足分を補ってはならない（MUST NOT）。
出典：r-6b75f5a5/FR-201

#### Scenario: 高頻度語が上位枠を消費しない
- **WHEN** 入力 `a a a z z b b c` に `--max-count 2 --top 2` を指定する
- **THEN** b の2回、z の2回の順で出力し、a と c は出力しない

#### Scenario: 表示順で選択集合を変えない
- **WHEN** 入力 `x x x x z z z b b a` に `--max-count 3 --top 2 --sort word` を指定する
- **THEN** 選択集合は z の3回と b の2回で、表示は b、z の順となり、a は選ばない

#### Scenario: 件数不足を上限超過語で補わない
- **WHEN** 入力 `apple apple banana` に `--max-count 1` を指定し、上位件数を省略する
- **THEN** banana の1回だけを出力し、apple は出力しない

### Requirement: 上限で割合の分母を減らさない

CLI は `--percent` 併用時、指定語の除外後、最小回数・最大回数・最小長・上位選択による絞り込み前の総出現回数を分母にしなければならない（MUST）。既存の小数点以下2桁・中間値を大きい側にする四捨五入、text の%付き列、JSON の%なし文字列を維持しなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: 上限で外れた語も分母に含める
- **WHEN** 入力 `apple apple apple banana banana cherry` に `--max-count 2 --top 1 --percent` を指定する
- **THEN** text は `2\tbanana\t33.33%\n`、JSON を選んだ場合は `[{"word": "banana", "count": 2, "percent": "33.33"}]` と末尾改行となり、分母は6である

#### Scenario: 指定語だけは分母から除く
- **WHEN** 入力 `the the apple apple apple banana banana c dddd` に `--exclude THE --max-count 2 --min-count 2 --min-length 2 --top 1 --sort word --percent` を指定する
- **THEN** 両形式とも banana の2回だけを割合 `28.57` で出力する。分母は除外後の7であり、上限・下限・長さ・上位選択によって減らさない

### Requirement: 両形式と空結果および入力失敗の維持

CLI は上限指定時も text・JSON の既存構造と末尾改行を維持しなければならない（MUST）。空結果は text が空文字、JSON が `[]\n`、標準エラーなし・終了コード0とし、割合のゼロ除算や仮の行を出してはならない（MUST NOT）。有効な引数での入力取得・UTF-8復号失敗は標準出力なし・標準エラーへの通知・終了コード1を維持しなければならない（MUST）。
出典：r-6b75f5a5/FR-201

#### Scenario: 上限指定での両形式
- **WHEN** 入力 `apple apple banana` に `--max-count 1` を指定し、text と JSON の各形式で実行する
- **THEN** text は `1\tbanana\n`、JSON は `[{"word": "banana", "count": 1}]` と末尾改行となり、標準エラーは空、終了コードは0となる

#### Scenario: 空になる各理由と割合
- **WHEN** 空入力、記号だけの入力、上限で全語除外、または指定語除外で全語除外となる有効な入力を、`--max-count 1` と割合あり・なし、両形式で実行する
- **THEN** 各形式の空結果を正常終了で返し、ゼロ除算・NaN・仮の割合行を出さない

#### Scenario: 有効な上限でも入力エラーを隠さない
- **WHEN** 存在しないファイルまたは不正なUTF-8のファイルに有効な `--max-count 2` を指定し、両形式で実行する
- **THEN** 入力の誤りを標準エラーへ通知し、標準出力は空、終了コードは1となる

### Requirement: ヘルプで上限と省略時を説明する

CLI は `--help` に `--max-count N`、1以上の整数、N 回を超える語を外し一致する語は残す意味、省略時は上限なしであることを `default: none` とともに示さなければならない（MUST）。入力ファイルなしで標準出力へヘルプを表示し、標準エラーなし・終了コード0としなければならない（MUST）。
出典：r-6b75f5a5/FR-202

#### Scenario: 入力なしのヘルプ
- **WHEN** 入力ファイルを指定せず `--help` を実行する
- **THEN** 指定方法、1以上という条件、超過語を外す意味、一致語は残す意味、上限なしと `default: none` が表示され、終了コードは0、標準エラーは空となる

### Requirement: 上限と互換性の自動試験

開発担当者が実行可能な自動試験を追加し、本仕様の上限境界・正規化・省略互換・不正引数・桁数超過・完全名限定・上下限・除外と長さ・上位選択・表示順・割合分母・空結果・入力失敗・ヘルプを検証しなければならない（MUST）。両形式の具体的な期待値と終了コード・標準エラーを照合し、出力の存在だけで合格としてはならない（MUST NOT）。
出典：r-6b75f5a5/FR-203

#### Scenario: 誤実装を検出できる試験
- **WHEN** 開発担当者が追加した自動試験を実行する
- **THEN** 本仕様の各シナリオが検証され、境界の一致語を除く誤り、上位選択後の除外、上限後の分母、単語順での上位選択、省略時の有限上限、桁数超過の原因不明な通知、ヘルプの上限なし欠落を検出できる

## _bmad-output/initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md

---
name: wordfreq-max-count
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: 最大出現回数 FR-201〜FR-203 / RULE-201〜RULE-206
status: final
created: '2026-12-08'
updated: '2026-12-08'
binds: [FR-201, FR-202, FR-203, RULE-201, RULE-202, RULE-203, RULE-204, RULE-205, RULE-206]
sources:
  - ../prd/prd-r-6b75f5a5.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md
  - ../../../wordfreq/
  - ../../../tests/
  - ../../../pyproject.toml
---

# Architecture Spine — 最大出現回数

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。CLI が配線・検証・副作用を所有し、aggregator が非破壊の上限選別を所有する。親の回数選別段階に今回の上限を追加する。親本文・既存API・既存オプションの意味は変更しない。本書は実装前の契約であり、実装済み・受入済みを意味しない。

```mermaid
flowchart TD
    CLI[__main__: validation and composition] --> SRC[sources: file acquisition]
    CLI --> TOK[tokenizer: extraction and casefold]
    CLI --> AGG[aggregator: counting and pure filters]
    CLI --> FMT[formatters: serialization]
```

依存許可は上図のみ。葉同士・葉から CLI への依存は追加しない。

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。以下は読み取り専用で継承し、同じ番号で参照する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 Invariants & Rules | CLI配線、各モジュールの責務と依存方向 |
| AD-2 | 同上 | casefoldキー、共通pairs、頻度top順位、両形式の同一性 |
| AD-3 | 同上 | 入力失敗と正常出力の分離、終了の単独所有 |
| AD-4 | 同上 | ローカル同期・一呼出し状態・入力読取専用・外部基盤なし |
| AD-5 | 同上 | 除外後かつ選別前の総数とpairsの分離、元計数の保持 |
| AD-6 | 同上 | 共通の整数half-up、割合なしの出力互換 |
| AD-7 | 同上 | 頻度top後のCLI表示整列のみ |
| AD-8 | 同上 | 包含下限・非破壊の最小回数選別 |
| AD-9 | 同上 | 正規化後の符号位置長による非破壊選別 |
| AD-10 | 同上 | 値全体casefold完全一致除外、除外後の分母 |

今回PRDの Change boundary による上限追加だけを適用する。親の「両下限/top前」の分母には最大回数選別前も含める。古い下位文書の sort/percent 未導入・短縮形受理の記述を復活させない。既存の人確認待ち・未検証flagは持ち越し、本書の final や後続試験合格で解除しない。

## Invariants & Rules

### AD-201 — 上限選別のAPIと非破壊性

- **Binds:** FR-201、RULE-201、RULE-202、RULE-204、CLI・aggregator。
- **Prevents:** 部品ごとの上限未指定の意味の相違、元Counterの変更、正規化前の選別、残存回数の書換え。
- **Rule:** aggregator に純粋関数 `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]` を置く。入力は正規化・合算済みの正の回数を持つCounter。`None` は有限上限なしで全項目をコピーし、それ以外はCLI検証済みの1以上の整数として `count <= maximum` の項目だけを新Counterに残す。入力Counterと実回数を変更せず、再抽出・再正規化しない。空入力は新しい空Counter。既存の `filter_min_count`・`filter_by_length`・`top_words` の公開契約は変えない。

### AD-202 — 一度の計数と選別前分母の共通経路 [ADOPTED]

- **Binds:** FR-201、RULE-201、RULE-202、RULE-204〜RULE-206、CLI・aggregator・両formatter。
- **Prevents:** top後の上限除外、上限で割合の分母を減らすこと、形式別選別、上下限逆転の誤エラー化。
- **Rule:** CLI は下図の順に一度だけ接続する。指定語除外後の同一Counterから割合指定時だけ総数を取得し、別Counterによる最小回数→最大回数→最小長の選別を経て、頻度top→表示整列→共通formatterへ進む。上限省略も `None` で同経路を通す。上限が下限より小さくても補正・組合せエラーにせず、有効な入力を読んだうえで正常な空結果にする。候補不足を条件外の語で補わない。両形式は同じ `list[tuple[str, int]]` と別渡しの `total_count` を使用し、formatterに上限引数・再選別を追加しない。空ではtext 0バイト・JSON `[]\n`、stderr空・終了0、割合計算なし。入力取得・復号失敗はstdout空・stderr通知・終了1を維持する。

```mermaid
flowchart LR
    INPUT[File read] --> TOK[Extract and casefold]
    TOK --> COUNT[Count once]
    COUNT --> EX[Exclude exact keys]
    EX --> MIN[Minimum count]
    MIN --> MAX[Maximum count or None]
    MAX --> LEN[Minimum length]
    LEN --> TOP[Frequency top]
    TOP --> SORT[CLI display order]
    SORT --> FMT[Text or JSON]
    EX -->|only percent enabled| TOTAL[Full remaining total]
    TOTAL --> FMT
    FMT --> OUT[stdout]
```

### AD-203 — 引数境界・検査順序・通知の単独所有 [ADOPTED]

- **Binds:** FR-201、FR-202、RULE-202、RULE-203、CLI。
- **Prevents:** パーサと計算層の別々の下限判定、重複値の独自救済、既存短縮形破壊、桁数超過の原因不明な通知。
- **Rule:** CLIだけが `--max-count N` を解析・検証する。完全名（等号形式も含む）のみ受理し、`--max`・`--max-c` 等の前方一致を拒否する。既存の完全名限定・他オプションの短縮形と除外値解釈は保持し、全体の省略形無効化は行わない。NはASCIIの `[0-9]+|-[0-9]+` 全体一致だけとし、先頭ゼロを許し、plus・空白・非ASCII数字・下線を拒否する。各重複値で表記・整数変換を検査し、全て成功した場合のみ最後の値の1以上を検査する。途中の解析失敗は救済しない。表記不正・欠落・整数変換桁数超過などの解析を先に完了し、次に `top`→`min-count`→`min-length`→指定時の `max-count` の下限を検査し、その後だけ入力を読む。最初の1件をstderrへ通知、stdout空・終了2とする。正負とも整数変換の桁数超過は範囲検査より先に対象オプションと桁数超過の原因を示す。製品固有の上限や実行環境の桁数制限解除は導入せず、既存min-countの契約も維持する。省略値は `None`、有限上限なし。入力不要のhelpはstdout・終了0・stderr空で、`--max-count N`、整数1以上、N超過語を除き一致語を残す意味、上限なしと `default: none` を示す。詳細シナリオは差分仕様を正とする。

### AD-204 — 純粋契約と公開CLI契約の試験境界 [ADOPTED]

- **Binds:** FR-203、FR-201、FR-202、RULE-201〜RULE-206、tests。
- **Prevents:** CLIとhelperの担当間で境界・非破壊性・既存互換の検査が落ちること、出力の存在だけの合格。
- **Rule:** aggregator単体試験でAD-201の包含境界・合算済みキー・Noneの全件コピー・入力不変・空を検査する。CLI subprocess試験では差分仕様の全シナリオを追跡し、両形式の具体的な語・回数・順序・割合文字列・改行とstderr/終了コードを照合する。上限一致/超過・casefold合算・省略互換・上下限逆転・除外/長さ・top前選別・top後sort・除外後かつ全選別前分母・空/全除外・入力失敗を含む。完全名、表記、先頭ゼロ、大きな有効整数、重複、途中解析失敗、0/負数、正負の桁数超過、複合エラー優先順、helpの上限なしも検査する。桁数超過試験は有限の実行環境上限を前提に実値を取得して構成し、製品側で解除しない。既存試験を併走し、上限省略時の既存stdout/stderr/終了コードを追加help/usage以外維持する。試験合格を人の受入・利用者成果の実証としない。

## Stack

観測seedであり対応環境・最新版採用の宣言ではない。依存追加なし。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（開発用検証環境） | 9.2.0 |

2026-12-08にコマンドとpyprojectで照合。既存の `setuptools>=61` / `setuptools.build_meta` と版未固定pytest宣言は変更しない。Python 3.14公式の [argparse](https://docs.python.org/3.14/library/argparse.html) と [Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter) の存在・用途を確認した。取得時の公式文書は3.14.10であり、実環境3.14.9とは区別する。

## Structural Seed

既存入口は `python3 -m wordfreq`。変更候補は `wordfreq/aggregator.py`、`wordfreq/__main__.py`、対応する既存tests。tokenizer・sources・formattersの再設計は不要。詳細構造はコードが所有する。配備・実行は親AD-4のローカル単一同期プロセスのみで、クラウド・DB・共有キャッシュ・ネットワーク・新規認証・秘密・監視基盤を導入しない。入力はOS権限下の読取りのみ。新たな運用状態・環境別providerはない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-201 / RULE-201 包含上限・合算後判定 | aggregator、CLI | AD-201、AD-202、親AD-2 |
| RULE-202 上限省略互換 | CLI、aggregator、tests | AD-201〜AD-204 |
| RULE-203 引数・エラー・上限なし | CLI、tests | AD-203、AD-204 |
| RULE-204 上下限・指定語・長さ | CLI、aggregator | AD-201、AD-202、親AD-8〜AD-10 |
| RULE-205 top前選別・選択後sort | CLI、aggregator | AD-202、親AD-2、親AD-7 |
| RULE-206 割合分母と既存丸め | CLI、aggregator、formatters | AD-202、親AD-5、親AD-6 |
| FR-202 ヘルプ | CLI、tests | AD-203、AD-204 |
| FR-203 自動試験と既存回帰 | tests | AD-204、差分仕様全シナリオ |

## Deferred

- **局所実装・試験分割:** helper内部の変数、parser内部のhook配置、試験名と配置は実装時に決める。API・None・非破壊性・エラー順序・文法・両形式と分母の意味は上記で固定済み。
- **配布・対応環境・性能:** 新しい配布要求や大容量保証が承認された時点で見直す。現行の全入力読込み・全語計数・全件ソートを変えず、ローカル確認を他OS/Python版の保証にしない。
- **追加機能・運用:** 最大長、第三のsort、正規化変更、外部入力/永続化は別要求時に親と再検討する。今回の下位単位が独自導入してよい選択肢ではない。
- **出力書込み失敗・内部防御:** 親の範囲外保証を追加しない。CLIが渡さない不正なhelper入力の防御は公開API要求が生じた時点で決める。
- **人の受入・成果:** 先行工程の人確認待ちと未検証を保持し、help/エラーの理解や利用者成果を設計確定・試験成功で承認済みにしない。後続の依頼者確認で扱う。

## Open Questions

新規の製品方針に関する仮定・依頼者判断待ち・過去決定との未解消の衝突はない。先行受入待ちは新しい設計上の未決へ戻さない。


## 依頼者の計画への指示（2026-12-08）

--max-count と --format json を一緒に使った例の試験を1つ足してください（入力「x x y」に --max-count 1 --format json で、出力が [{"word": "y", "count": 1}] の1行になる事を確かめる）。それ以外は変えないでください。
