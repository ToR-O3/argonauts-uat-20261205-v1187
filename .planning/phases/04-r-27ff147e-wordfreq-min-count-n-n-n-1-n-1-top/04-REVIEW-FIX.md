---
phase: 04
status: fixed
fixed: 1
skipped: 0
---

# Phase 04 Review Fix

## Fixed Issues

### WR-01: 必須ではないTMPDIR環境変数への直接依存で新規試験が機能検証前に失敗する

- 根拠を親でも再現：TMPDIR未設定・TMP/TEMPとpytest basetempをHermes scratchに指定した2試験がKeyErrorで失敗。
- tests/test_cli.pyの2箇所を`os.environ.get("TMPDIR")`へ変更。指定時のscratch配置を維持し、未指定時は標準tempfileのTMP/TEMP解決を利用する。
- 同じ環境条件で再試験：2 passed in 0.16s。
- 全体再試験：460 passed, 7 subtests passed in 17.90s。
- commit: 0b28f81
- 製品コード・承認済み仕様は不変更。既存の試験を回帰試験として用いた。新規の機能保証・対応環境拡張は行っていない。
