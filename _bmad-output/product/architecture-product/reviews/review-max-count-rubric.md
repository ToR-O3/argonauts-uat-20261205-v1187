# Reviewer Gate — maximum count / good-spine rubric walker

## 判定

**PASS（アーキテクチャ文書の意味的整合に関する判定）。修正を要求する findings なし。**

最大回数の追加によって下位の実装単位が分岐し得る API、包含境界、未指定、非破壊性、処理順、割合分母、上下限逆転、引数解析・範囲検査、両形式、試験責務は、AD-11 と既存AD、既決のfeature契約への参照で拘束されている。人の受入・利用者成果・flag解除の判定ではない。

## 対象・手法・制約

- 対象：`_bmad-output/product/architecture-product/architecture-product.md` 全文（確認時262行）。initiative高度の現状採録として、公式 `bmad-architecture/references/reviewer-gate.md` の good-spine checklist を独立評価した。他reviewerの結論は根拠に使用していない。
- 公式lint指摘0は依頼文で与えられた前提。今回lintを再実行したとはしない。`uv`、Kanban lifecycle、対象spine・PRD・仕様・コードの編集は実施していない。
- 直接照合：製品PRD、最大回数feature PRD・spine、採用済み `openspec/specs/maximum-word-count/spec.md` 全文、Phase09 CONTEXT、09-VERIFICATIONの技術証拠・人確認定義、製品5モジュール、`pyproject.toml`、最大回数のunit・CLI試験の関連箇所。
- 実行確認：`python3 --version` は `Python 3.14.9`、`PYTHONDONTWRITEBYTECODE=1 pytest --version` は `pytest 9.2.0`、終了0。今回全suite・版間互換試験・故障注入を再実行していない。4265 passed等は既存検証記録としてのみ評価した。
- 技術照合：Python3.14公式Counter・argparseページを今回取得し、名前・用途が実在することを再確認した。観測環境版と公式文書追従先を区別する対象文書の記述を維持する。今回「Pythonの最新リリース番号」や全対応版の保証を新たに認定しない。
- レポート以外の作業tree変更は行っていない。開始時から存在する変更・削除・未追跡ファイルをレビューによる変更とは扱わず、復元もしない。

## Good-spine checklist 全項目

| 公式項目 | 評価 | 独立照合と理由 |
|---|---|---|
| 下位単位が独立実装すると衝突する実際の分岐点を固定し、漏れがない | PASS | AD-1/2が責務・共通pairs・依存方向、AD-5/6が分母と丸め、AD-7が選択後表示順、AD-8〜11が除外・上下限・長さの接続を固定。最大回数のNone/包含/独立Counter/逆転時読込みはAD-11:138〜142。引数・試験はfeature AD-203/204と採用仕様へ具体的に接続され、Deferred:233にも既決内容を明記する。 |
| 各ADのRuleが強制可能で、Preventsの分岐を防ぐ | PASS | 下表で全11ADを検査。許容入力、所有者、変更禁止、順序、出力条件が識別でき、コード検査・unit・公開CLI試験で反証可能。単なる「適切に処理する」のような非検証的な規則に留まらない。 |
| Deferredに下位単位の意味分岐を残さない | PASS | :233〜245のfeature詳細は将来決定ではなく既決契約への委譲。API・文法・分母・検査順の再決定を禁止する。:246〜250は不正な内部入力、出力書込み失敗、将来の配布・性能・成果計測を追加要求時まで範囲外とし、現行の下位実装に任意追加を認めない。 |
| 名指しした技術の現行性・適合性を確認している | PASS（確認範囲を限定） | Stack:144〜165に観測版、標準ライブラリのみ、公式文書確認、追従版と環境版の区別がある。pyprojectのsetuptools>=61/pytest未固定を「版固定」と誤称しない。今回Python3.14.9/pytest9.2.0を実測し、公式Counter/argparseの存在と用途を再確認。新規技術採用・最新版更新は要求されていない。 |
| brownfield現実に反する再設計でなく現コードを追認する | PASS | CLI:135〜152がnormalize→read→count→exclude→total（percentのみ）→min→max→length→top→sort→formatter→stdout。aggregator:26〜29が包含・Noneコピー、formatters:5〜29が共通整数half-upと空出力を実装。下位文書の実装前状態や旧差分パスを現状の正本にせず、採用仕様・コードに接続する。 |
| 駆動するticket/PRDの全要求を網羅する | PASS | 製品FR-1〜9/RULE-1〜8、最大回数FR-201〜203/RULE-201〜206を下表で追跡。機能だけでなくhelp、エラー、試験、互換、非目標、人の受入境界も含む。 |
| 親spineの不変条件を弱めたり矛盾したりしない | PASS / 上位親なし | 本文:57が本書に上位親なしと明記。下位最大回数spineのInherited AD-1〜10とは別途照合し、AD-11が共通責務・pairs・分母・丸め・既存選別を弱めないことを確認。既存ADとfeature AD-201〜204のIDを維持する。 |
| 高度が所有する全構造次元を決定・延期・未決のいずれかに置く | PASS | 下記次元表のとおり、配備・環境・provider・運用を含め無言の領域なし。小規模ローカルCLIに不要なクラウド、DB、監視・認証基盤を要求しない。 |

## 全ADの強制可能性

| AD | 防ぐ分岐と検査点 | 判定 |
|---|---|---|
| AD-1 | CLIのみが配線と副作用、葉の責務と依存許可を固定。製品モジュールのimport・呼出しが同方向。 | PASS |
| AD-2 | casefoldのみ、同頻度時Unicode順位、共通pairsとformatterの順序保存。tokenizer、top_words、両formatterで直接確認できる。 | PASS |
| AD-3 | UTF-8取得/復号失敗→InputError→CLI stderr/失敗終了、正常stdoutなし。sources:17〜22、CLI:136〜140と整合。出力書込み失敗を別保証に広げない。 | PASS |
| AD-4 | 一呼出し・同期・読取りのみ・永続/外部サービスなし。現コードはローカルファイルと標準出力のみで、featureの勝手な基盤追加を禁止できる。 | PASS |
| AD-5 | 除外後かつ全選別前のCounterからpercent時だけ総数を取得し、pairsと別渡し。CLI:142〜151が順序・入力を明示。 | PASS |
| AD-6 | 共通純粋helperによる整数half-up、小数2桁、形式別の付帯表現、percentなし互換。formatters:5〜29で照合可能。 | PASS |
| AD-7 | 頻度top後にだけCLIでword表示整列。CLI:147〜150、formatterへのsort引数なしで検査可能。 | PASS |
| AD-8 | 包含下限、正規化合算後、新Counter、元の実回数不変。aggregator:21〜23およびCLI:144が責務と接続を満たす。 | PASS |
| AD-9 | casefold後の符号位置lenによる包含下限、新Counter、top前適用。aggregator:32〜34、CLI:146。省略形の旧仕様との差も本文が優先根拠を明記する。 | PASS |
| AD-10 | 値全体casefold集合→完全一致除外、新Counter、trim/分割なし。tokenizer:9〜11、aggregator:11〜13、CLI:135/142。 | PASS |
| AD-11 | Noneの全件独立コピー・count<=maximum・非破壊、min→max→length、逆転でも入力取得、共通pairs/分母。aggregator:26〜29、CLI:133〜151。unit:10〜32、CLI composition/pipelineが具体的な反証点を持つ。 | PASS |

## 要求トレーサビリティ

### 製品PRD

| 要求 | spineの拘束先 | 評価 |
|---|---|---|
| FR-1 / RULE-3 入力と失敗 | AD-1/3/4、Map:199/211 | 網羅 |
| FR-2 / RULE-1/2 集計・正規化・順位 | AD-1/2/7、Map:200/209〜210 | 網羅 |
| FR-3 両出力形式 | AD-1/2/3/6、Map:201 | 網羅 |
| FR-4 / RULE-4 割合・未指定互換 | AD-5/6/10/11、Map:202/212 | 網羅 |
| FR-5 表示順 | AD-7、Map:203 | 網羅 |
| FR-6 / RULE-5 最小回数 | AD-8、Map:204/213 | 網羅 |
| FR-7 / RULE-6 最小長 | AD-9、Map:205/214 | 網羅 |
| FR-8 / RULE-7 指定語除外 | AD-10、Map:206/215 | 網羅 |
| FR-9 / RULE-8 最大回数 | AD-11、Map:207/216 | 網羅 |
| 既存試験保守・機能追加なし | :64、Map:208、Deferred:235、受入境界:260 | 維持 |
| Non-goals・成果指標受入除外・未実施人確認 | AD-4、Structural Seed:193、Deferred:246〜250、:252〜262 | 維持 |

### 最大回数feature PRD・採用仕様

| 要求 | spineで保持する意味 | 根拠 |
|---|---|---|
| FR-201 / RULE-201 | casefold合算後の包含上限、残る実回数を変更しない | AD-2/11 |
| RULE-202 | 未指定Noneで有限上限なし、追加help/usage以外の互換 | AD-11、Deferred:233 |
| RULE-203 | 完全名/等号、ASCII整数表記、各出現解析と最後の範囲検査、1以上、正負桁数超過の対象名・原因、入力より前に終了2 | Map:217、Deferred:233→feature AD-203、採用仕様:36〜122 |
| RULE-204 | min-count/length/excludeとの全条件、逆転は補正/引数エラーでなく入力取得後の空 | AD-8〜11、AD-11の明文 |
| RULE-205 | 上限選別は頻度top前、word表示順はtop後、不足補充なし | AD-1/7/11 |
| RULE-206 | 除外後・全選別/top前分母、既存の丸めと両形式 | AD-5/6/11 |
| FR-202 | 入力不要help、包含上限/超過除外/整数1以上/省略時上限なし/default: none | Map:217、Deferred:233→feature AD-203 |
| FR-203 | 全33Scenario、両形式の具体的期待値、7故障検出と同一試験復元、既存回帰、D-19単独JSON例 | Map:217、Deferred:233、:256→feature AD-204/CONTEXT D-19 |

下位契約への参照は要求の脱落ではない。本書が共通経路と責務を固定し、局所の引数・試験詳細は既決文書を正としており、下位担当者の自由裁量に戻していない。

## 構造次元の網羅

| 次元 | 決定/延期 | 根拠 |
|---|---|---|
| パラダイム・境界・依存 | 決定 | Design Paradigm、AD-1、依存図 |
| 共有データ・所有・状態寿命 | 決定 | AD-2/4/5、Counterとpairs/total_count分離 |
| 変換順・非破壊性・選択と表示 | 決定 | AD-1/7〜11、Structural Seed図 |
| I/O・失敗・終了・空結果 | 決定＋範囲外保証の明記 | AD-3/10/11、Deferred:233/245/247 |
| 配備単位・起動・環境 | 決定＋将来配布の条件付き延期 | :171/193、AD-4、Deferred:248 |
| インフラ・provider・永続化 | 不採用を決定 | AD-4、:193、Deferred:249 |
| 運用・観測・リリース/更新 | 現行CLIのstdout/stderr/終了を決定、新監視なし、配布要求時に再検討 | AD-3/4、:193、Deferred:248 |
| セキュリティ・権限・秘密 | OS実行権限・読取りのみ、新認証/秘密管理なし | AD-4、:193。先行low security OPEN2は:256/260で未解除 |
| 性能・メモリ・大容量 | 現状全読込み/全計数/全ソート、上限保証なし | :193、Deferred:249 |
| 技術・依存・対応環境保証 | 観測版と宣言を区別、標準ライブラリ、他環境保証なし | Stack、Deferred:235/248 |
| 品質・試験・互換 | 決定 | Capability Map、Deferred各feature、:225〜260 |
| 利用者理解・受入・成果計測 | 未確認を保持、成果指標は承認済み範囲外 | :225/227/250/252〜262、製品PRD Change boundary |

## Findingsと非findingの区別

**修正要求：なし。** 件数合わせのための指摘は追加しない。Critical/Highを含む設計上のブロッカーは確認していない。

以下は問題として再起票しない。

- feature spineの「実装前」と旧OpenSpec差分パス：親の:66/233が来歴と採用済み仕様の優先を明記している。過去の承認文書を直す必要性にはならない。
- 従来featureのsort/percent未導入、最小長の旧省略形：親が適用優先根拠を示して既決にしており、新たな設計未決ではない。
- `human_needed` とflags：対象文書:256は09-VERIFICATION:43〜81/86〜87の未分類3件・禁止1件・人確認7項目を保持する。先行人確認とPhase06 low security OPEN2も解除しない。これらの解消を今回の文書整合PASSに含めない。
- 配布/対応版/性能/出力書込み失敗の追加保証：現行要求の穴ではなく、明示した範囲外と再開条件。ローカルCLIにサーバー運用設計を追加要求しない。

## 検証上の留保・実行上の問題

- 既存の全suite・両版実行・7故障の結果は09-VERIFICATIONの保存済み検証として読んだ。今回それらの原本をすべて再監査した、または全試験を再実行したとは主張しない。
- 最初の版確認は `python3 -B -c` を含むため実行承認ゲートにブロックされた。回避設定変更はせず、`python3 --version` と `pytest --version` へ切替えて確認した。レビューを妨げる未解消障害ではない。
- 本判定は対象spineを変更・final化する操作ではない。人によるhelp/通知の理解確認、未分類判断、禁止条件確認、マージ受入、利用者成果の実証は未実施のまま。
