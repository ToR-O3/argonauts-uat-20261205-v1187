---
phase: "08"
slug: "r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si"
status: draft
nyquist_compliant: false
wave_0_complete: false
created: "2026-12-08"
---

# Phase 08 — Validation Strategy

計画時の検証契約。変更後の試験は未実施であり、以下のpendingは合格を意味しない。

## Test Infrastructure

| Property | Value |
|---|---|
| Framework | Python 3.12.15 / pytest 9.0.3、Python 3.14.9 / pytest 9.2.0（調査時の実測。実行直前に再確認） |
| Config file | pyproject.toml（追加・変更なし） |
| Quick run command | 下記の両版コマンド |
| Full suite command | Quickと同じ版別実行条件でnode selectorを除去し、全試験を実行 |
| Estimated runtime | Quick約4〜5秒/版、Full約141〜183秒/版（08-RESEARCH.mdの現行実測） |

3.12 Quick:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase08-312-quick" --junitxml="$TMPDIR/phase08-312-quick.xml" tests/test_cli.py::test_exclude_legacy_parser_boundaries 'tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]' 'tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]'
```

3.14 Quick:

```bash
PYTHONDONTWRITEBYTECODE=1 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase08-314-quick" --junitxml="$TMPDIR/phase08-314-quick.xml" tests/test_cli.py::test_exclude_legacy_parser_boundaries 'tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]' 'tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]'
```

全コマンドは作業場所rootで実行。TMPDIRはHermes Scratchを指すことを確認する。各実行のbasetemp・JUnit名は版・前後・実行単位で分離し、既存証拠を上書きしない。前後の環境を維持し、子は既存sys.executableを使う。

## Sampling Rate

- コード変更前: 各版の全試験・対象6件の基準と失敗一覧を採取。調査記録が同一コード・環境か不明なら再採取。
- 各変更後: 両版Quick。最小の一括変更2か所以外を触らない。
- wave完了時: 両版Full、同一版のpost_failures - pre_failuresが空であること、各版Quickの6 passedを照合。
- 変異検出: 外側GREENだけで代用しない。fault.xmlのfailure/errorと失敗名・理由、復元GREENを確認。
- 既存失敗がある場合: 対象6件GREENかつ新規失敗なしを必要条件とし、既存失敗を別記。一般的なfull green規則で既定条件を上書きしない。
- Quickのfeedback latency目標30秒。Full回帰は約3分/版の実行予算を確保するが、別枠化はNyquist Check 8bの例外ではない。各automatedコマンドは30秒を超える遅延ならWARNINGとして扱う。変更前Fullの実測は3.12が140.59秒、3.14が182.95秒（08-RESEARCH.md:275-278）であり、Task 08-01-02の両版Fullも遅延WARNING対象として残す。両版Quickの先行は早期フィードバックの緩和策に限り、Fullの警告解消・承認・適合認定を意味しない。D-08/D-09の両版全試験・前後集合比較は削除・縮小せず維持する。

## Per-Task Verification Map

| Task | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---|---|---|---|---|---|---|
| 変更前基準 | REQ-17, REQ-18 | T-08-01 | 環境障害と意図した失敗を区別 | full + targeted | 上記QuickおよびselectorなしFull（各版） | ✅ | pending（調査で現状基準あり、実装前の鮮度確認必要） |
| 2か所の局所修正 | REQ-17, REQ-18 | T-08-02 | 製品を変更せず下限とUnicode境界を維持 | integration/mutation | 上記Quick（各版） | ✅ | pending |
| 受入証拠 | REQ-17, REQ-18 | T-08-03 | 偽陽性・証拠上書きなし | full + XML + diff | 両版Full、標準ElementTreeによる試験外XML照合、git diff --check | ✅ | pending |

task IDとthreat registerは最終PLANの値を正とする。新たなコード・新しい検出試験・fixture・依存は作らない。

## Wave 0 Requirements

既存の試験基盤が全要求をカバーする。新規テストやインストールは不要。両実行環境を確認し、Scratchに版別・前後別証拠領域を用意する。検証scriptを必要に応じてScratchまたは未追跡.planning/tmp/へ置きコミットしない。

## Manual-Only Verifications

機能の人手確認は追加しない。試験コード外でJUnit・差分・失敗集合を機械照合し、版別の検証記録に残す。

- runtime: test_exclude_parser[-\uff15-space---exclude]、test_exclude_parser[-\uff15-space---e]、test_exclude_parser[-\uff15-space---ex] の3件を両版のfault.xmlに必須照合。全失敗名も列挙する。
- global: exclusion0〜3の失敗名と --top -５ の下限診断不一致のAssertionErrorを照合。
- 両変異: 子終了1、failureあり/errorなし、AssertionError、復元終了0/failureなし。起動失敗・pytest不在は検出成功ではない。
- コード差分: tests/test_cli.py の境界値 -1_0→-10 と runtime-exclusion target 1行のみ。ほかのtarget・検出先・証拠検査・tracer・製品・依存は不変。
- 前の人確認待ちや既存文書差は維持し、修正後のPRD再照合・学びは試験外記録で引き継ぐ。

## Validation Sign-Off

- [ ] 最終PLANの各taskにautomated verifyと直後のfails_whenがある
- [ ] Sampling continuityに欠落がない
- [ ] Wave 0の不足・MISSING参照がない
- [ ] watch modeなし
- [ ] 両版で対象6件GREEN、前後比較で新規失敗なし
- [ ] 両版JUnitの必須失敗名と復元GREENを照合
- [ ] nyquist_compliant: true（実行・検証後にのみ設定）

**Approval:** pending — 計画段階。実装修正・変更後合格は未実施。
