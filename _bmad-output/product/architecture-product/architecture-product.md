---
name: wordfreq
type: architecture-spine
purpose: build-substrate
altitude: initiative
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-1〜FR-4 と RULE-1〜RULE-4 の機能間整合
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-1, FR-2, FR-3, FR-4, RULE-1, RULE-2, RULE-3, RULE-4]
sources:
  - ../prd/prd-product.md
  - ../../../README.md
  - ../../../docs/index.md
  - ../../../pyproject.toml
  - ../../../wordfreq/
  - ../../../tests/
  - ../../initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md
  - ../../../openspec/specs/word-frequency-percentage/spec.md
---

# Architecture Spine — wordfreq

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**。既存コードの責務境界を採用する。初回の FR-1〜FR-3 / RULE-1〜RULE-3 を保持し、別依頼 r-bf01ce20 で実装された割合表示 FR-4 / RULE-4 を追加採録する。親 spine はなく、入力一覧の parent_spine は本書自身を指す。追加 feature spine の AD-101・AD-102 は実装根拠として照合し、その番号・本文は変更しない。コード・依存関係・CLI 動作は変更しない。RULE-1〜RULE-3 を変える実装には依頼者の範囲変更判断を要する。README の教材説明ではなく、PRD の「頻出語を確認する道具」を製品目的とする。

下図は依存許可方向。葉同士の相互依存と、葉から CLI への依存は認めない。

```mermaid
flowchart TD
    CLI[__main__ / composition and effects] --> SRC[sources / input acquisition]
    CLI --> TOK[tokenizer / token extraction and casefold]
    CLI --> AGG[aggregator / count, total and ranking]
    CLI --> FMT[formatters / shared percent and serialization]
```

## Invariants & Rules

### AD-1 — 配線と計算責務の単独所有 [ADOPTED]

- **Binds:** FR-1〜FR-4、全モジュール。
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

- **Binds:** FR-1〜FR-4、実行・運用・セキュリティ境界。
- **Prevents:** 前回の集計の混入と、機能ごとに未承認の保存先・外部サービスを要求すること。
- **Rule:** 処理はローカルの単一同期プロセス内で完結し、集計状態の寿命は一回の呼出しに限る。入力は読取りのみとする。永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない。ファイルアクセスは実行ユーザーの OS 権限に従い、独自の認証・認可基盤を追加しない。GUI、標準入力、複数ファイルは初回の経路に加えない。

### AD-5 — 全件総数と上位ペアを分離する [ADOPTED]

- **Binds:** FR-4、RULE-4、CLI・aggregator・両 formatter。
- **Prevents:** 表示対象の回数合計を分母にする誤り、再計数、共通ペアの破壊、形式ごとの配線不一致。
- **Rule:** aggregator が全件 counts の回数総和（空なら0）を所有する。CLI は一度計数した同一 counts から総数と上位 pairs を得て、その間 counts を変更しない。AD-2 の pairs は拡張せず、両 formatter に共通の keyword-only `total_count: int | None = None` として総数を別渡しする。`None` は割合なし、非負整数は割合あり。非空 pairs では総数は正かつ各回数以上で、上位選択に依存しない全件総和でなければならない。CLI が事前条件を保証し、formatter は再取得・再計数しない。空 pairs では総数0でも百分率を計算せず従来の空出力を返す。一引数の formatter 呼出しは維持する。

### AD-6 — 百分率の意味・精度・互換性を共有する [ADOPTED]

- **Binds:** FR-3、FR-4、RULE-4、両 formatter。
- **Prevents:** 形式ごとの丸め差、末尾ゼロ・型の不一致、未指定時の出力変更。
- **Rule:** formatters 内の単一の純粋 helper が、回数 / 全件総数 × 100 を正確な整数演算で小数2桁へ half-up 四捨五入し、ASCII の `整数部.小数2桁` 文字列を生成する。float を介さず、語間の合計を100に補正しない。text は `%` 付き追加列、json は `%` なしの文字列 `percent` として同じ値を使う。`total_count is None` では追加列・項目を作らず、従来の文字列表現・語・回数・順序・エスケープ・改行を維持する。選択方法・具体的書式・期待値は採用済み [OpenSpec](../../../openspec/specs/word-frequency-percentage/spec.md) を正とする。

## Stack

観測 seed。対応バージョンの下限や将来の更新方針を決定する表ではない。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（検証環境、開発用のみ） | 9.2.0 |

実行時は標準ライブラリのみ。既存ビルド宣言は `setuptools>=61` / `setuptools.build_meta`、開発依存の宣言は版未固定の `pytest`。これらの既存宣言を変更・再固定しない。Python の現行公式文書（[型と casefold](https://docs.python.org/3/library/stdtypes.html#str.casefold)、[Counter](https://docs.python.org/3/library/collections.html#collections.Counter)）の存在と用途を確認した。`/3` の文書追従先と実行環境の版は同一とみなさない。

割合追加も依存追加なし。Python 3.14 公式文書の [divmod](https://docs.python.org/3.14/library/functions.html#divmod) と [json](https://docs.python.org/3.14/library/json.html#json.dumps) を再確認し、現行の整数演算・文字列の JSON 化はコードと試験でも照合した。最新版を採用する宣言ではなく、上表は実行環境の観測値である。

## Structural Seed

形の詳細は既存コードを正とする。実行入口は `python3 -m wordfreq`。インストール済みの console script を前提にしない。

```mermaid
flowchart LR
    FILE[Local UTF-8 file] --> READ[Read text]
    READ --> TOKENS[Extract and casefold]
    TOKENS --> COUNTS[Full counts]
    COUNTS --> TOP[Ordered top pairs]
    COUNTS --> TOTAL[Full count sum]
    TOP --> FORMAT[Text or JSON serialization]
    TOTAL -->|CLI only when percent selected| FORMAT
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
| FR-4 任意の割合表示 | aggregator、CLI、formatters | AD-1、AD-2、AD-4、AD-5、AD-6 |
| RULE-1 casefold、追加 Unicode 正規化なし | tokenizer、aggregator | AD-2 |
| RULE-2 頻度と語による順序 | aggregator、formatters | AD-2 |
| RULE-3 入力失敗時の通知・失敗終了 | sources、CLI | AD-3 |
| RULE-4 全件分母・未指定互換 | aggregator、CLI、formatters | AD-5、AD-6 |
| 追加PRD FR-103 ヘルプ・FR-104 試験 | CLI、tests | 採用済み OpenSpec のヘルプ・自動試験要求。下記の受入境界 |
| 初回範囲と成果指標 | PRD の MVP scope / Success metrics | 初回は既存機能のみ、割合は別依頼による追加。成果指標による受入判定は範囲外、利用者成果は未検証、数値未設定 |

実装の整合は `tests/` の総数・両形式・丸め境界・空・未指定の文字列互換性・ヘルプ・失敗経路の試験で確認する。割合の詳細は feature spine AD-101・AD-102 と採用済み OpenSpec を参照する。追加PRDとfeature spineの「追加前」「設計のみ」は来歴であり、現行状態はコードを正とする。英語helpの説明要素は自動試験で確認されているが、明瞭性は `.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md` の本文と UAT に従い人の受入待ちを維持する。文書確定や試験成功を人の受入の代わりにしない。

## Deferred

- **下位で所有する詳細:** 引数の既定値・検証、字句境界・BOM、空出力、書式、エラー文言・終了コード。割合については採用済み OpenSpec と feature spine AD-101・AD-102 が既に固定しており、未決へ戻さない。正規化・共通ペア・順序・通知先・全件分母・共通丸めは上記に従う。他の詳細は現行コードと `tests/` を根拠に下位で採録し、この更新では変更しない。
- **内部の防御と実装手段:** CLI が渡さない不整合な総数への防御は公開 API 要求が生じた時点で決める。通常経路は AD-5 の事前条件に従う。helper の局所変数や試験の配置はコード側に委ねる。
- **出力失敗の扱い:** stdout 書込み失敗への追加保証を求める時点で CLI の要求として決める。入力失敗の RULE-3 を拡張解釈しない。
- **配布・対応環境と運用詳細:** 配布要求が生じた時点で対応 Python / OS、導入方法、リリース方法、更新方針を決める。現状のローカル実行の確認を対応環境全体の保証にしない。
- **追加の非機能・基盤:** 大容量保証、ストリーミング、GUI、ネットワーク、認証、保存を必要とする範囲変更が承認された時点で本契約を見直す。初回は導入しないため独立した実装判断を残さない。
- **利用者の成果計測:** PRD の OQ-5 に従い今回は受入範囲外。依頼者が再開を求める時点で計測条件と正解基準を定める。機械検査合格や既存テスト成功で成果を実証したとは扱わない。

## Open Questions

今回の文書確定を止める未決・未解消の仮定・過去決定との衝突はない。PRD の回答済み OQ-1〜OQ-5、追加PRDの分母・桁数 OQ-101・OQ-102 は再質問しない。英語helpの明瞭性は既存の人の受入待ちであり、新たな設計上の未決や受入済みとは扱わない。
