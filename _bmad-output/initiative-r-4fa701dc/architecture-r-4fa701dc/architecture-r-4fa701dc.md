---
name: wordfreq-word-first
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-401〜FR-405 と RULE-401〜RULE-403 の単語先頭表示
status: final
created: '2026-12-09'
updated: '2026-12-09'
binds: [FR-401, FR-402, FR-403, FR-404, FR-405, RULE-401, RULE-402, RULE-403]
sources:
  - ../prd/prd-r-4fa701dc.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-4fa701dc/specs/word-first-output/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/result-ordering/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/word-frequency-percentage/spec.md
  - ../../../openspec/changes/r-4fa701dc/specs/cli-parser-test-compatibility/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/formatters.py
  - ../../../wordfreq/aggregator.py
  - ../../../tests/test_cli.py
  - ../../../tests/test_formatters.py
  - ../../../pyproject.toml
---

# Architecture Spine — 単語先頭表示

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**を継承する。列順をtextの直列化だけに閉じ込める。既存の選択・表示整列・割合経路は増やさない。これは実装前の整合契約であり、機能実装や人の受入の完了記録ではない。

## Inherited Invariants

親は[製品spine](../../product/architecture-product/architecture-product.md)。以下はread-onlyで継承し、親IDを変更しない。既存text列順の規定には、今回の仕様差分が指定時だけの交換を追加する。親の文字列化責務・共通データ契約を変更しない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 製品spine | CLIのみ配線。葉間依存禁止、formattersが文字列化を所有 |
| AD-2 | 製品spine | 正規化済み語・回数の共通pairs、formatterは順序保存 |
| AD-3 | 製品spine | 入力失敗の通知・終了と正常stdoutの分離 |
| AD-4 | 製品spine | ローカル同期呼出し、入力読取りのみ、永続・外部基盤なし |
| AD-5 | 製品spine | 除外後・全選別/top前総数の別渡し、一引数互換 |
| AD-6 | 製品spine | 共通整数half-up・小数2桁と既存表現 |
| AD-7 | 製品spine | top後の表示整列をCLIのみ所有 |
| AD-8 | 製品spine | 最小回数選別、非破壊・既存検査順 |
| AD-9 | 製品spine | casefold後符号位置数の最小長選別 |
| AD-10 | 製品spine | 値全体casefold完全一致除外・残存全件分母 |
| AD-11 | 製品spine | 最大回数の包含上限・逆転時にも入力取得 |
| AD-12 | 製品spine | 最大長の包含上限・逆転時にも入力取得 |

## Invariants & Rules

```mermaid
flowchart TD
    CLI[CLI: parse and compose] --> SRC[sources: read only]
    CLI --> TOK[tokenizer: extract and normalize]
    CLI --> AGG[aggregator: counts and selection]
    CLI --> FMT[formatters: serialization and shared percent]
    FMT --> TEXT[text: optional column exchange]
    FMT --> JSON[JSON: unchanged]
```

図の矢印は依存許可方向。TEXT/JSONはformatters内の責務で、別の集計経路ではない。

### AD-401 — 列順はtext直列化の引数に限定する

- **Binds:** FR-401、FR-402、FR-403、RULE-401、RULE-403、CLIとformatters。
- **Prevents:** pairsの組順交換、JSONへの引数漏出、文字列後加工、形式別の再集計・再ソート。
- **Rule:** `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str` にだけkeyword-onlyの真偽値を追加する。CLIはtextかつ指定ありの時だけ `word_first=True` を渡す。未指定textと全JSONは既存の呼出し形（割合なしは一引数、ありは `total_count` の別渡し）を維持する。`format_json` の署名・実装に新フラグを追加しない。両形式へ同じ意味・順序のpairsと同じ総数を渡し、それらを変更しない。textは各ペアを直接整形し、Falseなら `回数\t単語\n`、Trueなら `単語\t回数\n`。割合ありは共通helperによる `\t割合%` を第3列に追加する。列名・集計行なし、タブ・末尾改行・正規化語・実回数を維持する。空textは0バイト。JSONは割合有無それぞれで既存の型・キー順・配列順・ASCIIエスケープ・空白・改行を保持する。出力済み文字列の分割・再結合では交換しない。

### AD-402 — 完全名制約とhelp優先順を既存parser内に閉じ込める [ADOPTED]

- **Binds:** FR-401、FR-404、RULE-401、RULE-402、CLIと引数試験。
- **Prevents:** 全オプションの短縮形無効化、argv先走査によるhelp優先順の変化、JSON時の引数検査省略。
- **Rule:** `WordfreqParser` の既存構成を維持し、`--word-first` は `action="store_true"`・既定False。反復は一回と同じで位置引数を消費しない。既存の候補絞り込みの完全名限定集合にこの名前を加え、全体の `allow_abbrev` は無効化しない。値付き指定はparserのaction処理時に拒否し、`true`/`false`/空の診断は差分仕様の `argument --word-first: ignored explicit argument '値'` を含む。短縮形は未認識引数とし、helpなしではstdout空・終了2・入力取得前に通知する。先行helpは値付き指定より優先し、先行値付き指定は後続helpより優先する。短縮形とhelpの併用は両順序でhelp・stderr空・終了0とする。先走り拒否を追加しない。既存短縮形、回数・長さの完全名限定、`--`、既存の解析→top→min-count→min-length→指定max-count→指定max-length→入力の順と入力失敗終了1を維持する。helpは値なし・既定無効・完全名限定・textの2列/割合3列・JSON不変を示し、既存説明を保持する。

### AD-403 — 追加証拠と既存help互換の境界を固定する [ADOPTED]

- **Binds:** FR-405、FR-401〜FR-404、RULE-401〜RULE-403、追加試験と既存回帰。
- **Prevents:** 同一文字列の語と回数による誤合格、JSON構造比較だけでの表現変更見逃し、既存検出器の弱化。
- **Rule:** [word-first-output仕様](../../../openspec/changes/archive/2026-12-10-r-4fa701dc/specs/word-first-output/spec.md)と残る3仕様差分の全シナリオを、固定期待stdout・stderr条件・終了コード・入力取得有無で照合する。formatter単体ではFalse/True・総数None/正整数/空総数0、非破壊と意図的な非頻度順pairsを確認する。CLIでは両形式・割合有無・指定有無・全絞り込みとtop→sortの接続・空・逆転・入力失敗・反復・値付き・短縮形・既存省略形・help両順序を検証する。`apple apple banana`のように語と回数の文字列が異なる入力を使う。丸めは仕様のapple1語/z31語による `3.13%` を固定期待とする。JSONは生文字列でも照合し、追加前の未指定出力を互換基準とする。既存help期待の更新は[試験保守差分](../../../openspec/changes/archive/2026-12-10-r-4fa701dc/specs/cli-parser-test-compatibility/spec.md)の4件だけ。幅20/40/80の3件は既存max-length追加検証を残し、新word-firstブロックだけを比較免除して別途内容検証する。割合help1件は同ブロック除外後の既存 `%` 2個検査を維持し、help全体の `%%` 禁止も残す。既存説明全体比較・必須キー・tracer・変異注入・target対応・証拠検査・他試験・依存を変えず、削除・skip・期待弱化・製品の版別分岐で通さない。実装・検証担当は、試験保守仕様のJUnit境界照合と修正前後の失敗一覧比較を試験コード外の検証記録へ保存し、使用interpreter・コマンド・出力ファイルを明示する。先行保守の証拠を今回の実行結果と混同しない。

## Stack

観測seedであり対応版の保証・新しい版固定ではない。新依存なし、実行時は既存の標準ライブラリのみ。

| Name | Version |
| --- | --- |
| Python（本設計の実測） | 3.14.9 |
| wordfreq（既存宣言） | 0.1.0 |

既存開発依存は版未固定のpytest。本interpreterには未導入であり、本工程で製品試験を実行したとはしない。2026-12-09に[Python 3.14 argparse公式文書](https://docs.python.org/3.14/library/argparse.html)を確認し、store_true・help・省略形の用途を既存コードと照合した。公式文書の表示版3.14.10は実測版と区別する。

## Structural Seed

既存の `python3 -m wordfreq` を起点に、CLIの解析/形式分岐とformat_textを拡張し、formatter単体・CLIの追加試験を置く。CLIが所有する選択済みpairsと割合総数は従来どおり。新設定・共有状態・データ移行なし。

配備・環境・運用は親AD-4を維持する。単一のローカル同期プロセスで読み取り、stdout/stderrへ出力する。サーバー、外部provider、永続DB、ネットワーク、認証・秘密・監視基盤を追加しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-401 単語先頭指定 | CLI、format_text | AD-401、AD-402、親AD-1・AD-2 |
| FR-402 割合との併用 | CLI、formatters | AD-401、親AD-5・AD-6 |
| FR-403 JSON不変 | CLI、format_json | AD-401、AD-403、親AD-2 |
| FR-404 help説明 | parser、help試験 | AD-402、AD-403 |
| FR-405 自動試験 | tests | AD-403 |
| RULE-401 既定無効 | CLI、format_text | AD-401、AD-402 |
| RULE-402 完全名限定と既存短縮形 | WordfreqParser | AD-402 |
| RULE-403 列以外を不変 | CLI、aggregator、formatters | AD-401、AD-403、親AD-2・AD-5〜AD-12 |

## Deferred

- helperの局所変数・追加試験のファイル名や分割はコード所有。署名・共有データ・処理順・シナリオの意味は委譲し直さない。
- 各引数の全具体例・診断条件・固定出力は4仕様差分が正。既存の採用仕様との追加接続であり、未実装という過去記述による省略は認めない。
- 配布・対応OS/Python・CI・リリース方式は配布要求承認時に親Deferredと共に見直す。今回のローカル文書検査で両指定Pythonの試験成功や全環境対応を主張しない。
- 性能・大容量・ストリーミング・出力書込み失敗保証は別要求時に見直す。新しい制限・保証は追加しない。
- 先行の `human_needed`、`unclassified/unresolved/null/flagged`、`unverified/flagged`、low security OPEN2、Nyquist/source-scope/UI hookの保留を継承する。先行文書のpass/completeや本書finalで解除せず、利用者成果の実証・人の承認に変換しない。成果測定の再開は依頼者が求めた時のみ。

## Open Questions

本設計の進行を止める新規未決・未解消仮定・親決定との衝突はない。先行の人確認待ちは維持する。
