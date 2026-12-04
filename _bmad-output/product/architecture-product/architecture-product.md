---
name: wordfreq
type: architecture-spine
purpose: build-substrate
altitude: initiative
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-1〜FR-3 と RULE-1〜RULE-3 の機能間整合
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-1, FR-2, FR-3, RULE-1, RULE-2, RULE-3]
sources:
  - ../prd/prd-product.md
  - ../../../README.md
  - ../../../docs/index.md
  - ../../../pyproject.toml
  - ../../../wordfreq/
  - ../../../tests/
---

# Architecture Spine — wordfreq

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**。既存コードの責務境界を採用し、初回の既存機能のみを拘束する。親 spine の指定はない。コード・依存関係・CLI 動作は変更しない。RULE-1〜RULE-3 の振る舞いを変える実装は今回の範囲外であり、依頼者の範囲変更判断を要する。README の受入試験用リポジトリという説明ではなく、PRD で回答済みの「頻出語を確認する道具」を製品目的とする。

下図は依存許可方向。葉同士の相互依存と、葉から CLI への依存は認めない。

```mermaid
flowchart TD
    CLI[__main__ / composition and effects] --> SRC[sources / input acquisition]
    CLI --> TOK[tokenizer / token extraction and casefold]
    CLI --> AGG[aggregator / count and ranking]
    CLI --> FMT[formatters / serialization]
```

## Invariants & Rules

### AD-1 — 配線と計算責務の単独所有 [ADOPTED]

- **Binds:** FR-1、FR-2、FR-3、全モジュール。
- **Prevents:** 入出力処理の計算層への混入と、形式ごとの独自集計経路。
- **Rule:** CLI のみが入力取得→字句抽出・正規化→計数・上位選択→整形→出力を配線する。入力取得は sources、抽出・正規化は tokenizer、計数・順位は aggregator、文字列化は formatters が所有する。aggregator と formatters はファイル・標準ストリームを操作せず、終了を決めない。依存は上図に従う。

### AD-2 — 集計キーと順位の共通契約 [ADOPTED]

- **Binds:** FR-2、FR-3、RULE-1、RULE-2。
- **Prevents:** 同じ入力でテキストと JSON の語・件数・順位が食い違うこと。
- **Rule:** tokenizer は抽出した語を Unicode casefold した `str` の iterable を返す。NFC 等の追加正規化はしない。aggregator はこの文字列を唯一のキーとして計数し、頻度降順・同頻度では文字列の Unicode 符号位置昇順で上位を選ぶ。formatters へ渡す共通値はこの順序の `list[tuple[str, int]]`（語、正の出現回数）で、空なら空リスト。formatter はこの同じ語・回数・順序を使い、再正規化・再計数・再選別・再ソートしない。表示語は正規化後の文字列で、初出の綴りに戻さない。

### AD-3 — 入力失敗と正常出力の分離 [ADOPTED]

- **Binds:** FR-1、FR-3、RULE-3。
- **Prevents:** 入力を取得できないのに正常結果を出すことと、部品が別々に終了方針を決めること。
- **Rule:** sources は単一ローカルファイルを UTF-8 の文字列として取得する。先頭 BOM（U+FEFF）は読込み時には保持し、既定の字句抽出では単語に含めず、BOM を理由に失敗させない。取得・復号失敗を `InputError` に変換する。CLI はそれを捕捉してエラーを stderr に通知し失敗終了する。この経路で集計・整形・正常結果の stdout 出力を行わない。部品は `sys.exit` を呼ばず、CLI のみが終了を決める。正常時は整形済み文字列を CLI が stdout に書く。出力書込み失敗の保証は本契約に含めない。

### AD-4 — ローカル実行単位と状態の寿命 [ADOPTED]

- **Binds:** FR-1〜FR-3、初回の実行・運用・セキュリティ境界。
- **Prevents:** 前回の集計の混入と、機能ごとに未承認の保存先・外部サービスを要求すること。
- **Rule:** 処理はローカルの単一同期プロセス内で完結し、集計状態の寿命は一回の呼出しに限る。入力は読取りのみとする。永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない。ファイルアクセスは実行ユーザーの OS 権限に従い、独自の認証・認可基盤を追加しない。GUI、標準入力、複数ファイルは初回の経路に加えない。

## Stack

観測 seed。対応バージョンの下限や将来の更新方針を決定する表ではない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（検証環境、開発用のみ） | 9.2.0 |

実行時は標準ライブラリのみ。既存ビルド宣言は `setuptools>=61` / `setuptools.build_meta`、開発依存の宣言は版未固定の `pytest`。これらの既存宣言を変更・再固定しない。Python の現行公式文書（[型と casefold](https://docs.python.org/3/library/stdtypes.html#str.casefold)、[Counter](https://docs.python.org/3/library/collections.html#collections.Counter)）の存在と用途を確認した。`/3` の文書追従先と実行環境の版は同一とみなさない。

## Structural Seed

形の詳細は既存コードを正とする。実行入口は `python3 -m wordfreq`。インストール済みの console script を前提にしない。

```mermaid
flowchart LR
    FILE[Local UTF-8 file] --> READ[Read text]
    READ --> TOKENS[Extract and casefold]
    TOKENS --> COUNTS[Count and select top pairs]
    COUNTS --> FORMAT[Text or JSON serialization]
    FORMAT --> OUT[stdout]
    READ -->|InputError via CLI| ERR[stderr and failure exit]
```

配備単位はローカルの Python パッケージと一回の CLI 呼出し。サーバー、クラウド、遠隔ストレージ、環境別の外部基盤は不要。テストもローカルに実行する。認証、秘密管理、監視サービスの新設はない。大容量・ストリーミング・メモリ上限の保証はしない（現状は全入力読込み・全語計数・全件ソート）。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-1 入力ファイル | sources、CLI | AD-1、AD-3、AD-4 |
| FR-2 単語頻度・上位結果 | tokenizer、aggregator、CLI | AD-1、AD-2、AD-4 |
| FR-3 テキスト・JSON 出力 | formatters、CLI | AD-1、AD-2、AD-3 |
| RULE-1 casefold、追加 Unicode 正規化なし | tokenizer、aggregator | AD-2 |
| RULE-2 頻度と語による順序 | aggregator、formatters | AD-2 |
| RULE-3 入力失敗時の通知・失敗終了 | sources、CLI | AD-3 |
| 初回範囲と成果指標 | PRD の MVP scope / Success metrics | 既存機能のみ。成功の目安と成果指標による受入判定は範囲外、利用者の成果は未検証、数値未設定 |

## Deferred

- **下位要求で現状を確認する詳細:** 引数の既定値・検証、字句境界・BOM、空結果の具体的な出力表現、テキストと JSON の書式、エラー文言・終了コード。正規化・共通ペア形・順序・通知先の所有は上記で固定し、各部品が別の意味を定めない。詳細は現行コードと `tests/` を根拠に下位で採録し、この文書作成では変更しない。
- **出力失敗の扱い:** stdout 書込み失敗への追加保証を求める時点で CLI の要求として決める。入力失敗の RULE-3 を拡張解釈しない。
- **配布・対応環境と運用詳細:** 配布要求が生じた時点で対応 Python / OS、導入方法、リリース方法、更新方針を決める。現状のローカル実行の確認を対応環境全体の保証にしない。
- **追加の非機能・基盤:** 大容量保証、ストリーミング、GUI、ネットワーク、認証、保存を必要とする範囲変更が承認された時点で本契約を見直す。初回は導入しないため独立した実装判断を残さない。
- **利用者の成果計測:** PRD の OQ-5 に従い今回は受入範囲外。依頼者が再開を求める時点で計測条件と正解基準を定める。機械検査合格や既存テスト成功で成果を実証したとは扱わない。

## Open Questions

今回の文書確定を止める未決・未解消の仮定・過去決定との衝突はない。PRD の回答済み OQ-1〜OQ-5 は再質問しない。
