# Technology reality check — Reviewer Gate

## 判定

**PASS（このlensの範囲で進行を止める指摘なし）。** 採用する技術と版の記述は、現コード・pyproject・interpreter実測・公式webで根拠づけられている。未実装の機能契約を実行済みの保証へ読み替えていない。製品試験の合格判定ではない。

## 対象・適用方法

- 対象: `../architecture-r-4fa701dc.md` 全文。主に AD-401〜AD-403、Stack、Structural Seed、Deferred。
- 公式 `bmad-architecture/references/reviewer-gate.md` と customization resolver の結果を確認し、`workflow.finalize_reviewers` の technology reality check（先頭のplain-text lens）のみを実行した。他lens・gate全体の合格は主張しない。
- 読み取り・環境照会・公式文書取得だけで評価。変更成果物はこのレビューのみ。製品、試験、設計本文、memlog、依存、boardは変更していない。

## 技術・版・採用決定の照合

| 記述・採用判断 | 今回の根拠 | 結論と境界 |
| --- | --- | --- |
| Python実測 3.14.9（設計90行） | `python3 --version` → `Python 3.14.9`。`uv pip show --python python3 pytest` も Python 3.14.9 環境を表示 | 一致。最新リリース・対応版固定ではなく観測seedとする86行の限定は妥当。 |
| wordfreq既存宣言 0.1.0（91行） | `pyproject.toml:5-8` の name/version/dependencies | 一致。インストール済み配布物の版ではなく既存宣言と区別している。 |
| 実行時は標準ライブラリのみ、新依存なし（86行） | `pyproject.toml:8` は `dependencies = []`。`wordfreq` 内importは argparse/re/sys/textwrap/json/collections/collections.abc/typing と同一package内参照 | 既存コードと一致。計画する列交換も既存formatter内処理であり新パッケージを必要とする設計ではない。 |
| pytestは版未固定の既存開発依存、未導入（93行） | `pyproject.toml:10-11` は `dev = ["pytest"]`。`uv pip show --python python3 pytest` は `warning: Package(s) not found for: pytest`（終了1） | 一致。インストールはしていない。pytestの最新版や互換性は採用・保証していないため調査対象外。 |
| ビルド基盤 | `pyproject.toml:1-3` は `setuptools>=61` / `setuptools.build_meta` | 既存のビルド要求。設計86行は「実行時」を限定しており矛盾しない。今回ビルド変更・setuptools実測版の保証はない。 |
| AD-401: keyword-only真偽値でtext列だけ交換 | `wordfreq/formatters.py:13-29` は既に keyword-only `total_count`、textの直接整形、独立したJSON文字列化。`__main__.py:175-176` は既存形式分岐と一引数/総数別渡し | 既存責務に沿った将来拡張。現在の署名に `word_first` がない点は設計の未実装契約であり、現実と齟齬のある実装完了主張ではない。 |
| AD-401/親AD-6: 共通整数half-up、JSONの既存表現保持 | `formatters.py:5-10` の整数 `divmod` と丸め、同16-19/25-29の直接整形・共通helper・`json.dumps(..., ensure_ascii=True)` | 現コードで確認。別のDecimal/外部serializerを仮定していない。 |
| AD-402: argparse `store_true`、既定False、help、既存短縮形を残す | 公式Python 3.14 argparse文書の `action` / `allow_abbrev` / help説明。既存 `__main__.py:38-89,92-143` は `WordfreqParser` と候補絞り込み、既存 `--percent` は `store_true` / False | 技術は実在し用途に適合。`allow_abbrev` 全体無効化でなく既存集合への追加という判断は現コードに直接根拠がある。 |
| AD-402: 値付き指定の診断とhelp優先順 | 現parserの `_parse_known_args` / `_parse_optional` / `_get_option_tuples` override（`__main__.py:41-89`）、既存help順序試験定義（`tests/test_cli.py:265-286`） | 既存parser内へ閉じ込める方針は現実に沿う。ただし一般的な公式API説明だけで、新フラグの診断文字列・両順序まで実証済みにはならない。設計はAD-403でこれを将来検証契約にしているため、未検証の残りを現在の成功として扱わない。 |
| AD-403: pytestで互換性・固定出力・helpを確認する | `tests/test_cli.py` に既存pytestのparametrize、help幅20/40/80、help順序・非入力取得等の試験定義あり。設計82行は使用interpreter・コマンド・出力ファイルと前後比較の記録を要求 | 試験技術と既存構造に沿った採用。定義を読んだことは試験実行の代替ではない。 |
| 既存pipes-and-filters/functional coreを維持、ローカル同期・読取りだけ | `__main__.py:146-178` が解析・入力・集計・選別・top・sort・出力を配線。`aggregator.py:6-45` は入力非破壊の集計/選別、`sources.py:17-22` はUTF-8読取りと入力例外変換 | 新フレームワーク・DB・外部provider・starterを持ち込む判断ではない。greenfield starter既定値の確認は非該当。 |

## 公式webの今回再確認と版の区別

- URL: https://docs.python.org/3.14/library/argparse.html
- このレビューで `web_extract` により取得成功。ページ見出しは **Python 3.14.11 documentation** だった。確認内容は `store_true` のon/off flag用途、`allow_abbrev=True` の既定と曖昧でない省略形、help生成・終了の説明。
- 設計93行および依頼contextの **3.14.10** は、本runの先行確認で観測した表示版という記録。このレビューの再取得結果とは異なる。可変の `/3.14/` 文書であり、先行観測が誤りだったとは断定しない。
- **実測interpreter 3.14.9 / 先行文書表示3.14.10 / 今回再取得表示3.14.11** を分離する。文書表示版を実行環境の版・そのpatchでの試験結果へ転記してはいけない。設計を更新するなら、先行観測を消すのでなく再取得の出典と観測差を追記するのが適切（非阻害の証拠鮮度メモ）。

## 指摘・残余リスク

### 非阻害の観測: argparse内部hookの互換性は製品試験へ残る

- 場所: 設計 AD-402/AD-403、`wordfreq/__main__.py:41-89`。
- 条件: 既存parserはunderscore付き内部hookに依存する。公開文書の `store_true` 等の説明だけでは内部戻り値形状や厳密な診断・優先順を保証できない。
- 対応: 設計で既に要求する値付き・短縮形・help両順序・既存省略形の回帰を、記録したinterpreterで実施する。将来対応版を拡張するなら対象版ごとに確認する。
- 影響: ここを未実施のまま互換性検証済みと報告すると、parser回帰を見逃す。本設計は未実行を明示しDeferredでも対応環境保証を避けており、現時点の設計不備・新たなblockerとは判定しない。

## 実施記録・制約

- customization resolver は `bmad-review` と `bmad-architecture` について成功。最終的な評価基準は、依頼どおりarchitectureのconfigured technology lensを使用。
- `python3 --version` は成功し3.14.9を確認。
- 最初の `python3 -c` による導入有無照会はheadless承認規則で実行前に拒否された。迂回実行せず、読み取り専用の `uv pip show --python python3 pytest` に変更して未導入を確認。
- `python3 -m pip show pytest` は `No module named pip` で失敗。これはpytest未導入の証拠とは別であり、pytest未導入は上記uv照会で判断した。
- **pytestは未導入。本工程の製品試験は未実行。** 新フラグの動作、JUnit境界照合、前後の失敗一覧比較、全環境互換は未検証。先行保守の成功を本工程の結果として流用していない。
- リリース・ビルド・依存導入・board操作・人の受入は実施していない。設計が維持する先行保留事項は解除していない。

## 正規化した阻害指摘

```json
[]
```
