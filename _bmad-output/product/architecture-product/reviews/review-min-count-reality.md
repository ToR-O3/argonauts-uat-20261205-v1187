# finalize reviewer 1 — 採用決定と現実の独立照合

## 判定

**PASS（今回の文書確定を止める現実不一致・根拠欠落は検出せず）**。

対象: `_bmad-output/product/architecture-product/architecture-product.md`。審査範囲は、採用済み AD-1〜AD-8、技術スタック・版・用途、新 starter の採否について、公式 web 資料または現実コードの裏付けがあるか。骨格・製品・仕様の変更提案を実装する審査ではない。依頼者が指定した現実照合に限定し、編集構造・文章表現の全面審査や件数を満たすための指摘追加は行わない。

本判定は英語 help の明瞭性、人の受入、利用者成果、他環境での動作保証を意味しない。指定のレビュー文書だけを作成し、他ファイルは編集していない。uv は実行していない。

## 主要な確認結果

- AD-8 の新 Counter、元計数の非破壊、正規化・合算後の包含下限、filter → top → 表示整列という接続は実コードに存在する。
- 割合の分母は選別前の全件計数から取得され、表示順変更・回数選別と分離されている。両 formatter への同じデータ経路を確認した。
- Python 3.14.9 / pytest 9.2.0 は本 reviewer でもコマンドで観測した。wordfreq 0.1.0、実行時依存なし、既存 setuptools 宣言は pyproject と一致する。最新版採用や対応版下限の宣言にはなっていない。
- 既存パッケージを維持する更新で、新しい starter・framework の採用を要する決定はない。新 starter の比較研究がないことを、この更新の根拠不足とは判定しない。
- 全体試験を独立再実行し、`460 passed, 7 subtests passed in 17.86s`、終了コード0を確認した。

## 方法と根拠の区別

読取対象は architecture 全文、`pyproject.toml`、`wordfreq/` の全実装、`tests/test_aggregator.py`、`tests/test_formatters.py`、`tests/test_cli.py` の最小回数・既存順序・help 周辺、採用済み `openspec/specs/minimum-word-count/spec.md`、Phase 04 の検証本文。試験の網羅性をファイル名の存在だけでは認定せず、該当 assertion と実配線を読んだ。

公式資料をこの reviewer でも取得した。公式資料が機能の存在を示すことと、本製品の実装が仕様どおり配線されていることを分け、後者はコードと実行結果で確認した。過去の設計経緯や人の承認を、コードから逆算して認定していない。

レビュー手順の uv 指定は依頼者の禁止に従い実行しなかった。インストール済み review 設定を直接読取し、プロジェクト側の team/user override は該当パスに存在しなかった。今回は caller が限定した reality review の観点を優先した。

## 採用決定の全件照合

| 採用決定 | 独立して確認した現実の根拠 | 判定・適用限界 |
|---|---|---|
| AD-1 配線と責務所有 | `wordfreq/__main__.py:6-9,52-73` が取得から stdout までを配線。`aggregator.py:1-23` と `formatters.py:1-29` はファイル・stream・終了操作を持たない。各葉は CLI に依存せず、葉同士の import もない。 | 一致。functional core / imperative shell は現実コードの責務境界の説明として妥当。新 framework を採用する主張ではない。 |
| AD-2 共通キー・上位順位・共通ペア | `tokenizer.py:14-18` の casefold、`aggregator.py:6-8,21-23` の Counter と `(-count, word)` による明示ソート、`__main__.py:67-71` の表示列の受渡し。`formatters.py:13-29` は入力順を保持する。`tests/test_aggregator.py:64-99`、`tests/test_formatters.py:48-67,99-115` に値・順序の assertion がある。 | 一致。Counter の `most_common()` の同数順位を本製品の Unicode 順の根拠にはしていない。順位を定めるのは実コードのキー。 |
| AD-3 入力失敗と出力の分離 | `sources.py:17-22` は読取専用 UTF-8 と OSError / UnicodeDecodeError の InputError 化。`__main__.py:59-64` は失敗時に stderr と終了1へ進み、集計・正常出力には進まない。標準の `utf-8` 読取と `tokenizer.py:6-11` は BOM を明示除去する実装ではない。 | 一致。stdout 書込失敗は保証しないとの対象文書の限定も、実コードに追加処理がない現実と整合する。 |
| AD-4 ローカル実行と状態寿命 | 全実装を読取。集計は `main` の局所値。入力は read-only。DB・外部 provider・network・共有キャッシュを扱う実装や runtime dependency はない。CLI の positional filename は一つ。 | 一致。OS 権限に従うとの記述は通常の `open` を使い独自認証を持たない実装に対応する。他 OS や大容量の保証ではない。 |
| AD-5 全件総数と上位ペアの分離 | `aggregator.py:11-18`、`__main__.py:64-71`。総数を元 counts から算出した後、別 Counter を filter に使う。keyword-only `total_count` は `formatters.py:13,23`。`tests/test_aggregator.py:42-61`、`tests/test_cli.py:751-755` に実値の assertion。 | 一致。総数事前条件を全て formatter 自身が検査する契約ではなく、CLI が保証する契約として記載されている。 |
| AD-6 正確な half-up と互換性 | `formatters.py:5-10` は divmod と整数演算のみ。text / JSON が同じ helper を利用し JSON percent は文字列。`tests/test_formatters.py:9-38` が丸め境界・合計非補正、`:48-90` が既存出力・空で helper を呼ばないことを検査する。 | 一致。float を使わないという決定も現実コードで確認済み。 |
| AD-7 選択後の表示順所有 | `__main__.py:67-71` は top の後、形式分岐の前に word の場合だけ sorted を呼ぶ。上位 API と formatter に sort 引数はない。`tests/test_cli.py:758-762` および既存順序試験を確認。 | 一致。標準 sorted を利用する用途と、CLI が表示順を所有する判断が対応する。 |
| AD-8 元計数保持と最小回数選別 | `aggregator.py:16-18` の `Counter({word: count ... if count >= minimum})`、`__main__.py:12-24,30-34,54-71` の ASCII 表記、完全名制限、既定1、解析→top 下限→N 下限→入力、元 counts 分母、filter→top→sort。`tests/test_aggregator.py:10-39` は別 instance・非破壊・包含境界、`tests/test_cli.py:703-835` は両形式・既定互換・指定組合せ・本物の関数を使う配線・help を assertion する。 | 一致。採用済み minimum-word-count 仕様とも照合。新しい巨大整数 parser や独自の桁数保証は追加していない。 |

## 技術・版・用途の照合

| 項目 | 根拠 | 評価 |
|---|---|---|
| Python 3.14.9 | `python3 --version` の実出力 `Python 3.14.9` | Stack の「検証環境」と一致。対応環境下限や最新版の主張には拡張しない。 |
| wordfreq 0.1.0 | `pyproject.toml:5-8` の name / version / dependencies | 既存製品の宣言値として一致。別の同名外部パッケージを採用する記述ではない。 |
| pytest 9.2.0 | `python3 -m pytest --version` の実出力 `pytest 9.2.0`。`pyproject.toml:10-11` は dev に版未固定 pytest。 | 観測版と依存宣言の区別が正しい。開発専用で runtime 依存ではない。 |
| setuptools >=61 / setuptools.build_meta | `pyproject.toml:1-3` | 既存の宣言であり installed setuptools の観測値ではない。対象文書もそのように限定している。今回ビルド実行・配布可能性まで認定していない。 |
| Counter / collections | 公式 3.14 collections ページを取得。実コードは `Counter(tokens)`、元 mapping からの別 Counter 生成、sum を利用。 | 計数と非破壊の選別に対して実コードの裏付けがある。Counter 自体が製品の順位や正の回数を自動保証するとは扱わない。 |
| argparse | 公式 3.14 argparse ページを取得。実コードの type / choices / default / help / parse_args / error を確認。 | CLI 用途は適合。新オプションだけ省略形を拒否する実装は標準設定の単純適用ではなく、下記の私有 hook を含む。 |
| casefold / sorted / divmod / json | 公式の型・組込関数・json ページを取得。`tokenizer.py:18`、`aggregator.py:23`、`__main__.py:69`、`formatters.py:5-29` と対応。 | 単なる API 名列挙ではなく、採用用途の実コードと assertion がある。抽出が一部省略される web 結果だけで全仕様を認定していない。 |
| 新 starter / 外部 framework | pyproject、実入口、全実装を読取。既存 `python3 -m wordfreq` の経路と package 宣言を継続し、新 starter の採用決定や生成手順は記載されていない。 | 今回は新 starter なし。既存コードを substrate とする対象文書の立場に整合。starter 市場全体の調査を行ったという意味ではない。 |

### 公式文書の追従版と実行版

対象文書107〜112行は、`/3` の追従先、3.14 系の文書、実行環境を同一視しないと明記している。この限定は必要であり、実際の取得結果もそれを支持する。

- `https://docs.python.org/3.14/library/collections.html` と `https://docs.python.org/3.14/library/argparse.html` はこの reviewer でも取得成功。ただし今回の抽出本文・タイトルでは patch 番号を直接再確認できず、両ページの「確認時3.14.10」は親から提供された観測情報として区別する。
- `https://docs.python.org/3.14/library/json.html#json.dumps` の取得タイトルは **Python 3.14.10 documentation**。
- `https://docs.python.org/3.14/library/functions.html#divmod` の取得タイトルは **Python 3.14.7 documentation**。
- `https://docs.python.org/3/library/stdtypes.html#str.casefold` の取得タイトルは **Python 3.15.2 documentation**。

これは取得されたページの表示であり、最新リリースの独立確認ではない。すべての公式ページの patch が同一だと断定しない。112行の3.14.10を functions ページや実環境へ一般化してはならないが、対象文書は collections / argparse の確認時点に限定しており、実行版3.14.9も別記しているため、今回の技術採用との矛盾にはならない。各用途の正しさは上記の現実コードと実試験でも裏付けられている。

## 非阻害の留意事項

### argparse の私有 hook は他バージョン互換性の証明ではない

- 場所: `wordfreq/__main__.py:19-24`、対象文書 Stack / Deferred。
- 現実: `WordfreqParser._get_option_tuples` を override して新オプションだけ候補から除外している。公式 argparse の一般的な choices/default/help の説明だけから、この私有メソッドの将来互換性までは導けない。
- 判定: 現環境の実コードと回帰試験には裏付けがあり、対象文書はパーサ内部の実装方法をコードに委ね、配布・対応版を将来判断としている。このため現時点の根拠欠落や修正必須所見にはしない。
- 境界: 将来、対応 Python の範囲を定めるときには、この hook を含む文法・重複・優先順を対象環境で再試験する必要がある。今回のレビューは実装修正や対応範囲拡張を求めない。

### 人の受入は残存する

Phase 04 検証文書の本文は `human_needed`、禁止の disposition は `unverified` / `flagged:true`。対象文書157行はこれを維持している。frontmatter の passed や試験成功から人の承認を推定していない。この点を本レビューの PASS で上書きしない。

## 実行証拠

cwd は依頼で指定された work ディレクトリ。

```text
python3 --version
Python 3.14.9

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version
pytest 9.2.0

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/review-min-count-reality" -q
460 passed, 7 subtests passed in 17.86s
exit code: 0
```

pytest cache と bytecode の生成を抑え、一時物の基点は指定 scratch 配下の TMPDIR にした。全体試験は親の結果を転記しただけではなく、本 reviewer が独立実行した。

補助的な版観測の `python3 -c` は安全機構により実行前に拒否された。これを成功証拠に数えず、上記 `--version` に切り替えて必要な観測を完了した。製品・骨格・依存を変更する回避策は実施していない。

## 最終所見

全採用決定について、公式資料または現実コードという要求を満たす根拠を確認した。文書の観測値・依存宣言・用途・非保証範囲は現実と整合している。修正必須 findings はなし。人の受入・成果測定・配布対応版の未保証は既存の境界として残す。
