# ADV-01 独立再確認

## 判定

**解消（設計文書として合格）。今回の修正に起因する新たな不整合は確認できない。**

対象：`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`。
先行指摘：`reviews/review-adversarial.md` の ADV-01。

## 確認結果

| 確認点 | 根拠・結果 |
| --- | --- |
| 公開 API の固定 | AD-101（54行）が aggregator の入口を `total_words(counts: Counter[str]) -> int` と固定。名前・引数・戻り値を別実装者が別々に決める余地は解消している。 |
| 総数の意味と非破壊性 | 同じ54行で、一度計数した全件 counts の回数総和、空なら0、counts を変更しないことを規定。上位選択まで counts を変更しない既存条件も残っている。 |
| CLI との接続 | Structural Seed（84行）が CLI に aggregator の総数取得と既存上位選択の配線を割り当て、その公開入口を AD-101 の `total_words` と再明記。AD-101 と合わせて CLI の呼出し先が一意に定まる。 |
| 命名延期の除去 | Deferred（113行）は内部の局所変数・試験配置等のみを延期し、公開入口を変更しないと明記。公開名を実装側へ延期する記載は残っていない。 |
| formatter 契約との整合 | 関数名 `total_words` と formatter のキーワード `total_count` は異なる役割の識別子。CLI が戻り値を `total_count` として渡すため矛盾しない。両 formatter の入口、`None` の意味、空結果時の計算禁止も維持されている。 |
| 継承契約・仕様との整合 | 親 AD-1〜AD-4 の責務・共通ペア・失敗分離・状態寿命を変更しない。OpenSpec の全件分母、未指定互換性、空結果要求とも衝突しない。 |

先行レビューの反例である「aggregator が `count_total` のみを公開し、CLI が `total_count` を import する」組合せは、修正後は公開入口 `total_words` の契約違反になる。したがって、全 AD を守ったまま接続不能になるという ADV-01 の成立条件は除去された。

## 範囲・留保

- 対象文書全文、先行レビュー、親 architecture、OpenSpec、および既存 `wordfreq/aggregator.py`・`wordfreq/__main__.py`・`wordfreq/formatters.py` を読み合わせた、ADV-01 に限定した独立再確認である。
- 現行コードには新しい総数 API・割合表示は未実装。対象文書109行が設計のみと明記しているため、これは設計修正の不整合には数えない。
- 機能試験や反例コードの実行は行っておらず、実装完了・実行時の接続成功を認定するものではない。
- 新規指摘なし。対象文書・製品コードは変更せず、この再確認結果のみを保存した。
