---
name: wordfreq-maximum-word-length
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: r-637e51ee FR-301〜FR-303 / RULE-301〜RULE-303
status: final
created: '2026-12-08'
updated: '2026-12-08'
binds: [FR-301, FR-302, FR-303, RULE-301, RULE-302, RULE-303]
sources:
  - ../prd/prd-r-637e51ee.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/aggregator.py
  - ../../../wordfreq/tokenizer.py
  - ../../../pyproject.toml
  - ../../../tests/test_cli.py
  - ../../../tests/test_aggregator.py
---

# Architecture Spine — 最大単語長

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**を継承する。CLIが副作用と配線、aggregatorが非破壊選別を単独所有する。新規最大長条件を既存の長さ選別とtopの間へ追加し、親の既存処理の相対順序を変えない。本書は実装前のfeature契約であり、製品コード・親文書・既存仕様を改訂しない。

## Inherited Invariants

出典は[製品spine](../../product/architecture-product/architecture-product.md)。全Ruleを原番号のまま読取専用で継承する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品spine | CLI配線、葉同士・葉からCLIへの依存禁止 |
| AD-2 | 製品spine | casefoldキー、共通pairs、頻度順位・形式間同一性 |
| AD-3 | 製品spine | 入力失敗をCLIで通知、正常stdoutとの分離 |
| AD-4 | 製品spine | ローカル同期単一プロセス、呼出し単位状態、入力読取りのみ |
| AD-5 | 製品spine | 指定語除外後・全選別/top前総数の別渡し |
| AD-6 | 製品spine | 共通half-up小数2桁、割合未指定互換 |
| AD-7 | 製品spine | top後だけCLIで表示整列 |
| AD-8 | 製品spine | 非破壊の最小回数選別 |
| AD-9 | 製品spine | 正規化後の符号位置数、最小長APIの維持 |
| AD-10 | 製品spine | 値全体casefold完全一致除外、除外後分母 |
| AD-11 | 製品spine | 最大回数の包含上限、既存選別順・逆転時の入力失敗保持 |

## Invariants & Rules

### AD-301 — 最大長の純粋な包含上限

- **Binds:** FR-301、RULE-301、aggregator、CLI。
- **Prevents:** casefold前の判定、有限の既定上限、元計数破壊、最小長APIの非互換変更。
- **Rule:** aggregatorに `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` を設ける。入力は正規化・合算済みキーと正の実回数、maximumはCLI検証済み1以上またはNone。Noneは全件を独立した新Counterへ、整数は `len(word) <= maximum` の項目と元回数だけを新Counterへ残す。空でも新Counterを返す。入力変更・再抽出・再正規化・NFC・書記素数・バイト数による判定は禁止。既存 `filter_by_length(counts, min_length)`、count_words、top_wordsの公開契約を変えない。

### AD-302 — 共通経路への一回の接続

- **Binds:** FR-301、RULE-302、RULE-303、CLI・aggregator・両formatter。
- **Prevents:** 形式別選別、top後除外、分母縮小、上下限逆転による入力失敗の隠蔽。
- **Rule:** CLIは計数→指定語除外→割合指定時のみ除外後全件総数取得→最小回数→最大回数→最小長→最大長→頻度top→表示整列→共通整形を一度ずつ接続する。最大長省略もNoneで同経路を通る。選別で枠を補わず、残る実回数を変えない。同じpairsと選別前総数を両形式へ渡し、formatterに最大長引数・独自選別を加えない。有効な最大長が最小長未満でも補正・引数エラー・早期空終了にせず、入力取得・復号を行う。有効入力はtext 0バイト／JSON `[]\n`、stderr空・終了0、割合の計算・仮行なし。入力失敗はstdout空・stderr通知・終了1とする。

```mermaid
flowchart LR
    CLI[CLI: composition and effects] --> SRC[sources: read only]
    CLI --> TOK[tokenizer: extract and casefold]
    CLI --> AGG[aggregator: counts and pure filters]
    CLI --> FMT[formatters: serialization only]
```

```mermaid
flowchart LR
    READ[Read UTF-8] --> TOK[Extract and casefold]
    TOK --> COUNT[Count once]
    COUNT --> EX[Exclude exact keys]
    EX --> MINC[Minimum count]
    MINC --> MAXC[Maximum count]
    MAXC --> MINL[Minimum length]
    MINL --> MAXL[Maximum length or None copy]
    MAXL --> TOP[Frequency top]
    TOP --> SORT[CLI display order]
    SORT --> FMT[Shared text or JSON]
    EX -->|percent only| TOTAL[Full remaining total]
    TOTAL --> FMT
```

### AD-303 — 最大長だけの引数境界

- **Binds:** FR-301、FR-302、CLI parser・help・終了制御。
- **Prevents:** 既存省略形や除外値の文法変更、Python版差による負数の値欠落、反復指定やhelpの優先順の分裂。
- **Rule:** CLIは `--max-length N`／`--max-length=N` の完全名のみを受け、既定Noneとする。十進int変換規則（Unicode十進数字、前後空白、符号、数字間の単一下線）を使い、各反復値を変換し、全値成功後の最後だけ下限検査する。小数・指数・十六進表記、変換桁数超過、値欠落は入力前の引数エラーとし、製品固有上限・桁数制限解除を加えない。空白区切り `--max-length -1_0` も等号形式同様に両Python版で整数-10として扱う。追加の値分類は最大長の値境界だけに限定し、既存の選択肢・未知引数・実オプション・引数終端の分類を変えない。全体のallow_abbrev無効化や負数判定の一括緩和はしない。既存の完全名限定、`--t`・`--f`・`--p`・`--s`・`--e`等を維持する。解析完了後はtop→min-count→min-length→指定時max-count→指定時max-lengthの順に下限検査し、その後のみ入力を読む。最大長が1未満なら `--max-length must be >= 1` をstderrへ通知しstdout空・終了2。help処理時点で終了0とし、その後の変換・必須ファイル名・全下限・入力を検査しない。ただしhelpより前の整数変換失敗・値欠落はstdout空・終了2を優先する。helpは入力なしで最大長の用途・包含境界・整数1以上・casefold後Unicodeコードポイント数・省略時上限なし・完全名限定を説明し、既存説明を保持する。細部と具体例は[変更仕様](../../../openspec/changes/archive/2026-12-08-r-637e51ee/specs/maximum-word-length/spec.md)を正とする。

### AD-304 — 機能・版差・省略互換の独立照合

- **Binds:** FR-303、tests、FR-301・FR-302の検証。
- **Prevents:** 出力存在だけの合格、自己由来の期待値、最大長省略時の回帰、技術成功の人受入への誤変換。
- **Rule:** aggregator試験で包含境界・casefold済みキー・None独立コピー・空・入力不変と実回数保持を照合する。CLI試験は仕様の全シナリオを具体的な語・回数・順序・割合・改行・stdout/stderr・終了コードに結び付ける。除外・回数上下限・最小長との共通部分、選別前分母、top前選別・top後sort、入力失敗、逆転、完全名・既存省略形、helpを含める。追加前コードとの最大長省略の両形式比較を同一入力・既存引数で行い、help/usage追加以外の差を認めない。Python3.12・3.14で0と-1の下限診断、-1_0の単独/反復・両指定形式、helpと下限違反・解析失敗・値欠落の両順序を試験する。下限試験の代用に値欠落を使わない。既存の配線identity・呼出し順試験を最大長段階込みの経路へ移行し、旧配線文字列に依存する変異試験は注入点を更新して故障検出・同一試験での復元成功を維持する。試験削除・skip・期待値弱化で適合させない。既存全試験も実行し、境界一致除外、casefold前判定、top後除外、選択集合変更、最大長後分母、ゼロ正常扱い、省略時有限上限、help欠落を検出できる期待値を置く。先行のhuman_needed・未分類仮定・禁止flag・未確認事項は維持し、文書finalや試験成功を人の承認・利用者成果と呼ばない。

## Stack

実測seed。最新版採用や対応環境全体への保証ではない。新依存・版固定を追加しない。

| Name | Version |
| --- | --- |
| Python（本設計の観測環境） | 3.14.9 |
| pytest（開発用、観測環境） | 9.2.0 |
| wordfreq（既存製品） | 0.1.0 |

2026-12-08に公式の[Python3.14 argparse](https://docs.python.org/3.14/library/argparse.html)、[Python3.12 int](https://docs.python.org/3.12/library/functions.html#int)、[Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)の存在・用途をweb確認し、現コードのparser・新Counter方式・実行依存なしの宣言を照合した。3.12/3.14は後続試験の指定版であり、本工程で両版の新機能動作を確認した意味ではない。

## Structural Seed

既存CLI `python3 -m wordfreq`、`wordfreq/__main__.py`・`aggregator.py`と `tests/test_aggregator.py`・`tests/test_cli.py`を接点とする。実行時は標準ライブラリのみ。配備・状態・セキュリティは親AD-4を維持し、ローカルパッケージの同期実行以外にDB・ネットワーク・外部provider・保存・認証・監視サービスを追加しない。入力は実行ユーザーのOS権限で読取りのみ。依存宣言・ビルド方式・既存入力/出力形式は変更しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-301 最大単語長指定 | CLI、aggregator | AD-301、AD-302、AD-303 |
| FR-302 help | CLI parser | AD-303、AD-304 |
| FR-303 自動試験・互換性 | aggregator/CLI試験 | AD-304 |
| RULE-301 長さ尺度・正規化・実回数 | tokenizer、aggregator | 親AD-2・AD-9、AD-301 |
| RULE-302 top前選別・sort後置 | CLI、aggregator | 親AD-7、AD-302 |
| RULE-303 全選別前分母 | CLI、aggregator、formatters | 親AD-5・AD-6・AD-10、AD-302 |

## Deferred

- parser局所hook・内部変数・試験配置は実装へ委ねる。最大長の負数受理範囲、既存文法保存、反復/help順はAD-303と変更仕様で既決のため再選択しない。
- 配布・リリース・全Python/OS対応・CI基盤は親の範囲を維持し、別の配布要求時のみ見直す。今回の両指定版ローカル試験を他環境保証にしない。
- 大容量・ストリーミング・性能目標、書記素判定・追加Unicode正規化、他のフィルタ・入力経路・出力形式は本依頼外。追加要求が承認された場合だけ設計を見直す。
- stdout書込み失敗の追加保証・公開API防御は親のDeferredを維持する。先行の人確認・未分類・禁止条件はマージ時の受入へ引き継ぎ、ここでは解除しない。

## Open Questions

新規の設計未決、仮定、親決定との衝突はない。先行受入待ちは新しい製品方針の問いには変換しない。
