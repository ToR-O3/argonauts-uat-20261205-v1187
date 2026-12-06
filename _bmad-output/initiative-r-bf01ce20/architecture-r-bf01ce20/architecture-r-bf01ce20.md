---
name: wordfreq-percent
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-104 と RULE-101 の割合表示追加
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-101, FR-102, FR-103, FR-104, RULE-101]
sources:
  - ../prd/prd-r-bf01ce20.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — wordfreq 割合表示

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。既存の計数・順位経路を保ち、全件の総数だけを上位結果と別に整形へ渡す。詳細な外部動作の正は上記 OpenSpec とし、本書は別々に実装する部品間の契約を固定する。

```mermaid
flowchart TD
    CLI[__main__ / composition and effects] --> SRC[sources / input]
    CLI --> TOK[tokenizer / normalization]
    CLI --> AGG[aggregator / counts, total, ranking]
    CLI --> FMT[formatters / shared percent and serialization]
```

依存許可方向は上図のみ。葉同士や葉から CLI への依存を追加しない。百分率 helper は formatters 内部に置く。

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。元の番号を維持し、読み取り専用の制約として継承する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 spine | CLI が配線・I/O・終了を所有。aggregator が計数と順位、formatters が文字列化を所有 |
| AD-2 | 親 spine | casefold キー、頻度降順・同頻度は語昇順の共通 `list[tuple[str, int]]`。formatter は再集計・再選別・再ソートしない |
| AD-3 | 親 spine | 入力失敗は CLI で stderr と失敗終了へ分離し、正常出力を生成しない |
| AD-4 | 親 spine | ローカル単一同期プロセス、一呼出しの状態。入力読取りのみ、DB・共有キャッシュ・ネットワーク・外部 provider なし |

## Invariants & Rules

### AD-101 — 全件総数を選択済みペアと分離して渡す

- **Binds:** FR-101、FR-102、RULE-101、CLI・aggregator・両 formatter。
- **Prevents:** 上位件数から分母を復元する誤り、二度のトークン化、共通ペアの拡張による親契約の破壊、形式ごとの引数不一致。
- **Rule:** aggregator は `total_words(counts: Counter[str]) -> int` を提供し、一度計数した全件 counts の回数総和（空なら0）を変更せず返す。同じ counts から既存の上位 pairs を選ぶ。counts は総数取得と上位選択の間で変更しない。CLI は割合指定時だけ、この総数を両 formatter へ渡す。共通入口は `format_text(pairs, *, total_count: int | None = None) -> str` と `format_json(pairs, *, total_count: int | None = None) -> str` とし、第一引数の語・回数・順序と既存の一引数呼出しを維持する。`None` は割合なし、非負整数は割合あり。非空 pairs では総数は正かつ各回数以上とし、上位 pairs の回数合計を分母にしない。CLI がこの条件を満たす値を配線し、formatter は入力の再取得・再集計をしない。空 pairs は総数0でも百分率計算せず従来の空出力を返す。

### AD-102 — 両形式が同じ正確な百分率文字列を使う [ADOPTED]

- **Binds:** FR-101、FR-102、FR-104、RULE-101、formatters。
- **Prevents:** 形式ごとの丸め差、二進誤差・偶数丸め、JSON の末尾ゼロ消失、割合未指定時の書式変更。
- **Rule:** 百分率の計算と2桁固定文字列化は formatters 内の単一の純粋 helper が所有する。正の総数 `t` と回数 `c` から整数 `q, r = divmod(c * 10000, t)` を求め、`2*r >= t` なら `q` を1増やし、`q//100` と `q%100` を使いASCIIの `整数部.小数2桁` にする。float を介さず、語間の合計補正をしない。text はこの値に `%` を付けた第3列、json は `%` なしの文字列 `percent` を `word`・`count` の後に追加する。`total_count is None` の経路では両形式とも従来の文字列表現・項目・順序・エスケープ・改行をそのまま維持する。具体的な出力例と空出力は OpenSpec に従う。

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| CLI とエラー | `--percent` は argparse の値なし `store_true`、既定無効。重複、一意な省略形、等号値の拒否、ヘルプとエラーの優先順は OpenSpec を採用。既存引数の検証と入力取得前の終了を維持 |
| ヘルプ | 全単語分母、百分率、2桁四捨五入、text の追加列と json の文字列型を説明する。詳細は OpenSpec のヘルプ要求 |
| 状態・失敗 | 追加の永続状態なし。入力失敗は既存終了コード1、引数エラーは2、正常・ヘルプは0。出力・終了は CLI のみ |

## Stack

観測 seed。依存追加や対応環境の変更はない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（検証環境、開発用） | 9.2.0 |

実行時は標準ライブラリのみ。既存の依存宣言を維持する。公式文書で [argparse](https://docs.python.org/3/library/argparse.html#action)、[整数演算](https://docs.python.org/3/library/functions.html#divmod)、[json](https://docs.python.org/3/library/json.html#json.dumps) の存在・用途を確認し、採用動作はローカル環境でも検証する。`/3` の文書版を実行環境と同一視しない。

## Structural Seed

既存入口は `python3 -m wordfreq`。追加実装では CLI が全件 counts を保持し、aggregator の総数取得と既存上位選択を配線する。新しいデータモデル・パッケージ・外部依存は導入しない。総数取得の公開入口は AD-101 の `total_words`、内部実装はコード側で定める。

```mermaid
flowchart LR
    TOK[Normalized tokens] --> COUNT[Full counts]
    COUNT --> TOTAL[Total count before selection]
    COUNT --> TOP[Existing ordered top pairs]
    TOTAL --> ROUTE[CLI optional total_count]
    TOP --> FORMAT[Text or JSON formatter]
    ROUTE --> FORMAT
    FORMAT --> OUT[CLI stdout]
```

配備・実行環境は親と同じローカル Python パッケージ、一回の同期呼出し。クラウド・外部 provider・認証・監視・秘密管理を増やさない。総数の取得で入力を再走査しないが、既存の全入力保持・全件ソートの資源特性は変更も保証もしない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 text の割合 | CLI、aggregator、formatters | AD-101、AD-102、OpenSpec text 要求 |
| FR-102 json の割合 | CLI、aggregator、formatters | AD-101、AD-102、OpenSpec json 要求 |
| FR-103 ヘルプ | CLI | CLI とエラー・ヘルプ規約、OpenSpec ヘルプ要求 |
| FR-104 自動試験 | tests | AD-101、AD-102、下記検証契約 |
| RULE-101 未指定互換性 | CLI、formatters、tests | AD-101、AD-102、親 AD-2・AD-3 |

検証は既存試験を残し、OpenSpec の全シナリオを両形式の厳密な期待値で確認する。特に top に依存しない分母、`1/32 → 3.13`、`201/20000 → 1.01`、`1/3 → 33.33`、末尾ゼロ・型・合計非補正・空結果、重複・省略形・等号値・ヘルプ順、既存の引数／入力失敗、未指定の文字列互換性を含める。単体試験で総数・共通百分率を、サブプロセス試験で stdout/stderr/終了コードを確認する。本工程は設計のみで、機能実装完了を意味しない。

## Deferred

- 総数 helper 内部の局所変数、試験の配置・パラメータ化は実装側で定める。総数の意味・公開入口・formatter 入口・百分率演算は上記から変更しない。
- CLI から渡らない不整合な内部値への防御方法は公開 API 要求が生じた時点で決める。通常経路は AD-101 の事前条件を必ず満たす。
- 配布、対応 Python/OS の保証、更新・運用手順は親の Deferred を継承し、配布要求発生時に検討する。外部サービス導入や非同期化は今回行わない。
- 大容量・ストリーミング・出力書込み失敗の追加保証は親の範囲外を維持する。要求変更時に親契約から見直す。

## Open Questions

依頼者だけが決められる未決、未解消の仮定、親決定との衝突はない。回答済みの分母・桁数は再質問しない。
