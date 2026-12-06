---
status: testing
phase: 07-r-b97b2e06-wordfreq-exclude-word-top
source: [07-VERIFICATION.md]
started: 2026-12-06T18:19:59Z
updated: 2026-12-06T18:19:59Z
---

## Current Test

number: 1
name: 除外helpを読み、繰返し・受理と一致・Unicode比較の違いを理解できるか確認する。
expected: |
  --exclude=-wordは受理されてもwordと一致せず、値全体casefoldであり非分割・非trim・NFC/NFD非同一視であることを説明から理解できる。
awaiting: user response

## Tests

### 1. 除外helpを読み、繰返し・受理と一致・Unicode比較の違いを理解できるか確認する。
expected: --exclude=-wordは受理されてもwordと一致せず、値全体casefoldであり非分割・非trim・NFC/NFD非同一視であることを説明から理解できる。
result: [pending]

### 2. 値なし--exclude、空白区切り--exclude -word、不正topの通知を読み、原因と修正方法を確認する。
expected: 除外値欠落・filename欠落・不正topを区別し、必要な等号形式や正しい件数への修正を理解できる。
result: [pending]

### 3. REQ-14/15/16の分類不能assumption各1件を、元のunclassified/unresolved/null/flagged状態のまま人が確認する。
expected: 具体的試験の成功だけで3件をresolved/dismissedへ変換しない。A1 resolvedとは区別する。
result: [pending]

### 4. 07-01の禁止条件について、指定していない語を隠す道具への黙った拡張がないか人が確認する。
expected: 除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。
result: [pending]

### 5. 07-02の禁止条件について、helpが値の受理・一致・casefoldを誤解させないか人が確認する。
expected: helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。
result: [pending]

### 6. 07-03の禁止条件について、本報告とSUMMARYの技術成功・受入・成果の区別を人が確認する。
expected: 自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。
result: [pending]

### 7. 先行Phase01/02/04/06のhuman_needed・未確認prohibitionsをマージ時の人受入へ引き継ぐ。
expected: helpの明瞭性・受理と一致の区別・エラー修正の理解は人の確認待ち。先行Phase01/02/04/06のhuman_neededと未確認prohibitionsは保持し、技術GREENで解除しない。
result: [pending]

## Summary

total: 7
passed: 0
issues: 0
pending: 7
skipped: 0
blocked: 0

## Gaps

技術的gapは独立検証で検出なし。人の未確認を合格へ変換しない。

## Handoff

Argonautsの指定によりhuman_neededで本パートを停止。マージ時の人確認へ引き継ぎ、ここではverify-work・phase.complete・次フェーズ・マイルストーン完了を起動しない。先行UATの記録は変更しない。
