---
name: wordfreq-result-ordering
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-101〜FR-105、上位選択後の表示順
status: final
created: '2026-12-05'
updated: '2026-12-05'
binds: [FR-101, FR-102, FR-103, FR-104, FR-105]
sources:
  - ../prd/prd-r-eb5d076e.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-eb5d076e/specs/result-ordering/spec.md
  - ../../../wordfreq/__main__.py
  - ../../../wordfreq/aggregator.py
  - ../../../wordfreq/formatters.py
  - ../../../tests/test_cli.py
  - ../../../pyproject.toml
---

# Architecture Spine — 結果表示順

## Design Paradigm

親の **Pipes-and-filters + functional core / imperative shell** を継承する。変更対象は CLI の表示順選択とヘルプ、対応する試験のみ。追加の人向け文書は作らない。

**承認済みの限定改訂:** `.argonauts-line/answers.json` の Q-1=1 と注記により、親 AD-2 の formatter 入力順の条項を、この feature の `--sort word` に限り精緻化する。頻度上位選択後、CLI が選択済みペアを単語順にして formatter へ渡す。既定/count の順序、上位選択、正規化、語と回数、共通ペア形、formatter の非ソート契約は変更しない。親文書そのものは読取り専用とし、本書が承認済みの限定差分を記録する。その他の親規則は引き続き拘束する。

## Inherited Invariants

出典は `../../product/architecture-product/architecture-product.md`。親文書は読取り専用とし、ID を振り直さない。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 配線と計算責務の単独所有 | CLI が配線し、sources/tokenizer/aggregator/formatters の葉同士を依存させない |
| AD-2 | 集計キーと順位の共通契約 | casefold キー、頻度上位選択、共通 `list[tuple[str, int]]`、formatter 非ソートを維持。既定/count は頻度順のまま。word 時の formatter 入力順のみ Q-1 で承認された AD-101 の限定改訂を適用 |
| AD-3 | 入力失敗と正常出力の分離 | 入力失敗時は正常結果なし。通知・終了の所有は CLI |
| AD-4 | ローカル実行単位と状態の寿命 | 一回のローカル同期実行、入力読取りのみ、永続化・ネットワークなし |

## Invariants & Rules

### AD-101 — 上位選択と表示順の単独所有

- **Binds:** FR-101、FR-102、FR-103、CLI と両 formatter。
- **Prevents:** 辞書順から上位語を選ぶ実装、形式ごとの別ソート、語や回数の変化。
- **Rule:** aggregator の既存 `top_words(count_words(iter_tokens(text)), args.top)` による頻度降順・同頻度なら正規化語の Unicode 符号位置昇順の選択を維持する。CLI はその選択済みペア列に対し、形式分岐より前の一か所だけで表示順を決める。省略と `count` は列の順序を維持する。`word` のときだけ、選択済みペアのみを語の Unicode 符号位置昇順にした新しい列を作る。再正規化・再集計・追加の件数制限・ロケール照合はしない。両 formatter は同じ表示用ペア列を受け取り、既存書式のまま順序を保存する。選択用 API に表示順を渡さず、formatter にも sort 引数を追加しない。空リストは空のまま扱う。

依存許可方向は親と同じ。表示順処理は CLI 内に置き、新モジュール・葉間依存を作らない。

```mermaid
flowchart TD
    CLI[CLI: parse and compose and presentation order] --> SRC[sources]
    CLI --> TOK[tokenizer]
    CLI --> AGG[aggregator: count and select]
    CLI --> FMT[formatters: serialize ordered pairs]
```

### AD-102 — 引数と失敗順序は既存 CLI で一元化

- **Binds:** FR-104、FR-105、`build_parser` と `main`。
- **Prevents:** 独自の引数事前走査によるヘルプ優先順位の変化、入力取得後の引数検査、書式ごとの異なる既定値。
- **Rule:** `build_parser` の argparse に `--sort` を `choices=["count", "word"]`、`default="count"`、通常の単一値 store として追加する。既存 `parse_args` と省略形許可を維持する。全指定値を解析時に検証し、有効な重複は最後を採用する。解析成功→既存の `top < 1` 検査→入力取得の順を維持する。等号形式・値欠落・前方省略・help と型/選択肢エラーの順序は `result-ordering/spec.md` の契約に従い argparse に任せ、独自の先読みやエラー集約をしない。引数エラーは stderr/終了2、help は stdout/終了0 で入力未取得。入力失敗は既存の stderr/終了1・stdout 空を維持する。ヘルプには許容値、既定 count、両順序の意味、既定10件を選択後に並べ替える関係、Unicode 符号位置順でロケール照合ではない点を含める。

## Structural Seed

既存 `wordfreq` 0.1.0 と標準ライブラリの argparse のみを利用し、依存・ビルド宣言を変更しない。バージョン採用の新判断はない。既存 API と試験を実読し、[公式 argparse 文書](https://docs.python.org/3/library/argparse.html)で機能の実在と用途を確認した。文書の追従版を対応 Python の保証にしない。

```mermaid
flowchart LR
    PARSE[CLI argument validation] --> READ[Read and tokenize]
    READ --> TOP[Count and select frequency top N]
    TOP --> ORDER[CLI: count unchanged / word ascending]
    ORDER --> TEXT[format_text]
    ORDER --> JSON[format_json]
    TEXT --> OUT[CLI stdout]
    JSON --> OUT
```

配備・環境・運用・セキュリティは親 AD-4 のローカル単一プロセスを維持する。外部 provider、サーバー、保存先、移行、認証、秘密管理、監視基盤を追加しない。集計状態は一回の呼出し内のみ。性能・対応環境保証を新設しない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-101 既定/count の互換性 | CLI、既存 formatter | AD-101、親 AD-2 |
| FR-102 単語順・両出力形式・空結果 | CLI の選択後処理、formatter は順序保存 | AD-101 |
| FR-103 top と表示順の分離 | 既存 aggregator + CLI | AD-101、親 AD-1、AD-2 |
| FR-104 ヘルプ | build_parser | AD-102 |
| FR-105 不正値と境界引数 | build_parser/main | AD-102、親 AD-3 |
| 入力失敗・ローカル状態 | 既存 sources と CLI | 親 AD-3、AD-4 |

## Deferred

- **実装・試験の局所詳細:** 関数内の変数名、ヘルプ文章の折返し、試験ファイルの分割は実装者が決める。意味・責務・ペア形・順序は上記で固定済み。受入ケースは既存 `tests/test_cli.py` と `result-ordering/spec.md` を根拠に追加し、両形式、選択境界、既定10件、非 ASCII、空、入力失敗、引数優先順、既存回帰を検証する。
- **配布・環境・容量:** 新しい配布や容量保証の要求が出た時点で親の Deferred とともに扱う。今回はローカル CLI の既存境界から出ない。
- **成果計測・追加機能:** PRD の Non-goals と Success metrics に従い、逆順・ロケール順・入力方式追加・利用者成果の数値測定は対象外。別依頼時に再検討する。

## Open Questions

未決・未解消の仮定・既存決定との未解消の衝突はない。Q-1 は依頼者の明示回答で解決済み。親 AD-2 との差分は冒頭と AD-101 に記録した承認済みの限定改訂だけであり、親の他条項を弱めない。以後の別機能へ一般化しない。
