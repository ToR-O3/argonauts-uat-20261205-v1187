# Phase 08: CLI試験のPython 3.12・3.14互換性 - Context

**Gathered:** 2026-12-08
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-90a78ef7-prd.md)

<domain>
## Phase Boundary

既存CLIの製品動作を変えず、Python 3.12・3.14で境界4件と変異検出2件を検証できる試験保守を計画する。REQ-17 = r-90a78ef7/FR-201、REQ-18 = r-90a78ef7/FR-202。本工程は計画までで実装を実行しない。
</domain>

<decisions>
## Implementation Decisions

### 変更権限（RULE-201、RULE-202、AD-201）
- D-01: コード差分は tests/test_cli.py の test_exclude_legacy_parser_boundaries 内の --min-length の値 -1_0 を -10 にする変更と、test_exclude_parser_mutations のtarget対応表の runtime-exclusion を test_exclude_parser_tracer から test_exclude_parser に変える1行だけとする。
- D-02: global-negative → test_exclude_legacy_parser_boundaries、help-hyphens → test_exclude_help を保持する。検出先・tracer・変異注入・証拠検査・他試験・wordfreq/・依存宣言は変更しない。試験削除・skip・期待弱化・版別製品分岐は禁止。

### 境界4条件（REQ-17、FR-201、AD-202）
- D-03: 除外なし、--exclude absent、--e absent、--ex absent の4条件で --min-length -10 が整数変換後に --min-length must be >= 1 を示し、終了2、stdout空、入力未読となる既存アサーションを保つ。値欠落や整数変換失敗を代用しない。
- D-04: --top -５ の行は、--top must be >= 1、終了2、stdout空、入力未読を保つ。--t 1 --f json と入力 a a b の出力 [{"word": "a", "count": 2}]＋末尾改行・stderr空を保持し、引数終端 -- 後の -filename をファイル名として解析し、内容 pear から 1\tpear\n を出す検査を保持する。

### 変異の検出（REQ-18、FR-202、AD-203）
- D-05: runtime-exclusion の if False 変異を test_exclude_parser で検出する。両版の fault.xml の失敗testcase名を試験コード外で列挙し、test_exclude_parser[-\uff15-space---exclude]、test_exclude_parser[-\uff15-space---e]、test_exclude_parser[-\uff15-space---ex] の3件すべてを照合する。別値の失敗だけでは合格にしない。
- D-06: global-negative のASCII限定正規表現への変異を、既存 --top -５ の下限診断不一致のAssertionErrorで両版とも検出し、fault.xml の失敗testcase名と失敗内容を試験外の記録で照合する。
- D-07: 親と同じ sys.executable による既存子プロセス実行、変異時の終了1・JUnit failureあり/errorなし・AssertionError、復元後の終了0/failureなしを維持する。pytest不在・起動失敗・JUnit errorを変異検出成功にしない。

### 版別の受入証拠（SM-201、SM-202、AD-204）
- D-08: 変更前に同じ作業場所で各Python版の全試験失敗一覧を基準採取し、変更後は同じ版別条件で対象6件と全試験を実行する。対象は境界 exclusion0〜exclusion3 と変異 wave_terminal-runtime-exclusion・wave_terminal-global-negative。両版の対象6件合格、全試験の前後失敗集合差で新規失敗なしを確認し、既存失敗は別記する。
- D-09: 3.12は PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q。3.14は /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q を使う。実行ファイルとPython/pytestの存在・版を再確認し、pytestのない別Pythonを代用しない。
- D-10: 実行ファイル・Python/pytest版・cwd・環境・コマンド・終了コード・ログ・JUnit照合を版別に関連付ける。差分でD-01〜02を確認する。一時コピー・JUnit原本・試行scriptはHermes Scratch、または未追跡 .planning/tmp/ に置きコミットしない。

### 継承と非対象
- D-11: 親AD-1〜AD-10と既存製品PRD RULE-1〜RULE-7を再定義せず保持する。集計・並び順・割合・除外・公開API・製品引数解析を変えない。先行工程の人確認待ちと既存文書差は解消済みにしない。
- D-12: 新オプション・新依存・他Python版保証・CI基盤・性能保証・DB・外部サービスを追加しない。修正後はPRD再照合と実行結果・学びの引継ぎを計画するが、要求文書や製品の差分範囲を緩めない。

### Claude's Discretion
- 局所作業の分割・順序と試験コード外の検証記録名。変更値・target・JUnit照合の意味・版別比較条件は変更不可。
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### 要求と仕様
- .planning/argonauts/r-90a78ef7-prd.md — 本工程のPRD・差分仕様・設計の結合入力。
- .planning/ROADMAP.md — Phase 08、Phase 7依存、REQ-17・REQ-18。
- .planning/REQUIREMENTS.md — REQ-17/FR-201、REQ-18/FR-202対応。
- _bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md — FR-201・FR-202、RULE-201・202、SM-201・202。
- openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md — 既存境界・変異・JUnitと前後比較の詳細受入条件。
- openspec/changes/r-90a78ef7/proposal.md — 試験保守の理由と範囲。
- _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md — AD-201〜204。

### 継承
- _bmad-output/product/prd/prd-product.md — 製品RULE-1〜7。
- _bmad-output/product/architecture-product/architecture-product.md — AD-1〜10。
- openspec/specs/minimum-word-count/spec.md
- openspec/specs/minimum-word-length/spec.md
- openspec/specs/result-ordering/spec.md
- openspec/specs/word-exclusion/spec.md
- openspec/specs/word-frequency-percentage/spec.md

### 既存コード（読取り専用調査、実装は上記2か所だけ）
- tests/test_cli.py — 対象境界・既存検出先・変異証拠。
- wordfreq/__main__.py — 解析と下限診断の正本、変更禁止。
- pyproject.toml — 既存開発環境宣言、変更禁止。
</canonical_refs>

<specifics>
## Specific Ideas
- -1_0 はPython版により引数受理が異なる。-10 で共通の下限検査に到達させ、-５ の独立したUnicode境界は残す。
- 既存tracerはruntime-exclusion変異を3.12で見逃すためtargetだけを変更する。
- 仕様・計画検査成功を実装修正完了や試験合格と同一視しない。
</specifics>

<deferred>
## Deferred Ideas
他Python版・配布・CI基盤、既存文書差の解消、先行受入、性能・保存・認証・外部provider・新リリース単位は対象外。依頼者判断の未決事項はない。
</deferred>

---
*Phase: 08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si*
*Context gathered: 2026-12-08 via PRD Express Path*
