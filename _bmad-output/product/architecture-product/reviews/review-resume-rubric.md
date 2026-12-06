# 再開時 Reviewer Gate — rubric walker / 製品・追加PRD照合

## Verdict

**PASS（骨格の意味的ゲート）。重要指摘なし。** initiative / build-substrate の骨格として、独立した下位実装が食い違う共有境界を AD-1〜AD-6 が拘束している。両PRDの要求を欠落なく継承し、現行コードに反する規則、既存番号の変更、受入状態の水増しは認めない。

これは本担当の rubric walker 判定であり、他のReviewer Gateレンズや工程全体の合格を代行しない。英語helpの明瞭性は引き続き人の受入待ち。成果指標による受入判定は範囲外のままとする。

## 対象と独立性

- 対象: `_bmad-output/product/architecture-product/architecture-product.md`（全文、L1–138）。
- 必須入力: `_bmad-output/product/prd/prd-product.md`（全文、L1–119）、`_bmad-output/initiative-r-bf01ce20/prd/prd-r-bf01ce20.md`（全文、L1–106）。
- 追加の照合根拠: 製品骨格 `.memlog.md`、feature spine 全文、採用済み `openspec/specs/word-frequency-percentage/spec.md` 全文、`wordfreq/__main__.py`・`aggregator.py`・`formatters.py`・`tokenizer.py`・`sources.py` 全文、`pyproject.toml` 全文、`tests/test_cli.py` 全文、既存 `01-VERIFICATION.md` 全文、製品骨格のGit差分。
- 評価基準: 公式 `bmad-architecture/references/reviewer-gate.md` の good-spine checklist。作成者の過去レビューは読まず、本文と入力・コードから判定した。memlogの過去PASS記録は合格証拠に用いない。
- 担当範囲は独立した rubric walker と要求照合のみ。骨格、memlog、コード、入力、他レビューは編集せず、本報告だけを新規作成する。

## 1. 公式 good-spine checklist

| チェック | 判定 | 根拠 |
| --- | --- | --- |
| 下位の実装が独立に選ぶと不整合になる箇所を固定し、欠落がない | PASS | CLIの配線と副作用、キー・順序・共通ペア、入力失敗、状態寿命、全件総数、共通丸め・表現をAD-1〜6で固定。割合追加による主要な横断差分をAD-5・6が閉じる。 |
| 全ADのRuleが実施可能でPreventsに効く | PASS | 所有者、許可依存、渡す値の型と前提条件、失敗時の通知先、共有helperを指定。単なる目的表明ではなく、コード検査と試験で違反を判断できる。個別評価は次節。 |
| Deferredが下位に不整合な自由を残さない | PASS | L129は詳細を白紙にせず、割合は既採用OpenSpecとfeature AD-101・102、それ以外は現行コードとtestsを根拠に採録すると限定。内部不整合値への防御はCLI前提条件の外側。配布・大容量等は再開条件付きで分離。 |
| 技術の現行性・適合を確認している | PASS | Stackは最新採用版やサポート範囲ではなく観測seedと明示。実環境のPython・pytestを再確認し、割合に関わるPython公式文書を取得。依存追加なし。公式文書の現行パッチ版と実環境版を混同しない。 |
| brownfieldの現実を追認し、コードと矛盾しない | PASS | 現行コードはCLIから各葉への相対import、一度の計数、同一countsから総数・top、keyword-onlyの総数、整数divmodの共有helper、InputError分離。ADと一致。 |
| 入力要求を全件網羅 | PASS | 製品FR-1〜4/RULE-1〜4と追加FR-101〜104/RULE-101を後掲で照合。ヘルプ・試験を割合機能へ埋没させずL122・125に採録。 |
| 親決定の弱体化・矛盾がない | PASS | このinitiative骨格に上位親はない。feature spineが継承するAD-1〜4の規則本文はGit差分で維持を確認。新AD-5・6はfeature AD-101・102と整合し、その番号を移動・再利用しない。 |
| 所有する全次元が決定・Deferred・未決のいずれか | PASS | 機能・データ・依存・失敗・状態だけでなく、配備、環境、provider、権限、運用、資源、配布更新、受入を明示。詳細は第4節。黙殺された次元は認めない。 |

## 2. ADごとの Binds / Prevents / Rule 実効性

| AD / 本文位置 | 防ぐべき独立実装のずれ | Ruleの実効性とコード適合 |
| --- | --- | --- |
| AD-1 / L41–45 | formatterごとの入力取得や独自集計、計算層からの終了・逆依存 | 全機能・全モジュールをBindsし、単独所有者と依存許可方向を明示。CLIのみが各段階を配線し、計算層はI/Oも終了もしない。`__main__.py:5–8,25–41`および葉モジュールが合致。 |
| AD-2 / L47–51 | text/jsonで異なる正規化・集計キー・同頻度順・表示語 | casefold済み文字列、追加NFCなし、共通ordered `list[tuple[str,int]]` とformatterの再計数等禁止まで拘束。`tokenizer.py:14–18`、`aggregator.py:6–8,16–18`、`formatters.py:13–29`に合致。 |
| AD-3 / L53–57 | 入力失敗後の正常結果生成、例外・stderr・終了責任の分散 | UTF-8/BOM、InputError変換、CLI捕捉、stderr、失敗終了、失敗経路で集計・正常stdoutなしを固定。`sources.py:17–22`、`__main__.py:30–35`と合致。出力失敗を別保証として明確に切り分ける。 |
| AD-4 / L59–63 | 実装ごとに永続状態・network/providerや独自認証を追加 | 全機能の同期プロセス・呼出し単位状態・読取入力・OS権限・禁止基盤を指定。既存パッケージと標準ライブラリで成立し、下位で未承認基盤を選ぶ余地を閉じる。 |
| AD-5 / L65–69 | top内合計分母、二重計数、ペア型の変更、両formatterの引数不一致 | 同一全件countsを変更せず総数とtopに使用し、pairsと別のkeyword-only総数を渡す。Noneと非負整数、非空時の前提、空時の非計算、一引数互換を規定。`__main__.py:35–39`、`aggregator.py:11–18`、両formatterの署名に合致。 |
| AD-6 / L71–75 | float誤差、形式ごとの丸め・末尾ゼロ・型差、未指定時の文字列変更 | 単一純粋helper、整数half-up・ASCII2桁、textの%列/jsonのpercent文字列、合計補正禁止、Noneの旧出力維持を指定。`formatters.py:5–29`と合致。具体的書式の正を採用済みOpenSpecに置き、下位で再選択させない。 |

AD-5・6は局所実装の説明だけではない。同じ入力の分母・精度・文字列互換を、CLI・aggregator・text/json formatterの全てに共有させるための非自明な境界契約であり、initiativeの下位整合を実際に拘束する。AD-2のpairs契約を拡張しない点も既存下位との整合に効く。

## 3. 製品・追加PRD 全要求の照合

### 製品PRD

| 要求 | 骨格への着地点 | 判定 |
| --- | --- | --- |
| FR-1 単一ローカル入力 | AD-1・3・4、Capability Map L114 | 網羅 |
| FR-2 頻度と上位結果 | AD-1・2・4、L115 | 網羅 |
| FR-3 text/jsonとstdout | AD-1・2・3、AD-6、L116 | 網羅 |
| FR-4 任意の両形式割合 | AD-5・6、L117 | 網羅 |
| RULE-1 casefold・追加Unicode正規化なし | AD-2、L118 | 網羅 |
| RULE-2 頻度降順・正規化語の符号位置昇順 | AD-2、L119 | 網羅 |
| RULE-3 取得・復号失敗時は正常結果なし・通知・失敗終了 | AD-3、L120 | 網羅 |
| RULE-4 任意指定・未指定互換・共通全件分母 | AD-5・6、L121 | 網羅 |
| 主目的・利用者・journey | Design Paradigmの製品目的とファイル→集計→出力の図。教材説明を製品目的に置換しない | 整合 |
| 初回範囲と追加の区別、従来規則の変更制約 | L27、L123。FR-4追加を別依頼とし、RULE-1〜3変更に範囲判断を要求 | 整合 |
| Non-goals・詳細委譲 | AD-4、L108、Deferred L129–133 | 整合 |
| 成果指標除外・数値未設定・成果未検証 | L123・134。再開は依頼者要求時のみ | 保持 |
| コード・CLI・依存・パッケージを変更しない | L27・87、既存コードをseedとして採録 | 保持 |
| 英語helpの明瞭性は人の受入待ち | L125・138で自動試験・文書確定と区別 | 保持 |
| OQ-1〜5解決済み、再質問しない | L138 | 保持 |

### 追加PRD

| 要求 | 骨格への着地点 | 判定 |
| --- | --- | --- |
| FR-101 textの任意割合・全件分母・2桁 | FR-4、AD-5・6、採用済みOpenSpec text要求 | 網羅 |
| FR-102 jsonの同じ意味・精度 | FR-4、AD-5・6、採用済みOpenSpec json要求 | 網羅 |
| FR-103 --helpの選択肢と意味の説明 | L122・125、feature spine規約、採用済みOpenSpecヘルプ要求 | 網羅。明瞭性の人受入は保留 |
| FR-104 両形式割合と未指定の厳密互換性の実行可能試験 | L122・125、採用済みOpenSpec自動試験要求。`tests/test_cli.py`に厳密raw期待値、型・分母・丸め・help・空・エラー試験 | 網羅 |
| RULE-101 未指定のtext/jsonは旧出力 | AD-5のNone/一引数契約、AD-6の文字列・escape・改行維持 | 網羅 |
| 親RULE-1〜3を変更しない | AD-2・3とL27 | 保持 |
| 表示件数で分母を変えない、両形式同じ意味 | AD-5・6 | 保持 |
| 抽出・順位・入力拡張・別形式・可変分母/桁数を追加しない | AD-1〜4と採用済みOpenSpecの固定選択肢に従う。新しい可変設定は導入しない | 整合 |
| 桁数・分母を回答どおり保持し、下位の都合で変えない | AD-5・6、L129・138、OpenSpec | 保持 |
| 後続の表現・列・型・丸め・空・失敗・構造決定 | 既採用OpenSpec・feature spineへ明示委譲。整数百分率2桁表現がコードに存在し、回答の無断変更なし | 解決済み詳細として保持 |
| 成果指標による受入は範囲外 | L123・134 | 保持 |
| 追加前の現状記述と現在の実装状態を混同しない | L125が来歴と現行コードを明示的に区別 | 整合 |

追加PRDのFR-101・102はCapability Mapに番号の直書きこそないが、FR-4・AD-5・6に能力全体が収まり、採用OpenSpecとfeature spineへの参照もある。番号表記の重複追加を、実質的な欠落として要求しない。

## 4. initiativeで所有する全次元の棚卸し

| 次元 | 決定 / Deferred / 未決 | 根拠・再開条件 |
| --- | --- | --- |
| paradigm・部品境界・依存 | 決定 | Design Paradigm、AD-1、依存図 |
| 共有データ・変換・キー・順序 | 決定 | AD-2、AD-5、データフロー図 |
| 状態寿命・永続化・同期性 | 決定 | AD-4。呼出し単位、DB/cacheなし |
| エラー・stdout/stderr・終了所有 | 決定 | AD-3。詳細は既存実装/OpenSpec、出力書込み追加保証のみDeferred |
| 表現・精度・互換性・選択 | 決定 | AD-5・6。選択肢・具体書式は採用OpenSpecに固定 |
| 配備単位・実行入口 | 決定 | L93・108。ローカルPython packageと単一CLI、console script前提なし |
| 環境・対応Python/OS・導入 | 現在のローカル実行を決定、サポート保証はDeferred | Stackを観測seedと限定。配布要求発生時に導入・対応環境を決める（L132） |
| infra/provider・外部依存 | 決定 | AD-4・L108。network/cloud/外部providerなし、標準ライブラリのみ |
| セキュリティ・権限・秘密 | 決定 | OS権限と入力読取。独自認証・秘密管理基盤なし |
| 運用・監視・release/update | 現行包絡を決定、配布時詳細はDeferred | 一回のローカル処理、監視サービスなし。リリース・更新方針は配布要求時（L108・132） |
| 性能・大容量・メモリ | 現行特性を明示、追加保証はDeferred | 全入力保持・全語計数・全件ソート。範囲変更承認時に再検討（L108・133） |
| 品質確認・help・人の受入 | 決定＋既存人受入待ち | L122・125。自動検証とhelp明瞭性を分離 |
| 利用者成果・数値目標 | 今回の受入から除外、Deferred | OQ-5に従い未検証・未設定、依頼者要求で再開 |

現在のローカルCLIに不要なサーバー運用・環境別インフラ等を新たに設計させない。不存在とDeferredが明示されているため、運用/配布/環境の丸ごとの沈黙には当たらない。

## 5. 決定番号・継承・再開の検査

- `git diff -- architecture-product.md`で、既存AD-1〜4の番号・名称・Ruleを維持し、Bindsの適用範囲のみ割合へ拡張していることを確認。新規番号はAD-5・6であり再利用なし。
- feature spineのAD-101・102は全文を読み、全件counts/total/pairsの分離と整数half-up/両形式表現が製品AD-5・6と整合することを確認。親側で下位番号を付け替えていない。
- Deferred L129は既採用詳細を未決へ戻さないと明記する。AD-3のBOM規定等、既存に固定済みの内容をDeferredの一般的な列挙が解除するとは読まない。
- PRDの回答済みOQ-1〜5・101・102を再質問しない。成果指標やhelpの人受入待ちを新しい設計上の未決として扱わない。

## 6. 今回の実行証拠と制限

### 実行した確認

公式lintを環境同期・lock生成を伴わない直接Python呼出しで実行した。

```text
python3 <bmad-architecture skill root>/scripts/lint_spine.py --workspace <product architecture workspace>
exit_code: 0
{"ok": true, "spine": "architecture-product.md", "total_findings": 0, "by_severity": {}, "findings": []}
```

- `PYTHONDONTWRITEBYTECODE=1 python3 --version`: `Python 3.14.9`。
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest --version`: `pytest 9.2.0`。
- `git diff --check -- _bmad-output/product/architecture-product`: 診断なし。
- `git diff`で既存AD番号とRuleの維持を直接確認。
- Python公式 `https://docs.python.org/3.14/library/functions.html#divmod` と `https://docs.python.org/3.14/library/json.html#json.dumps` をweb取得。取得ページはPython 3.14.10 documentationを名乗る。これは実環境3.14.9が最新という証拠ではなく、骨格の観測版と公式文書版を分ける記述に矛盾しない。

### 実施していないこと

- 書込みを報告ファイルに限定するため、入力一時ファイル・cache等を生成する全pytestの再実行はしていない。今回確認したのは試験コードと既存検証記録であり、過去の「127 passed」を今回の実行結果とは主張しない。
- 英語helpの人による理解度評価を実施・承認していない。既存 `01-VERIFICATION.md` はfrontmatterのpassedと本文のhuman_neededが食い違うが、対象骨格L125は本文を明示参照し、人受入待ちを保持するため誤承認を防いでいる。範囲外の検証記録は修正しない。
- feature spineの旧OpenSpecパスは来歴上の参照で、対象骨格は実在する採用済みOpenSpecを直接参照する。範囲外の参照修正を今回の必須修正にしない。
- 既存memlogに記録された範囲外生成物の工程問題について、今回の`git status`では`uv.lock`や`wordfreq.egg-info`の未追跡表示はなかった。ただしline checkを再実行しておらず、工程問題の解消や全工程合格は宣言しない。
- 同じ作業領域には既存の他変更がある。読取り時の状態を本レビューの変更とみなさず、清掃・復元もしない。
- 補助探索のスキル置場横断検索は工程の読取制限により拒否された。許可された`bmad-architecture`のReviewer Gate/headless参照を`skill_view`で直接ロードし、必要な基準は全文取得できている。判定に必要な入力欠落はない。

## 7. 指摘・処置

**Critical / High: なし。必須修正: なし。** Medium / Lowの修正要求も設けない。

既存の人受入待ち、配布要求時のDeferred、範囲外の検証記録・参照の来歴、工程ゲートの再確認は残るが、いずれも本骨格の共有実装契約の欠陥としては扱わない。対象と両PRDの照合上、新たな仮定・設計上の未決・過去決定との衝突は見つからない。

本報告を親担当へ返し、他レンズと工程検査の結果と併せて判断する。本担当による追加成果物はこのファイルのみ。
