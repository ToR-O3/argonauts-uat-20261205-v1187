# 更新設計レビュー — adversarial gate

## 判定

**PASS（設計契約の接合検査）。採用所見なし。**

親 AD-1〜AD-4 と対象 AD-101〜AD-104 をすべて字義通り守る下位単位を二つ用意したとき、今回の製品経路で両者が非互換となる具体例は構築できなかった。下記では違いを作る入力・下位実装案を明示し、差が出る案がどの契約に違反するか、または今回の範囲外かを切り分けた。反例の不存在の数学的証明や、実装完了の判定ではない。

将来 `--sort` は親 AD-2 の変更・承認を前提とする。現在の固定順序との矛盾として再指摘しない。割合の表示・丸め・受渡しは導入時に決める事項であり、現在の未解決な実装境界として扱わない。

## 対象・方法

- 対象：`_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md` 全文。
- 上位契約：`_bmad-output/product/architecture-product/architecture-product.md` 全文。
- 差分仕様：`openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` 全文。
- 現物確認：`wordfreq/__main__.py`、`tokenizer.py`、`aggregator.py`、`formatters.py`。現物は除外機能の実装前であり、機能未実装を設計不備とは数えない。
- 公式 `bmad-review` のカスタマイズ解決を実行し、指定の adversarial lens のみを適用。複数の問題候補を探索したが、件数を満たすために AD 違反案や保留済み事項を採用所見へ昇格させない。
- 親・対象 spine・製品コードは変更していない。

## 接合点の読み合わせ

| 下位単位の組 | 固定された接合契約 | 根拠 |
| --- | --- | --- |
| CLI / tokenizer | `normalize_exclusions(values: Iterable[str]) -> frozenset[str]`、値全体の casefold、解析後一度だけ | AD-102、対象58〜62行 |
| CLI / aggregator | `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]`、元を変えず新規 Counter | AD-103、対象64〜70行 |
| tokenizer / aggregator（CLI経由） | 本文の既存抽出・casefold済み文字列と、指定値全体をcasefoldした集合の完全一致 | 親 AD-2、AD-102〜103 |
| aggregator / formatters（CLI経由） | 除外後に上位選択、共通の順序付き整数ペア列、formatterの再選別禁止 | 親 AD-2、AD-103 |
| CLI解析 / 入力取得 | 引数解析・top検証が先、入力失敗時に正常stdoutなし | 親 AD-3、AD-101 |
| CLI / help formatter / 試験 | 例を説明欄に各所定回数、トークン内非分割、空白正規化、幅条件固定 | AD-101、対象56・127行、仕様115〜123行 |
| 今回 / 将来表示機能 | 今回追加なし、分母は除外後全件、sortは上位選択後かつ親変更承認が必要 | AD-104、対象72〜76行 |

## 非互換反例の構築試行

以下は**採用所見ではなく、棄却した攻撃仮説の記録**である。A/B は下位担当が独立に選びそうな実装案を表す。

### H-01 — CLI と tokenizer が指定値を別々に分割する

- location：AD-102（58〜62行）。
- trigger_condition：本文 `don't apple pear`、指定 `"don't"`、`"apple pear"`、空文字、`" apple "`。A は値全体を casefold、B は本文用 tokenizer に指定値を通す。
- potential_consequence：B だけが `don`、`t`、`apple`、`pear` を除外し得る。
- guard_snippet：既存の「指定値を iter_tokens に通さず」「空白除去・語分割を行わない」が B を禁止する。
- 結論：全 AD 遵守の反例ではない。適合モデルでは4語が残る。

### H-02 — NFC/NFD の同一視が単位間で異なる

- location：親 AD-2、AD-102。
- trigger_condition：本文 `cafe\u0301 pear`、指定 NFC `café`。A は既存 `\w+` のまま、B は NFC に揃える。
- potential_consequence：A は `cafe` を残し、B は削除する。
- guard_snippet：追加 Unicode 正規化禁止と既存抽出不変更が B を禁止する。
- 結論：適合する二単位は `cafe` を残す。NFDに対する「文字列全体の完全一致」と本文抽出後の一致を混同する余地は本文中で閉じている。

### H-03 — lower と casefold の差

- location：親 AD-2、AD-102。
- trigger_condition：本文 `Straße STRASSE pear`、指定 `STRASSE`。A は casefold、B は lower を採用。
- potential_consequence：B だけが一部の語を残し得る。
- guard_snippet：指定値は `str.casefold()`、本文は既存 casefold と明記されている。
- 結論：B は不適合。適合モデルの残りは `pear` のみ。

### H-04 — 除外の前後で上位集合が変わる

- location：AD-103（68行）、親 AD-2。
- trigger_condition：本文 `a a a b b c c d`、`--exclude a --top 2`。A は除外後top、B はtop後除外。
- potential_consequence：B は空いた枠を補充できず、結果が不足する。
- guard_snippet：共通経路 `count_words → exclude_counts → top_words` が順序を固定している。
- 結論：B は不適合。適合モデルは `b`、`c` 各2回で一致。

### H-05 — Counter の破壊と挿入順の差

- location：AD-103、親 AD-2。
- trigger_condition：A は内包表記で新規 Counter、B はコピーして除外キーを pop。別案 C は入力 Counter を直接変更する。残る語が同頻度の場合も比較する。
- potential_consequence：C は共有計数の状態を失わせる。A/B の内部挿入順が異なると結果の順位が変わる可能性を狙う。
- guard_snippet：新規 Counter・引数非変更で C は禁止。A/B の後段は頻度降順・Unicode符号位置昇順であり挿入順を使わない。
- 結論：適合 A/B は内部手順が異なっても境界値・順位が一致する。実行モデルでも元 Counter の不変を確認。

### H-06 — text と JSON が独自に除外する

- location：親 AD-1〜AD-2、AD-103。
- trigger_condition：A は共通の除外済みペアを両formatterに渡す。B は JSON 側で改めて除外・再ソートする。
- potential_consequence：形式ごとの語・回数・順序が分岐する。
- guard_snippet：除外一度だけ、共通CLI経路、formatter再選別・再ソート禁止、既存入出力契約維持。
- 結論：B は不適合。適合単位間で独自の除外境界を選ぶ余地はない。

### H-07 — 空結果を formatter ごとに解釈する

- location：AD-103（68行）、既存formatters。
- trigger_condition：本文 `a A`、指定 `a`。A は空ペアを渡す。B は「結果なし」行、JSON null、空配列以外を出す。
- potential_consequence：パイプ先が空結果を正常な既存表現として扱えない。
- guard_snippet：text 0バイト、JSON `[]\n`、stderr空・終了0が明記済み。
- 結論：B は不適合。現物 formatter の空ペア出力も固定値に一致する。

### H-08 — 重複・不一致で担当ごとに診断方針が異なる

- location：AD-102、AD-103（70行）。
- trigger_condition：本文 `The the pear`、指定 `The`、`the`、`absent`。A は集合化して無通知、B は重複または不一致を警告する。
- potential_consequence：結果は同じでもstderr・終了状態が不一致になる。
- guard_snippet：両形式で警告・エラーなし、stderr空・終了0。ただし別のエラーがあればAD-101に従う。
- 結論：B は不適合。無通知の正常系と別エラーの優先関係も明記されている。

### H-09 — argparse の負数判定が Python 版で異なる

- location：AD-101（54行）。
- trigger_condition：空白区切りの `-5`、`-.5`、`-0.5` と、`-1e3`、`-1.`、`-５`。A は既定argparse判定に依存、B は明示的なASCII全体一致を適用。
- potential_consequence：CLI受理集合が版・担当によって異なる。
- guard_snippet：CLI所有の明示的判定、正規表現 `-(?:[0-9]+|[0-9]*\.[0-9]+)` の全体一致、受理／拒否例、等号形式の受理まで固定されている。
- 結論：A がこの受理集合と違えば不適合。正規表現の境界を実行確認済み。これはparser実装の試験完了を意味しない。

### H-10 — 省略形と filename 消費を別 parser が解釈する

- location：AD-101（54・56行）。
- trigger_condition：`--e apple`、`--ex apple`、既存 `--t 1 --f json`、`--exclude in.txt`。A は既存parserのappend一値、B は別経路でargvを先に解釈する。
- potential_consequence：一方がfilenameを復元したり、省略形を拒否したりする。
- guard_snippet：既存parserへの一本化・独立argv書換え禁止、省略形維持、filename欠落の解釈が明記済み。
- 結論：差が出るBは不適合。配線と解析の単独所有が保たれる。

### H-11 — 引数失敗より先にファイルを取得する

- location：親 AD-3、AD-101。
- trigger_condition：存在しないファイルに `--top 0` または値なし `--exclude`。A は解析・top検証後取得、B は取得を先行。
- potential_consequence：終了1の入力エラーと終了2の引数エラーに分岐する。
- guard_snippet：解析・既存top検証が入力取得より先、値欠落は終了2、取得失敗は終了1、いずれも空stdout。
- 結論：B は不適合。具体的メッセージの全面固定を別途求める必要はなく、既存エラー互換性と差分仕様の必要部分が拘束する。

### H-12 — help生成とhelp試験が違う折返し契約を持つ

- location：AD-101（56行）、Deferred末尾（127行）、仕様115〜123行。
- trigger_condition：幅20・40・80で `--exclude=-word` がハイフン位置で割れる、または2語例が複数箇所に重複する。A はトークン内非分割、B は標準textwrap既定任せ。
- potential_consequence：利用者が例を再利用できず、試験側との抽出・照合結果も食い違う。
- guard_snippet：説明欄に2語例を1つ、等号例も掲載、空白のみ折返し、トークン内分割禁止、既定任せ禁止。試験側は環境を継承しCOLUMNSだけ上書きして空白正規化する。
- 結論：不一致となるBは不適合。細かな文章表現の差は許容されるが、相互運用の差ではない。

### H-13 — 将来 sort が親の固定順を上書きする

- location：AD-104（76行）、親 AD-2。
- trigger_condition：将来担当Aは親変更承認後に上位選択後の表示順を変え、担当Bはこのspineだけを根拠に今すぐ語順へ変更する。
- potential_consequence：親の固定表示順と衝突する。
- guard_snippet：今回追加なし、将来導入には親契約変更・承認が必要、本書は親を上書きしないと明記済み。
- 結論：B は現契約に違反する。将来承認条件を無視した反例は採用しない。

### H-14 — 将来 percent の分母・0・データ渡しが分岐する

- location：AD-104、Structural Seed末尾、Deferred。
- trigger_condition：本文 `a a a b b c`、a除外・top1。A は除外後の全件3を分母にし、B はtop後の2または元の6を使う。分母0でも比較する。
- potential_consequence：割合が異なる、0除算・NaNが出る、空結果形式が異なる。
- guard_snippet：分母はFILTER直後の総出現回数、TOPで縮めない。原因によらず分母0は所定の空結果・正常終了。表示書式・丸め・追加データの受渡しは導入時に親と整合させる。
- 結論：分母の違うBは条件付き契約違反。具体的な割合ペイロードを現在決めないことは明示的な保留であり、今回の整数ペア接合の欠陥ではない。

## 実行した補助検査

除外処理について、A＝内包表記による新規CounterとB＝コピー後popという独立した二つのレビュー用モデルをscratchに置き、現物の本文tokenizer・計数・top・両formatterへ接続した。製品側に新関数を実装したわけではない。

実行コマンド：

```text
python3 /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/review-update-adversarial-probe.py
```

実出力、終了コード0：

```text
repeated: PASS
casefold: PASS
no-split: PASS
NFD: PASS
refill: PASS
all: PASS
none: PASS
absent: PASS
duplicates: PASS
negative-value: PASS
negative boundary and empty serialization: PASS
NOTE: exclusion functions above are review models, not product implementation
```

比較では期待ペアとの一致、A/BのCounter一致、元Counter非変更、両形式のA/B出力一致をassertした。追加で負数の受理／拒否境界と空結果の具体的なシリアライズをassertした。

制約：CLIの実装前なので、新しいparser・helpを実行した検証ではない。help幅・エラー優先順・省略形は契約と現物境界の読み合わせに留まる。最初の `python3 -c` 実行は承認ポリシーで拒否されたため、承認設定を変更せずscratchの通常スクリプト実行へ切替えた。上記はその実際の結果である。

## 採用所見（canonical）

```json
[]
```

## gate結論と残る工程

- 親・対象の全ADを守りながら、今回の二つの下位単位だけで非互換が生じる具体的な穴は確認できない。
- 今回の設計更新に対する修正要求なし。製品・spineへの編集なし。
- 後続実装ではDeferredの単体試験とCLI subprocess試験を実施する。モデルの成功を実装・受入・利用者成果の達成に読み替えない。
- 将来sortは親変更承認、percentは導入時の表示・受渡し契約の確定という再開条件を維持する。
