# Reviewer Gate — resume reality lens

## Verdict

**PASS（reality lens の範囲）。重要指摘・必須修正なし。** AD-1〜AD-6 は既存コード、採用済み OpenSpec、試験の実態と整合する。実在しない技術・用途不適合・観測バージョンを最新版採用と取り違える記述は認めなかった。brownfield の既存環境を維持する判断は妥当で、バージョン更新・再固定は要求しない。

本判定は独立した技術実在性・現実適合性レビューであり、工程全体の合格、範囲外生成物の清掃完了、英語 help の人による受入完了を意味しない。

## 検査方法と対象

- `bmad-architecture/references/reviewer-gate.md` を読み、解決済み `workflow.finalize_reviewers` の reality 指示（全決定の web または既存現実による検証）に従った。rubric / adversarial は本担当の判定対象外。
- 対象文書：`_bmad-output/product/architecture-product/architecture-product.md` 全文、および同階層 `.memlog.md` 全文。
- コード：`wordfreq/__init__.py`、`__main__.py`、`sources.py`、`tokenizer.py`、`aggregator.py`、`formatters.py` の全コード。
- 宣言：`pyproject.toml` 全文。
- 試験：`tests/test_cli.py`、`test_formatters.py`、`test_aggregator.py`、`test_sources.py`、`test_sources_boundary.py`、`test_tokenizer.py` 全文。
- 採用仕様：`openspec/specs/word-frequency-percentage/spec.md` 全文。
- 既存レビュー結果に依拠せず、上記一次根拠と今回の公式文書取得・試験再実行で判定した。

## 決定別の独立照合

| 決定 | 実装・採用仕様の根拠 | reality 判定 |
| --- | --- | --- |
| AD-1：配線と計算責務の単独所有 | `__main__.py:5-8,30-40` が葉モジュールを組み立てる。`sources.py` は入力取得、`tokenizer.py` は抽出と casefold、`aggregator.py` は計数・総数・順位、`formatters.py` は文字列生成を所有する。葉から CLI や別の葉への依存はない。 | 既存 pipes-and-filters / functional core・imperative shell の命名は実態に適合する。新規フレームワークや starter を必要としない。 |
| AD-2：共通キー・共通順位・共通 pairs | `tokenizer.py:18` の casefold、`aggregator.py:6-8,16-18` の Counter と `(-count, word)` ソート、両 formatter の pairs 順走査を確認。追加の Unicode 正規化・初出綴り復元はない。`test_formatters.py:48-67` は意図的に未ソートの pairs を渡して順序不変を検証する。採用 spec:71-85 と整合。 | 共有データ形状と正規化・順位の所有は現実に裏付けられる。Counter の挿入順や `most_common()` を同頻度順の根拠に誤用していない。 |
| AD-3：入力失敗と正常出力の分離 | `sources.py:17-22` は UTF-8 読取りと OSError / UnicodeDecodeError の InputError 化。`__main__.py:30-40` は捕捉後 stderr・終了1とし正常経路へ進まない。`encoding="utf-8"` は UTF-8-SIG 除去ではなく、既定 `\w+` 抽出は先頭 U+FEFF を語に含めない。採用 spec:87-94、入力失敗試験と一致。 | 実装可能な境界であり現行実装とも整合する。stdout 書込み失敗を保証対象外と明記しており、入力失敗契約の過大主張はない。BOM はコード静的照合で確認し、今回専用の追加動的試験は行っていない。 |
| AD-4：ローカル同期実行・状態寿命 | 全コードはローカルファイル読取り、呼出し内変数による集計、stdout/stderr 出力で完結。DB・通信・provider・共有キャッシュ・認証追加はない。`test_cli.py:358-386` は入力非破壊と隔離 Git 作業木不変を検証。 | 既存製品に適合し、不要なインフラ採用はない。Python の import 時 bytecode cache と、禁止している製品の永続集計状態・共有キャッシュを混同しない。 |
| AD-5：全件総数と上位 pairs の分離 | `aggregator.py:11-13` は全 counts の総和、`__main__.py:35-39` は同じ counts から一度の計数後に総数と上位結果を取得。両 formatter は keyword-only `total_count: int | None = None` を持つ。空 pairs の反復は helper を呼ばない。採用 spec:29-48,71-85 と一致。 | 分母所有・既存一引数互換・空結果は実装と試験に裏付けられる。不正な外部呼出しへのランタイム検証は現状存在しないが、本文が CLI の事前条件と公開 API 防御の延期を明示しており矛盾ではない。 |
| AD-6：共通整数 half-up・出力互換 | `formatters.py:5-10` の単一 helper は整数 `divmod(count * 10000, total_count)` と剰余比較を使い、float を経由しない。text は `%` を付加、JSON は同じ文字列を `percent` に格納する。未指定枝は従来の形状、ASCII escape、改行を保持する。採用 spec:29-81 と一致。 | divmod / json の公式仕様に適合する。1/32、201/20000、1/3、巨大整数、補正なし、空、未指定、両形式の固定期待値試験がある。公式仕様が独自の half-up helper を提供すると誤認していない。 |

## 技術の実在性・用途・版の扱い

1. **Python / 標準ライブラリ**：今回の `python3 --version` は `Python 3.14.9`。全実行コードの import は標準ライブラリと製品内部のみ。`pyproject.toml:8` の `dependencies = []` と整合する。
2. **wordfreq 0.1.0**：`pyproject.toml:6-7` の既存製品名・版に一致する。同名外部パッケージの採用宣言ではない。
3. **pytest 9.2.0**：今回の `pytest --version` は `pytest 9.2.0`。`pyproject.toml:10-11` は開発用 optional dependency の版未固定 `pytest`。観測値を lock や必須版と扱っていない。
4. **setuptools**：既存宣言 `setuptools>=61` と `setuptools.build_meta` は `pyproject.toml:1-3` に実在する。本文はビルド宣言と実行時依存を区別しており、インストール済み setuptools の版や最新版採用を主張しない。本レビューでビルド・再インストールは不要と判断し実施しなかった。
5. **公式文書と実行版は別物**：今回、指定された `/3.14` 公式ページは **Python 3.14.10 documentation** と表示された。一方、実行環境は 3.14.9 である。これは系列文書の更新と観測版の差であり、骨格:79-89 が観測 seed と明示しているため誤記ではない。更新や 3.14.10 への追従を要求しない。
6. `/3` の collections 文書ではソースリンクが 3.15 を指した。`.memlog.md:14` と骨格:87 の「追従文書と実行版は同一としない」という注意に適合する。greenfield starter の採用はなく、starter の最新既定値調査は非該当。

### 今回取得した公式資料

- <https://docs.python.org/3.14/library/functions.html#divmod>：取得成功。整数では結果が `(a // b, a % b)` と同じであることを、全文キャッシュの該当箇所まで確認。正の分母に対する整数商・剰余を使う現行計算に適合する。
- <https://docs.python.org/3.14/library/json.html>：取得成功。`json.dumps()` の戻り値は JSON 形式の `str`、`ensure_ascii=True` の escape、既定での入出力順保存を確認。`percent` を文字列として先に生成し、既存 word/count の後へ追加する実装と適合する。末尾改行は JSON ライブラリの保証ではなく製品が明示的に付加する。
- <https://docs.python.org/3/library/stdtypes.html#str.casefold>：公式ページの到達性を確認。採用動作そのものは tokenizer のコードと casefold 試験で照合した。
- <https://docs.python.org/3/library/collections.html#collections.Counter>：取得成功。hashable object 計数用 dict subclass という用途を確認。現行 Counter による文字列キー計数に適合する。

## 自動試験の再実行

既存環境のまま、プロジェクト同期・依存更新・ビルドをせず実行した。

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp "$TMPDIR/reality-resume-pytest"
```

実結果：**127 passed in 3.80s、終了コード0**。

環境 `TMPDIR` は `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch`。試験一時領域はこの配下を使用し、リポジトリへの pytest cache / bytecode 生成を抑止した。customization 解決の uv 呼出しには `--no-project` を付けた。

採用 OpenSpec の選択肢・省略形・値指定拒否・help 順序、全件分母、half-up 中間値、text / JSON の正確な文字列、空結果、未指定互換、入力失敗、既存引数エラーを、対応する `test_cli.py` と `test_formatters.py` の固定期待値まで照合した。help の説明要素を機械的に確認する試験の成功を、人にとっての明瞭性の受入に置き換えていない。

## memlog・工程上の留保

- `.memlog.md:10-14,20-22` の決定と版記録は、骨格・現行コード・今回の版観測と整合する。過去の `43 passed` と `127 passed` は各時点の履歴として区別し、今回の結果へ書き換えない。
- `.memlog.md:25` は範囲外生成物による line check 未合格と清掃権限の未解決を明記する。本レビューでは `uv.lock` を含む既存作業木状態を観測したが、生成・削除・修復はしていない。C6 / line check の再判定は担当外であり、reality PASS によって解消したとは扱わない。
- 最初の補助的な版・BOM 確認用 `python3 -c` を含む複合コマンドは承認制約で実行拒否された。版確認は `python3 --version` / `pytest --version`、試験は上記直接実行へ切り分け、成功した実出力だけを採用した。拒否された補助 probe の結果は主張しない。
- スキル全体への探索は読取範囲制約で拒否されたため拡張せず、許可された `bmad-review` / `bmad-architecture` と直接指定の Reviewer Gate を使用した。レビュー完遂を妨げる未取得の必須根拠はない。

## 指摘と変更

- **重要指摘：なし。** 未裏付けの採用技術、既存実装または採用仕様と衝突する AD、不要な更新要求はない。
- **必須修正：なし。** 本文・memlog・コード・spec・依存宣言は変更していない。
- 作成ファイルは本報告 `reviews/review-resume-reality.md` のみ。
