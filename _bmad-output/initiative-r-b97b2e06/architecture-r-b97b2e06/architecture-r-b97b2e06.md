---
name: wordfreq-word-exclusion
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: 除外語指定 FR-101〜FR-103 と RULE-101〜RULE-103
status: final
created: '2026-12-06'
updated: '2026-12-06'
binds: [FR-101, FR-102, FR-103, RULE-101, RULE-102, RULE-103, AD-1, AD-2, AD-3, AD-4]
sources:
  - ../prd/prd-r-b97b2e06.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md
  - ../../../wordfreq/
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 除外語指定

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を親から継承する。CLI が一つの経路を配線し、除外は純粋な集計変換とする。今回の成果は設計文書であり、以下の追加 API は後続実装の契約であって実装済みではない。

依存許可方向は次のとおり。葉同士および葉から CLI への依存を追加しない。

```mermaid
flowchart TD
    CLI[__main__ / parse and compose] --> SRC[sources / input]
    CLI --> TOK[tokenizer / tokens and exclusion normalization]
    CLI --> AGG[aggregator / count exclude rank]
    CLI --> FMT[formatters / serialize]
```

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。次の番号・規則は読み取り専用で継承し、ローカルな番号に置き換えない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 spine / 配線と計算責務 | CLI のみが配線・副作用を所有し、入力・正規化・集計・整形の単独所有を維持 |
| AD-2 | 親 spine / 集計キーと順位 | casefold キー、追加 Unicode 正規化なし、頻度降順・同数語昇順、共通 `list[tuple[str, int]]`、formatter の再選別禁止 |
| AD-3 | 親 spine / 失敗と出力 | sources の `InputError`、CLI の通知・終了、失敗時に正常 stdout なし |
| AD-4 | 親 spine / 実行と状態 | ローカル単一同期プロセス、一回の呼出し内の状態、入力は読取りのみ、DB・共有キャッシュ・ネットワーク・provider 追加なし |

## Invariants & Rules

### AD-101 — 引数境界を既存 CLI に一本化 [ADOPTED]

- **Binds:** FR-101、FR-102、RULE-103、CLI と help。
- **Prevents:** 独自 argv 解釈や別 parser による繰り返し・省略形・失敗優先順の不一致。
- **Rule:** `build_parser` の既存 argparse に `--exclude` を一値の `append`、既定値 `[]`、表示名 `WORD` として追加する。既存の一意な長いオプション前方一致を維持し、`--e`・`--ex` を受理する。曖昧な省略形は引数エラーとする。解析と既存 `--top >= 1` 検証を入力取得より先に行う。値欠落は stderr・終了2・空 stdout、取得／復号失敗は既存の stderr・終了1・空 stdout を維持する。先頭ハイフンの値は `--exclude=VALUE` で受ける。空白区切りで先頭 `-` の値を受理する範囲は ASCII 数字の整数・小数、すなわち `-(?:[0-9]+|[0-9]*\.[0-9]+)` の全体一致だけとし、CLI 解析器が所有する明示的な判定で Python 版による argparse の負数判定の差を吸収する。独立した argv 書換え経路は作らない。`-word` は値欠落エラー、`-5`・`-0`・`-12`・`-.5`・`-0.5` は受理し、`-1e3`・`-1_000`・`-0x5`・`-inf`・`-1.`・`-５` は空白区切りでは引数エラー、等号形式では受理する。`--exclude in.txt` は値を消費した後の filename 欠落である。help はファイル不要で終了0とし、完全形推奨、一意省略、繰り返し、casefold 完全一致、値の非分割、NFC/NFD 非同一視・結合文字の語境界、ハイフン値の構文と受理／一致の違いを差分仕様どおり説明する。

help の `--exclude` 説明欄に2語を外す例 `--exclude the --exclude a` を1つ載せ、等号形式の例 `--exclude=-word` も載せる。CLI 所有の help formatter は両例を空白位置で折り返してよいが、ハイフン位置を含めトークン内では分割しない。既定の折返し設定任せにしない。help は stderr 空・終了0。既存 `--t`・`--f` は `--exclude` の有無によらず従来の意味で受理する。

### AD-102 — 除外値の正規化を tokenizer が所有

- **Binds:** FR-101、RULE-101、tokenizer と CLI の境界。
- **Prevents:** 指定値の語分割・trim・NFC 化や、CLI と集計層による異なる正規化。
- **Rule:** tokenizer に純粋関数 `normalize_exclusions(values: Iterable[str]) -> frozenset[str]` を置き、各指定値全体を `str.casefold()` した集合を返す。CLI は解析後に一度だけこれを呼び、集合を aggregator に渡す。指定値を `iter_tokens` に通さず、空白除去・語分割・追加 Unicode 正規化を行わない。本文の既存 `iter_tokens` と `\w+` の抽出は変更しない。重複値は集合上で同一となり、空文字・記号・空白を含む値も拒否や分割をせず完全一致だけで照合する。

### AD-103 — 計数後・上位選択前の非破壊除外

- **Binds:** FR-101、RULE-102、RULE-103、aggregator と両出力形式。
- **Prevents:** 上位選択後に除外して枠を失うこと、形式ごとの除外、共有集計の破壊。
- **Rule:** aggregator に純粋関数 `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]` を置く。正規化済みのキーを集合と完全一致で照合し、一致しないキーと元の回数だけを新しい Counter に移す。引数は変更しない。CLI の共通経路は `iter_tokens → count_words → exclude_counts → top_words → formatter` とし、除外を一度だけ行う。除外値なしは空集合で同じ経路を通し、既存の結果・順位・回数を維持する。`top_words` と両 formatter の既存入出力契約は変えない。全語除外は空ペア列となり、text は0バイト、JSON は `[]\n`、stderr は空、終了0とする。

casefold 後に同じになる重複指定と、入力に一致しない除外語は、両形式とも警告・エラーにせず stderr 空・終了0とする。ただし別の入力・引数エラーがある場合は AD-101 のエラー契約に従う。重複は除外結果に影響せず、不一致値だけなら指定なしと同じ結果となる。

### AD-104 — 将来表示機能との接合点だけを固定 [ADOPTED]

- **Binds:** FR-103、RULE-102、将来の `--sort`・`--percent` との条件付き併用。
- **Prevents:** 除外前／上位だけの分母、表示順で上位集合を変えること、未承認オプションの先行実装。
- **Rule:** 今回 `--sort`・`--percent` 自体を追加せず、実行可能性を今回の受入条件にしない。別途導入時、割合の分母は `exclude_counts` が返す全件の出現回数合計であり、`--top` で縮めない。分母0は全語除外・空入力・語を含まない入力など理由によらず空結果（text は0バイト、JSON は `[]\n`、stderr 空、終了0）で、0除算・NaN を生じさせない。表示順の指定は頻度に基づく上位選択後だけに適用する。今回の整数ペアと既存 formatter は変更しない。割合の表示書式・丸め・追加データの受け渡しは割合導入時に親契約との整合を決める。`--sort` の導入も親 AD-2 の固定表示順と整合する親契約の変更・承認を前提とし、本書は親の順序規則を上書きしない。現在は親の順序を維持し、将来機能の導入工程でこの接合条件を解決する。

## Stack

観測 seed。新しい依存や対応バージョンの保証は追加しない。

| Name | Version |
| --- | --- |
| Python（実測環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |

実行時は既存の標準ライブラリのみ。既存 `pyproject.toml` を変更しない。argparse の適合は現物 parser の一時拡張で確認し、[公式 argparse 文書](https://docs.python.org/3/library/argparse.html)と [casefold 文書](https://docs.python.org/3/library/stdtypes.html#str.casefold)の存在・用途を2026-12-06に確認した。`/3` の追従版を実測版と同一視しない。

help の非分割折返しは既存標準ライブラリの [textwrap 公式文書](https://docs.python.org/3/library/textwrap.html)で `break_long_words` と `break_on_hyphens` の既定が真であることを2026-12-06に確認した。標準設定のままでは仕様を保証しないため、CLI の formatter がこの境界を所有する。新たな外部依存は不要。

## Structural Seed

```mermaid
flowchart LR
    FILE[UTF-8 file] --> READ[sources read]
    READ --> TOK[extract and casefold]
    TOK --> COUNT[count all tokens]
    ARGS[exclude values] --> NORM[casefold to frozenset]
    COUNT --> FILTER[exclude matching keys]
    NORM --> FILTER
    FILTER --> TOP[select top pairs]
    TOP --> FMT[text or JSON]
    FMT --> OUT[stdout via CLI]
```

配備・環境・運用は親 AD-4 のローカル実行を継承する。単一パッケージ・単一呼出しのまま、除外集合も集計状態も呼出しごとに新規作成する。設定ファイル・秘密・外部 provider・保存・常駐サービス・監視基盤は不要で追加しない。将来割合の分母は図の FILTER の直後に接続し、TOP の出力から再計算しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 繰り返し除外・空結果 | CLI、tokenizer、aggregator、既存 formatter | AD-101〜AD-103、親 AD-1〜AD-3 |
| FR-102 help | CLI / build_parser | AD-101 |
| FR-103 割合の条件付き併用 | 将来の CLI 配線・割合機能 | AD-104、親 AD-2 |
| RULE-101 casefold と完全一致 | tokenizer、aggregator | AD-102、AD-103、親 AD-2 |
| RULE-102 除外・上位・表示の順序 | CLI、aggregator | AD-103、AD-104 |
| RULE-103 指定なしの互換性 | 共通 CLI 経路・既存 formatter | AD-101、AD-103、親 AD-3 |
| ローカル・状態・入力権限 | 一回の CLI 呼出し | 親 AD-4 |

## Deferred

- **試験配置・細部:** 後続実装で新しい純粋関数の単体試験と CLI subprocess 試験を先に追加する。期待値は `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` を正とし、繰り返し・Unicode/NFD・非分割値・引数の境界・上位の補充・両形式の空結果・指定なし・入力失敗・help を覆う。検査の意味は固定済みなのでファイル名や fixture の選択は下位でよい。
- **将来機能の実装:** `--sort` 導入時に上位後の表示を、`--percent` 導入時に分母・空結果・書式・丸め・受け渡しを再確認する。今回の条件付き契約を実装の予定・完了保証にしない。
- **配布・非機能・出力失敗:** 対応 OS/Python の保証、配布・更新、大容量・ストリーミング、stdout 書込み失敗への追加保証は親 Deferred の再開条件に従う。本機能で新しい環境・セキュリティ・運用基盤を選ばない。
- **利用者成果の計測:** 親 PRD の判断を継承し、今回は成果指標による受入範囲外。設計検査や後続試験の合格を利用者成果の実証にしない。

help 試験は呼出元の環境を引き継ぎ、子プロセスの `COLUMNS` だけを `20`・`40`・`80` に上書きする。各幅で `--exclude` 説明欄の連続空白・改行・字下げを単一空白に正規化し、2語例が1つと等号例が分断なく含まれること、stderr 空・終了0を確認する。負数形は上記の受理／拒否境界と等号形式、重複・不一致語は両形式の無通知正常終了、既存省略形は除外有無を検証する。将来割合は全語除外・空入力・語なしの各分母0も導入時に検証する。

## Open Questions

依頼者の判断を要する未決、未解消の仮定、親決定との衝突はない。割合の分母に関する OQ-101 は回答済みで再質問しない。
