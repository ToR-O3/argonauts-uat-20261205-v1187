---
name: wordfreq-minimum-word-length
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-102、RULE-101〜RULE-106 の機能間整合
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, RULE-101, RULE-102, RULE-103, RULE-104, RULE-105, RULE-106]
sources:
  - ../prd/prd-r-4cbf5335.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-4cbf5335/specs/minimum-word-length/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 最小単語長

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を親から継承する。CLI が配線・引数・副作用を所有し、長さによる選別は aggregator の純粋処理とする。今回の追加は `--min-length N` とその説明のみ。親の初回範囲を本機能要求に限って追加し、親の不変条件は変更しない。

## Inherited Invariants

親: `_bmad-output/product/architecture-product/architecture-product.md`。元の番号をそのまま継承し、以下は読取り専用の拘束とする。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 配線と計算責務の単独所有 | CLI が配線。sources は取得、tokenizer は抽出・casefold、aggregator は計数・選別・順位、formatters は整形。葉から CLI・葉同士への依存なし |
| AD-2 | 集計キーと順位の共通契約 | 正規化済み str、NFC なし、頻度降順・同頻度は語昇順、共通 `list[tuple[str, int]]`。formatter は再選別しない |
| AD-3 | 入力失敗と正常出力の分離 | InputError を CLI が通知・失敗終了し正常結果を出さない。終了と標準ストリーム操作は CLI のみ |
| AD-4 | ローカル実行単位と状態の寿命 | 単一同期プロセス、呼出し単位の状態、入力読取りのみ、DB・ネットワーク・外部 provider 追加なし |

依存許可方向は次のとおり。今回も新しい層や葉間依存を加えない。

```mermaid
flowchart TD
    CLI[__main__ / arguments and composition] --> SRC[sources / read]
    CLI --> TOK[tokenizer / extract and casefold]
    CLI --> AGG[aggregator / count filter and top]
    CLI --> FMT[formatters / serialize]
```

## Invariants & Rules

### AD-101 — CLI 引数契約の単独所有 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-102、RULE-103、OpenSpec の引数・ヘルプ要件。
- **Prevents:** 独自整数規則、重複指定の解釈差、入力取得後の引数エラー、部品ごとの終了方針。
- **Rule:** CLI は既存 argparse に `--min-length` を `type=int`、`default=1`、`metavar="N"` の通常の store 引数として登録する。一意な前方一致は既存設定のまま受理し、曖昧なら引数エラーとする。整数表記は Python の十進 `int` 変換に従い、Unicode 十進数字・前後空白・符号・数字間の単一 `_` を受理し、小数・指数・十六進接頭辞を拒否する。重複時は各指定を変換し、変換不能や欠落は救済せず、最後の値のみ下限検査する。parse 完了後、ファイル取得前に有効値が 1 未満なら `parser.error("--min-length must be >= 1")` とする。不正な引数は stdout 空、stderr 通知、終了 2。既存引数との複合エラーの優先順は固定しない。ファイル名なしの `--help` は用途・1 以上・既定値 1・casefold 後の Unicode 符号位置数を stdout に説明し、stderr 空、終了 0 とする。

### AD-102 — 全計数を保持した純粋選別

- **Binds:** FR-101、RULE-101、RULE-102、RULE-104、親の集計・整形契約。
- **Prevents:** 正規化前の長さ判定、上位選択後の除外による枠不足、全計数の破壊、形式間での結果差。
- **Rule:** aggregator が `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` を所有する。入力は `count_words(iter_tokens(text))` が返す正規化済みキーの全計数、下限は CLI で検証済みの 1 以上の整数とする。`len(word) >= min_length` のキーと元の回数を新しい Counter に残し、入力 Counter は変更しない。再正規化・再トークン化はせず Unicode 符号位置数を使う。CLI は全計数→この選別→既存 `top_words` の順に一度ずつ配線する。既存 `count_words` と `top_words` の公開契約を変更しない。既定値 1 では全語が残る。formatter へは既存順序の共通ペアだけを渡し、text/JSON の語・回数・順序・書式を変えない。空結果も既存どおり text は空文字列、JSON は `[]` と末尾改行、stderr 空、終了 0。

### AD-103 — 未導入機能との境界 [ADOPTED]

- **Binds:** RULE-105、RULE-106、別途導入される表示機能との接点。
- **Prevents:** 本件への sort/percent の混入、表示順による上位集合変更、長さ除外後の数を割合分母にすること。
- **Rule:** 現行コードに `--sort`・`--percent` はなく、本件では追加せず未対応引数の終了 2 を保つ。両機能の先行導入を本件の前提にしない。別途導入済みの環境でだけ、sort は長さ選別・上位選択後に適用し、percent の分母は全計数の出現回数合計（異なり語数ではない）を CLI が選別前に保持してその機能へ渡す。既存の表示規則を変えず、共通ペア形の拡張をこの文書から要求しない。他機能との同時統合で親契約の変更が必要なら、その機能の契約として解決してから統合する。

## Stack

現行実物の seed であり、新規採用版や対応環境の保証ではない。

| Name | Version |
| --- | --- |
| Python（実行環境） | 3.14.9 |
| wordfreq（現行製品） | 0.1.0 |

実行時依存は標準ライブラリのみ。既存のビルド・開発依存宣言を変更しない。[Python 公式 argparse](https://docs.python.org/3/library/argparse.html) と [組込み型](https://docs.python.org/3/library/stdtypes.html#str.casefold) の存在・用途を確認した。`/3` の文書追従版を実行環境の版と同一視しない。casefold・引数処理の現行利用箇所は tokenizer と CLI で確認済み。

## Structural Seed

```mermaid
flowchart LR
    ARG[CLI parse and validate] --> READ[Read UTF-8]
    READ --> TOK[Extract and casefold]
    TOK --> COUNT[Count all tokens]
    COUNT --> FILTER[Filter normalized keys by length]
    FILTER --> TOP[Select top pairs]
    TOP --> FMT[Text or JSON]
    FMT --> OUT[stdout]
```

現行の `wordfreq/aggregator.py` に選別関数、`wordfreq/__main__.py` に引数・検査・配線を加える seed。tokenizer・sources・formatters の契約は不変。配備は既存ローカル Python パッケージのまま `python3 -m wordfreq` で実行し、環境別サービス、永続状態、認証、監視基盤は増やさない。状態更新は一回の実行内のローカル計数と新しい選別 Counter の生成に限る。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 / RULE-101 正規化後の文字数 | tokenizer → aggregator | AD-102、親の集計キー契約 |
| RULE-102 省略時互換 | CLI、aggregator、formatters | AD-101、AD-102 |
| RULE-103 / 引数表記・重複・前方一致 | CLI | AD-101 |
| RULE-104 上位選択前の除外 | CLI、aggregator | AD-102 |
| RULE-105 / RULE-106 条件付き併用 | CLI、導入済みの場合のみ表示処理 | AD-103 |
| FR-102 ヘルプ | CLI | AD-101 |
| 空結果・二形式・入力失敗の維持 | formatters、sources、CLI | AD-102、継承した入力失敗分離 |
| 実行・状態・運用・セキュリティ | ローカル実行境界 | 継承したローカル状態寿命 |

## Deferred

- **試験データの配置とテスト関数の分割:** 実装工程で決める。境界値、`ß` の casefold、NFC 非適用、省略/1、top 前選別、text/JSON、空結果、各引数エラー、重複、前方一致、ヘルプ、入力失敗は上記契約と差分仕様に従い、意味を各試験で再定義しない。
- **部品の不正な直接呼出し:** 選別関数の下限 1 以上という前提を破る利用の追加保証は今回不要。公開 API として広げる要求が生じた時点で検証責務を再検討する。CLI の利用者向け検査は延期しない。
- **他機能の内部 API:** sort/percent の未導入環境に足場コードを追加しない。導入時は AD-103 と親の整形契約を照合して統合する。既存の全計数は本件で保持する。
- **運用・環境・性能の拡張:** 配布対象 Python/OS、インストール・リリース方法、大容量・ストリーミング保証は親の Deferred を継承する。今回新しい環境や外部基盤を要求しないため実装間の選択を残さない。範囲変更が承認された時点で再検討する。

## Open Questions

新たな仮定、依頼者判断を要する未決、親の不変条件との衝突はない。PRD の採用済み補足前提を維持する。骨格の検査合格は最小単語長機能の実装・試験合格を意味しない。
