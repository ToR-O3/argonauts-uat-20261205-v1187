# Reviewer Gate — 公式 rubric walker（製品 spine 更新）

## Verdict

**PASS — 本担当の good-spine 評価では修正を要する指摘なし。** FR-1〜FR-5 / RULE-1〜RULE-4 の共有分岐は AD-1〜AD-7 と参照先の採用済み契約で固定されている。表示順追加は回答済み Q-1 の限定改訂を超えず、割合との組合せ、既定互換、brownfield の責務境界にも矛盾を認めない。

これは rubric walker 単独の判定であり、他レンズを含む Reviewer Gate 全体の合格、実装の新規受入、人による英語 help の承認を意味しない。文書の `status: final` と人の受入待ちは両立する。

## 重要な確認結果（上位2件）

1. **適合：独立機能間の分岐を閉じている。** AD-2・AD-5〜AD-7 が、頻度による上位選択、選択後の表示順、上位に依存しない全件分母、共通丸め、両 formatter の順序保存を別々の所有者へ割り当てる。表示順担当が分母や選択語を変えること、形式担当が独自ソート・再計数することは規則違反として検出できる（対象50〜84行）。
2. **適合：延期と受入境界が安全である。** 下位に既に存在する仕様を未決へ戻さず参照し、未承認の追加機能・配布・容量保証には再開条件を置く。機械検証、文書確定、人の help 確認、利用者成果の実証を分離している（対象139〜154行）。

これらは改善要求ではなく、判定を支える確認事項である。

## 基準・調査範囲・証拠の限界

公式 `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist を使用した。委任された独立 rubric walker のみを実施し、他担当のレビュー本文を判定根拠にしていない。

直接読んだ資料：

- 対象：`_bmad-output/product/architecture-product/architecture-product.md` 全154行。
- 製品要求：`_bmad-output/product/prd/prd-product.md` 全123行。
- 表示順 feature：`_bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md` 全102行。
- 採用済み仕様：`openspec/specs/result-ordering/spec.md`、`openspec/specs/word-frequency-percentage/spec.md`。
- 実装：`wordfreq/__main__.py`、`aggregator.py`、`formatters.py`、`tokenizer.py`、`sources.py`。
- 宣言：`pyproject.toml`。
- 本レビュー保存先の既存本文。旧本文は FR-1〜FR-3 時点の評価であり、今回の判定は現行全文を読み直した結果で置き換えた。

依頼元からの前段検証結果は **lint 指摘0、357試験成功**。本担当はこれを提供済み証拠として扱い、lint・pytest を独立再実行したとは主張しない。旧レビューの43試験成功を今回の検証結果として流用しない。Q-1 は回答済みという入力と feature の承認記録を照合し、回答ファイルそのものの独立監査や再質問は行っていない。UAT 原本の再監査も本担当の範囲外であり、人の受入待ちは PRD と対象本文に従って維持する。

## 1. 独立機能間の実在する発散点

**適合。** initiative 層で FR-1〜FR-5 を別々に扱っても、次の共有判断は自由選択にならない。

| 発散し得る判断 | 拘束箇所 | 評価 |
| --- | --- | --- |
| 入出力・計算・表示整列・文字列化の所有者、依存方向 | AD-1、依存図 | CLI の配線、葉間依存禁止を固定 |
| キーの正規化と表示語、同率順位、共通ペア形 | AD-2 | casefold のみ、符号位置順、正の回数のペア列を固定 |
| 入力失敗でも正常結果を出す、部品が終了する | AD-3 | InputError→CLI の stderr・失敗終了、正常経路停止を固定 |
| 呼出し間の状態共有、外部 provider の独自追加 | AD-4 | 一回のローカル同期処理内に限定 |
| 上位分母、形式別の再計数、ペア型の拡張 | AD-5 | 同一 counts の全件総数を別引数で渡す |
| float 丸め、数値型・末尾ゼロ・形式間の差 | AD-6 | 単一 helper、整数 half-up、2桁 ASCII 文字列を固定 |
| 単語順で全語を先に選別、形式別ソート、割合への干渉 | AD-7 | 上位選択後・形式分岐前に CLI が一度だけ整列 |

構造図だけに暗黙の規則を置かず、禁止事項と共有値を Rule 本文でも指定している。feature の AD-101・AD-102 は文書ローカルの ID と明示され、異なる feature での同名 ID を同一決定と誤認させない。

## 2. 各 AD の enforceability と brownfield 一致

全 AD に Binds / Prevents / Rule がある。次の照合により、Rule は検査可能で、記載された発散を実際に禁止する。

| AD | 直接照合した実装・契約 | 判定 |
| --- | --- | --- |
| AD-1 | CLI 42〜49行が計数→総数→上位→整列→整形→書込みを配線。5〜8行の import と各葉の import は依存図に一致。計算・formatter に I/O・終了処理なし | 適合 |
| AD-2 | tokenizer 18行の casefold、aggregator 8・18行の Counter と `(-count, word)`。formatter は受取ペアの順序・語・回数を使用し再ソートしない | 適合 |
| AD-3 | sources 19〜22行が UTF-8 読込みと取得・復号失敗の InputError 化。CLI 37〜41行は計数前に stderr / exit 1。既定抽出の `\w+` は BOM を単語に含めない | 適合 |
| AD-4 | sources は読取り専用、CLI は同期呼出し、counts は main 内。実読したモジュールに永続 DB・共有キャッシュ・ネットワーク・独自認証なし | 適合 |
| AD-5 | aggregator 11〜13行が総和を所有。CLI 42〜48行は同一 counts から全件総数と top を取得し、keyword-only total_count を割合指定時だけ渡す。空列の formatter は helper を呼ばない | 適合 |
| AD-6 | formatters 5〜10行は divmod と整数比較による half-up。13〜29行で共通 helper、text の %、JSON の文字列 percent、None 時の既存経路を確認 | 適合 |
| AD-7 | CLI 44〜47行は top_words 後、形式分岐前に word のみ新列 sorted を生成。aggregator と formatter の API に sort を追加していない | 適合 |

AD-5 は公開 API の全不正値を formatter が拒否する要求ではなく、CLI が満たす事前条件である。防御検査がないことを、通常経路の契約違反と取り違えない。AD-4 も製品の集計状態と入力の境界であり、Python 自体のキャッシュまで無条件に禁止する記述ではない。

## 3. Deferred の安全性

**適合。** 下位実装へ意味の自由選択を残す延期は確認しなかった。

- 表示順の既定/count/word、10件、引数検証・重複・優先順、空・入力失敗・help は feature AD-101・AD-102 と採用済み仕様に拘束される。「Deferred」という見出しだけで未決へ戻していない。
- 割合の引数・書式・丸め・空出力は採用済み仕様に固定され、横断契約は AD-5・AD-6 が所有する。その他の下位詳細も現行コードと試験の採録に限定され、この更新で変更しない。
- 不正 total_count の防御は公開 API 要求が生じた時点。通常経路では AD-5 の事前条件が有効なので、担当ごとの別分母を許さない。
- 出力書込み失敗の保証は明示的に範囲外。入力失敗 RULE-3 と混同せず、追加要求時に CLI 契約として再開する。
- 配布・対応 Python / OS・導入・リリース・更新は配布要求時、大容量・外部基盤等は承認された範囲変更時、成果計測は依頼者の再開要求時に扱う。
- 逆順・ロケール順・第三の表示順は追加承認なしに導入できない。局所変数や試験配置だけが実装裁量であり、共有意味は裁量にしていない。

## 4. 要求網羅と feature 継承

**適合。** 製品 PRD の全 FR / RULE は対象122〜139行の Map に対応する。

| 要求 | 決定・参照 | 評価 |
| --- | --- | --- |
| FR-1 / RULE-3 | AD-1・AD-3・AD-4 | 単一ローカル UTF-8 入力、失敗時正常結果なし |
| FR-2 / RULE-1 | AD-1・AD-2・AD-4 | casefold キーと頻度上位選択 |
| FR-3 | AD-1〜AD-3 | text / JSON の共通結果と出力所有 |
| FR-4 / RULE-4 | AD-5・AD-6 と割合仕様 | 全件分母、両形式、任意指定、未指定互換 |
| FR-5 / RULE-2 | AD-2・AD-7 と表示順 feature / 仕様 | 選択と表示の分離、符号位置順、既定/count 維持 |
| help・引数境界・試験 | Map の追加PRD対応行、feature AD-102、両採用済み仕様 | 詳細の所有先を明示し、黙って脱落させていない |
| 非目標・初回と追加の範囲・成果 | AD-4、Structural Seed、Deferred、Open Questions | 新機能・指標・未検証成果を補っていない |

対象に外部の親 spine はなく、自身への parent_spine 指定を別の継承元と誤認していない。表示順 feature 29・38・48行が示す Q-1 の限定改訂は対象30・54・84行に反映される。維持されるのは頻度上位選択、既定/count、正規化、語と回数、ペア形、formatter 非ソートである。feature の「親読取り専用」は当該 feature 作成時の変更境界であり、今回依頼された製品文書更新そのものを禁止する恒久不変条件とは読まない。

## 5. 環境・運用を含む全次元

| 次元 | 対象の扱い | 判定 |
| --- | --- | --- |
| paradigm・責務・依存 | Design Paradigm、AD-1 | 決定済み |
| データ・正規化・順位・精度・互換性 | AD-2・AD-5〜AD-7 | 決定済み |
| 状態・寿命・保存・アクセス | AD-4、OS 権限、入力読取りのみ | 決定済み |
| 入力失敗・通知・終了・正常出力 | AD-3、出力失敗の Deferred | 決定／明示的保証外 |
| 配備単位・入口・実行環境 | ローカル Python package、`python3 -m wordfreq`、単一同期プロセス | seed と境界あり |
| 対応環境・配布・導入・更新 | 観測環境と保証を区別し、配布要求時に再開 | 安全な延期 |
| infra / provider・ネットワーク | AD-4、Structural Seed | 現行範囲では導入しない |
| 認証・秘密・監視・運用サービス | OS 権限を利用、新設なし | 不要を明示 |
| 性能・容量・メモリ | 全読込み・全語計数・全件ソート、大容量保証なし | 現状と限界を明示 |
| 品質・人の受入・利用者成果 | 自動試験、人の help 確認待ち、成果未検証を分離 | 境界を維持 |

ローカル CLI に無根拠なクラウド構成・可用性 SLO・移行基盤を追加する必要はない。該当次元が黙示なのではなく、不要・保証外・再開条件付き延期として扱われている。

## 6. named tech / Stack の扱い

`pyproject.toml` の wordfreq 0.1.0、実行時依存 `[]`、開発依存 pytest、ビルド setuptools>=61 / setuptools.build_meta は対象と一致する。版未固定の既存宣言を今回固定し直す要求にはしていない。Python 3.14.9 / pytest 9.2.0 は対象に記された観測 seed であり、本担当による実環境再測定値や最新採用版ではない。

公式の Python 3.14 [組込み関数](https://docs.python.org/3.14/library/functions.html#sorted) と [argparse](https://docs.python.org/3.14/library/argparse.html) を取得した。取得時のページ題名は Python **3.14.10** で、対象の観測版 **3.14.9** と一致しない。対象96〜100行は追従文書と実環境・対応版を区別しているため、これは矛盾ではない。argparse の存在・用途と標準ライブラリの利用先は確認できるが、抽出本文は部分的であり、sorted の全仕様や全 API 動作の独立再検証を実施したとは主張しない。選択後ソート、choices/default、整数 divmod、JSON 文字列化の使い方は実コードと採用済み契約を直接照合した。

新規技術や最新バージョンの採用判断はなく、観測 seed を「verified latest」と誤って認定しない。この範囲で named-tech rubric の阻害事項は認めない。

## 指摘・処置・残存境界

- **Critical / High / Medium / Low：修正を要する指摘なし。**
- **autofix / discuss / 追加 defer / ignore：いずれもなし。** 既存 Deferred を新たな未決へ戻さない。
- Q-1 は解決済み。人による英語 help 明瞭性等の受入待ち、利用者成果未検証、他環境・性能の未保証は残す。文書 final や357試験成功で置換しない。
- 更新したのは本レビュー1ファイルのみ。対象 spine・PRD・feature・コード・依存宣言は変更せず、uv・インストール・試験・lint の実行は行っていない。
