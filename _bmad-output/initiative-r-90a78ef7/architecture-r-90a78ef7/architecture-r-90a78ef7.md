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
