# OpenSpec 入力照合

## 判定

**合格（共有契約の取り落しなし）。** initiative 層として、共通意味は AD-1〜AD-6 に固定され、CLI・書式・検証の詳細は実在する採用済み OpenSpec と feature spine に委譲されている。詳細シナリオの本文への再掲は不要。

## 照合対象

- 入力: `openspec/specs/word-frequency-percentage/spec.md`（全119行）
- 対象: `_bmad-output/product/architecture-product/architecture-product.md`（全138行）
- 委譲先: `_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`（全120行、実在確認）

## 共有契約の照合

| OpenSpec 要求 | 対象での保持・委譲 | 結果 |
| --- | --- | --- |
| 割合表示を選択する（9〜27行） | AD-5 の `None` / 非負整数による選択境界、AD-6 の採用済み OpenSpec 参照。詳細は Deferred と feature spine の CLI 規約（66行） | 保持 |
| 全単語分母・2桁四捨五入（29〜48行） | AD-5 が上位選択前の同一 counts の全件総和を所有。AD-6 が float 非使用・正確な整数演算・half-up・合計非補正を固定 | 保持 |
| text の百分率列（50〜60行） | AD-6 が共通文字列に `%` を付けた追加列と定義。厳密な列区切り・改行・例は採用済み OpenSpec に委譲 | 保持 |
| json の固定2桁文字列（62〜69行） | AD-6 が `%` なしの文字列 `percent` を固定。項目位置などの具体書式は OpenSpec と feature AD-102（60行） | 保持 |
| 空結果・既存出力の維持（71〜94行） | AD-2 が語・回数・順序、AD-3 が失敗と正常出力の分離、AD-5 が空時の非計算、AD-6 が未指定の文字列互換性を固定。引数検証・終了コードは Deferred と feature の規約（66〜68行） | 保持 |
| ヘルプ契約（96〜110行） | Capability Map（122行）と受入境界（125行）が CLI / OpenSpec に委譲。feature の規約（66〜67行）と検証契約（109行）がヘルプ・不正値の順序も扱う | 保持 |
| 自動試験（112〜119行） | Capability Map と125行で tests に委譲。feature の検証契約（109行）が全シナリオの厳密な期待値、単体・サブプロセスでの出力・終了確認を指定 | 保持 |

## 指摘

- **修正必須の指摘: なし。** 採用済み OpenSpec 自体が実在し、対象の sources（20行）および AD-6（75行）から正しい相対パスで参照される。feature spine の AD-101・AD-102 と対象 AD-5・AD-6 の総数・選択・丸め・型・互換性に矛盾はない。
- **参考（下位文書の参照切れ）:** feature spine の sources（15行）は `openspec/changes/r-bf01ce20/specs/word-frequency-percentage/spec.md` を指すが、このファイルは存在しない。対象文書は採用済み `openspec/specs/word-frequency-percentage/spec.md` を明示的に正とし、feature の過去記述の扱いも125行で定めているため、今回の initiative 共有契約の欠落とは判定しない。下位文書を更新する機会に現行仕様への参照を補修することを推奨する。

## 検証範囲

仕様・対象文書・委譲先の全文を読み、参照先の存在と契約の意味を照合した。実装・自動試験の再実行、およびヘルプ明瞭性の人の受入は本照合の対象外。対象文書・入力・下位文書は変更していない。
