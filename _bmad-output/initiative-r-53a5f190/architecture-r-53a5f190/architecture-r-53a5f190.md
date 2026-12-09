---
name: wordfreq-reverse
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: r-53a5f190 の最終表示反転と既存解析・出力互換性
status: final
created: '2026-12-09'
updated: '2026-12-09'
binds: [FR-401, FR-402, FR-403, RULE-401, RULE-402, RULE-403, RULE-404]
sources:
  - ../prd/prd-r-53a5f190.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-53a5f190/proposal.md
  - ../../../openspec/changes/r-53a5f190/specs/result-ordering/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/aggregator.py
  - ../../../wordfreq/formatters.py
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — wordfreq 表示結果の逆順指定

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。CLIが副作用と配線、葉のモジュールが純粋計算を所有する。今回の追加は、CLIの表示順確定後に置く最終反転だけである。本文は実装契約であり、製品コード・親文書・正本仕様を更新済みとは扱わない。

依存許可方向は次図に限定する。葉同士、葉からCLIへの依存を追加しない。

```mermaid
flowchart TD
    CLI[__main__: 解析・配線・表示整列・最終反転・出力] --> SRC[sources: 入力取得]
    CLI --> TOK[tokenizer: 抽出・casefold]
    CLI --> AGG[aggregator: 計数・除外・選別・top]
    CLI --> FMT[formatters: 割合・順序保存の直列化]
```

## Inherited Invariants

出典は [製品spine](../../product/architecture-product/architecture-product.md)。親のAD番号・本文は読み取り専用とする。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 配線と計算責務の単独所有 | CLIだけが反転を配線し、葉の責務を移さない |
| AD-2 | 共通ペアと順位 | casefold済み `list[tuple[str, int]]`、頻度topの選択とformatterの順序保存 |
| AD-3 | 入力失敗と正常出力の分離 | InputErrorはCLIでstderr・終了1、正常stdoutなし |
| AD-4 | ローカル実行と状態寿命 | 同期単一プロセス、一呼出し限り、入力読取りのみ、DB・ネットワーク・外部providerなし |
| AD-5 | 全件総数とペアの分離 | 除外後・全選別/top前の総回数をkeyword-onlyの `total_count` で別渡し |
| AD-6 | 共通割合 | 整数half-up小数2桁、text/jsonの既存表現 |
| AD-7 | CLIによるtop後の表示順所有 | sortを適用済みの列にだけ追加反転。上位APIとformatterに順序引数を増やさない |
| AD-8 | 非破壊の最小回数選別 | 正規化・合算後、top前、新Counter |
| AD-9 | 非破壊の最小長選別 | casefold後のUnicode符号位置長 |
| AD-10 | 非破壊の指定語除外 | 値全体casefold完全一致、除外後分母 |
| AD-11 | 包含最大回数 | 省略None、逆転でも入力取得、既存検査順 |
| AD-12 | 包含最大長 | casefold後の長さ、省略None、既存API・検査・入力順 |

親の「逆順は別依頼時のみ再検討」というDeferredは、今回の明示依頼・PRD Change boundary・[仕様差分](../../../openspec/changes/archive/2026-12-10-r-53a5f190/specs/result-ordering/spec.md)により、`--reverse` 指定時の最終反転だけを追加対象とする。親AD-1・AD-2・AD-7が定める選択と既定/count/word整列を先に完了し、その後の拡張をAD-401で固定する。親の既存sortそのものは再定義せず、他の順序や省略時には拡張しない。未解消の権限衝突はない。

## Invariants & Rules

### AD-401 — 共通表示列の最終反転をCLIが所有する [ADOPTED]

- **Binds:** FR-401、RULE-402・RULE-403、CLI・aggregator・両formatter。
- **Prevents:** top前の反転による選択語の変化、同頻度を保つ単なる回数昇順ソート、形式ごとの順序・割合の乖離。
- **Rule:** CLIは既存の除外→最小回数→最大回数→最小長→最大長→頻度top→sortを完了し、形式分岐前の一か所で、reverse有効時だけ表示列全体を末尾から先頭へ並べた新しい `list[tuple[str, int]]` を作る。省略/countはtopの列、wordは単語昇順列を起点とする。同頻度語も列の一部として反転し、再選択・再計数・再正規化しない。元Counter・選択列・語・実回数・割合分母を変更しない。両formatterは同じ最終列を順序保存し、既存API・書式・改行・エスケープ・割合計算を変えず、reverse引数や独自反転を持たない。省略時は既存列をそのまま渡す。空・1件は不変で、空はtext 0バイト、json `[]\n`、stderr空・終了0。入力取得・復号は選別結果にかかわらず先行し、失敗を空結果で隠さない。

### AD-402 — 完全名限定を既存パーサの局所解決に接続する [ADOPTED]

- **Binds:** FR-401・FR-402、RULE-401・RULE-404、CLI引数・help。
- **Prevents:** 全体の省略形無効化、argv事前検査によるhelp優先順破壊、重複フラグによる二重反転、既存値境界の変更。
- **Rule:** CLIは `--reverse` を値なし `store_true`・既定Falseとして登録する。反復は冪等とする。既存 `WordfreqParser` の局所的な完全名限定をreverseにも適用し、`--r`・`--rev`・`--revers`・`--rev=1` は未認識にする。全体 `allow_abbrev=False`、全argvの事前拒否、既存の除外値・最大長負数の局所分類の変更は禁止する。`--t`・`--f`・`--s`・`--so`・`--p`・`--e`・`--ex` と回数/長さ上下限の完全名限定を維持する。値付き完全名の即時解析エラーと短縮形の未認識は別経路とし、helpの処理位置を維持する。既存の解析中終了（型・選択肢・値欠落・help）と、その後の必須filename→未認識→top→min-count→min-length→指定時max-count→指定時max-length→入力の順を変えない。解析失敗時は入力を取得しない。等号指定・値の位置・引数終端の解釈と個別診断は、仕様差分「値なし完全名の逆順指定」「逆順短縮形の拒否と既存解析の優先順」「逆順省略時と既存引数の互換性」の全Scenarioを規範参照する。helpは値なし・既定無効・完全名限定・全選別/top/sort後の最終反転・両形式・割合の値と分母不変を説明し、既存説明を維持する。具体的診断と優先順の全条件は仕様差分の引数・help Scenarioを正とする。

### AD-403 — 固定期待値と既存互換証拠を分離して維持する [ADOPTED]

- **Binds:** FR-403、RULE-401〜RULE-404、CLI・試験。
- **Prevents:** 実装を正解とする自己照合、出力の存在だけの合格、新helpで既存比較を全面無効化する保守、旧故障検出の劣化。
- **Rule:** 追加自動試験は仕様差分の全Scenarioを固定期待値で検証する。両形式×sort省略/count/word、同頻度・top境界・既定10件・全選別・除外後かつ全選別/top前の割合分母、非ASCII、空・1件、反復、値付き・短縮形・help両順序、必須filename、型/選択肢/値欠落、既存省略形・終端・入力/復号失敗を含め、stdoutの語・回数・順序・割合・構造・改行とstderr・終了コード、入力未取得を照合する。省略互換は変更直前の製品コードを固定した基準との出力比較も行い、実装後のコードを基準にしない。既存 `test_max_length_compatibility[help-columns-*]` の幅20/40/80では、新 `--reverse` ブロックと本差分の説明契約を先に検証し、その追加ブロックだけを既存 `--max-length` と同様に旧版比較から外す。既存max-length確認と残り全説明の正規化後の完全一致を維持する。既存試験の削除・skip・他の期待値の弱化、target対応表・変異注入・証拠検査の変更は禁止する。top前反転・sort前反転・二重反転・分母変更・短縮形受理・一律早期拒否・既存省略形拒否を検出できる期待値とし、過去保守工程だけのファイル制限を今回の機能追加禁止へ転用しない。

## Stack

観測seed。対応下限・新規版固定・依存更新の決定ではない。

| Name | Version |
| --- | --- |
| Python（今回の実行環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |

実行時は標準ライブラリのみで、新依存を追加しない。2026-12-09に公式 [argparse](https://docs.python.org/3.14/library/argparse.html) と [reversed](https://docs.python.org/3.14/builtins/functions.html#reversed) をweb確認した。公式文書の表示版3.14.11を実測3.14.9と混同しない。現 `python3` にpytestは未導入で、親文書の別環境のpytest版を今回の実測値へ転記しない。後続実装の試験実行環境では実行ファイルとpytestの存在・版を再確認する。

## Structural Seed

既存入口は `python3 -m wordfreq`。局所変更候補は `wordfreq/__main__.py` のparser・help・sort後の配線、および関連試験。関数名・行番号・試験分割はコードが所有する。反転後も公開境界はlistの共通ペアと別渡し総数のまま。

```mermaid
flowchart LR
    FILE[ローカルUTF-8] --> READ[取得・抽出・casefold・計数]
    READ --> EX[指定語除外]
    EX --> FILTER[回数・長さの上下限]
    FILTER --> TOP[頻度top]
    TOP --> SORT[既定/countそのまま・word昇順]
    SORT --> REV[CLI: reverse有効時だけ列全体を最終反転]
    REV --> FMT[text または json: 順序保存]
    EX --> TOTAL[percent指定時だけ全選別/top前の総数]
    TOTAL --> FMT
    FMT --> OUT[stdout]
```

配備・環境・運用は親AD-4を継承し、ローカル単一同期CLIの一呼出しで完結する。サーバー・外部provider・DB・ネットワーク・認証基盤・監視基盤・永続状態を追加しない。ファイル権限は実行ユーザーのOS権限に従い、入力を変更しない。大容量・性能・他OS/全Python版対応を今回保証しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-401、RULE-402 最終反転と選択不変 | CLIのsort後・形式分岐前 | AD-401、親AD-1・AD-2・AD-7〜AD-12 |
| RULE-403 両形式・割合不変 | CLI、既存formatter | AD-401、親AD-5・AD-6 |
| RULE-401 値なし・完全名・反復 | CLIパーサ | AD-402 |
| FR-402 help | CLIパーサ・help formatter | AD-402 |
| RULE-404 省略・既存文法・終了互換 | CLI、既存sources | AD-401〜AD-403、親AD-3 |
| FR-403 追加試験と互換性検証 | 自動試験 | AD-403 |
| Non-goals・運用・状態境界 | ローカル実行単位 | 親AD-4、本書Structural Seed・Deferred |

## Deferred

- **局所実装:** リスト反転の構文、helper抽出、変数名・試験名・ファイル分割は後続コードへ委ねる。共通list境界・処理位置・非破壊・引数意味・固定期待値はADで決定済みであり、委ねない。
- **配布と対応環境:** リリース要求時に配布方法、Python/OS対応範囲、CIと版別実行環境を決める。親の過去ローカル試験結果や今回のparser確認を全環境保証にしない。
- **範囲外の機能・基盤:** 下位語の再選択、別ソートキー・ロケール照合、GUI、ネットワーク入力、性能保証・ストリーミング・永続化・セキュリティ基盤は要求変更が承認されたときだけ再検討する。
- **受入と文書の採録:** 親文書・正本仕様への採録は後続工程で実装事実と照合する。本工程のfinalや機械検査は利用者成果の実証・人の受入ではない。親が持つhuman_needed・未分類/禁止flags・先行人確認・低risk OPEN2等は保持し、新規の設計上の問いや承認済みへ読み替えない。

## Open Questions

新しい製品方針の推定、依頼者だけが決める未決、過去決定との未解消の衝突はない。既定の選択・sortを済ませた後だけを反転する今回の追加境界を維持する。
