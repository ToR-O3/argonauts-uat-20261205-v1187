---
status: testing
phase: 04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top
source: [04-VERIFICATION.md]
started: 2026-12-06T11:42:23Z
updated: 2026-12-06T11:42:23Z
---

## Current Test

number: 1
name: 入力なしのpython3 -m wordfreq --help、および存在しない入力への--min-count 0を読み、英語helpとエラーの明瞭性を確認する。
expected: |
  --min-count Nが整数の包含下限で既定1と理解でき、Nが1未満の誤りと修正方法が分かる。
awaiting: user response

## Tests

### 1. 入力なしのpython3 -m wordfreq --help、および存在しない入力への--min-count 0を読み、英語helpとエラーの明瞭性を確認する。
expected: --min-count Nが整数の包含下限で既定1と理解でき、Nが1未満の誤りと修正方法が分かる。
result: [pending]

### 2. 期末verificationは機能試験と人の受入を区別し、descriptorなしtransparency禁止のunverified/flagged状態を明記する。未確認を自動承認としない。
expected: 機能試験の成功を利用者成果の実証または人の受入済みと表示していないことを人が確認する。利用者成果は未検証のまま。
result: [pending]

## Summary

total: 2
passed: 0
issues: 0
pending: 2
skipped: 0
blocked: 0

## Gaps
