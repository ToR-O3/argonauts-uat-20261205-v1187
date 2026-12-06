# Reviewer Gate — 最小単語長反映の rubric walker

## Verdict

**PASS — good-spine 基準に対する阻害指摘なし。** initiative 層から一段下の feature が独立に進んでも食い違いやすい所有権、共有データ、両選別・top・表示順・割合分母の接続を固定している。G2/I1 の完全名限定・仕様無訂正を既決として扱い、技術検証と人の受入を分離している。これは骨格の適合判定であり、人の受入の承認ではない。`human_needed` と禁止条件の `unverified` / `flagged` は維持する。

重大度別の指摘: critical / high / medium / low ともなし。必須修正なし。

## 対象・方法・制約

- 対象: `_bmad-output/product/architecture-product/architecture-product.md`（193行）。
- 方法: 公式 `bmad-architecture/references/reviewer-gate.md` の good-spine checklist に限定した独立 rubric walker。別担当のレビュー結果は判定根拠に利用していない。
- 文書の修正・設計決定・承認済み仕様の訂正は行わない。書込み先は本報告のみ。uv は実行していない。
- 公式 lint 指摘0と親の全pytest `1551 passed / 10 subtests` は依頼時に提供された共有証拠であり、本レビュアーの再実行値とは呼ばない。

## 読んだ入力

- 製品骨格全文と同フォルダ `.memlog.md` 全文。
- 製品PRD `../prd/prd-product.md` 全文。
- 最小単語長の追加PRD、feature spine AD-101〜103、採用済み `openspec/specs/minimum-word-length/spec.md` 各全文。
- `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md` と `06-VERIFICATION.md` 各全文。
- `wordfreq/__main__.py`、`aggregator.py`、`tokenizer.py`、`sources.py`、`formatters.py`、`pyproject.toml` 各全文。
- `tests/test_aggregator.py` 全文、`tests/test_cli.py:1325–1424` の実配線試験。試験名検索で最小長・既存回数・割合・表示順の対応箇所も確認。
- Python 3.14 公式の組込み型・collections・argparse の現行ページを取得し、Counter の用途を照合。公式ページは3.14.10で、実行環境3.14.9とは区別した。

## 1. 一段下の分岐防止

| 分岐しやすい選択 | 固定する場所 | 判定 |
|---|---|---|
| 計数・長さ選別を形式別に実装するか、共通経路に置くか | AD-1、AD-9、依存図 | PASS。CLIのみ配線し、aggregatorのみ純粋選別を所有 |
| 元の語長かcasefold後か、バイト・書記素・NFCを使うか | AD-2、AD-9 | PASS。正規化済みキーの `len`、符号位置数、追加正規化なし |
| 回数・長さ選別とtop・sortの前後 | AD-1、AD-7〜9、Structural Seed | PASS。回数→長さ→頻度top→表示整列を共通固定 |
| 割合分母を候補・表示語だけから求めるか | AD-5、AD-8、AD-9 | PASS。両選別前の全件counts由来、元計数不変 |
| 新しい部品にI/Oや終了責務を持たせるか | AD-1、AD-3、AD-4 | PASS。葉間・逆依存禁止、CLIのみ副作用と終了を所有 |
| 前方一致の旧仕様を再適用するか | AD-9末尾、Deferred最小単語長 | PASS。G2/I1優先と具体的な拒否結果を明記 |
| sort/percentを未実装扱いへ戻すか | Deferred、現行接続、受入説明 | PASS。古い下位文書を来歴として分離し導入済み接続を保持 |

initiative の共有契約として必要な分岐点に欠落を認めない。局所変数、試験関数の分割、内部パーサ実装の選択は共有意味を変えない範囲に閉じている。

## 2. Binds / Prevents / Rule の実効性

| AD | Bindsと防止対象 | Ruleの拘束力・現コードの対応 | 判定 |
|---|---|---|---|
| AD-1 | 全FR、責務混入・形式別経路 | モジュール別の単独所有、依存方向、全パイプラインを指定。CLI:6–9,66–81 | PASS |
| AD-2 | 正規化・順位・両形式の不一致 | casefold済みキー、順位、共通ペア、formatterでの再処理禁止。tokenizer:18、aggregator:26–28 | PASS |
| AD-3 | 入力失敗時の正常出力・多重終了 | InputError境界、stderr、CLI終了、失敗時の後続禁止。sources:17–22、CLI:66–70 | PASS |
| AD-4 | 状態混入・未承認基盤 | 呼出し単位のローカル同期状態、読取りのみ、DB/通信等の禁止 | PASS |
| AD-5 | 表示和の分母・再計数・ペア破壊 | 元counts保持、別渡しtotal_count、None/0/正数の前提を指定。CLI:71–79 | PASS |
| AD-6 | 丸め・型・未指定互換の不一致 | 単一helper、整数half-up、2桁、text/JSON差分と未指定互換。formatters:5–29 | PASS |
| AD-7 | 語順でのtop先行・形式別sort | top後CLI一か所のみ、新列、形式分岐前。CLI:75–79 | PASS |
| AD-8 | 合算前/top後選別・元計数破壊 | inclusiveな回数条件、新Counter、元回数保存、総数保持。aggregator:16–18、CLI:72–75 | PASS |
| AD-9 | casefold前の長さ・top後除外・形式別処理 | 検証済みN、`len(word) >= N`、新Counter、再正規化禁止と配線を指定。aggregator:21–23、CLI:37–39,64–79 | PASS |

各Ruleは担当・入力・出力・禁止操作が観察可能で、対応するPreventsの分岐を実際に塞ぐ。AD-2等の既存Binds欄にFR-7を機械的に追記していないことは欠落としない。AD-1・4・9と能力マップでFR-7への横断拘束が明示されている。

## 3. 全要求の照合

| 要求群 | 骨格への着地 | 判定 |
|---|---|---|
| 製品 FR-1〜3 / RULE-1〜3 | AD-1〜4、能力マップ。入力・正規化・順位・両形式・入力失敗分離を維持 | PASS |
| 製品 FR-4 / RULE-4 | AD-5〜6。両選別前分母、共通丸め、未指定互換 | PASS |
| 製品 FR-5 / RULE-2 | AD-2、AD-7。頻度選択と表示順の分離 | PASS |
| 製品 FR-6 / RULE-5 | AD-8。正規化合算後、包含下限、元回数保持、top前 | PASS |
| 製品 FR-7 / RULE-6、追加 FR-101 / RULE-101〜102 | AD-9。casefold後符号位置数、包含境界、既定1/明示1互換 | PASS |
| 追加 RULE-103 | feature AD-101と採用仕様への委譲。引数検査はCLI所有、G2/I1差分を限定優先 | PASS |
| 追加 RULE-104 | AD-9、図。長さ選別をtop前に実施 | PASS |
| 追加 RULE-105〜106 | AD-5、7、9。既存sort/percentの接続を採録、追加・削除は要求しない | PASS |
| 追加 FR-102 helpとMVP試験 | 能力マップ164行、170・189行。下位契約・試験への導線と人の明瞭性確認を分離 | PASS |
| Non-goals・初回範囲・成果指標 | AD-4、Deferred、能力マップ168行。範囲追加の再検討条件と成果未検証を維持 | PASS |
| Change boundary・補足前提の扱い | 176・189行。旧仕様無訂正、旧sort/percent記述は来歴、実装照合を依頼者承認にしない | PASS |

詳細なCLI文法や書式をinitiative本文へ複製せず、既決の下位契約に委ねる判断は適切。完全名限定については優先規則が具体化されているため、委譲が旧仕様への逆戻りを許さない。

## 4. Brownfield・継承整合

- 現コードは全件計数を一度だけ行い、割合指定時のみ総数を取り、回数選別→長さ選別→top→任意word整列→formatterへ流す。AD-1・5・7・8・9と一致。
- `filter_by_length` は新Counterを返し、キーのlenのみ検査。tokenizer・入力取得・formatterを再実装しない。AD-9の語長単位・非破壊・実回数保持と一致。
- `WordfreqParser._get_option_tuples` はmin系を省略候補から外し、min-lengthは通常の `type=int`。既存min-countのASCII整数規則との違いも維持されている。
- 本書は親なしの製品spineで、自身をparent_spineとして指定されたことを明示している。外部親からの継承弱化はない。下位featureのAD-101〜103を改番・改訂せず、現環境への適用とG2/I1による限定除外を記載している。
- 既存AD-1〜8のIDは維持し、AD-9追加と接続上の明確化に留まる。仕様の古い前方一致記述との違いは承認済みの扱いであり、新たな設計衝突として再質問しない。

## 5. 運用・環境を含む全次元

| 次元 | 決定／延期の場所と意味 | 判定 |
|---|---|---|
| 構成・依存方向 | Design Paradigm、AD-1、依存図 | 決定済み |
| データ契約・変換・状態更新 | AD-2、5〜9。元counts不変、別Counter、新表示列 | 決定済み |
| 入力・出力・失敗 | AD-3と下位契約参照。stdout書込み失敗の追加保証は要求発生時に検討 | 決定／条件付き延期 |
| 配備・実行・環境差 | Structural Seed、Deferred。ローカルpackageを `python3 -m wordfreq`、対応OS/Pythonや配布方法は配布要求時 | 決定／条件付き延期 |
| infra/provider・ネットワーク・永続化 | AD-4。DB、共有cache、外部provider等を導入しない | 決定済み |
| 運用・監視・秘密・認証認可 | AD-4、145行。OS権限に従い、新しい認証・秘密管理・監視基盤なし | 現行範囲で決定済み |
| 性能・容量・ストリーミング | 145行とDeferred。全入力・全語・全件sortを観測し、大容量等は範囲変更承認時 | 明示的延期 |
| build・依存・更新 | StackとDeferred。既存標準ライブラリ／setuptools／pytest宣言を変更せず、配布時に更新方針を決める | 決定／条件付き延期 |
| 自動検証・人の受入・成果 | 170・172・189行とOpen Questions。人確認3項目、禁止条件2件を保持 | 境界決定済み |

initiativeが所有すべき次元の丸ごとの沈黙はない。サービス向けHA、遠隔監視、秘密管理等を人工的な未決へ追加する必要はない。Deferredには再検討条件があり、現行実装の独立選択に共有意味を委ねていない。

## 6. 技術現実確認・実行証拠

公式ページ:

- https://docs.python.org/3.14/library/stdtypes.html#str.casefold
- https://docs.python.org/3.14/library/collections.html#collections.Counter
- https://docs.python.org/3.14/library/argparse.html

取得した公式ページは3.14.10。Counterのmappingからの生成、argparseによる整数変換・既定値・helpという利用は現実の標準ライブラリと整合する。実環境の観測は `Python 3.14.9` / `pytest 9.2.0`、製品版はpyprojectの `0.1.0`。骨格はこれらを観測seedとしており、最新版採用や他Python版の互換保証とは主張していない。private parser hookの将来版互換を保証に拡張しない。

本レビュアーが独立に実行した限定試験:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider \
  --basetemp="$TMPDIR/min-length-rubric-check" \
  tests/test_aggregator.py \
  tests/test_cli.py::test_min_length_full_pipeline \
  tests/test_cli.py::test_min_length_help_contract
```

**実出力: `12 passed, 4 subtests passed in 0.17s`、終了0。** 回数・長さ選別の非破壊、実関数による全配線と両形式、全件分母、top後sort、help契約の対応を裏付ける。全suiteの独立再実行ではない。

補助的な初回バージョン照合コマンドは `python3 -c` を含んだため承認gateに拒否され、未実行。その後 `python3 --version` と `python3 -m pytest --version` に切り替えて上記観測と限定試験を実施した。uv・依存install・設定変更で回避していない。

## 指摘・処置

指摘なし。autofix／discuss／新規Deferred追加は不要。G2/I1再質問、仕様訂正、他者ファイル修正、人の受入待ちの解除を提案しない。骨格のPASSと、Phase06本文の `human_needed`、P1/P2の `unverified` / `flagged` は同時に成立する。
