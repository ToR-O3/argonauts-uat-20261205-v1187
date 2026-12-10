# 単語先頭表示 — 独立 reality / technology レビュー

## 判定

**PASS（文書確定のreality / technology観点。訂正を要する新規所見なし）。**

AD-14は現コード・採用仕様・Phase15記録に裏付けられ、採用技術の存在と用途は公式web資料でも確認できた。AD-1〜13の基礎となる既存責務・データ経路も実コードに対応する。訓練知識だけを根拠にした、新しい依存・最新版・starter既定値・全環境保証は認められない。

これは製品の全試験成功、Python 3.14のpytest検証、旧総合監査完了、人受入、利用者成果の実証を意味しない。それらの未検証・未完了は維持する。

## 依頼されたレビュー規準

> Verify every committed decision was web-researched or reality-checked rather than asserted from training data: current library/framework versions, that each named technology still exists and fits, and — greenfield — the live defaults of any starter it leans on. Flag anything that could be out of date and wasn't confirmed against the web, the existing project, or the current starter.

対象はbrownfieldの製品骨格更新。AD-14の追加とAD-1〜13の継承を、web・既存プロジェクト・保存検証記録で照合した。greenfield starterの採用はなく、そのlive defaults監査は非該当である。文体・全体構造の批評や別設計の提案は行わない。BMad reviewの参照手順を確認したが、uv禁止のためresolverは実行せず既定customize.tomlを直接読んだ。本報告は依頼で指定された独立technologyレンズのみであり、別レンズの結論は判定根拠にしない。

## 対象と読取資料

基準root：
`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-4fa701dc/work`

以下のパス表記はこのrootを基準とする。

- `_bmad-output/product/architecture-product/architecture-product.md` 全文。
- `wordfreq/__main__.py`、`formatters.py`、`aggregator.py`、`tokenizer.py`、`sources.py` 全文。
- `pyproject.toml` 全文。
- `.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md` 全文。
- 同ディレクトリの `15-VERIFICATION.md` 本文・主要メタデータ。toolが明示したcovered_files長大行の省略部分を全読したとは扱わない。
- `openspec/specs/word-first-output/spec.md:1–100`。引数、列順、割合、JSON、空・失敗の契約を照合。

関連する先行reconcileレビューも読んだが、そのclean判定や過去のweb確認という説明だけで独立照合を代替していない。

## 主要確認事項

### 1. AD-14は標準ライブラリの現実と既存実装に一致

- 製品骨格:179–183と `formatters.py:13–22` は同じkeyword-only `word_first: bool = False` を持つ。各pairから直接列を組み立て、完成文字列の分割・交換を行わない。
- `__main__.py:177–194` では計数・除外・上下限・top・sort・reverseの後に列順を決める。`word_first=True` は指定ありtextにだけ渡され、未指定textとJSONは従来形を維持する。
- `format_json` の署名は `total_count` のみで、新引数を受けて無視する形ではない。`json.dumps(..., ensure_ascii=True)` と末尾改行が明示される。
- `__main__.py:149–154` は `action="store_true", default=False`。公式argparse文書もstore_trueを値なしの真偽action、既定Falseと説明している。完全名限定だけは既存parserの局所hookで実現する。
- `_format_percent` は既存の整数divmod方式であり、word-first用の別丸めや依存を導入していない。

**所見:** 技術の存在・用途・実装との接続が確認できる。AD-14を修正する根拠はない。

### 2. 公式文書表示版と実行版・pytest観測履歴の区別は適切

- 本レビューの `python3 --version` は **Python 3.14.9 / exit0**。
- Python 3.14 argparse公式ページの取得タイトルは **Python 3.14.11 documentation**。製品骨格:212の最新確認記述と一致する。
- built-in functions / collectionsも今回の取得では3.14.11表示。jsonページは3.14.10表示を返した。追従URLの取得結果はページ・取得経路で異なり得るため、公式ページ表示を一律に実行版や最新版の採用宣言へ変換しない。
- 製品骨格:202–208、216の3.14.10等は過去の確認記録であり、現在の全ページの版と主張していない。履歴の数値を現在値で上書きする必要はない。
- Stackは冒頭で「観測seed」と限定する。:210はpytest9.2.0を過去観測と明示し、現在の3.14環境での存在証明にしない。
- 3.12.15 / pytest9.0.3については保存された検証環境の記録として扱った。今回別途3.12の版確認・pytest起動は行っていない。親から提供されたfocused 78 passed / lint0も本レビューの独立実行結果とは数えない。

**所見:** 陳腐化し得る版数は履歴として適切に限定される。Python 3.14 pytest未検証を維持する現在の記述に矛盾はない。

### 3. argparseの非公開hook依存は存在するが、新しい保証として隠されていない

`__main__.py:38–89` は `_parse_known_args`、`_parse_optional`、`_get_option_tuples` と内部候補を用いる。公式のstore_true / allow_abbrevの説明だけで、この内部hookの将来互換性まで証明できるわけではない。

ただし、この依存は実コードに存在するbrownfieldの実装手段であり、製品骨格は局所候補除外と既存文法の保持を記述している。Python全版への恒久互換性や非公開APIの安定性を約束していない。Phase15 VERIFICATIONのT1〜T4には3.12のparser/help優先・未読等の実行記録があり、3.14はT5/H9で未検証に分離されている。

本レビューでは3.14.9の `python3 -B -m wordfreq --help` が **exit0** となり、word-firstの値なし・既定無効・完全名限定・text列・割合第3列・JSON不変を表示することを実確認した。これは3.14 parser全境界やpytest試験成功ではない。

**所見:** 将来の更新で再確認を要する実装依存だが、今回の文書に未根拠の安定性保証はない。既決の3.14未検証を新規blocker・再質問・導入要求に置き換えない。

### 4. Phase15の不完全な技術証拠を成功へ変換していない

製品骨格:326–328をSUMMARY:118–170,210–212とVERIFICATION:66,88,100,160–165,215–217へ照合した。

- 保存3.12全suiteは **12843 passed / 既知1 failed / 10 subtests passed**。全greenではない。
- 既知失敗は旧reverse仕様パスの不在。新たなword-first動作不良やWR-01と同一視しない。
- 固定省略互換4612件・六故障0/1/0・全34 Scenarioは保存証拠の要約として一致する。本レビューによる再注入・再集計とはしない。
- 旧監査の期待25対旧30+reverse7、pre/post各22 baseline不足、audit exit1は未完了・未検証のまま。
- I1第4回答のSkip (mark incomplete)を監査成功・受容とは扱っていない。SUMMARYの古い停止記録より末尾の最新処遇を優先する。
- 本文human_needed / 15/17 / FAILED 0と人確認11項目を残す。VERIFICATIONのfrontmatter passedだけを承認根拠にしない。

**所見:** 現実の不足を隠す技術断定はない。既存の未検証・risk・人受入は本レビューでも解除しない。

## AD-1〜14の現実照合台帳

| 決定 | 実コード・資料による根拠 | technology判定 |
|---|---|---|
| AD-1 配線単独所有 | main:172–195、葉モジュールのimportと関数 | CLIが入力から出力を構成し葉からCLIへ逆依存なし。 |
| AD-2 共通キー・順位 | tokenizer:19–23、aggregator:43–45、main:184–188 | casefoldと共通pairs、頻度top→表示sort→reverseに一致。 |
| AD-3 入力失敗分離 | sources:17–22、main:172–176 | UTF-8読取、InputError変換、stderr/exit1に一致。 |
| AD-4 状態寿命・ローカル処理 | 製品ソースのimport・呼出し、pyproject dependencies=[] | ネットワーク・DB・永続集計状態を導入しない。 |
| AD-5 分母とpairs分離 | aggregator:16–18、main:177–194 | 除外後・全選別前の総数別渡しに一致。 |
| AD-6 丸めと直列化 | formatters:5–10,17–31、公式divmod/json | 整数half-up共用、追加依存なし。 |
| AD-7 選択後表示順 | main:184–186、公式sorted | top後にwordだけソート。 |
| AD-8 最小回数 | aggregator:21–23、main:180 | 新Counterと包含下限。 |
| AD-9 最小長 | aggregator:32–34、tokenizer:23 | casefold後lenで選別。 |
| AD-10 除外 | tokenizer:9–11、aggregator:11–13、main:171,178 | 値全体casefold、frozenset、完全一致・非破壊コピー。 |
| AD-11 最大回数 | aggregator:26–29、main:181 | Noneを含む新Counter・包含上限。 |
| AD-12 最大長 | aggregator:37–40、main:183 | None・casefold済みlenの包含上限。 |
| AD-13 最終反転 | main:187–188、公式reversed | sort後に新list、形式分岐前。 |
| AD-14 text列順 | main:189–194、formatters:13–31、採用仕様:47–86 | text直列化だけを変更、JSON新引数なし。 |

この台帳は各決定の技術前提が既存プロジェクトに存在することを確認するもので、全要件・全入力・全過去版の試験を再実施したという意味ではない。AD番号の改番や旧決定の本文変更は行っていない。

## 依存・ビルド・starter

`pyproject.toml`は製品名wordfreq、版0.1.0、runtime依存空、build要件 `setuptools>=61` / backend `setuptools.build_meta`、dev依存 `pytest` 版未固定である。製品骨格:194,197,212と一致する。

setuptools公式Build System Supportページを取得し、PEP517 backendとしてsetuptools.build_metaが現在も説明されていることを確認した。取得ページの表示版は84.2.1だったが、これはプロジェクトの導入版・採用版を示さない。`>=61`は既存の許容範囲であり、61を最新とする記述でもない。pytest公式output文書も取得でき、保存JUnit・出力の利用が存在する技術に基づくことを確認した。今回build/install、最新pytestへの更新、対応Python下限の確定は要求されていない。

starter生成物を前提にした採用判断はない。setuptools公式例の内容を現在のpyprojectへ強制適用したり、未宣言のconsole scriptやCIをあるものとして扱ったりしない。`python3 -m wordfreq`の入口は実在し、今回helpで起動を確認できた。

## 今回確認した公式web資料

確認日は依頼コンテキストの2026-12-10。以下は本レビューが実取得したURLであり、過去レビューのURL転記だけではない。

- https://docs.python.org/3.14/library/argparse.html — 3.14.11表示。store_trueの既定False、allow_abbrev=True、help/解析APIの存在を確認。取得全文の該当箇所も検索した。
- https://docs.python.org/3.14/library/functions.html — 3.14のbuiltins/functionsページへ遷移、3.14.11表示。sorted / reversed / divmod / lenの掲載を確認。
- https://docs.python.org/3.14/library/collections.html — 3.14.11表示。Counterの存在と計数用途を確認。
- https://docs.python.org/3.14/library/json.html — 今回3.14.10表示。json.dumpsと既存エンコード用途を確認。取得の表示版を実行版と同一視しない。
- https://docs.python.org/3.14/library/stdtypes.html および https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold — 3.14.11表示。抽出結果には中間省略があるため、casefoldの全仕様をwebだけで精読したとは主張しない。実プロジェクトのcasefold呼出しを直接照合した。
- https://setuptools.pypa.io/en/latest/build_meta.html — Build System Support、84.2.1表示。setuptools build backendが現存することを確認。
- https://docs.pytest.org/en/stable/how-to/output.html — Managing pytest’s output。出力・検証記録の用途を確認。現在の3.14環境へのpytest導入有無・版はこのweb資料から推定しない。

## 実行・制約・問題

成功した独立実行は `python3 --version` と `PYTHONDONTWRITEBYTECODE=1 python3 -B -m wordfreq --help` のみ。いずれも固定rootをworkdirとして終了0だった。helpが起動した事実をもって、3.14のpytest前提・全suite・非公開hook全境界を検証済みにしない。

追加のpython -cによるformatter/parser直接spot-checkを一度試みたが、single-queryの承認ポリシーにより実行前BLOCKEDとなった。設定変更・迂回実行はせず、このassertion群の成功を主張しない。許可されたversion/helpと静的コード照合を用いた。

uv・pytest・kanban操作、依存導入、製品コード変更、仕様変更、Phase記録変更、旧監査修復、再質問は行っていない。raw JUnit原本の全再解析やPhase01〜13全記録の再確認も本レビューではしていない。

## 訂正要求と引継ぎ

**新規訂正要求：なし。** 既存のPython3.14 pytest未検証・旧監査未完了・既知1試験失敗・人確認・未分類flags・未受容riskをそのまま引き継ぐ。レビューPASSをそれらの解除へ用いてはならない。

作成ファイルは本レビューのみ。製品骨格本文を含む他ファイルは変更しない。
