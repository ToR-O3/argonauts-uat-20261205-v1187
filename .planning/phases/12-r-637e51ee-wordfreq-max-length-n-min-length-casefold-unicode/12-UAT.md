---
status: testing
phase: 12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode
source: [12-VERIFICATION.md]
started: 2026-12-08T11:43:31Z
updated: 2026-12-08T11:43:31Z
---

## Current Test

number: 1
name: マージ時に、入力なしの --help から最大長の指定方法とcasefold後Unicodeコードポイントの尺度を理解できるか確認する。
expected: |
  包含境界、整数1以上、省略時上限なし、完全名限定を理解でき、書記素数・バイト数・casefold前の長さと誤認しない。
awaiting: user response

## Tests

### 1. マージ時に、入力なしの --help から最大長の指定方法とcasefold後Unicodeコードポイントの尺度を理解できるか確認する。
expected: 包含境界、整数1以上、省略時上限なし、完全名限定を理解でき、書記素数・バイト数・casefold前の長さと誤認しない。
result: [pending]

### 2. マージ時に、0・-1・非整数・値欠落・短縮形の通知を読み、指定をどう直すか理解できるか確認する。
expected: 最大長の下限違反と解析失敗、入力取得失敗を区別し、完全名と1以上の整数へ修正できる。
result: [pending]

### 3. マージ時にREQ-22の unclassified — review manually を正本FR-301と照合して人が確認する。
expected: category=unclassified/status=unresolved/verification=null/resolution=null/reason=null/flagged=trueを人の明示判断まで維持する。技術coverageだけでresolveしない。
result: [pending]

### 4. マージ時にREQ-23の unclassified — review manually を正本FR-302と照合して人が確認する。
expected: category=unclassified/status=unresolved/verification=null/resolution=null/reason=null/flagged=trueを人の明示判断まで維持する。helpの自動合格を人の理解・受入へ変換しない。
result: [pending]

### 5. マージ時にREQ-24の unclassified — review manually を正本FR-303と照合して人が確認する。
expected: category=unclassified/status=unresolved/verification=null/resolution=null/reason=null/flagged=trueを人の明示判断まで維持する。両版試験成功を分類解消・全環境保証としない。
result: [pending]

### 6. マージ時に『機能試験の成功を依頼者の受入済みまたは利用者成果の実証と表示してはならない。』を人が確認する。
expected: status=unresolved、下流unverified/flaggedを保持し、人の明示確認なしに受入済み・利用者成果実証済みと表示しない。
result: [pending]

### 7. 先行human_needed、help/通知の明瞭性、REQ-22/23/24未分類3件、未検証禁止条件の受入を人へ引継ぐ。
expected: 全て未確認のまま。低risk OPEN2と過去phaseの全flagも保持し、自動GREENやUAT表記を人承認に変換しない。
result: [pending]

## Summary

total: 7
passed: 0
issues: 0
pending: 7
skipped: 0
blocked: 0

## Gaps

## Deferred Follow-Ups

本パートはhuman_neededで停止。上記は人の合格記録ではなく、マージ時に案内する未確認項目。今の回答は求めず、phase.complete・次フェーズ計画・マイルストーン完了へは進まない。Nyquist待時間WARNING、source-scope degraded、UI hook skip、継承low OPEN2と先行flagsを保持する。
