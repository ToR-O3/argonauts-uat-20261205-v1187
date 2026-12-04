# 公式 finalize_reviewers lens2 — 敵対的整合レビュー

## Verdict

**PASS — 今回の既存機能・コード変更なしの範囲では、受理すべき整合性の穴は確認できない。** Critical / High / Medium の指摘なし。以下の3件は攻撃候補を具体化した結果であり、brownfield の既存契約または AD 自体で排除されるため、修正要求には数えない。件数のために新しい AD を要求しない。

## 対象・判定方法

- 対象: `_bmad-output/product/architecture-product/architecture-product.md`。
- 公式 lens2: “Attack the spine as an adversary: construct two units one level down that each obey every AD to the letter yet still build incompatibly — clashing shared-data shapes, two owners of one entity, conflicting state-mutation paths. Every pair you find is a hole to close with a new or tightened AD.”
- initiative の一段下を FR-1 入力、FR-2 集計、FR-3 出力の各機能として攻撃した。CLI はそれらの配線の所有者として扱う。
- 「AD の文章だけなら選べる」ことと、「既存コードを正とし、コード・依存・CLI 動作を変えない今回の契約でも選べる」ことを区別した。後者まで満たす非互換実装ペアのみを本当の穴とする。
- 全4 AD、Structural Seed、Deferred を読んだうえで `wordfreq/` の関係する実装と `tests/` の全6ファイルを照合した。別レビュアーのレビュー結果は根拠として使っていない。

## 上位の攻撃候補と判定

### A1 — 共有データ形: 集計結果と JSON の受渡し

**重大度: 低（非指摘、AD-2 によって排除済み）**

**独立した2機能の衝突案**

- FR-2 側実装 A: `top_words(...)` が `[("apple", 2), ("zoo", 1)]` を返す。
- FR-3 側実装 B: formatter が `[{"word": "apple", "count": 2}, ...]` を入力として期待し、`item["word"]` で読む。
- 接続すると B は tuple に文字列キーでアクセスして失敗する。同様に `[(2, "apple")]` を期待する count-first の実装でも衝突する。

**AD 充足の精査**

A は AD-1〜4 に適合し得る。しかし B は AD-2（49行）の `list[tuple[str, int]]`、順番が「語、正の出現回数」という契約に違反する。表示上の count-first と内部形を取り違えても、両方が AD 準拠するペアにはならない。

**brownfield の根拠**

- `wordfreq/aggregator.py:11-13`: 実際の出力はソート済み tuple のリスト。
- `wordfreq/formatters.py:5-13`: 両 formatter とも `(word, count)` を読み、JSON の dict 化は formatter 内部でだけ行う。
- `wordfreq/__main__.py:29-30`: 同一の `pairs` を選択された formatter に渡す。
- `tests/test_formatters.py:7-28`: 入力形、出力順序、大整数、入力保持を確認。

**処置**: 無視。新しい共有 DTO や JSON スキーマ AD を足す必要はない。JSON の外部書式の詳細は105行のとおり現行コード・テストから下位要求に採録すればよい。

### A2 — 状態変更: formatter が共有リストを消費する場合

**重大度: 低（非指摘、現行実装・テストで確定済み）**

**独立した2機能の衝突案**

- FR-3 側実装 A: `while pairs: word, count = pairs.pop(0)` で取り出して、元の順序どおりに正しい文字列を返す。
- FR-2 / 配線側実装 B: 集計結果リストを自身の結果として保持し、formatter 呼出し後も同じリストの語と件数を参照する。
- A の処理後に B の保持値が `[]` になる。A は再計数・再ソートせず、呼出しをまたぐ状態も持たないため、AD-2 / AD-4 の文面だけでは入力破壊を明記して排除できない。functional core の名称だけを根拠に禁止済みとは断定しない。

**AD 充足の精査と棄却理由**

これは AD だけを切り離すと成立する変異所有の攻撃である。しかし今回の基準では、A は「コードを変更しない」（25行）および「形の詳細は既存コードを正とする」（77行）を満たせない。現行 formatter は非破壊であり、テストも明示的にそれを拘束する。また現在の CLI は片方の formatter を一度だけ呼び、二形式への逐次出力経路は持たない。逐次呼出しを現在の製品機能として要求することもできない。

**brownfield の根拠**

- `wordfreq/formatters.py:7,12-13`: 入力を走査し、新しい文字列・別の items を生成するだけで、`pairs` を変更しない。
- `tests/test_formatters.py:11-13,21-28`: 両 formatter の呼出し後に入力リストが不変であることを assert。
- `wordfreq/aggregator.py:13` と `tests/test_aggregator.py:20-23`: ランキング処理も新規リストを生成し、元 Counter を保持する。
- `wordfreq/__main__.py:29-31`: 共有値は一回の配線内で作られ、選択した一形式だけに渡される。

**処置**: 今回は変更不要。将来コード変更を許す再設計で元コード・テストへの拘束を外すなら、「aggregator / formatter は受け取った Counter / pairs を変更しない」を AD-2 に明示する再検討余地はある。現時点のブロッカーや未解決事項にはしない。

### A3 — 所有者と下位詳細: 語境界・上位件数・出力表現を別々に決める場合

**重大度: 低（非指摘、所有分離と brownfield の参照先で確定済み）**

**独立した2機能の衝突案**

- FR-2 側実装 A: `r"[^\W\d_]+"` を使って英字等だけを抽出し casefold する。入力 `snake_case abc123 _ 123` の集計キーを `snake`, `case`, `abc` とする。
- FR-3 / CLI 側実装 B: 現行の Unicode `r"\w+"` による `snake_case`, `abc123`, `_`, `123` の4キーを表示対象とし、既定上位10件、text の空結果 `""`、JSON の空結果 `"[]\n"` を前提にする。
- A と B は語の意味について一致せず、同じ入力の結果・下位受入条件が衝突する。AD-2 の casefold と順位だけなら A の抽出も実現可能だが、そのことだけでは今回の穴とはいえない。

**AD 充足の精査と棄却理由**

語の抽出は AD-1（43行）で tokenizer が単独所有し、formatter が分割し直す案なら即 AD-1 / AD-2 違反となる。A のように tokenizer 自体を差し替える案も、現行コードを正とする77行と詳細の採録元を指定する105行、および変更禁止条件に反する。したがって既存の語境界・既定値・空出力が文書本文に展開されていないことを、独立した再決定権と扱えない。

**brownfield の根拠**

- `wordfreq/tokenizer.py:6-18`: 既定抽出と casefold の所有者が一つに固定されている。
- `tests/test_tokenizer.py:15-38`: 句読点、underscore、数字、日本語の最大連続列を明示。
- `wordfreq/__main__.py:11-23`: 上位件数と形式選択・検証は CLI 所有。
- `tests/test_cli.py:22-59,137-149`: 既定上位10件、上位指定、両形式、空結果を確認。
- `wordfreq/formatters.py:5-13`: 空結果や外部表現も既存コードで確定し、formatter に独自の語抽出経路はない。

**処置**: Deferred のままで妥当。全ての境界条件を initiative の新規 AD として複製しない。

## その他の攻撃の照合

- **二重の例外所有**: FR-1 が独自 `InputError` を作り、CLI が別クラスを捕捉する案は、現行 `wordfreq/__main__.py:7,24-28` が `sources.InputError` を直接 import することで排除済み。`sources.py:5-6,17-22` が例外化を所有し、CLI が通知と終了を所有する。例外定義を重複させる必要も自由もない。
- **遅延読込みで正常結果の後に失敗**: sources が文字列ではなく後で読み込む generator を返す案は AD-3 の「UTF-8 の文字列として取得」に違反する。現行 `sources.py:19-22` は全文を読んでから返す。CLI の try より後に読込みを移す経路はない。
- **前回結果の混入・別保存先**: グローバル Counter の使い回し、永続キャッシュ、ファイル追記は AD-4 に違反。入力を変更する案も AD-4 違反。初回の一回呼出しに状態を限定しており、削除や更新を競合させる永続 entity は存在しない。
- **同率順位を formatter が変更**: 頻度のみの安定ソートやロケール順への並べ替えは AD-2 に違反する。Unicode 符号位置順が固定され、formatter の再ソートも禁止済み。
- **出力書込み失敗・大容量ストリーミング**: 明示的に保証対象外であり、今回の隠れた共有状態の要件として持ち込まない。

## 実行による確認

以下を実行した。既存コード・テスト・依存宣言は編集していない。

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_aggregator.py tests/test_formatters.py tests/test_tokenizer.py tests/test_sources.py tests/test_sources_boundary.py tests/test_cli.py
...........................................                              [100%]
43 passed in 2.42s
```

この成功は検査した既存契約の裏付けであり、成果指標や利用者の成果を実証するものではない。補助的な `python3 -c` による照合は環境の承認ポリシーで実行前に拒否されたため、その出力を根拠にはせず、上記の既存テストで実行確認した。

## 最終処置

spine / コード / tests / 依存には変更要求なし。今回の変更は本レビュー文書の新規作成のみ。AD-2 の非破壊性の明文化は、将来の再実装を今回と別に認める場合の任意の改善であり、現行の文書確定条件にはしない。
