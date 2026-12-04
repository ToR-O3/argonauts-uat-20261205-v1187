# Adversarial review — r-bf01ce20

## Verdict

**要調整：独立実装する CLI／aggregator 間の新規 API に、全 AD を守ったまま接続不能になる余地が1件ある。**

対象は設計文書。実装の不具合や受入試験の失敗を報告するものではない。spine・製品コード・spec は変更していない。

## 適用レンズと根拠

- `_bmad/scripts/resolve_customization.py` の解決結果から、明示指定された `adversarial` のみを選択した。
- 公式の `bmad-review/references/lens-adversarial.md` に従い、欠けている契約を攻撃した。
- 対象：`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`。
- 継承元：`_bmad-output/product/architecture-product/architecture-product.md`。
- 振る舞いの正：`openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md`。
- 現状確認：`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`wordfreq/__main__.py`。新 API はまだ実装されていない。

仕様への参照で既に固定される動作、明白な AD 違反を必要とする反例、単独部品の内部実装差は、境界契約の穴として数えなかった。以下の10経路を検討したが、実在する指摘は1件であり、件数を満たすための欠陥は追加しない。

## 指摘

### ADV-01 — 総数取得 API の名前が部品間契約ではなく内部実装として延期されている

- **lens:** adversarial
- **location:** 対象文書「AD-101」54行、「Structural Seed」84行、「Deferred」113行。現行 `wordfreq/aggregator.py:6–13`、`wordfreq/__main__.py:5,29–30`。
- **trigger_condition:** aggregator と CLI を別々に実装すると、総数取得の意味を共有していても、総数取得関数の名前・公開入口が一致しない実装を両者が選べる。
- **guard_snippet:** aggregator が公開する総数取得関数を、例えば `total_count(counts: Counter[str]) -> int` のように名前・引数・戻り値まで固定し、CLI はその入口を呼ぶと明記する。関数名は例であり、別名の採用も可能。延期できるのは関数本体と局所変数で、別モジュールの呼出し先は延期対象から外す。総数の意味や既存 `top_words` の契約は変えない。
- **potential_consequence:** 統合時に import または属性参照が失敗し、割合表示以前に CLI が起動できない。未指定経路にも import があれば既存利用を巻き込む。

**構成する反例（未実行の設計反例）**

部品 A の aggregator 実装者は次を公開する。

```python
def count_total(counts: Counter[str]) -> int:
    return sum(counts.values())
```

部品 B の CLI 実装者は次を接続先として選ぶ。

```python
from .aggregator import count_words, top_words, total_count

counts = count_words(iter_tokens(text))
total = total_count(counts) if args.percent else None
pairs = top_words(counts, args.top)
output = formatter(pairs, total_count=total)
```

CLI の `formatter` は既存の形式選択で `format_text` または `format_json` を選ぶものとする。両 formatter は AD-101 の署名と AD-102 の helper を実装済みと仮定する。

**全 AD との照合**

| AD | A と B の設計が守っている内容 |
| --- | --- |
| 親 AD-1 | 計数・総数取得・順位は aggregator、配線・I/O・終了は CLI、文字列化は formatters。依存方向も CLI → 葉のみ |
| 親 AD-2 | casefold キーと既存 `list[tuple[str, int]]`、既存順位を維持し、formatter で再集計しない |
| 親 AD-3 | 入力失敗分離の既存設計は変更しない |
| 親 AD-4 | ローカル単一同期呼出し、永続状態なし |
| AD-101 | 両者が意図する総数は同じ全件 counts の値の総和。同一 counts を変更せず選択に使用し、総数を別引数で渡す。総数関数の名前は84・113行で実装側に延期されている |
| AD-102 | 百分率計算・文字列化の責務と入口は変更しない |

部品 B に必要な `total_count` が A に存在しないため、組合せると import が解決できない。これは分母計算の誤りではなく、計算まで到達しない API の不一致である。既存の AD が実際に実行される前の接続失敗であり、正常に実行できた反例だとは主張しない。

**留保**

単一実装者がコード上で両側を同時に合わせれば解消できるため、利用者判断を要する仕様未決ではない。また、文書はこの延期を明記しているため、隠された矛盾でもない。ただし25行の「別々に実装する部品間の契約を固定する」という目的に照らすと、他モジュールから呼ぶ新規関数の名前は内部変数と同列に延期できない。実装担当間で API を別途確定する工程を必須にするなら、その工程と所有者を明記する方法でも閉じられる。

## その他の攻撃経路と棄却根拠

以下は指摘ではなく、追加の穴が成立するかを調べた結果。

| 検討した異なる選択 | 整合しない結果の候補 | 結論・根拠 |
| --- | --- | --- |
| 2. 全件総数／上位だけの総数 | top を変えると百分率が変化 | AD-101 の同じ全件 counts・総和・分母の禁止事項に明確に反するため反例不成立 |
| 3. 総数取得の前後で counts を破壊的に選別 | 分母または順位の変化 | AD-101 の counts 不変条件に反する。現行 `top_words` も元の counts を変更しない |
| 4. 総数を pairs 内へ追加／別のキーワードで渡す | tuple unpack または呼出しの不一致 | AD-101 が両 formatter の `total_count` keyword-only 署名と既存ペア維持を明記しており反例不成立 |
| 5. CLI が未指定時に0、formatter が None を期待 | 既存経路のゼロ除算や割合列追加 | `None` は割合なし・非負整数はあり、および割合指定時だけ総数を渡す規則により禁止済み |
| 6. text が四捨五入、json が float/偶数丸め | 同じ割合の不一致 | AD-102 が単一 helper と整数演算を固定しており禁止済み。helper 自体の局所名は外部境界ではない |
| 7. JSON が数値 percent、text が文字列 percent | 末尾ゼロ消失・型の差 | AD-102 と OpenSpec の json 要求が文字列型・桁数・キー順を固定しており禁止済み |
| 8. 空結果時に0除算、JSONを空文字列にする | 空入力だけ形式不一致 | AD-101 が百分率計算を禁止し、AD-102 が参照する OpenSpec が text 空文字列／json `[]\n` を固定しており禁止済み |
| 9. CLI と別部品がそれぞれ百分率状態を所有 | 呼出しをまたぐ状態混入・別判定 | 親 AD-4 が一呼出しの状態に限定し、AD-101 の引数と AD-102 の純粋 helper が通常経路を固定する。依存方向違反や共有キャッシュなしで具体的な不整合例を構成できなかった |
| 10. argparse の略記・等号値・help 順序を別解釈 | 実装方式ごとの終了動作差 | Consistency Conventions が OpenSpec を採用し、spec が左右順を含めた終了結果を固定している。異なる結果は仕様違反であり全契約準拠の反例ではない |

## 境界と検証の結論

- 確認できた穴は総数取得の公開 API の固定不足のみ。分母、丸め、formatter 間の表現、状態所有には追加の具体的な穴を確認できなかった。
- CLI が誤った総数を渡す、formatter が勝手にソートする、といった既存 AD 違反を「AD を守れる反例」として扱わない。
- 不正な内部引数に対する防御は114行で明示的に延期されている。CLI が通常経路の事前条件を満たす限り、今回の欠陥には数えない。
- 設計のみのレビューであり、製品の機能試験・改変・反例コードの統合実行は行っていない。根拠は解決済みレンズ、対象・親・spec・既存コードの読取りである。
