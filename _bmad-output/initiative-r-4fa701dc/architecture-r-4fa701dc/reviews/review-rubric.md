# Reviewer Gate — 単語先頭表示 / 公式 rubric walker

## 判定

**PASS（rubric walker単独）。設計を差し戻す指摘なし。** 下位のCLI・formatter・試験が独立して実装されても共有契約が分岐する穴は、今回の照合範囲では認めない。これは実装完了、製品試験成功、他レンズを含む総合Gate、人の受入を意味しない。

## 方法と対象

- 基準: インストール済み `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist。
- 対象: `architecture-r-4fa701dc.md` 全文と同フォルダの `.memlog.md`。
- 直接照合: 今回のPRD全文、製品親spine全文、`openspec/changes/r-4fa701dc/specs/` の4差分全文、`wordfreq/__main__.py`・`formatters.py`・`aggregator.py`、`tests/test_formatters.py` 全文、`tests/test_cli.py` の関連箇所、`pyproject.toml`。
- 公式architecture/reviewのcustomizationをresolverで取得。独立rubric walkerという委任に限定し、configured reality/adversarialや汎用編集レンズを代行しない。他レビュー本文は判定根拠にしていない。
- 製品・試験・仕様・親・対象spine・memlogを変更せず、ボード操作なし。新規出力は本報告のみ。

## 決定論的検査

実行コマンド（作業場所は依頼指定root）:

```text
uv run /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/skills/bmad-architecture/scripts/lint_spine.py --workspace _bmad-output/initiative-r-4fa701dc/architecture-r-4fa701dc
```

実出力は終了0、`ok: true`、`total_findings: 0`、`findings: []`。機械検査の成功だけを意味的適合の根拠にはしていない。

## Good-spine checklist

| 観点 | 判定 | 根拠 |
| --- | --- | --- |
| 下位の実分岐点を閉じ、欠落させない | PASS | AD-401が公開署名・形式分岐・共通pairs・文字列表現、AD-402がparser所有・完全名限定・help優先、AD-403が試験証拠と既存保護境界を固定。下記の分岐表で照合した。 |
| 各ADのRuleが強制可能でPreventsを実現する | PASS | 3決定とも具体的な呼出し・禁止・固定期待・差分/検証記録で違反を識別できる。強制方法は次節。 |
| Deferredが互換不一致を許さない | PASS | 116–120行。コードへ委ねるのは変数・ファイル分割で、署名・共有値・処理順・シナリオ意味は委ねない。詳細は4仕様差分に固定。未保証領域の再開条件もある。 |
| named techの現実根拠 | PASS（既存技術継承の範囲） | Python/argparse、標準ライブラリ、wordfreq、pytestは既存コード/宣言と結び付く。Stackは観測seedで最新版採用の決定ではない。93行は公式3.14文書の確認と実測版との差を明示。独立reality担当のweb再検証までは本担当の成果に含めない。 |
| brownfieldを追認し矛盾しない | PASS | 現行CLIの限定prefix除外、検査順、選別→top→sort、formatterの純粋性・共通整数丸めを維持。未実装のword-firstを実装済みとは扱わない。 |
| ticket/PRDの全要求 | PASS | FR-401〜405、RULE-401〜403を下記で個別追跡。 |
| 親ADの弱化・矛盾がない | PASS | 親AD-1〜12をID維持で継承。指定時text列交換とhelp期待の限定更新は今回PRD/仕様の明示差分に限定され、共通集計・既定出力・既存説明保護を弱めない。 |
| altitude所有の全次元が決定/Deferred/問いに収まる | PASS | 機能境界・データ・状態・失敗・検証・配備・環境・外部基盤・運用・権限・性能・対応環境の扱いを後記の表で確認。新規阻害未決を隠す次元は認めない。 |

## 下位実装の分岐点と各ADの強制可能性

### AD-401（66–70行）

| 分岐点 | 固定契約 / 検査方法 |
| --- | --- |
| CLIとformatterで引数名・位置・既定が食い違う | `format_text(pairs, *, total_count=None, word_first=False)` を型付きで固定。text指定時のみTrue、未指定text/全JSONは既存呼出し形を維持。署名・呼出し検査で識別可能。 |
| 列交換をpairsや集計経路で実施する | pairsの意味・順序・非破壊を維持し、文字列化の各ペア直接整形に限定。JSONの新フラグ・文字列の分割再結合・形式別再集計/ソートは禁止。 |
| 割合列移動、精度差、空時0除算 | 第3列に共通helperの値を追加し、親AD-5/6の総数と整数half-upを使用。空textは0バイト。固定文字列と空総数0の試験で反証可能。 |
| JSONの構造だけ同じで表現が変わる | 型・キー順・配列順・ASCII escape・空白・改行まで既存表現を維持。AD-403の生文字列照合が検出する。 |

RuleはPreventsにあるpairs組順交換、JSON漏出、文字列後加工、形式別計算をそれぞれ明示禁止しており、実装担当に両立しない裁量を残さない。

### AD-402（72–76行）

| 分岐点 | 固定契約 / 検査方法 |
| --- | --- |
| 一方が全省略形を無効化する | 既存 `_get_option_tuples` の完全名限定集合に追加し、全体の `allow_abbrev` は無効化しない。既存コード87–89行と整合する。 |
| 値あり/反復/位置引数の解釈が分かれる | store_true・既定False、反復同値、位置引数非消費を固定。true/false/空の等号値はaction処理の引数エラー。 |
| JSONなら不正指定を無視する | parserで形式分岐前に検査し、両形式で入力取得前・stdout空・終了2。 |
| helpとの優先が先走査で逆転する | 先行help→成功、先行値付き→終了2、短縮形+helpは両順序でhelp成功。argv先走り拒否禁止。 |
| 新指定が既存の失敗順を変える | 解析→top→min-count→min-length→指定max-count→指定max-length→入力と終了1の入力失敗を維持。`--`と既存省略形も保持。 |

action処理時の値拒否とparse_args完了時の未認識拒否を区別しており、同じ「不正引数」扱いによるhelp順の互換不一致を閉じている。helpの6説明要素も実装/試験間の共有契約になる。

### AD-403（78–82行）

- 全4差分の全シナリオを固定期待stdout・stderr条件・終了コード・入力取得有無で照合するため、単なる出力存在や同じ数字語による誤合格を許さない。
- formatterのFalse/True、None/正整数/空総数0、意図的非頻度順pairs・非破壊を要求する。CLIの全形式/割合/指定有無と既存条件への接続は単体と統合の責任境界を補う。
- 丸めの `3.13%`、JSON生文字列、追加前未指定出力を固定し、自己比較だけでの互換認定を防ぐ。
- help既存4件の更新は幅20/40/80と割合help1件に限定。追加word-firstブロック以外の説明全体・必須キー検査を維持し、max-length検証、既存 `%` 2個、help全体 `%%` 禁止を残す。
- tracer・変異注入・target対応・証拠検査と他試験は保持。試験コード外のJUnit境界照合・失敗一覧前後比較にinterpreter/コマンド/出力ファイルを記録し、試験の削除・skip・期待弱化・版別製品分岐で合格させない。

これらは試験差分、固定期待、実行記録から監査可能であり、Preventsの誤合格・表現変更見逃し・既存検出器弱化を実際に禁止する。現時点でその試験が追加/実行済みだという判定ではない。

## 全要求の追跡

| 要求 | 設計拘束 | 仕様/確認内容 |
| --- | --- | --- |
| FR-401 | AD-401/402/403 | 値なし完全名・反復・位置引数・2列の固定出力・不正値/省略形・空/失敗。 |
| FR-402 | AD-401/403、親AD-5/6 | 第3列の割合・全選別/top前かつ除外後分母・half-up・末尾ゼロ。 |
| FR-403 | AD-401/403 | JSON呼出し/署名不変、指定有無の生文字列、percent別期待、非ASCII escape。 |
| FR-404 | AD-402/403 | 入力不要help、値なし/既定無効/完全名/text2列/割合3列/JSON不変、helpと不正値/短縮形の両順序。 |
| FR-405 | AD-403 | 4差分全シナリオと既存回帰、固定期待、入力取得の有無、限定help保守と試験外証拠。 |
| RULE-401 | AD-401/402 | CLI/formatter既定False、未指定呼出しと既存出力維持。 |
| RULE-402 | AD-402 | 新指定と上下限は完全名限定、他の一意な省略形は維持。 |
| RULE-403 | AD-401/403、親AD-1/2/5〜12 | 集計/除外/選別/top/行順/回数/割合を不変とし、textの2列位置だけ交換。 |

4差分の接続も照合済み。result-orderingはtop後行順と空、word-frequency-percentageは第3列と既存未指定表現、cli-parser-test-compatibilityはhelpだけの明示例外に対応する。word-first-outputの全条件併用、丸め、入力失敗、非ASCII、help優先等をAD-403の「全シナリオ」から除外する裁量はない。

## brownfieldと親整合

- 現行 `__main__.py:165–176` の計数→除外→総数→最小回数→最大回数→最小長→最大長→top→sort→formatterという単一路線を維持。新しい列順は最後のtext整形だけに接続できる。
- 現行 `formatters.py:5–29` は整数丸めと直接整形・JSON dumpsを所有する。text署名のkeyword追加は既存一引数とtotal_count呼出しを壊さず、JSON関数には変更を要求しない。
- `aggregator.py` の非破壊Counterと共通pairs契約を変えない。列順のために計数/選別へ新フラグを導入しない。
- 親AD-10の「formatter公開契約を変えない」は先行除外実装の拘束として、共通pairs/total_countと既存呼出し互換を保持する。今回FRの明示的なtext任意keyword追加を否定する新たな親衝突とは認めない。
- 親Deferredの試験保守限定は先行保守の記録。今回差分が明示的に許可したhelp4件だけの例外を採用し、既存2行保守・target・検出力を維持するため、無制限な下位上書きにならない。
- 古いsort/percent未実装・旧省略形許可記述を復活させない優先関係がPRD88行、対象117行、親Deferredに揃っている。

## Deferredと運用・環境の次元

| 次元 | 所有/扱い | 評価 |
| --- | --- | --- |
| モジュール・依存方向 | 親AD-1、図、Structural Seed | CLI compositionと純粋formatterを維持。 |
| データ形・状態変更・保存 | 親AD-2/4/5、AD-401 | 共通pairs/総数、非破壊、一呼出し寿命、新共有状態・移行なし。 |
| CLI/公開互換・失敗 | AD-401/402、親AD-3 | 既定・形式・help・診断・終了・入力未読を固定。 |
| 配備単位・実行環境 | 97–99行、親AD-4 | ローカル単一同期Pythonプロセス、既存 `python3 -m wordfreq`。サーバー化なし。 |
| provider/infra/ネットワーク | 99行、親AD-4 | 外部provider・DB・ネットワーク・認証基盤を追加しない。 |
| セキュリティ・権限・秘密 | 親AD-4と99行 | 入力読取りのみ・実行ユーザーOS権限、秘密管理基盤なし。既存low security OPEN2を解除しない。 |
| 運用・観測 | stdout/stderr、AD-403 | 正常/失敗分離、ローカル試験と検証記録。監視基盤なし。 |
| OS/Python対応・導入/CI/リリース | Deferred 118行、親270行 | 配布要求承認時に再検討。今回のローカル確認を両Python成功や全環境保証へ拡大しない。 |
| 性能/大容量/ストリーミング | Deferred 119行、親210/271行 | 別要求時に再検討。新たな制限・保証は導入しない。 |
| 出力書込み失敗 | Deferred 119行、親AD-3/269行 | 今回保証外で、入力失敗契約を拡張解釈しない。 |
| 検証/受入/利用者成果 | AD-403、Deferred 120行 | 実装試験・人受入・成果を分離。先行human_needed/flags/Nyquist/source-scope/UI hook保留を継承。 |
| 下位の局所実装 | Deferred 116–117行 | 変数・試験分割のみ委譲。署名/共有値/順序/診断条件は確定済み仕様が拘束。 |

この機能altitudeで、環境・基盤・運用を黙って下位の自由判断にしている次元は認めない。対応環境未保証は明示した非保証であり、既存互換性を任意に変更してよいという委任ではない。

## 指摘と検証限界

- Critical / High: なし。
- その他の修正要求: なし。追加の設計決定・質問・Deferredへの移動を要求しない。
- 製品suiteや両Pythonでの実行は行っていない。今回実行したのは公式spine lintのみ。既存試験の参照は契約と検出器保護の設計照合であって、新機能試験の合格ではない。
- 既存の人受入、未分類/禁止flag、低risk OPEN2等は対象120行どおり保留継続。他レンズと親Gateの判断を先取りしない。
