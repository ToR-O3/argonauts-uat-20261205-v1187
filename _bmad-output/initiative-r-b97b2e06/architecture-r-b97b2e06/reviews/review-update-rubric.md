# 更新版 Architecture Spine — 公式 gate rubric walker

## 判定

**合格。good-spine checklist に対する修正必須所見なし。** 実際の分岐点、要求の取りこぼし、AD の強制可能性、親との矛盾、Deferred に隠れた整合性判断、環境・運用次元の欠落を独立に確認した。これは設計文書の合格であり、除外機能の実装済み・試験済みを意味しない。

## 対象と方法

- 対象: `architecture-r-b97b2e06.md` 全文（1–131行）。spine は変更しない。
- 判定基準: インストール済み `bmad-architecture/references/reviewer-gate.md` の good-spine checklist。今回の担当は rubric walker に限定し、他 reviewer の評価・既存 review は参照していない。
- 照合: feature PRD 全文、親 product spine 全文、OpenSpec `word-exclusion/spec.md` 全文、現行 `wordfreq/__main__.py`・`tokenizer.py`・`aggregator.py`・`formatters.py`・`sources.py`、`tests/test_cli.py`、`pyproject.toml`。
- 公式 lint は依頼文の「0所見」を前提とし、本レビューで再実行したとは扱わない。

## 1. 実際の分岐点を固定できているか

| 分岐点 | spine の拘束 | 評価 |
| --- | --- | --- |
| 既存 parser 拡張か別 argv 経路か | AD-101: 既存 argparse、append、一値、既定空リスト、解析・top 検証が入力取得より先 | 固定済み |
| 負数形の受理が Python 版任せになるか | AD-101: ASCII 数字の全体一致規則、受理・拒否例、parser 所有の明示判定 | 固定済み |
| 値を本文と同じように分割するか | AD-102: tokenizer 所有の専用純粋関数、値全体の casefold のみ | 固定済み |
| CLI と aggregator が別々に正規化するか | AD-102: CLI が一度だけ正規化し、frozenset を受け渡す | 固定済み |
| 上位抽出前か後か、形式別に除外するか | AD-103: count → exclude → top → formatter の単一経路 | 固定済み |
| Counter を破壊するか、回数を再計算するか | AD-103: 新しい Counter、引数不変、元の回数維持 | 固定済み |
| help が幅次第で例を壊すか | AD-101 と127行: CLI formatter 所有、トークン内分割禁止、環境を継承した幅別検証 | 固定済み |
| 将来割合の分母・表示順をどこに接続するか | AD-104: FILTER 後・TOP 前の分母、上位後の表示順、親変更の承認条件 | 条件付き契約として固定済み |

現行規模で、独立に作る CLI・tokenizer・aggregator・formatter が各 AD を守りながら不一致となる共有データ形・所有者・更新経路は見つからない。呼出し回数と純粋性も固定されている。fixture 名やクラス実装方式は共有意味を変えないため、上位でさらに固定する必要はない。

## 2. 全要求の照合

| 入力要求 | 到達先 | 評価 |
| --- | --- | --- |
| FR-101: 繰返し指定・複数語の除外 | AD-101 の append、AD-102 の集合化、AD-103 の完全一致除外 | 被覆 |
| FR-102: help と2語例 | AD-101、56行、127行 | 被覆 |
| FR-103: 導入後の割合分母 | AD-104、構造図直後106行、Deferred 123行 | 被覆。今回の実行受入にしない |
| RULE-101: casefold、別の語分割・Unicode 正規化を追加しない | AD-102、親 AD-2 | 被覆 |
| RULE-102: 除外 → 上位選択 → 将来表示順 | AD-103、AD-104 | 被覆 |
| RULE-103: 指定なし、既存 top/format と失敗の互換性 | AD-101、AD-103、56行 | 被覆 |
| PRD Developer experience の空文字・記号・空白・NFD | AD-102、help 契約、Deferred の試験対象 | 被覆 |
| PRD の重複・不一致語の通知と終了状態 | 70行: 両形式とも stderr 空・終了0、別エラーを優先 | 被覆 |
| PRD の空結果・先頭ハイフン・help 折返し | AD-101、AD-103、127行 | 被覆 |
| OpenSpec の入力・復号失敗、top 不正の優先順位 | AD-101、親 AD-3 | 被覆 |
| OpenSpec の負数境界・等号形式・filename 消費 | AD-101 | 被覆 |
| OpenSpec の一意省略形、既存 --t/--f | AD-101、56行、127行 | 被覆 |
| OpenSpec の将来分母0: 全除外・空入力・語なし | AD-104、127行 | 被覆 |
| 範囲制約: sort/percent の先行追加なし、入力非編集、追加出力形式・除外方式なし | AD-104、AD-102、Inherited AD-4、106行 | 被覆 |

Capability Map の FR/RULE 行だけで合格にせず、上記の静かな要求まで本文に対応づけた。原要求を今回の実装可能性へ無断で拡張していない。

## 3. AD ごとの強制可能性

| AD | Rule が強制できる内容 | 検査境界 | 判定 |
| --- | --- | --- | --- |
| AD-101 | parser 所有・引数形・負数判定・エラー順・help と省略形 | build_parser の静的確認、subprocess の stdout/stderr/終了値、幅別 help 試験 | 強制可能 |
| AD-102 | API の入力・返却形、値全体 casefold、無 trim/分割/追加正規化 | 純粋関数単体試験、CLI 呼出し位置の確認 | 強制可能 |
| AD-103 | Counter 非破壊、回数維持、単一経路、両形式共通、空結果 | 入力 Counter の事前事後比較、上位補充・両形式・指定なし subprocess 試験 | 強制可能 |
| AD-104 | 今回は未承認オプションを追加しない、将来の分母・表示接合点 | 今回の parser/差分確認、将来導入仕様と試験で条件付き拘束を再確認 | 強制可能。未来の完了保証ではない |

各 Rule はそれぞれの Prevents に対応する。AD-104 の割合書式・丸めを今回固定しないのは穴ではなく、現行整数ペア・formatter 契約を保持した上で将来機能側に決定時点を指定しているためである。

### 実行した補助確認

現行環境 `python3 --version` は `Python 3.14.9`。scratch 上の独立 parser probe を実行し、終了0で次を確認した。

- parser 内部の負数 matcher を明示的な全体一致判定にした実験では、`-5`・`-0`・`-12`・`-.5`・`-0.5` を受理し、`-1e3`・`-1_000`・`-0x5`・`-inf`・`-1.`・`-５` を終了2で拒否した。
- 同じ parser で `--e absent --t 1 --f json` を受理した。
- `textwrap` の両分割スイッチを偽にした実験で、幅2・10・20・40・80の空白位置折返し後も両例のトークン列を保てた。

これは契約の実現可能性を支える限定的 probe であり、製品 parser の実装試験ではない。private matcher 属性の使用を必須実装方式として推奨・拘束するものでもなく、他 Python 版で実行した証拠でもない。初回の `python3 -c` 実行は承認ポリシーで拒否されたため、scratch のスクリプトを通常実行して確認した。

## 4. 親継承・brownfield 整合

- 親 AD-1: CLI に配線を集め、葉同士の依存を増やさない。正規化を tokenizer、除外計算を aggregator に置く今回の拡張は責務を弱めない。
- 親 AD-2: casefold キー・追加正規化なし・同頻度順・共通整数ペア・formatter の再選別禁止を維持。将来 sort に親変更・承認を要求しており、子が固定表示順を上書きしていない。
- 親 AD-3: sources の InputError と CLI の通知・終了を維持。top 検証の順序、入力失敗の終了1は現行コードと一致。stdout 書込み失敗保証へ拡張していない。
- 親 AD-4: 単一同期ローカル実行、呼出し単位の状態、入力読取りのみ、外部 provider/DB/共有キャッシュなしを継承。
- 現行 API は `iter_tokens`、`count_words`、`top_words`、両 formatter の契約と一致。追加2関数を未実装の契約と明記し、既存コードに存在すると誤認させていない。
- `pyproject.toml` の版 `0.1.0`、実行時依存なしと一致し、ビルド宣言変更も要求していない。

## 5. Deferred の安全性

| Deferred | 後続が独立判断してよい範囲 | 共有意味が既に固定されている理由 |
| --- | --- | --- |
| 試験配置・細部 | ファイル名、fixture、単体・subprocess の配置 | 期待値は OpenSpec、処理所有と API は AD、追加境界は127行に固定 |
| 将来機能 | sort/percent の実装・書式・丸め・追加データ | 導入時点を指定、分母と選択順は固定、親との整合を要求 |
| 配布・非機能・出力失敗 | 新要求承認後の対応範囲・運用判断 | 親 Deferred の再開条件に従い、今回の保証外と明記 |
| 利用者成果の計測 | 依頼者が成果計測を再開した場合 | 今回の受入範囲外、設計検査合格との混同禁止 |

今回必要な整合性判断を Deferred に逃がした項目は認められない。

## 6. 環境・運用次元と named tech

- 配備単位・環境: 単一 Python パッケージ、一回のローカル CLI。対応 OS/Python の保証は親の再開条件に従う。
- 状態・保存・入力権限: 呼出しごとに新規状態、入力読取りのみ、OS 権限を継承。独自認証・秘密管理・保存を要求しない。
- インフラ/provider: DB、共有キャッシュ、ネットワーク、外部 provider、常駐サービスを追加しない。
- 運用: 更新・配布・大容量保証・監視基盤・stdout 障害保証を明示的に適用外または親 Deferred へ接続。次元全体の沈黙はない。
- named tech: 現行コードで argparse・casefold・Counter・既存 formatter と標準ライブラリ構成を確認。公式 argparse/textwrap/stdtypes URL も取得できた。textwrap 文書で `break_long_words=True`・`break_on_hyphens=True` の既定を確認。取得した `/3` 文書の表題は Python 3.15.2 であり、実測3.14.9と区別する spine の注意書きは適切。stdtypes 抽出はページ部分取得に留まるため、casefold の使用実態は現行 tokenizer の直接確認を根拠とする。
- Python 3.14.9 を最新版・最低対応版と主張せず「実測環境」としたため、最新版採用やサポートマトリクスの再決定は不要。

## 所見・処置

- Critical / High: なし。
- Medium / Low: なし。
- spine の修正、追加質問、AD の追加、Deferred への移送は不要。
- 後続実装では本文122・127行と OpenSpec に従い先に試験を追加する。本レビューの限定 probe を機能受入の代用にしない。

作成したレビュー成果物は本ファイルのみ。製品コード・仕様・PRD・親文書・対象 spine は編集していない。補助 probe は profile の scratch 内にのみ作成した。
