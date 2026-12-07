# r-90a78ef7

## _bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md

---
title: "CLI試験のPython 3.12・3.14互換性"
template: prd
version: 1.1.0
status: final
created: "2026-12-08"
updated: "2026-12-08"
---

# CLI試験のPython 3.12・3.14互換性

## Table of Contents

- [Document purpose](#document-purpose) — 入力と読み手
- [Vision](#vision) — Python版依存の試験失敗を解消
- [Users and journeys](#users-and-journeys) — 開発担当者の必要
- [Glossary](#glossary) — 境界試験と突然変異試験
- [Features and requirements](#features-and-requirements) — FR-201・FR-202
- [Rules](#rules) — RULE-201・RULE-202
- [Non-goals](#non-goals) — 製品仕様の変更はしない
- [MVP scope](#mvp-scope) — 対象の6件
- [Success metrics](#success-metrics) — SM-201・SM-202
- [Change boundary](#change-boundary) — 今回の文書と後続の修正
- [Open questions](#open-questions) — 未決なし

## Document purpose

設計・実装・検証担当者が、試験だけを直す範囲と維持すべき検出能力を共有するためのfeature層の要求文書。

直接の根拠は `.argonauts-line/request.md`。入力一覧と番号割当は `.argonauts-line/inputs.json`、文書検査条件は `.argonauts-line/conditions.txt` に従う。`.argonauts-line/learnings.json` は空である。

既存製品の範囲は `_bmad-output/product/prd/prd-product.md` に従う。参照した仕様は `openspec/specs/` 内の `minimum-word-count`、`minimum-word-length`、`result-ordering`、`word-exclusion`、`word-frequency-percentage` の各 `spec.md`。本書はこれらを再定義しない。

## Vision

開発担当者が、Python 3.12と3.14のどちらでも、既存CLIの境界と誤った修正を検査できるようにする。依頼者は試験用mainで6件の失敗を報告している。負数形の引数を値として受け取るargparseの版差を、製品の不具合と混同する試験期待を取り除く。

これは製品機能の追加ではない。利用者向けの単語集計とCLIの振る舞いは変えない。

## Users and journeys

対象は試験を実行・保守する開発担当者。必要なのは、両Python版で境界試験が通り、突然変異試験が誤った修正を引き続き検出すること（FR-201・FR-202）。利用者の体験談を補作せず、この保守作業に必要な能力だけを定める。

## Glossary

| 用語 | 意味 |
|---|---|
| 対象6件 | 境界試験4件と突然変異試験2件。MVP scopeで識別する |
| 境界試験 | 除外指定の有無や省略形を含む条件で、既存の短縮形と負の値の扱いの境目を確かめる試験 |
| 突然変異試験 | 意図的に誤らせた実装を既存の検査が見つけることを確かめる試験 |
| 版依存の期待 | 同じ引数でもargparseのPython版差によって成立しなくなる診断の期待 |

## Features and requirements

### 既存境界の検証

- FR-201: 開発担当者がPython 3.12と3.14の両方で対象の境界試験を実行できる。確認結果は、既存の短縮形と負の値の境目を確かめる4件が両版で合格すること。

### 誤った修正の検出

- FR-202: 開発担当者がPython 3.12と3.14の両方で対象の突然変異試験を実行できる。確認結果は、誤った修正を見つける能力を保った2件が両版で合格すること。

置換値と検出能力の維持条件はRules・MVP scope・Success metricsに従う。アサーションの具体形は後続仕様に委ねるが、版ごとの診断を無条件に許容したり、検査を外したりして合格させない。

## Rules

- RULE-201: 後続の変更を許すのは、`tests/test_cli.py` の `test_exclude_legacy_parser_boundaries` の境界試験の値と、`test_exclude_parser_mutations` 内のtarget対応表だけとする。検出先の既存試験を利用してよいが、その試験自体（tracerを含む）、`wordfreq/`、依存関係と製品機能は変更しない。
- RULE-202: 既存の短縮形・負の値の境界と突然変異の検出意図を保つ。試験の削除・スキップ・期待の弱化で失敗を隠さない。

製品PRDの RULE-1〜RULE-7 は現状維持の参照先であり、本書では定義し直さない。最小単語長の省略形などの既存文書差分や先行工程の人確認待ちも、本件で解消済みとは扱わない。

## Non-goals

新オプション、引数解析の製品修正、Python版による製品の分岐、集計・並び順・割合・除外の仕様変更は対象外。他のPython版への対応保証、既存文書差分の訂正、先行工程の受入完了も含めない。

## MVP scope

依頼された次の6件を一括の最小変更とする。

- `test_exclude_legacy_parser_boundaries` の4件（`exclusion0`〜`exclusion3`）：FR-201。
- `test_exclude_parser_mutations` の2件（`wave_terminal-runtime-exclusion`・`wave_terminal-global-negative`）：FR-202。

`runtime-exclusion` は、`if False` の変異を入れてもPython 3.12では従来のtracerが通るため、`-1_0` の置換だけでは直らない。target対応表を、両版の既定argparseでは負数として扱われるが製品は空白区切りの除外値として拒む `--exclude -５` を検証する既存試験（例：`test_exclude_parser`）へ向ける。変異後の誤受理をその試験が検出することを確認する。

`global-negative` のASCII限定正規表現では負数と扱われず、両版の既定argparseでは負数と扱われる `-５` の行を境界試験に残す。`-1_0` を `-10` などに置き換えた後も、この行によって当該変異を両版で検出する。

## Success metrics

依頼者によれば、`--min-length -1_0` はPython 3.14では負数の値として扱われ、期待は `--min-length must be >= 1`。Python 3.12では `argument --min-length: expected one argument` となる。置換値は両版で整数として受理され、1以上かの検査に到達し、同じ `--min-length must be >= 1` を出す値とする（レビューで確認済みの例：`-10`・`-５`）。終了コード2・標準出力なし・入力未読も保持する。`-1e3` のように版によって値欠落と整数変換失敗に分かれる値では代用しない。これは既存境界の検証条件であり、新たな製品契約ではない。

- SM-201: FR-201・FR-202を検証する。依頼時の現状はPython 3.12で対象6件が失敗との報告。目標はPython 3.12・3.14それぞれで対象6件すべて合格すること。両版の実行結果を別々に記録し、一方だけの合格で代用しない。3.14側は下記のpytestを持つ実行ファイルを使い、突然変異試験の子プロセスも既存の `sys.executable` を維持する。pytest不在や子プロセスの起動失敗を、変異を検出した証拠としない。
- SM-202: SM-201の対抗指標として、検出能力と変更範囲の退行を確認する。目標は対象の誤修正を引き続き検出し、ほかの試験の新規失敗がなく、RULE-201に反する製品コード・ほかの試験の変更がないこと。全試験の結果と差分で確認する。

依頼されたPython 3.12の実行条件は `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`。本工程でこの条件のPython 3.12.15・pytest 9.0.3を確認した。レビュー時のpytest 7.4.3とは異なるため、後続の検証記録には実際の版を残す。

Python 3.14は、pytest 9.2.0を持つ実行ファイル `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`（Python 3.14.9）で `-m pytest -q` を実行する。pytestのない `~/.hermes/tools/python-3.14.9` を代用しない。環境が変わった場合は実行ファイルとpytestの存在・版を再確認する。本工程は起動環境の確認までで、試験修正・両版の試験合格は未検証である。

## Change boundary

本工程は本PRDとその作成・検証記録だけを作る。後続工程で対象試験を直す際も、製品コードを変更しないという依頼を守る。依頼者の「未決事項は無い」を保持し、技術的な置換値の選定を新たな依頼者判断にはしない。

AI動作、画面体験、複数チーム展開、運用連携、個人データ、公開API改版、性能保証、利用者移行、ハードウェア配備は本件に追加しない。開発者向け説明と受入条件は既存の各節に集約し、個別のストーリーや設計は後続へ委ねる。製品成果の新しい数値目標は設定しない。

後続で修正が完了した時点で本PRDを再照合し、実行結果と学びを反映する。要求の整理・精緻化はSofia、必要な設計はその後のアーキテクチャ工程へ渡す。

## Open questions

| ID | 問い | 選択肢 | 推奨 | 止まる物 |
|---|---|---|---|---|

## openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md

# CLI parser test compatibility Spec Delta

## Purpose

開発担当者がPython 3.12と3.14の双方で、既存CLIの引数境界と誤った修正の検出能力を検証できるようにする。製品の振る舞いを変更せず、試験入力の版依存を取り除き、変異検出の根拠を保つ。

## ADDED Requirements

### Requirement: 両Python版で同じ下限境界を検証する

境界試験はPython 3.12・3.14の双方で、除外指定なし・完全形・2種類の省略形の4条件を維持し、整数として受理される負の最小単語長で下限違反を検出しなければならない（MUST）。値欠落や整数変換失敗を下限検証の代用にしてはならない（MUST NOT）。

出典：r-90a78ef7/FR-201

#### Scenario: 4条件で同じ下限診断を確認する
- **GIVEN** Python 3.12または3.14で、除外指定なし、`--exclude absent`、`--e absent`、`--ex absent` の各条件を試す
- **WHEN** 既存の境界試験で `--min-length -10` を指定する
- **THEN** 各条件で整数変換後の下限検査に到達し、標準エラーは `--min-length must be >= 1` を含み、終了コード2、標準出力は空、入力ファイルは未読となる

### Requirement: 既存の省略形と全角負数の境界を保持する

境界試験は、既存の `--t`・`--f`、引数終端 `--`、全角数字を含む負数 `-５` の検査をPython 3.12・3.14で保持しなければならない（MUST）。最小長の置換のために、ASCII限定の負数判定への誤変更を検出する行を削除・弱化してはならない（MUST NOT）。

出典：r-90a78ef7/FR-201、r-90a78ef7/FR-202

#### Scenario: 上位件数の全角負数を下限検査へ渡す
- **GIVEN** 前述の除外指定4条件のそれぞれで実行する
- **WHEN** Python 3.12・3.14で既存の `--top -５` の境界検査を実行する
- **THEN** 終了コード2、標準出力は空、標準エラーは `--top must be >= 1` を含み、入力は未読となる。値欠落として扱う誤変更ではこの検査が失敗する

#### Scenario: 既存省略形と引数終端を検証する
- **WHEN** 両版で除外指定4条件の境界試験を実行する
- **THEN** 内容 `a a b` への `--t 1 --f json` は終了コード0で `[{"word": "a", "count": 2}]` と末尾改行を出力し標準エラーは空となる。`--` の後の `-filename` はファイル名として保持され、内容 `pear` の同名ファイルから `1\tpear\n` が出力される検査も維持される

### Requirement: 意図した誤修正を両版で検出する

突然変異試験は、実行時の除外値制限を無効化する変異と、負数判定を全体でASCII限定にする変異を、Python 3.12・3.14の双方で検出しなければならない（MUST）。変異のない製品では検出先が合格し、変異を入れた場合だけ意図した境界のアサーション失敗になることを検証しなければならない（MUST）。境界の確認は試験コードの証拠検査を変更せず、版ごとの既存の `fault.xml` の失敗testcase名を照合し、試験コード外の検証記録に残さなければならない（MUST）。

出典：r-90a78ef7/FR-202

#### Scenario: 除外値制限の無効化を検出する
- **GIVEN** 両版の既定の引数解析は `-５` を負数として受理するが、既存製品は空白区切りの `--exclude -５` を拒否する
- **WHEN** 除外値制限を無効化する変異に対し、既存の除外引数試験を検出先として実行する
- **THEN** 変異なしでは標準出力が空で終了コード2となる既存検査が合格し、変異後の誤受理を同じ検査が両版で検出する。従来のtracerが通ることを根拠にこの変異を見逃さない
- **AND** 版ごとの `fault.xml` の失敗testcase名を検証記録に列挙し、両版とも `test_exclude_parser[-\uff15-space---exclude]`、`test_exclude_parser[-\uff15-space---e]`、`test_exclude_parser[-\uff15-space---ex]` の3件が含まれることを確認する。他の値の失敗だけでは合格としない

#### Scenario: 全体のASCII限定化を検出する
- **WHEN** 全体の負数判定をASCII整数・小数に限定する変異を入れ、既存の全角負数行を含む境界試験を両版で実行する
- **THEN** `--top -５` が値欠落となり、期待する下限診断と一致しないため検出先の検査が失敗する。変異なしでは同じ検査が合格する
- **AND** 版ごとの `fault.xml` の失敗testcase名を検証記録に列挙し、既存の全角負数行でのアサーション失敗であることを照合する

### Requirement: 検証結果と変異検出の証拠を区別する

検証は、Python 3.12・3.14それぞれの対象6件と全試験の結果、実行ファイル・Python・pytestの版を個別に記録しなければならない（MUST）。変異検出は子プロセスの終了コード1とJUnitのfailureがありerrorがないことを根拠とし、pytest不在や起動失敗を検出成功と扱ってはならない（MUST NOT）。子プロセスは親と同じPython実行ファイルを使わなければならない（MUST）。

出典：r-90a78ef7/FR-201、r-90a78ef7/FR-202

#### Scenario: 両版の受入記録を残す
- **GIVEN** 試験修正前に同じ作業場所で、依頼PRDのPython 3.12の実行条件とpytestを備えたPython 3.14の実行環境を使い、全試験の失敗一覧を版ごとの基準として記録する
- **WHEN** 試験修正後、同じ作業場所と版ごとの実行条件で対象6件と全試験を検証する
- **THEN** 境界4件と対象変異2件が両版で合格し、修正前後の全試験の失敗一覧を版ごとに比較して新規失敗がない記録を残す。環境に依存する既存失敗と新規失敗を区別し、一方だけの合格や本仕様の検査合格を実装完了の代用にしない

#### Scenario: 環境障害を誤検出としない
- **WHEN** 変異検出用の子プロセスでpytest不在、起動失敗、またはJUnitのerrorが発生する
- **THEN** 意図した変異の検出成功とは認めず、実行環境または検証の失敗として扱う

### Requirement: 試験保守の変更範囲を守る

後続の変更は対象境界試験の値と、target対応表の `runtime-exclusion` を `test_exclude_parser_tracer` から `test_exclude_parser` に変える1行だけに限定しなければならない（MUST）。ほかの2行、検出先の試験・tracer・変異注入・証拠検査・他の試験・製品コード・依存関係を変更してはならない（MUST NOT）。試験の削除・スキップ・期待の弱化や版別の製品分岐で合格させてはならない（MUST NOT）。既存製品契約と先行工程の人確認待ちを維持する。

出典：r-90a78ef7/FR-201、r-90a78ef7/FR-202

#### Scenario: 差分で保守範囲を確認する
- **WHEN** 後続の修正差分と全試験の結果を確認する
- **THEN** `tests/test_cli.py` の対象境界値とtarget対応表の `runtime-exclusion` 1行以外に変更がない。`global-negative` は `test_exclude_legacy_parser_boundaries`、`help-hyphens` は `test_exclude_help` の現行値を保ち、変異注入と証拠検査、無関係な試験と製品機能も保持されている。JUnitの境界照合と修正前後の失敗一覧比較は試験コード外の検証記録で行い、既存文書差分や人確認待ちを解消済みと扱わない

## _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md

---
name: cli-parser-test-compatibility
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-201・FR-202、CLI試験のPython 3.12・3.14互換性
status: final
created: '2026-12-08'
updated: '2026-12-08'
binds: [FR-201, FR-202, RULE-201, RULE-202, SM-201, SM-202]
sources:
  - ../prd/prd-r-90a78ef7.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-90a78ef7/proposal.md
  - ../../../openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md
  - ../../../tests/test_cli.py
  - ../../../wordfreq/__main__.py
  - ../../../pyproject.toml
---

# Architecture Spine — CLI試験のPython版互換性

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を既存製品から継承する。本featureは製品経路を増やさず、試験入力・変異検出先・試験外の検証証拠の境界だけを固定する。新しい共有データ、公開API、状態変更経路は導入しない。

## Inherited Invariants

親は [製品spine](../../product/architecture-product/architecture-product.md)。以下は読取り専用の継承であり、IDを振り直さない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品spine | CLI配線と各計算モジュールの責務所有を変えない |
| AD-2 | 製品spine | casefold済みキー、共通pairs、順位を変えない |
| AD-3 | 製品spine | 入力失敗と正常stdoutの分離を変えない |
| AD-4 | 製品spine | ローカル同期・一呼出し内状態・外部基盤なしを維持 |
| AD-5 | 製品spine | 除外後・両下限/top前の全件総数の別渡しを維持 |
| AD-6 | 製品spine | 共通百分率のhalf-upと未指定互換を維持 |
| AD-7 | 製品spine | top選択後の表示整列をCLIのみが所有 |
| AD-8 | 製品spine | 非破壊の回数選別と既存引数検査を維持 |
| AD-9 | 製品spine | casefold後の長さ選別と完全名限定の既決例外を維持 |
| AD-10 | 製品spine | 除外値全体のcasefold・完全一致・非破壊除外を維持 |

親の先行工程の人確認待ち、既存文書と実装の差、他環境・性能の未保証も維持する。本書のfinalや後続試験合格で承認済みにしない。

## Invariants & Rules

### AD-201 — 試験保守と製品の変更権限を分離する [ADOPTED]

- **Binds:** FR-201、FR-202、RULE-201、RULE-202、後続実装・検証。
- **Prevents:** 版差を製品修正で吸収することと、検出側まで書き換えて通すこと。
- **Rule:** 後続のコード差分は `tests/test_cli.py` の `test_exclude_legacy_parser_boundaries` にある `--min-length` の値 `-1_0` を `-10` にする変更と、`test_exclude_parser_mutations` のtarget対応表の `runtime-exclusion` 1行だけに限定する。検出先の試験、tracer、変異注入・証拠検査、ほかの試験、`wordfreq/`、依存宣言は変更しない。削除・スキップ・期待弱化・版別の製品分岐を認めない。本設計工程自身は指定architectureフォルダ以外を変更しない。

### AD-202 — 受理後の下限とUnicode境界を別々に保持する [ADOPTED]

- **Binds:** FR-201、FR-202、境界試験の4条件。
- **Prevents:** 値欠落・変換失敗を下限検査と誤認することと、全体ASCII限定化を見逃すこと。
- **Rule:** 除外なし・`--exclude absent`・`--e absent`・`--ex absent` の全4条件で `--min-length -10` を使い、整数変換後の `--min-length must be >= 1`、終了2、stdout空、入力未読を既存アサーションのまま検査する。既存の `--top -５` の下限診断・終了2・stdout空・入力未読の行は保持する。`--t 1 --f json` による `a a b` のJSON出力と、引数終端 `--` の後の `-filename` の解析・ファイル実行も保持する。具体的期待値は [差分仕様](../../../openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md) に従う。

### AD-203 — 変異検出先と検証証拠の所有を固定する [ADOPTED]

- **Binds:** FR-202、RULE-202、突然変異試験・検証担当。
- **Prevents:** tracerの版依存や別の失敗を根拠に、意図した誤修正を検出済みとすること。
- **Rule:** targetは `runtime-exclusion` → `test_exclude_parser` に変更し、`global-negative` → `test_exclude_legacy_parser_boundaries`、`help-hyphens` → `test_exclude_help` は現行のままにする。既存の親と同じ `sys.executable` による子プロセス実行、変異時の終了1・JUnit failureあり/errorなし・AssertionError、復元後の終了0/failureなしの証拠検査を維持する。検証担当が試験コード外で両Python版の各 `fault.xml` の失敗testcase名を列挙し、runtimeでは `test_exclude_parser[-\uff15-space---exclude]`、`test_exclude_parser[-\uff15-space---e]`、`test_exclude_parser[-\uff15-space---ex]` の3件を必須照合する。globalでは既存の `--top -５` 行における下限診断不一致のアサーション失敗を照合する。名前の `\uff15` はJUnit中の表現に合わせて照合し、別値の失敗で代用しない。pytest不在・起動失敗・JUnit errorは検出成功ではない。

### AD-204 — 版別の修正前後比較を受入証拠の境界とする [ADOPTED]

- **Binds:** SM-201、SM-202、FR-201、FR-202、検証担当。
- **Prevents:** 片版の成功、環境由来の既存失敗、文書検査成功を実装完了と混同すること。
- **Rule:** 同じ作業場所で版ごとに、修正前の全試験の失敗一覧を採取してから変更し、同じ版別実行条件で修正後の対象6件と全試験を実行する。対象は境界 `exclusion0`〜`exclusion3` と変異 `wave_terminal-runtime-exclusion`・`wave_terminal-global-negative`。両版で対象6件合格かつ修正前後の全試験失敗一覧の集合差で新規失敗なしを確認し、既存失敗は別記する。各記録に実行ファイル、Python/pytest版、作業場所、環境条件、実行コマンド、終了コード、ログとAD-203のJUnit照合を関連付ける。差分でAD-201の変更範囲を照合する。一時コピー・JUnit原本・試行scriptはHermes Scratch内に置き、必要な証拠を検証記録へ残す。

依存許可方向は次のとおり。製品から試験・検証記録への依存は追加しない。検証担当は証拠を読むが試験の証拠検査を書き換えない。

```mermaid
flowchart TD
    VERIFY[版別の試験外検証] --> TEST[tests/test_cli.py]
    TEST --> CLI[wordfreq.__main__]
    TEST --> COPY[Scratch内の変異コピーと復元]
    COPY --> XML[fault.xml と実行ログ]
    VERIFY --> XML
    CLI --> CORE[sources / tokenizer / aggregator / formatters]
```

## Stack

観測seedであり最新版採用・依存固定・対応版全体の保証ではない。

| Name | Version |
| --- | --- |
| Python（3.12検証環境） | 3.12.15 |
| pytest（3.12環境、開発用） | 9.0.3 |
| Python（3.14検証環境） | 3.14.9 |
| pytest（3.14環境、開発用） | 9.2.0 |
| wordfreq（既存製品） | 0.1.0 |

2026-12-08に実行ファイルとpytestを実測した。標準argparseのprobeで `-10`・`-５` のint受理を両版で確認し、`-1_0` は3.12で値欠落・3.14でint受理となる版差を確認した。公式 [Python 3.12 argparse](https://docs.python.org/3.12/library/argparse.html)・[Python 3.14 argparse](https://docs.python.org/3.14/library/argparse.html) と [pytest出力文書](https://docs.pytest.org/en/stable/how-to/output.html) の存在・用途を再確認した。公式文書の表示版3.12.16・3.14.10と実行版は区別する。既存の標準ライブラリのみの実行時依存、`setuptools>=61` / `setuptools.build_meta`、開発用pytest宣言は変更しない。

## Structural Seed

製品入口は既存 `python -m wordfreq`、解析は `wordfreq/__main__.py`。本件の修正先は `tests/test_cli.py` の2か所だけ。詳細形状はコードを正とする。

- 3.12の指定条件: `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`。
- 3.14のpytest付き実行ファイル: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3` で `-m pytest -q`。子プロセスも既存 `sys.executable` を維持する。
- 環境変更時は実行ファイルとPython/pytest版・存在を再確認する。pytestのない別Pythonを代用しない。
- 配備は親のローカルCLIのまま。製品にDB・キャッシュ・ネットワーク・外部provider・認証・監視・新しいリリース単位は追加しない。試験用コピーの変異はScratchに閉じ、製品状態・利用者入力を変更しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-201 境界4条件の両版検証 | legacy parser boundaries、版別検証記録 | AD-201、AD-202、AD-204 |
| FR-202 誤修正検出2件 | parser mutations、既存検出先、JUnit照合記録 | AD-201、AD-202、AD-203、AD-204 |
| RULE-201 変更範囲 | 後続差分照合 | AD-201 |
| RULE-202 検出意図保持 | 既存アサーション・変異証拠 | AD-201、AD-202、AD-203 |
| SM-201 両版の対象6件合格 | 版別の対象実行記録 | AD-203、AD-204 |
| SM-202 新規失敗なし・範囲退行なし | 版別の全試験失敗一覧比較と差分 | AD-201、AD-204 |

## Deferred

- **実装・作業分割:** 後続計画で局所作業順・検証記録のファイル名を決める。変更先・値・target・版別比較とJUnit照合の意味は上記で固定済みであり委譲しない。本工程では試験修正も全試験合格の主張もしない。修正完了時は後続担当がPRDを再照合し、実行結果と学びを記録して要求文書への反映を引き継ぐ。試験修正のコード差分制限は緩めない。
- **他Python版・配布・CI基盤:** 新たな対応要求・環境変更が承認された時点で検討する。本件は3.12と3.14の指定ローカル環境のみで、新starterやCIサービスは導入しない。
- **既存文書差・先行受入・非機能:** 親とPRDの既決を保持する。別依頼時のみ再検討し、試験保守で文書差や英語helpの人確認待ちを解除しない。性能・ストリーミング・保存・認証・外部サービス・利用者成果計測は追加しない。

## Open Questions

本設計を止める依頼者判断、未解消の仮定、親決定との衝突はない。
