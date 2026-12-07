---
name: wordfreq-max-count
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: pipes-and-filters with functional core / imperative shell
scope: 最大出現回数 FR-201〜FR-203 / RULE-201〜RULE-206
status: final
created: '2026-12-08'
updated: '2026-12-08'
binds: [FR-201, FR-202, FR-203, RULE-201, RULE-202, RULE-203, RULE-204, RULE-205, RULE-206]
sources:
  - ../prd/prd-r-6b75f5a5.md
  - ../../product/architecture-product/architecture-product.md
  - ../../../openspec/changes/r-6b75f5a5/specs/maximum-word-count/spec.md
  - ../../../wordfreq/
  - ../../../tests/
  - ../../../pyproject.toml
---

# Architecture Spine — 最大出現回数

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell** を継承する。CLI が配線・検証・副作用を所有し、aggregator が非破壊の上限選別を所有する。親の回数選別段階に今回の上限を追加する。親本文・既存API・既存オプションの意味は変更しない。本書は実装前の契約であり、実装済み・受入済みを意味しない。

```mermaid
flowchart TD
    CLI[__main__: validation and composition] --> SRC[sources: file acquisition]
    CLI --> TOK[tokenizer: extraction and casefold]
    CLI --> AGG[aggregator: counting and pure filters]
    CLI --> FMT[formatters: serialization]
```

依存許可は上図のみ。葉同士・葉から CLI への依存は追加しない。

## Inherited Invariants

親は `_bmad-output/product/architecture-product/architecture-product.md`。以下は読み取り専用で継承し、同じ番号で参照する。

| Inherited | From parent | Binds here |
| --- | --- | --- |
| AD-1 | 親 Invariants & Rules | CLI配線、各モジュールの責務と依存方向 |
| AD-2 | 同上 | casefoldキー、共通pairs、頻度top順位、両形式の同一性 |
| AD-3 | 同上 | 入力失敗と正常出力の分離、終了の単独所有 |
| AD-4 | 同上 | ローカル同期・一呼出し状態・入力読取専用・外部基盤なし |
| AD-5 | 同上 | 除外後かつ選別前の総数とpairsの分離、元計数の保持 |
| AD-6 | 同上 | 共通の整数half-up、割合なしの出力互換 |
| AD-7 | 同上 | 頻度top後のCLI表示整列のみ |
| AD-8 | 同上 | 包含下限・非破壊の最小回数選別 |
| AD-9 | 同上 | 正規化後の符号位置長による非破壊選別 |
| AD-10 | 同上 | 値全体casefold完全一致除外、除外後の分母 |

今回PRDの Change boundary による上限追加だけを適用する。親の「両下限/top前」の分母には最大回数選別前も含める。古い下位文書の sort/percent 未導入・短縮形受理の記述を復活させない。既存の人確認待ち・未検証flagは持ち越し、本書の final や後続試験合格で解除しない。

## Invariants & Rules

### AD-201 — 上限選別のAPIと非破壊性

- **Binds:** FR-201、RULE-201、RULE-202、RULE-204、CLI・aggregator。
- **Prevents:** 部品ごとの上限未指定の意味の相違、元Counterの変更、正規化前の選別、残存回数の書換え。
- **Rule:** aggregator に純粋関数 `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]` を置く。入力は正規化・合算済みの正の回数を持つCounter。`None` は有限上限なしで全項目をコピーし、それ以外はCLI検証済みの1以上の整数として `count <= maximum` の項目だけを新Counterに残す。入力Counterと実回数を変更せず、再抽出・再正規化しない。空入力は新しい空Counter。既存の `filter_min_count`・`filter_by_length`・`top_words` の公開契約は変えない。

### AD-202 — 一度の計数と選別前分母の共通経路 [ADOPTED]

- **Binds:** FR-201、RULE-201、RULE-202、RULE-204〜RULE-206、CLI・aggregator・両formatter。
- **Prevents:** top後の上限除外、上限で割合の分母を減らすこと、形式別選別、上下限逆転の誤エラー化。
- **Rule:** CLI は下図の順に一度だけ接続する。指定語除外後の同一Counterから割合指定時だけ総数を取得し、別Counterによる最小回数→最大回数→最小長の選別を経て、頻度top→表示整列→共通formatterへ進む。上限省略も `None` で同経路を通す。上限が下限より小さくても補正・組合せエラーにせず、有効な入力を読んだうえで正常な空結果にする。候補不足を条件外の語で補わない。両形式は同じ `list[tuple[str, int]]` と別渡しの `total_count` を使用し、formatterに上限引数・再選別を追加しない。空ではtext 0バイト・JSON `[]\n`、stderr空・終了0、割合計算なし。入力取得・復号失敗はstdout空・stderr通知・終了1を維持する。

```mermaid
flowchart LR
    INPUT[File read] --> TOK[Extract and casefold]
    TOK --> COUNT[Count once]
    COUNT --> EX[Exclude exact keys]
    EX --> MIN[Minimum count]
    MIN --> MAX[Maximum count or None]
    MAX --> LEN[Minimum length]
    LEN --> TOP[Frequency top]
    TOP --> SORT[CLI display order]
    SORT --> FMT[Text or JSON]
    EX -->|only percent enabled| TOTAL[Full remaining total]
    TOTAL --> FMT
    FMT --> OUT[stdout]
```

### AD-203 — 引数境界・検査順序・通知の単独所有 [ADOPTED]

- **Binds:** FR-201、FR-202、RULE-202、RULE-203、CLI。
- **Prevents:** パーサと計算層の別々の下限判定、重複値の独自救済、既存短縮形破壊、桁数超過の原因不明な通知。
- **Rule:** CLIだけが `--max-count N` を解析・検証する。完全名（等号形式も含む）のみ受理し、`--max`・`--max-c` 等の前方一致を拒否する。既存の完全名限定・他オプションの短縮形と除外値解釈は保持し、全体の省略形無効化は行わない。NはASCIIの `[0-9]+|-[0-9]+` 全体一致だけとし、先頭ゼロを許し、plus・空白・非ASCII数字・下線を拒否する。各重複値で表記・整数変換を検査し、全て成功した場合のみ最後の値の1以上を検査する。途中の解析失敗は救済しない。表記不正・欠落・整数変換桁数超過などの解析を先に完了し、次に `top`→`min-count`→`min-length`→指定時の `max-count` の下限を検査し、その後だけ入力を読む。最初の1件をstderrへ通知、stdout空・終了2とする。正負とも整数変換の桁数超過は範囲検査より先に対象オプションと桁数超過の原因を示す。製品固有の上限や実行環境の桁数制限解除は導入せず、既存min-countの契約も維持する。省略値は `None`、有限上限なし。入力不要のhelpはstdout・終了0・stderr空で、`--max-count N`、整数1以上、N超過語を除き一致語を残す意味、上限なしと `default: none` を示す。詳細シナリオは差分仕様を正とする。

### AD-204 — 純粋契約と公開CLI契約の試験境界 [ADOPTED]

- **Binds:** FR-203、FR-201、FR-202、RULE-201〜RULE-206、tests。
- **Prevents:** CLIとhelperの担当間で境界・非破壊性・既存互換の検査が落ちること、出力の存在だけの合格。
- **Rule:** aggregator単体試験でAD-201の包含境界・合算済みキー・Noneの全件コピー・入力不変・空を検査する。CLI subprocess試験では差分仕様の全シナリオを追跡し、両形式の具体的な語・回数・順序・割合文字列・改行とstderr/終了コードを照合する。上限一致/超過・casefold合算・省略互換・上下限逆転・除外/長さ・top前選別・top後sort・除外後かつ全選別前分母・空/全除外・入力失敗を含む。完全名、表記、先頭ゼロ、大きな有効整数、重複、途中解析失敗、0/負数、正負の桁数超過、複合エラー優先順、helpの上限なしも検査する。桁数超過試験は有限の実行環境上限を前提に実値を取得して構成し、製品側で解除しない。既存試験を併走し、上限省略時の既存stdout/stderr/終了コードを追加help/usage以外維持する。試験合格を人の受入・利用者成果の実証としない。

## Stack

観測seedであり対応環境・最新版採用の宣言ではない。依存追加なし。

| Name | Version |
| --- | --- |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（開発用検証環境） | 9.2.0 |

2026-12-08にコマンドとpyprojectで照合。既存の `setuptools>=61` / `setuptools.build_meta` と版未固定pytest宣言は変更しない。Python 3.14公式の [argparse](https://docs.python.org/3.14/library/argparse.html) と [Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter) の存在・用途を確認した。取得時の公式文書は3.14.10であり、実環境3.14.9とは区別する。

## Structural Seed

既存入口は `python3 -m wordfreq`。変更候補は `wordfreq/aggregator.py`、`wordfreq/__main__.py`、対応する既存tests。tokenizer・sources・formattersの再設計は不要。詳細構造はコードが所有する。配備・実行は親AD-4のローカル単一同期プロセスのみで、クラウド・DB・共有キャッシュ・ネットワーク・新規認証・秘密・監視基盤を導入しない。入力はOS権限下の読取りのみ。新たな運用状態・環境別providerはない。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-201 / RULE-201 包含上限・合算後判定 | aggregator、CLI | AD-201、AD-202、親AD-2 |
| RULE-202 上限省略互換 | CLI、aggregator、tests | AD-201〜AD-204 |
| RULE-203 引数・エラー・上限なし | CLI、tests | AD-203、AD-204 |
| RULE-204 上下限・指定語・長さ | CLI、aggregator | AD-201、AD-202、親AD-8〜AD-10 |
| RULE-205 top前選別・選択後sort | CLI、aggregator | AD-202、親AD-2、親AD-7 |
| RULE-206 割合分母と既存丸め | CLI、aggregator、formatters | AD-202、親AD-5、親AD-6 |
| FR-202 ヘルプ | CLI、tests | AD-203、AD-204 |
| FR-203 自動試験と既存回帰 | tests | AD-204、差分仕様全シナリオ |

## Deferred

- **局所実装・試験分割:** helper内部の変数、parser内部のhook配置、試験名と配置は実装時に決める。API・None・非破壊性・エラー順序・文法・両形式と分母の意味は上記で固定済み。
- **配布・対応環境・性能:** 新しい配布要求や大容量保証が承認された時点で見直す。現行の全入力読込み・全語計数・全件ソートを変えず、ローカル確認を他OS/Python版の保証にしない。
- **追加機能・運用:** 最大長、第三のsort、正規化変更、外部入力/永続化は別要求時に親と再検討する。今回の下位単位が独自導入してよい選択肢ではない。
- **出力書込み失敗・内部防御:** 親の範囲外保証を追加しない。CLIが渡さない不正なhelper入力の防御は公開API要求が生じた時点で決める。
- **人の受入・成果:** 先行工程の人確認待ちと未検証を保持し、help/エラーの理解や利用者成果を設計確定・試験成功で承認済みにしない。後続の依頼者確認で扱う。

## Open Questions

新規の製品方針に関する仮定・依頼者判断待ち・過去決定との未解消の衝突はない。先行受入待ちは新しい設計上の未決へ戻さない。
