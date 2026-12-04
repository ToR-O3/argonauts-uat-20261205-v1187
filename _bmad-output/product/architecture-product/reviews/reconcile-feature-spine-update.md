# Feature spine 入力照合 — 製品 spine 更新

## 判定

**適合。旧 AD-1〜AD-4 と feature AD-101・AD-102 の契約を破壊する変更は認めない。修正要求なし。**

## 対象と根拠

- 入力：`_bmad-output/initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md`（以下 feature）。
- 対象：`_bmad-output/product/architecture-product/architecture-product.md`（以下 product）。
- 旧親：`git show HEAD:_bmad-output/product/architecture-product/architecture-product.md`。HEAD は `b3bbc03`。
- 更新差分：上記 product に対する `git diff`。
- 補助照合：採用済み `openspec/specs/word-frequency-percentage/spec.md`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`wordfreq/__main__.py`。

実装後に元親へ追加機能を採録する文書更新として照合した。一般的な文章校正や人による受入の再判定は対象外。

## 旧親契約の保持

| 契約 | 更新後の根拠 | 照合結果 |
| --- | --- | --- |
| AD-1 責務と依存方向 | product:29–45 | Rule 本文は旧親から不変。Binds の FR-4 追加と図の総数・共通百分率の表記追加のみで、CLI が配線・I/O・終了、aggregator が計数と順位、formatters が整形を所有する境界と葉同士の依存禁止を維持。 |
| AD-2 正規化・共通ペア・順位 | product:47–51、69 | AD-2 本文は不変。casefold、追加正規化なし、頻度降順・語昇順、`list[tuple[str, int]]`、formatter の再計数・再選別・再ソート禁止を維持。総数は pairs を拡張せず別渡し。 |
| AD-3 入力失敗と正常出力の分離 | product:53–57 | 本文は不変。UTF-8/BOM、InputError、stderr、正常 stdout を出さない失敗経路、終了の CLI 所有を維持。割合の追加により失敗経路を緩和していない。 |
| AD-4 ローカル実行・状態寿命 | product:59–63、108 | Rule 本文は不変。Binds は FR-4 へ拡張。単一同期プロセス、呼出し限りの状態、読取りのみ、DB・共有キャッシュ・ネットワーク・外部 provider 不使用を維持。 |

## Feature 契約の採録

| 入力契約 | 製品側の対応 | 照合結果 |
| --- | --- | --- |
| AD-101 全件総数の分離（feature:50–54） | AD-5（product:65–69）、図（103）、詳細参照（125、129） | 同一 counts を変更せず総数と上位 pairs を取得し、全件総和を分母にする。keyword-only `total_count: int \| None = None`、未指定 None、非空時の事前条件、空時の非計算、一引数呼出し互換を保持。 |
| AD-101 の公開入口 | product:125、129 と feature:54 | product の要約で `total_words(counts: Counter[str]) -> int` を再掲していないが、feature の詳細を明示的に参照し「既に固定」「未決へ戻さない」としているため撤回ではない。実装 `aggregator.py:11–13` と formatter の入口（`formatters.py:13、23`）も入力契約に一致。 |
| AD-102 共通の正確な百分率（feature:56–60） | AD-6（product:71–75）、詳細参照（125、129） | formatters 内の単一純粋 helper、整数演算、half-up、ASCII 小数2桁、float 不使用、合計非補正を保持。text の % 付き列、json の % なし文字列 percent、未指定時の文字列表現・順序・エスケープ・改行互換を保持。 |
| AD-102 の具体演算・列と項目順 | product:75、125、129、採用済み OpenSpec | 要約から divmod の式を省いたことは演算の変更ではない。feature の式と `formatters.py:5–10` が一致し、text 第3列と JSON の word・count 後の percent は実装と OpenSpec にも保持される。 |
| 割合指定時だけの総数配線 | feature:54、product:103、`__main__.py:35–39` | 指定時だけ総数を取得・別渡しし、未指定時は従来の一引数 formatter 呼出し。上位結果から分母を復元しない。 |
| ヘルプ・失敗・試験・未決の扱い | feature:64–68、109、113–116、product:122–130、138 | 採用済み OpenSpec を参照し、割合で既存引数・入力失敗を変えない。内部不整合値の防御、大容量、出力失敗の追加保証は引き続き範囲外。設計時の「設計のみ」を来歴とすることは契約解除ではない。人の受入待ちを試験成功で置換していない。 |

AD-5・AD-6 は製品側の追加番号であり、feature AD-101・AD-102 の改番・置換ではない。product:27 で元番号・本文を変更しないと明記し、125・129 でも feature の拘束を残している。

## 指摘

契約破壊、相反する二重定義、必須条件の未決への差戻しは検出しなかった。製品側で公開入口や丸めの式を逐語再掲していない点も、feature の明示参照と固定済み宣言により欠落とは判定しない。

入力 feature の source にある変更前 OpenSpec パスは作業ツリーで archive へ移動済みだが、product は採用済み仕様の現存パスを参照している。入力を読み取り専用の来歴として保持する今回の更新を阻害しない。

## 検証範囲・制約

旧親本文と差分、feature 全文、採用済み仕様、実装の入口・配線・演算を読み合わせた。追加の Python 自動比較コマンドは実行承認ポリシーで拒否されたため、自動比較成功とは扱わず、取得済みの git 差分で旧 AD-1〜AD-4 の Rule 本文保持を確認した。本照合ではテストを実行しておらず、テスト合格や機能の人による受入完了を新たに主張しない。

書込みは本レビューのみ。product 本文、feature 本文、コード、既存レビューは変更していない。
