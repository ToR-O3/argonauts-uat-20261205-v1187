---
name: wordfreq-minimum-word-count
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: r-27ff147e の最小出現回数指定と既存経路の整合
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, RULE-101, RULE-102, RULE-103, RULE-104, RULE-105, AD-1, AD-2, AD-3, AD-4]
sources:
  - ../prd/prd-r-27ff147e.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md
  - ../../../wordfreq/
  - ../../../tests/
  - ../../../pyproject.toml
---

# Architecture Spine — 最小出現回数

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。CLI が検証済みの下限を純粋な集計層へ渡し、正規化・合算後、上位選択前に絞り込む。本書は実装間の契約であり、機能の実装完了を示すものではない。

依存許可方向は以下のみ。葉同士および葉から CLI への依存を禁止する。

```mermaid
flowchart TD
    CLI[__main__: 配線・引数・副作用] --> SRC[sources: 入力]
    CLI --> TOK[tokenizer: 抽出・casefold]
    CLI --> AGG[aggregator: 計数・回数選別・上位選択]
    CLI --> FMT[formatters: 直列化]
```

## Inherited Invariants

親は [製品 spine](../../product/architecture-product/architecture-product.md)。以下は read-only の拘束で、番号も意味も変更しない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品 spine | CLI のみが配線・入出力・終了を所有。計数・選別・順位は aggregator、直列化は formatters が所有 |
| AD-2 | 製品 spine | casefold 済み文字列を合算し、頻度降順・同数時 Unicode 符号位置による語昇順。共通値は `list[tuple[str, int]]`。formatter の再選別・再ソート禁止 |
| AD-3 | 製品 spine | sources の `InputError` を CLI が stderr に通知し、正常出力と分離 |
| AD-4 | 製品 spine | ローカル単一同期プロセス、呼出し限りの状態、入力読取りのみ。永続化・ネットワーク・外部 provider なし |

## Invariants & Rules

### AD-101 — 引数契約と検査順の単独所有 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-101、RULE-105、minimum-word-count 差分仕様の指定形式・重複・引数検査・ヘルプ。
- **Prevents:** 字面の検査と下限検査の混同、既存引数文法の破壊、入力失敗による引数エラーの隠蔽。
- **Rule:** CLI のみが `--min-count N` を解析・検証し、既定値を1とする。新オプションは完全形のみ受け付け、前方一致の省略形を拒否するが、既存オプションの文法は変えない。N は ASCII の `[0-9]+|-[0-9]+` への全体一致のみ受理し、先頭ゼロを許す。重複時も各指定の表記を解析し、全解析成功時のみ最後の整数値を採用する。表記不正・値欠落等の解析エラーを先に処理し、全解析成功後は `--top` の1以上検査、採用 N の1以上検査、入力読込みの順とする。引数エラーは入力を読まず stdout なし・stderr 通知・終了2、N の下限エラーは `--min-count` と1以上の条件を示す。`--help` は入力ファイルなしで stdout に指定方法・N 以上を残す意味・既定値1を示し、stderr なし・終了0とする。

### AD-102 — 不変の全件計数から純粋に選別する

- **Binds:** FR-101、RULE-102、RULE-103、RULE-104、集計と CLI 配線の境界。
- **Prevents:** 正規化前の判定、上位選択後や出力形式別の判定、全件計数の破壊的変更。
- **Rule:** 回数選別は aggregator 所有の純粋な段階とし、全語を正規化・合算した `Counter[str]` と CLI 検証済み N を受け、回数が N 以上の項目のみからなる新しい `Counter[str]` を返す。入力 Counter を変更しない。CLI は `count_words` →回数選別→既存 `top_words` →既存 formatter の順に配線し、他の場所に回数選別を実装しない。上位選択は既定10件と親の順位規則を維持し、除外した語で不足を補わない。共通ペア列には実際の正の出現回数を保持し、formatter はその列をそのまま直列化する。

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| 未指定との互換 | N=1 と省略時は、同じ入力・既存オプションに対する追加前の stdout / stderr / 終了コードを維持する |
| 正常・空結果 | 既存 formatter を共用。text は回数・タブ・語・改行、空なら空文字。JSON は順序付き word/count 配列を既存の `ensure_ascii=True` で直列化し末尾改行、空なら `[]\n`。正常0・stderr なし |
| 入力失敗 | 有効な引数で読込み・UTF-8 復号に失敗した場合は既存 `InputError` 経路で stdout なし・stderr 通知・終了1。部品は終了を決めない |
| 状態と環境 | 元の計数も選別結果も一回のローカル呼出しに限定。配備単位、権限、入力・正規化・出力形式は親のまま |

## Stack

既存コードと実行環境を観測した seed。対応版の下限や最新版への更新を要求する表ではない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |

実行時は標準ライブラリのみ。新規依存・starter・基盤は導入しない。既存の `argparse` を維持する。[公式文書](https://docs.python.org/3/library/argparse.html) の `allow_abbrev`、`type`、`ArgumentTypeError` を確認した。`/3` の追従先は検証環境と同じ版とみなさない。既存 build / dev 依存の宣言も変更しない。

## Structural Seed

既存コードが形の正であり、以下の選別段階だけを追加する。矢印は実行順で、モジュール間の直接依存ではない。

```mermaid
flowchart LR
    ARGS[解析・下限検査] --> READ[UTF-8 入力]
    READ --> TOK[抽出・casefold]
    TOK --> COUNT[全語の合算]
    COUNT --> FILTER[N 以上を新しい Counter に選別]
    FILTER --> TOP[top_words]
    TOP --> FORMAT[text / JSON]
    FORMAT --> OUT[stdout・終了0]
    ARGS -->|引数エラー| E2[stderr・終了2]
    READ -->|InputError| E1[stderr・終了1]
```

実行は `python3 -m wordfreq`。ローカル Python パッケージのままで、環境別サービス、クラウド、DB、秘密管理、認証、監視サービスは追加しない。今回の変更による新たな性能・大容量保証は設けない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 最小出現回数指定 | CLI、aggregator | AD-101、AD-102、親 AD-1・AD-2 |
| FR-102 ヘルプ | CLI parser | AD-101 |
| RULE-101 既定1・既存互換 | CLI、共通出力経路 | AD-101、互換規約 |
| RULE-102 N と同数を残す | aggregator | AD-102 |
| RULE-103 絞り込み後に上位選択 | CLI、aggregator | AD-102、親 AD-2 |
| RULE-104 percent は対象外 | 本依頼の変更境界 | Deferred、親 AD-4 |
| RULE-105 検査・エラー優先順 | CLI | AD-101、親 AD-3 |
| 差分仕様の表記・重複・空結果・入力失敗 | CLI、aggregator、formatters、sources | AD-101、AD-102、共通規約 |

## Deferred

- **下位実装詳細:** 選別関数の名前、CLI で新オプションだけを完全形に制限する実装方法、具体的エラー文は下位で決める。入出力型・所有者・検査順・メッセージに必要な条件は上記で固定しており、独立した意味の選択は残さない。パーサ全体で既存の前方一致を禁止してはならない。
- **試験配置と説明文:** 具体的な試験関数名やヘルプの文面・配置は下位で決める。試験は差分仕様の境界一致、casefold 合算、順序・top、全除外・空入力、既定互換、表記・重複・エラー優先順、ヘルプを根拠にする。既存試験43件の成功は新機能の実装確認ではない。
- **未実装の sort / percent:** 本依頼では追加も試験追加もしない。別依頼で導入する時点で接続契約を確定する。percent の分母に関する依頼条件は「絞り込み前の全語の出現回数合計」として引き継ぎ、合計0の出力もその依頼で定める。今回の元計数保持を割合機能の実装済み保証にしない。
- **配布・運用・非機能:** 対応 OS / Python の保証範囲、リリース手順、出力書込み失敗、大容量・性能、利用者成果の測定は親の Deferred のまま。新しい要求が承認された時点で見直し、今回の下位実装で新設しない。

## Open Questions

今回の確定を止める未決・未解消の仮定・親決定との衝突はない。
