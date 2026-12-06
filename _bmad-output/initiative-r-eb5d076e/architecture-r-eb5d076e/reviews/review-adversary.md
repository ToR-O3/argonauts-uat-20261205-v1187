# 独立 adversary review — 結果表示順

## Verdict

**PASS — findings 0件。** 全 AD と参照先の既存契約を守りながら互換性が壊れる二つの実装を探索したが、成立する反例は得られなかった。具体的に検証した二候補は、いずれも明示された AD 違反であり、設計の穴として報告しない。

Q-1=1 と回答 notes を確認した。従来レビューに残っていた Q-101 未承認という留保は現状には該当しない。子 spine は29行・38行・102行で承認済みの限定改訂を記録し、親を読取り専用としている。この判定は文書レビューであり、機能実装の完成・受入合格の宣言ではない。

## 対象・方法

公式 `bmad-review` の adversarial レンズを単独で適用した。customization 解決は成功し、追加の standing directive はなかった。他レンズの結果は参照していない。

対象は `../architecture-r-eb5d076e.md` 全文。突合した資料は feature PRD、`openspec/changes/r-eb5d076e/specs/result-ordering/spec.md`、親 architecture、`.argonauts-line/answers.json`、`wordfreq/__main__.py`、`wordfreq/formatters.py`、`tests/test_cli.py`。aggregator/tokenizer の既存公開関数は実行プローブでも使用した。

共有データ形、責務所有者、変更許可経路、引数解析と失敗の状態遷移から反例を探索した。明文違反、参照先の既存契約を無視する変更、明示的な非対象保証は findings から除外した。件数を満たすための推測・改善提案は追加しない。

## Findings

```json
[]
```

## 具体的な二実装候補と棄却根拠

### 候補 A — 表示用ペアを generator にする

- **実装案:** 上位選択と単語順整列は正しく行うが、formatter へ `(pair for pair in ordered)` を渡す。一方の formatter が消費した後、同じ値を別 formatter に渡すと空になる。
- **実行観測:** 入力 `zebra zebra zebra beta beta alpha` の上位2件は `[("zebra",3),("beta",2)]`、word 表示列は `[("beta",2),("zebra",3)]`。generator を text formatter で消費すると `2\tbeta\n3\tzebra\n`、続いて同じ generator を JSON formatter に渡すと `[]\n` となった。
- **棄却根拠:** 親 AD-2 の共通値 `list[tuple[str, int]]` は、子29行の共通ペア形維持と38行の継承表により存続する。AD-101（48行）は新しい表示列を作り、両 formatter が同じ語・回数・順序を保存すると定める。generator は既に型契約に違反するため、全 AD 準拠の反例ではない。
- **限定:** 現行 CLI は一回の呼出しで一方の formatter だけを実行する。二重消費は候補の危険性を示す部品プローブであり、現行 CLI のバグという主張ではない。

### 候補 B — argparse の前方省略を無効化する

- **実装案:** 通常の単一値 store、`choices=["count", "word"]`、`default="count"` を守りつつ `allow_abbrev=False` にする。完全名は動くが `--so word` が拒否される。
- **実行観測:** 現行 `build_parser()` に指定の sort 引数をメモリ上で追加した parser は `missing --so word` を受理し、sort は word となった。同じ parser で `allow_abbrev=False` とすると終了2となった。parser 単体の観測であり、ファイルは取得していない。
- **棄却根拠:** AD-102（64行）は既存 `parse_args` と省略形許可の維持を明記する。spec 123〜138行も前方省略と `--so word` の受理を要求する。argparse を使うという条件だけでは準拠にならず、この変更は AD-102 違反である。

**結論:** 二候補とも互換性を破る仕組みは具体化できたが、「全 AD 準拠」という前提を満たさない。設計欠陥としては不採用。

## 境界別の反例探索

| 検査面 | 想定した破綻 | 既存の拘束・判定 |
| --- | --- | --- |
| 共通コンテナ | generator・辞書へ置換 | 親 AD-2 と子29・38行がリスト／タプル形を維持。候補Aとして棄却。 |
| ペアの意味 | `(count, word)` や初出綴りを渡す | 親 AD-2 が語・正の回数・casefold 後の表示語を固定。 |
| 上位選択 | 全語を単語順にしてから制限 | AD-101 が既存の選択式と選択済みペアのみの整列を固定。 |
| 同頻度境界 | 出現順やロケール順で選択 | AD-101 と親 AD-2 が Unicode 符号位置順を固定。 |
| 正規化 | CLI で NFC 等を追加 | AD-101 と親 AD-2 の追加正規化禁止に違反。 |
| 表示順所有 | formatter ごとにソート | AD-101 の CLI・形式分岐前・一か所という所有規則に違反。 |
| 選択 API | aggregator に sort 引数を追加 | AD-101 が明示禁止。 |
| count と列の同一性 | 同順のコピーに置換 | 値・形・順序は等しく、意味上の非互換は生じない。word の in-place sort は新しい列という規定に違反。 |
| 空・書式 | 空 text に改行追加、JSON の構造変更 | AD-101 の既存書式維持と spec 57〜68行に違反。 |
| argparse | 最後の値だけ検査、help の先読み、前方省略禁止 | AD-102 が全値検証・通常 store・既存省略許可・独自先読み禁止を固定。 |
| 失敗経路 | top 検査前に読む、InputError を正常空結果にする | AD-102 と親 AD-3 が順序・通知先・終了コード・stdout 空を固定。 |
| 状態・変更範囲 | 共有キャッシュ、入力変更、親の直接改訂 | 親 AD-4、子29・33行と81行、および今回の変更範囲に違反。 |

Q-1 の許可は word 時の選択済みペアの formatter 入力順だけに限定される。既定/count、上位選択、共通ペア形、正規化、formatter 非ソートへ一般化する余地はない。

## 実行による裏づけ

現行 parser に指定どおりの `--sort` をメモリ上で追加した限定プローブを実行し、全 assertion が成功した。

| 引数 | 観測 |
| --- | --- |
| `--help --sort bad` | 終了0、stdout に help、stderr 空 |
| `--sort bad --help` | 終了2、stdout 空、sort の invalid choice |
| `missing --sort bad --top 0` | 終了2、sort の invalid choice |
| `missing --top x --sort bad` | 終了2、top の整数変換エラー |
| `missing --sort=` | 終了2、空文字列の invalid choice |
| `--sort word` | 終了2、必須 filename 不足 |
| `missing --so word` | sort は word |
| `missing --sort word --sort count` | sort は count |
| `missing --sort=count` | sort は count |

上位2件の選択、単語順整列、両 formatter の出力も確認した。JSON は `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]` と末尾改行、text は `2\tbeta\n3\tzebra\n` で、spec のシナリオと一致する。

## 制約・変更ファイル

- 本レビューを更新した。製品コード、親 architecture、PRD、spec は変更していない。
- profile の scratch に `adversary_ordering_probe.py` を作成した。実行終了コードは0。
- 最初の `python3 -c` は承認ポリシーにより実行前にブロックされた。scratch の通常のスクリプト実行で検証を完了した。設定は変更していない。
- 全機能の実装・回帰試験はこの独立文書レビューの対象外。限定プローブを新機能全体のテスト合格とは扱わない。
- 欠陥不存在の証明ではない。出力書込み失敗、追加配布環境、大容量保証は明示的な非対象のため、新規の穴には数えていない。
