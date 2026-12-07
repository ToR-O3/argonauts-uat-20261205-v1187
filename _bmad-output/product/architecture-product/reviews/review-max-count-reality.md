# Reviewer Gate — 最大出現回数 / reality lens

## 最終判定

**PASS — 必須修正なし。**

製品spineの全採用決定 AD-1〜AD-11 と最大回数の下位契約参照を、現行ソース・試験・Phase09の実行記録に独立照合した。採用技術の存在・用途は公式webにも照合した。学習知識だけで断定された技術選択、未確認の最新版採用、存在しないAPI、新starterへの暗黙依存は見つからなかった。

これは **reality lensによる文書・実体整合のPASS** であり、Reviewer Gate全体、製品の人受入、利用者成果、未分類・禁止flagsの解除を宣言するものではない。

## 適用した公式設定と範囲

- 指定対象：`_bmad-output/product/architecture-product/architecture-product.md` 全文と同フォルダの `.memlog.md` 全文。
- 公式configured reviewer：アクティブprofileの `skills/bmad-architecture/customize.toml:83-99`、`finalize_reviewers` 第1項。全committed decisionについてwebまたは現実照合、技術の存在と適合、版、greenfieldの場合のstarter現行既定値を確認する指示に従った。
- 今回は既存製品への文書更新でありgreenfieldではない。rubric/adversarialの代行はせず、realityだけを独立評価した。
- `uv`禁止のためcustomization resolverは起動せず、設定を直接読取。repositoryの `_bmad/custom` 探索では当該architecture/review overrideファイルを認めなかった。
- レビュー成果物以外のrepositoryファイルは編集していない。Kanban lifecycle、依存導入、版固定、設計・人受入・flags更新はしていない。既存dirty/untrackedはレビュー開始時から存在し、清掃していない。

## 1. 技術の存在・版・適合

| 確認対象 | 独立根拠 | 判定 |
| --- | --- | --- |
| Pythonの観測版 | 今回の `python3 --version` は `Python 3.14.9` | Stackの3.14観測値と一致。最新版・全対応版宣言ではない |
| pytestの観測版 | 今回の `python3 -m pytest --version` は `pytest 9.2.0` | Stackと一致。開発用でありruntime依存へ混同なし |
| wordfreqと依存宣言 | `pyproject.toml:1-14` は version `0.1.0`、`dependencies = []`、既存 `setuptools>=61` / `setuptools.build_meta`、dev `pytest` | 文書と一致。宣言の実在を確認したのであってsetuptoolsのインストール版を推定していない |
| Counter | 公式collectionsページはCounterをhashable objectの計数用dict subclassとして記載。`aggregator.py:6-39` はCounter生成・別Counter選別・総和・順位を実装 | 計数と非破壊の上限選別に適合。Counterの既定同順位挙動に頼らずtopは明示sorted |
| argparse | 公式argparseページは標準CLI解析・help・usage・不正引数通知を記載。`__main__.py:13-134` はtype/choices/default/appendと範囲検査を実装 | 存在・用途とも一致。独自要件は既存subclassで処理され、公式標準動作だけで全契約が成立するとは述べていない |
| casefold / Unicode / frozenset | `tokenizer.py:6-23` の実装は本文抽出後casefold、除外値全体casefold→frozenset。追加Unicode正規化なし | AD-2/9/10と一致。技術の振舞いを現コード・試験で確認し、一般論から補っていない |
| sorted / int / divmod / json | `aggregator.py:37-39`、`__main__.py:148-149`、`formatters.py:5-29` の実コード。整数half-upとJSON文字列化の具体的実装あり | 既存AD-2/6/7に現実の根拠あり。依存追加なし |
| Python3.12側の版 | Phase08 `08-BASELINE.md` を出典とするspine/既存記録、Phase08 ACCEPTANCEの版別run、Phase09 SUMMARY/VERIFICATIONの両指定版記録 | 歴史的観測seedとして扱う。今回はPython3.12.15/pytest9.0.3を新規起動確認したとは主張しない |

### 今回直接取得した公式web

- <https://docs.python.org/3.14/library/collections.html>
  - 応答タイトル：`collections — Container datatypes — Python 3.14.10 documentation`。
  - 本文にCounterの存在・計数用途とCPythonソースへのリンクがある。
- <https://docs.python.org/3.14/library/argparse.html>
  - 応答タイトル：`argparse — Parser for command-line options, arguments and subcommands — Python 3.14.10 documentation`。
  - 本文にArgumentParser、add_argument、parse_args、help/usage/errorの説明がある。

公式文書の表示版 **3.14.10** と実測 **3.14.9** は区別する。公式サイトの追従版を実行版・最低対応版・更新必須版と取り違えていない。casefold/divmod/json/sorted等については、過去web確認を記したmemlogだけを証明にせず、今回読んだ実コードと試験を現実照合の根拠とした。

## 2. 全committed decisionsの現実照合

| Decision | 現実の根拠 | 検査結果 |
| --- | --- | --- |
| AD-1 配線と計算責務 | `__main__.py:7-10,124-153` が各葉をimportして配線・stdout/stderr・終了を所有。各葉の全文にCLI逆依存なし | pipes-and-filters / core-shellは既存構造の採録。架空の分割・未実装責務ではない |
| AD-2 キー・順位・共通pairs | `tokenizer.py:19-23`、`aggregator.py:6-8,37-39`、`formatters.py:13-29` | casefold済みstr、頻度降順/語昇順のtuple列、formatter順序保存を確認 |
| AD-3 入力失敗 | `sources.py:17-22`、`__main__.py:136-140` | UTF-8読取、OSError/UnicodeDecodeError→InputError、CLI通知・終了1、失敗時stdoutなし。BOM追加除去・出力失敗保証を創作していない |
| AD-4 状態・運用境界 | 全製品moduleと `pyproject.toml`、`main`内のローカル値 | 1呼出し同期処理、入力read-only。DB・ネットワーク・共有cache・provider・独自認証の実体なし |
| AD-5 分母とpairs分離 | `aggregator.py:16-18`、`__main__.py:141-151`、`formatters.py:13,23` | 除外後Counterから割合時だけ全件総和、全選別/top前、同じpairsと別keyword引数。新max段階を分母へ混入していない |
| AD-6 共有百分率 | `formatters.py:5-10,13-29` | 整数divmodとhalf-up、小数2桁、text `%` / JSON string、floatなし。空列はhelperを呼ばない |
| AD-7 選択後表示順 | `aggregator.py:37-39`、`__main__.py:147-151` | 頻度top後にwordのみsorted、新列を両形式へ共通配線。formatter/top APIにsort引数なし |
| AD-8 最小回数 | `aggregator.py:21-23`、`__main__.py:95-97,129-130,144` | 包含下限、新Counter、既定1、全件分母保持。新maxへ先行接続 |
| AD-9 最小長 | `aggregator.py:32-34`、`__main__.py:71-73,103-107,131-132,146` | casefold後strのlen、新Counter、max後/top前。完全名限定の現実を反映し、旧省略形仕様を無断で現行化していない |
| AD-10 指定語除外 | `tokenizer.py:9-11`、`aggregator.py:11-13`、`__main__.py:82-93,135,141-143` | 値全体casefold・完全一致・非破壊・分母前。trim/分割/NFC/既定除外なし |
| AD-11 最大回数 | `aggregator.py:26-29`、`__main__.py:20-27,98-102,133-145` | Noneは全件独立コピー、包含上限、新Counter、正整数の事前検証、min→max→length。上下限逆転でもreadへ進み、有限既定なし |

`.memlog.md` の古い各decisionは追記時点の経路を記録している。後続のdecisionによって除外・下限・上限が接続され、現spineに蒸留されているため、初回の全件分母説明を現在の除外前分母へ読み替えなかった。最新の最大回数decision/eventは実コードの配線と一致する。

## 3. 下位契約・試験証拠の実在

- `tests/test_aggregator.py:10-32` は上限一致/超過/None/空/巨大整数、Counter型・別identity・入力不変を独立固定値で確認する。
- `tests/test_cli.py:182-275` は実CLIの固定stdout/stderr/exit、casefold合算、包含上限、全条件、top前選別、top後word整列、33.33/28.57、D-19単独JSON例を持つ。
- 同 `:317-419` のpipelineは製品関数を実行するspyで、Counter identity、順序、総数7、割合なし時の総数未呼出し、formatter一度を検査する。stubの固定戻り値だけで結線を認定していない。
- CLIのASCII全体一致と桁数原因通知は `__main__.py:20-27`、完全名限定は `:71-73`、全parse後の範囲順は `:126-137` に実装される。今回のdigit-limit/help/input-errors試験も成功した。
- 同 `tests/test_cli.py:14-86` は固定追加前commitの6sourceを取得して旧新CLIを比較する。現行製品を期待値生成に使うだけの循環ではない。
- 同 `:89-179` に隔離コピーでの7故障・AssertionError・復元・同node・作業source不変のharnessが存在する。今回は変異試験を新規実行していない。
- `09-03-SUMMARY.md:118-119` は両版各4265 passed / 10 subtestsを記録。`09-VERIFICATION.md:177-202` は独立3.12全suiteと保存済み両版原本監査を区別する。spine:256はこの既存実行記録を出典とし、本更新の全suite再実行とは述べていない。
- `09-VERIFICATION.md:107-125,206-243` の技術15/15、全33Scenario対応、7故障表は実source/testの名前・契約と一致する。今回保存JUnitの全原本を再解析したという主張はしない。

## 4. 今回の新規実行

実際に実行したコマンド：

```bash
python3 --version
python3 -m pytest --version
PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/reality-max-count-tests" tests/test_aggregator.py tests/test_cli.py::test_max_count_tracer tests/test_cli.py::test_max_count_pipeline tests/test_cli.py::test_max_count_help_contract tests/test_cli.py::test_max_count_composition tests/test_cli.py::test_max_count_digit_limit tests/test_cli.py::test_max_count_input_errors
```

実tool結果：

```text
Python 3.14.9
pytest 9.2.0
78 passed, 4 subtests passed in 2.72s
exit_code: 0
```

bytecode・pytest cacheの書込みは無効化し、試験一時ファイルは指定TMPDIR配下。これは現行3.14環境の対象試験であり、全4265件、3.12、旧新網羅比較、7変異を今回再実行したという証拠ではない。

## 5. starter不要・適用限界

- 既に `wordfreq/` の実module・`python3 -m wordfreq` 入口・pyproject・実CLI試験があり、新starterで埋める欠落はない。AD-11は既存Counter選別と既存parser/配線への小さい追加である。
- console-script生成やframework scaffoldを前提としない。starter選定やそのlive defaultsの検証は非該当であり、未調査starterへの依存を「不要」と言い換えたわけではない。
- argparseのprivate hook（`_parse_known_args`、`_parse_optional`、`_get_option_tuples`）は現コードに存在し将来版互換の一般保証にはできない。ただしspineは観測seedと両指定ローカル環境に限定し、全Python/OS対応・恒久互換性を宣言していないため、今回の未確認技術選択には該当しない。
- 全入力読込・全語計数・全件sortの現実をStructural Seedが明示し、大容量/ストリーミング/メモリ上限を保証しない。DB/クラウド/監視等の選定調査を今回追加する必要はない。

## 6. 上位findingsと未解除事項

**修正を要するreality finding：なし。**

既存の `09-VERIFICATION.md` はfrontmatter passedと本文human_neededが併存するが、製品spine:256は本文の人確認7項目と未解除状態を明示的に優先して保持する。spineのfinal、技術truth15/15、既存UAT pass/completeを人受入の根拠へ昇格していない。

REQ-19/20/21の `unclassified/unresolved/null/flagged`、禁止条件の `unverified/flagged`、先行人受入、Phase06 low security OPEN2は未解除。これらの保持は本レビューのPASSと両立し、レビューが解消・承認を代行するものではない。

```json
[]
```
