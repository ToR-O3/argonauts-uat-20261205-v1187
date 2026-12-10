---
name: wordfreq
type: architecture-spine
purpose: build-substrate
altitude: initiative
paradigm: pipes-and-filters with functional core / imperative shell
scope: FR-1〜FR-12 と RULE-1〜RULE-11 の機能間整合
status: final
created: '2026-12-05'
updated: '2026-12-10'
binds: [FR-1, FR-2, FR-3, FR-4, FR-5, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, RULE-1, RULE-2, RULE-3, RULE-4, RULE-5, RULE-6, RULE-7, RULE-8, RULE-9, RULE-10, RULE-11]
sources:
  - ../../initiative-r-4fa701dc/prd/prd-r-4fa701dc.md
  - ../../initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md
  - ../../../openspec/specs/word-first-output/spec.md
  - ../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md
  - ../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-VERIFICATION.md
  - ../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-UAT.md
  - ../../initiative-r-53a5f190/prd/prd-r-53a5f190.md
  - ../../initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md
  - ../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-03-SUMMARY.md
  - ../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-VERIFICATION.md
  - ../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-UAT.md
  - ../../initiative-r-637e51ee/prd/prd-r-637e51ee.md
  - ../../initiative-r-637e51ee/architecture-r-637e51ee/architecture-r-637e51ee.md
  - ../../../openspec/specs/maximum-word-length/spec.md
  - ../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-03-SUMMARY.md
  - ../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-VERIFICATION.md
  - ../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-UAT.md
  - ../../initiative-r-6b75f5a5/prd/prd-r-6b75f5a5.md
  - ../../initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md
  - ../../../openspec/specs/maximum-word-count/spec.md
  - ../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-CONTEXT.md
  - ../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-03-SUMMARY.md
  - ../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-VERIFICATION.md
  - ../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-UAT.md
  - ../../initiative-r-90a78ef7/prd/prd-r-90a78ef7.md
  - ../../initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md
  - ../../../openspec/specs/cli-parser-test-compatibility/spec.md
  - ../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-01-SUMMARY.md
  - ../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-ACCEPTANCE.md
  - ../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-VERIFICATION.md
  - ../../initiative-r-b97b2e06/prd/prd-r-b97b2e06.md
  - ../../initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md
  - ../../../openspec/specs/word-exclusion/spec.md
  - ../../../.planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-CONTEXT.md
  - ../../../.planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-VERIFICATION.md
  - ../../initiative-r-4cbf5335/prd/prd-r-4cbf5335.md
  - ../../initiative-r-4cbf5335/architecture-r-4cbf5335/architecture-r-4cbf5335.md
  - ../../../openspec/specs/minimum-word-length/spec.md
  - ../../../.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md
  - ../../../.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-VERIFICATION.md
  - ../prd/prd-product.md
  - ../../../README.md
  - ../../../docs/index.md
  - ../../../pyproject.toml
  - ../../../wordfreq/
  - ../../../tests/
  - ../../initiative-r-bf01ce20/architecture-r-bf01ce20/architecture-r-bf01ce20.md
  - ../../../openspec/specs/word-frequency-percentage/spec.md
  - ../../initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md
  - ../../initiative-r-eb5d076e/prd/prd-r-eb5d076e.md
  - ../../../openspec/specs/result-ordering/spec.md
  - ../../initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md
  - ../../initiative-r-27ff147e/prd/prd-r-27ff147e.md
  - ../../../openspec/specs/minimum-word-count/spec.md
  - ../../../.planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-VERIFICATION.md
---

# Architecture Spine — wordfreq

## Design Paradigm

**Pipes-and-filters + functional core / imperative shell**。既存コードの責務境界を採用する。初回の FR-1〜FR-3、割合表示 FR-4 / RULE-4 を保持し、r-eb5d076e で実装された表示順選択 FR-5 を採録する。RULE-2 / AD-2 の formatter 入力順だけは、依頼者の Q-1=1 と注記に従い `--sort word` に限定して改訂する。上位選択・既定/count・formatter 非ソートは維持する。親 spine はなく、入力一覧の parent_spine は本書自身を指す。両追加 feature spine の AD-101・AD-102 は各文書内の ID として保持し、本文・番号を変更しない。コード・依存関係・CLI 動作は変更しない。これ以外に従来規則を変える実装は別途依頼者の範囲判断を要する。README の教材説明ではなく、PRD の「頻出語を確認する道具」を製品目的とする。

下図は依存許可方向。葉同士の相互依存と、葉から CLI への依存は認めない。
最小出現回数 FR-6 / RULE-5 は r-27ff147e の実装を AD-8 として採録する。追加PRD・feature spine の「sort / percent 未実装・対象外」は作成時点の来歴であり、現在は製品PRD・実コード・Phase 04検証に従い既存の両機能との接続を保持する。これらの下位文書と AD-101・AD-102 は変更しない。

除外語指定 FR-8 / RULE-7 は AD-10 として採録する。Phase 07 CONTEXT D-17〜19 の回答に従い、既存 sort/percent との接続・併用を適用し、AD-5 の分母を除外後・全回数・長さ選別/top前とする。除外featureのAD-101〜104と採用仕様の導入前記述は来歴であり、本文・番号は訂正しない。新規実装や既存機能本体の再設計は行わない。

r-90a78ef7 の Python 3.12・3.14 試験互換性保守は機能追加ではない。FR-1〜FR-8・RULE-1〜RULE-7 と AD-1〜AD-10 の番号・契約をそのまま保持し、製品のAPI・状態・依存方向を増やさない。試験保守の境界は下位 feature spine の AD-201〜AD-204 と採用仕様に固定済みのため、新しい initiative AD は追加しない。下位IDは移動・改番しない。本更新は現状・出典の採録だけとする。

最大出現回数 FR-9 / RULE-8 は r-6b75f5a5 の現行実装を AD-11 として採録する。既存 AD-1〜10 の番号を維持し、回数選別段階への上限接続だけを明確化する。feature AD-201〜204 の番号・本文は変更しない。追加PRD・featureの実装前記述と旧OpenSpec差分パスは来歴であり、現状はコード・採用済みmaximum-word-count仕様・Phase09検証に従う。

最大単語長 FR-10 / RULE-9 は r-637e51ee の実装を AD-12 として採録する。AD-1〜11とfeature AD-301〜304の番号を維持し、最小長の後・topの前への上限接続だけを明確化する。featureの実装前記述と旧差分仕様パスは来歴であり、現状はコード・採用済みmaximum-word-length仕様・Phase12検証を正とする。本文のhuman_neededと先行flagsは保持する。

逆順表示 FR-11 / RULE-10 は r-53a5f190 の現行実装を AD-13 として採録する。AD-1〜12とfeature AD-401〜403のIDを保持する。明示依頼による変更は、選択・sort完了後の表示列全体の最終反転だけ。AD-1・AD-2・AD-7はこの接続に限り明確化し、既存の選択・表示整列を変えない。追加PRD・featureの実装前記述と旧差分仕様パスは来歴とし、現在は採用済みresult-ordering仕様・実コード・Phase13検証本文に従う。製品PRDの更新を人受入や最終証拠監査の完了に変換しない。

単語先頭表示 FR-12 / RULE-11 は r-4fa701dc の現行実装を AD-14 として採録する。AD-1〜13と当該feature AD-401〜403のIDは維持する（逆順featureの同番号とは別文書）。変更はtext直列化の列順だけで、選別・上位選択・sort・reverseとJSONは変えない。featureの実装前記述とarchive前パスは来歴として変更せず、現在は採用済みword-first-output仕様・実コード・Phase15検証本文に従う。旧監査と3.14の未検証を文書確定で解除しない。

```mermaid
flowchart TD
    CLI[__main__ / composition and effects] --> SRC[sources / input acquisition]
    CLI --> TOK[tokenizer / token extraction and casefold]
    CLI --> AGG[aggregator / count, total, filter and selection]
    CLI --> FMT[formatters / shared percent and serialization]
```

## Invariants & Rules

### AD-1 — 配線と計算責務の単独所有 [ADOPTED]

- **Binds:** FR-1〜FR-12、全モジュール。
- **Prevents:** 入出力処理の計算層への混入と、形式ごとの独自集計経路。
- **Rule:** CLI のみが入力取得→字句抽出・正規化→計数→指定語除外→最小回数選別→最大回数選別→最小長選別→最大長選別→上位選択→表示整列→AD-13の任意最終反転→整形→出力を配線する。入力取得は sources、本文・除外値の正規化は tokenizer、計数・指定語除外・回数選別・長さ選別・上位選択順位は aggregator、選択後の表示順と最終反転は CLI、文字列化は formatters が所有する。aggregator と formatters はファイル・標準ストリームを操作せず、終了を決めない。依存は上図に従う。

### AD-2 — 集計キーと順位の共通契約 [ADOPTED]

- **Binds:** FR-2、FR-3、FR-5、FR-6、RULE-1、RULE-2、RULE-5。
- **Prevents:** 同じ入力でテキストと JSON の語・件数・順位が食い違うこと。
- **Rule:** tokenizer は抽出した語を Unicode casefold した `str` の iterable を返す。NFC 等の追加正規化はしない。aggregator はこの文字列を唯一のキーとして計数し、頻度降順・同頻度では文字列の Unicode 符号位置昇順で上位を選ぶ。共通値は `list[tuple[str, int]]`（語、正の出現回数）で、空なら空リスト。既定/count は選択順のまま、word のときだけ CLI が AD-7 に従って表示整列する。その後だけAD-13の任意最終反転を適用し、同じ最終列を両 formatter へ渡す。formatter は受け取った同じ語・回数・順序を使い、再正規化・再計数・再選別・再ソートしない。表示語は正規化後の文字列で、初出の綴りに戻さない。

### AD-3 — 入力失敗と正常出力の分離 [ADOPTED]

- **Binds:** FR-1、FR-3、RULE-3。
- **Prevents:** 入力を取得できないのに正常結果を出すことと、部品が別々に終了方針を決めること。
- **Rule:** sources は単一ローカルファイルを UTF-8 の文字列として取得する。先頭 BOM（U+FEFF）は読込み時には保持し、既定の字句抽出では単語に含めず、BOM を理由に失敗させない。取得・復号失敗を `InputError` に変換する。CLI はそれを捕捉してエラーを stderr に通知し失敗終了する。この経路で集計・整形・正常結果の stdout 出力を行わない。部品は `sys.exit` を呼ばず、CLI のみが終了を決める。正常時は整形済み文字列を CLI が stdout に書く。出力書込み失敗の保証は本契約に含めない。

### AD-4 — ローカル実行単位と状態の寿命 [ADOPTED]

- **Binds:** FR-1〜FR-12、実行・運用・セキュリティ境界。
- **Prevents:** 前回の集計の混入と、機能ごとに未承認の保存先・外部サービスを要求すること。
- **Rule:** 処理はローカルの単一同期プロセス内で完結し、集計状態の寿命は一回の呼出しに限る。入力は読取りのみとする。永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない。ファイルアクセスは実行ユーザーの OS 権限に従い、独自の認証・認可基盤を追加しない。GUI、標準入力、複数ファイルは初回の経路に加えない。

### AD-5 — 全件総数と上位ペアを分離する [ADOPTED]

- **Binds:** FR-4、FR-6、FR-7、FR-8、RULE-4、RULE-7、CLI・aggregator・両 formatter。
- **Prevents:** 表示対象の回数合計を分母にする誤り、再計数、共通ペアの破壊、形式ごとの配線不一致。
- **Rule:** aggregator が指定語除外後の全件 Counter の回数総和（空なら0）を所有する。CLI は一度だけ計数し、AD-10 の新しい除外後 Counter から割合指定時だけ総数を得て、同じ Counter を起点に AD-8→AD-11→AD-9→AD-12 の最小回数・最大回数・最小長・最大長選別と上位選択へ順に接続して pairs を得る。元 counts と除外後 Counter は変更しない。総数は回数選別・長さ選別・上位選択に依存せず、除外指定なしでは従来の全件総数となる。AD-2 の pairs は拡張せず、両 formatter に共通の keyword-only `total_count: int | None = None` として総数を別渡しする。`None` は割合なし、非負整数は割合あり。非空 pairs では総数は正かつ各回数以上で、除外後・全回数・長さ選別/top前の全件総和でなければならない。CLI が事前条件を保証し、formatter は再取得・再計数しない。空 pairs では総数0でも百分率を計算せず従来の空出力を返す。一引数の formatter 呼出しは維持する。

### AD-6 — 百分率の意味・精度・互換性を共有する [ADOPTED]

- **Binds:** FR-3、FR-4、RULE-4、両 formatter。
- **Prevents:** 形式ごとの丸め差、末尾ゼロ・型の不一致、未指定時の出力変更。
- **Rule:** formatters 内の単一の純粋 helper が、回数 / 全件総数 × 100 を正確な整数演算で小数2桁へ half-up 四捨五入し、ASCII の `整数部.小数2桁` 文字列を生成する。float を介さず、語間の合計を100に補正しない。text は `%` 付き追加列、json は `%` なしの文字列 `percent` として同じ値を使う。`total_count is None` では追加列・項目を作らず、従来の文字列表現・語・回数・順序・エスケープ・改行を維持する。ただしtextの単語/回数列はAD-14の指定時だけ交換し、割合の値・丸め・第3列は不変とする。選択方法・具体的書式・期待値は採用済み [OpenSpec](../../../openspec/specs/word-frequency-percentage/spec.md) を正とする。

### AD-7 — 上位選択後の表示順を CLI が単独所有する [ADOPTED]

- **Binds:** FR-5、FR-6、RULE-2、CLI・aggregator・両 formatter。
- **Prevents:** 全語を単語順にしてから上位を選ぶこと、形式別のソート、割合の分母や選択語の変化。
- **Rule:** CLI は既存の頻度上位選択を終えた後、形式分岐より前の一か所で表示順を決める。省略/count は選択列をそのまま使い、word のときだけ選択済みペアを正規化語の Unicode 符号位置昇順にした新列を作る。ロケール照合・再正規化・再計数・追加の件数制限をしない。counts、全件総数、選択語と回数を変えず、空列は空のまま。表示整列の後だけAD-13の任意最終反転を接続し、両 formatter は同じ最終表示列を順序保存する。上位選択 API に表示順を渡さず、formatter に sort 引数を追加しない。具体的な引数・ヘルプ・失敗順序は結果表示順 feature spine AD-102 と [採用済み OpenSpec](../../../openspec/specs/result-ordering/spec.md) に従う。

### AD-8 — 元の全件計数を保持して回数選別する [ADOPTED]

- **Binds:** FR-6、RULE-2、RULE-4、RULE-5、CLI・aggregator・両 formatter。
- **Prevents:** 正規化前または上位選択後の選別、選別で割合分母を減らすこと、形式ごとの独自選別と破壊的変更。
- **Rule:** aggregator の回数選別は、正規化・合算済みの全件 `Counter[str]` と CLI 検証済みの整数 N（1以上、既定1）を受け、回数が N 以上の項目だけを持つ新しい `Counter[str]` を返す純粋処理とする。元 counts と実回数を変更しない。CLI は一度だけ計数し、AD-10 の除外後 Counter を回数選別の入力とし、割合指定時はその残存全件総数を AD-5 に従って取得し、別 Counter の選別結果を AD-11 の最大回数選別→AD-9 の長さ選別へ渡してから既存の上位選択へ渡し、その後だけ AD-7 の表示整列を行う。除外語で件数不足を補わず、両 formatter には同じ選択済み列とAD-5 の除外後全件総数を渡す。全除外・空では既存の空出力と正常終了を維持し、割合計算は行わない。省略と N=1 は同じ入力・既存オプションの追加前 stdout / stderr / 終了コードを維持する。CLI の引数解析・検査・終了の所有を維持し、指定形式・重複・解析→top下限→N下限→入力の順序・ヘルプは最小出現回数 feature AD-101 と [採用済み OpenSpec](../../../openspec/specs/minimum-word-count/spec.md) に従う。

### AD-9 — 正規化済みキーの長さを非破壊で選別する [ADOPTED]

- **Binds:** FR-7、RULE-1、RULE-2、RULE-4、RULE-5、RULE-6、CLI・aggregator・両 formatter。
- **Prevents:** casefold 前の長さ判定、top 後の除外、選別後の割合分母、形式別の独自選別と元計数の破壊。
- **Rule:** aggregator が純粋な `filter_by_length(counts: Counter[str], min_length: int) -> Counter[str]` を所有する。入力キーは tokenizer の casefold 済み文字列、下限 N は CLI 検証済みの1以上の整数（既定1）とする。`len(word) >= N` のキーと元の回数を新しい Counter に保持し、入力を変更せず再正規化・再トークン化しない。長さは Unicode 符号位置数で、NFC・書記素・バイト数を導入しない。CLI は一度だけ全件計数し、AD-10 の指定語除外後に、割合指定時は全回数・長さ選別前の残存 Counter から総数を取り、最小回数選別→最大回数選別→最小長選別→最大長選別→既存 top→AD-7 の表示整列→共通 formatter と接続する。両下限を満たす候補だけから選び、除外語で枠を補わず、count_words/top_words と共通 pairs の公開契約を変えない。省略・明示1は同じ入力と既存オプションの従来 stdout / stderr / 終了コードを維持し、空は既存の正常空出力、入力失敗は AD-3 に従う。引数・help の詳細は最小単語長 feature AD-101 と採用仕様を参照するが、省略形だけは下記の G2/I1 回答による適用除外を優先する。

### AD-10 — 除外値の正規化と非破壊除外の単独所有 [ADOPTED]

- **Binds:** FR-8、RULE-1、RULE-2、RULE-4、RULE-7、CLI・tokenizer・aggregator・両 formatter。
- **Prevents:** 値分割・trim・追加正規化、形式別除外、top後除外、元計数の破壊、除外前や下限後の割合分母。
- **Rule:** tokenizer の純粋関数 `normalize_exclusions(values: Iterable[str]) -> frozenset[str]` は各指定値全体の casefold だけを行う。本文の抽出は変えず、指定値を語分割・trim・NFC/NFD正規化しない。CLI が解析・下限検証後に一度呼び、集合を aggregator の純粋関数 `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]` に渡す。aggregator は正規化済みキーを完全一致で照合し、非一致キーと元の回数を新 Counter に保持する。元 counts・集合を変更しない。CLI は計数→除外→割合指定時だけ残存全件総数→最小回数選別→最大回数選別→最小長選別→最大長選別→頻度top→表示整列→共通 formatter の順に一度ずつ接続する。重複・不一致は無通知で結果を重ねて変えず、除外なしも空集合で同経路を通して従来の出力・通知・終了を維持する。両形式は同じ pairs と AD-5 の総数を使い、formatter の公開契約を変えない。全除外・空入力・語なしは割合指定の有無によらず text 0バイト、JSON `[]\n`、stderr 空・終了0とし、0除算・NaNを出さない。ただし別の引数・入力エラーは既存失敗契約を優先する。入力は読取りのみとし、既定除外・意味判断・部分一致・正規表現・除外ファイルを追加しない。

### AD-11 — 非破壊の包含上限と共通経路 [ADOPTED]

- **Binds:** FR-9、RULE-2、RULE-4、RULE-7、RULE-8、CLI・aggregator・両 formatter。
- **Prevents:** 正規化前やtop後の上限除外、有限の既定上限、元計数の破壊、上限後の分母、形式別選別、上下限逆転の誤エラー化。
- **Rule:** aggregator が純粋な `filter_max_count(counts: Counter[str], maximum: int | None) -> Counter[str]` を所有する。正規化・合算済みの正回数Counterを受け、`None` は全件コピー、CLI検証済み1以上の整数は `count <= maximum` の項目だけを新Counterへ残す。入力・実回数を変更せず、空も新Counterとし再抽出・再正規化しない。CLI は一度の計数→指定語除外→割合指定時だけ残存総数取得→最小回数→最大回数→最小長→最大長→頻度top→AD-7の表示整列→共通formatterを一度ずつ接続する。省略も `None` で同経路を通し、追加help/usage以外の従来stdout/stderr/終了動作を保つ。上限＜下限でも補正・引数エラー・早期空終了にせず入力を取得し、有効入力は正常な空結果とする。条件外の語で補わない。両形式へ同じpairsとAD-5の除外後・全選別/top前総数を別渡しし、formatterに上限引数・再選別を追加しない。空はtext 0バイト・JSON `[]\n`、stderr空・終了0で割合計算なし。別の引数・入力失敗は既存失敗契約を優先する。引数・help・試験境界は最大回数feature AD-203・AD-204と採用仕様の既決を維持する。

### AD-12 — 正規化済み単語長の包含上限と共通経路 [ADOPTED]

- **Binds:** FR-10、RULE-1、RULE-2、RULE-4、RULE-7、RULE-9、CLI・aggregator・両 formatter。
- **Prevents:** casefold前の判定、有限の既定上限、元計数破壊、top後の除外、形式別選別、分母縮小、逆転による入力失敗の隠蔽。
- **Rule:** aggregator が純粋な `filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` を単独所有する。正規化・合算済みキーと正の実回数を受け、Noneは全件を、CLI検証済み1以上の整数は `len(word) <= maximum` の項目を独立した新Counterへ残す。空でも新Counterを返し、入力・実回数を変更せず再抽出・再正規化しない。長さはcasefold後のUnicode符号位置数とし、NFC・書記素・バイト数へ替えない。既存 `filter_by_length(counts, min_length)`、count_words、top_wordsの公開契約を変えない。CLIは一度の計数→指定語除外→割合指定時だけ除外後総数取得→最小回数→最大回数→最小長→最大長→頻度top→AD-7表示整列→共通formatterを一度ずつ接続する。省略もNoneで同経路を通り、help/usage追加以外の従来stdout/stderr/終了を保つ。全条件を満たす候補から選び、条件外で枠を補わない。両形式へ同じpairsとAD-5の全選別/top前総数を別渡しし、formatterへ最大長引数や再選別を加えない。有効な上限＜最小長でも補正・引数エラー・早期空終了にせず入力取得・復号を行う。有効入力の空はtext 0バイト・JSON `[]\n`、stderr空・終了0で割合計算なし。別の引数・入力失敗は既存失敗契約を優先する。最大長固有の引数・help・版別試験はfeature AD-303・AD-304と採用仕様に従う。

### AD-13 — 共通表示列の最終反転をCLIが所有する [ADOPTED]

- **Binds:** FR-11、RULE-2、RULE-4、RULE-10、CLI・aggregator・両formatter。
- **Prevents:** top前反転による低頻度語の再選択、同頻度を反転しない単純な頻度昇順化、形式別反転、割合値・分母や上流列の変更。
- **Rule:** CLIは全選別→頻度top→AD-7の表示整列を完了し、形式分岐前の一か所でreverse有効時だけ、表示列全体を末尾から先頭へ並べた新しい `list[tuple[str, int]]` を作る。省略/countはtop選択順、wordはUnicode符号位置昇順を起点とし、同頻度語も含めて反転する。元のCounter・選択列・表示整列列・選択語・実回数・AD-5の総数を変更せず、再選択・再計数・再正規化しない。両formatterは同じ最終列を順序保存し、reverse引数・独自反転を持たず、既存API・構造・改行・エスケープ・割合の値と表現を維持する。逆順省略時は既存列をそのまま渡し、help/usage追加以外の従来動作を保持する。空・1件は不変。入力取得・復号は選別前に行い、空結果で入力失敗を隠さない。引数・help・試験の固定契約は下記feature AD-402・AD-403と採用済みresult-ordering仕様に従う。

### AD-14 — text列順を直列化だけに閉じ込める [ADOPTED]

- **Binds:** FR-12、RULE-11、CLI・formatters、既存RULE-2・RULE-4・RULE-10との接続。
- **Prevents:** pairsの組順交換、行順・選択・分母の変更、JSONへの引数漏出、出力文字列の後加工による語内タブ/改行の破壊。
- **Rule:** `format_text(pairs: list[tuple[str, int]], *, total_count: int | None = None, word_first: bool = False) -> str` だけが列順を所有する。CLIはAD-13まで完了した同じ最終pairsを使い、textかつ指定ありの時だけ `word_first=True` を渡す。未指定textと全JSONは既存の呼出し形（割合なしは一引数、ありはtotal_count別渡し）を保つ。`format_json` に新引数・独自の無視処理を追加しない。pairs・Counter・語・実回数・行順・AD-5の総数を変更しない。format_textは各pairから直接整形し、Falseは `回数\t単語\n`、Trueは `単語\t回数\n`、割合ありはAD-6の同じhelper値を `%` 付き第3列に置く。列名・集計行なし、空textは0バイト。文字列を分割・再結合して交換しない。JSONは指定有無によらず既存の型・キー順・配列順・ASCIIエスケープ・空白・末尾改行を保つ。AD-6・AD-13の表現維持はこのtext列交換だけを例外とし、選択・sort・reverse・割合値/分母/丸めと未指定時の表現は不変。引数・help・試験の固定意味は下記単語先頭featureの既決に従う。

## Stack

観測 seed。対応バージョンの下限や将来の更新方針を決定する表ではない。

| Name | Version |
| --- | --- |
| Python（3.12保守検証環境） | 3.12.15 |
| pytest（3.12環境、開発用のみ） | 9.0.3 |
| Python（検証環境） | 3.14.9 |
| wordfreq（既存製品） | 0.1.0 |
| pytest（検証環境、開発用のみ） | 9.2.0 |

実行時は標準ライブラリのみ。既存ビルド宣言は `setuptools>=61` / `setuptools.build_meta`、開発依存の宣言は版未固定の `pytest`。これらの既存宣言を変更・再固定しない。Python の現行公式文書（[型と casefold](https://docs.python.org/3/library/stdtypes.html#str.casefold)、[Counter](https://docs.python.org/3/library/collections.html#collections.Counter)）の存在と用途を確認した。`/3` の文書追従先と実行環境の版は同一とみなさない。

割合追加も依存追加なし。Python 3.14 公式文書の [divmod](https://docs.python.org/3.14/library/functions.html#divmod) と [json](https://docs.python.org/3.14/library/json.html#json.dumps) を再確認し、現行の整数演算・文字列の JSON 化はコードと試験でも照合した。最新版を採用する宣言ではなく、上表は実行環境の観測値である。

表示順追加も標準ライブラリのみ。Python 3.14 公式文書の [sorted](https://docs.python.org/3.14/library/functions.html#sorted) と [argparse](https://docs.python.org/3.14/library/argparse.html) を再確認し、実コードの選択後ソートと choices/default の用途を照合した。公式文書の追従版を実環境・対応版の保証とはしない。
最小出現回数も依存追加なし。[Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter) と argparse の公式文書を再確認し、別 Counter の生成と CLI 検査の用途を現コードで照合した。確認時の公式文書は3.14.10、実行環境は3.14.9であり、最新版への更新を宣言しない。

試験保守も依存追加・版固定なし。2026-12-08に公式 [Python 3.12 argparse](https://docs.python.org/3.12/library/argparse.html)・[Python 3.14 argparse](https://docs.python.org/3.14/library/argparse.html)・[pytest出力文書](https://docs.pytest.org/en/stable/how-to/output.html) の存在を再確認し、現コードのparser・同版子プロセス・JUnit証拠検査を照合した。公式文書の表示版3.12.16・3.14.10と上表のPhase08実行記録の版を区別する。指定実行条件は保守featureのStructural Seedに従い、環境変更時は実行ファイルとpytestの存在・版を再確認する。

最大回数も標準ライブラリのみ。2026-12-08にPython3.14公式 [Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)・[argparse](https://docs.python.org/3.14/library/argparse.html) の存在・用途をweb確認し、新Counter生成とCLI配線・検証を現コードに照合した。公式文書表示3.14.10と実測Python3.14.9/pytest9.2.0は区別する。新依存・版固定・全Python対応保証は追加しない。

最大長も標準ライブラリのみ。2026-12-08にPython3.14公式 [Counter](https://docs.python.org/3.14/library/collections.html#collections.Counter)・[argparse](https://docs.python.org/3.14/library/argparse.html)・[len/int](https://docs.python.org/3.14/library/functions.html) の存在・用途をweb確認し、新Counter・len判定・type=int・最大長だけの値分類と現コードを照合した。実測Python3.14.9/pytest9.2.0で、新依存・版固定・全環境保証は追加しない。

逆順も依存追加・版固定なし。2026-12-10に公式 [argparse](https://docs.python.org/3.14/library/argparse.html#action)・[reversed](https://docs.python.org/3.14/library/functions.html#reversed) の存在をweb確認し、store_trueと選択/sort後の新list生成を現コードに照合した。文書表示版3.14.10/3.14.11と実行版3.14.9を区別する。上表のpytest9.2.0は過去の観測値であり、現在の3.14環境のpytest存在を示さない。Phase13のPython3.12.15/pytest9.0.3の実行記録を採録し、3.14全試験は未検証のまま保持する。

単語先頭も新依存・版固定なし。2026-12-10に[Python3.14 argparse公式文書](https://docs.python.org/3.14/library/argparse.html#action)をweb確認し、store_true・既定False・省略形候補の局所除外とhelpを現コードに照合した。表示版3.14.11を実測版3.14.9と区別する。format_textのkeyword-only引数とJSONの既存署名を実読し、Python3.14のpytest導入・試験成功は主張しない。

## Structural Seed

除外語も依存追加なし。2026-12-07にPython3.14公式のcasefold・Counter・argparse文書の存在と用途を再確認し、値全体のcasefold集合・新Counter・既存parserの責務を実コードと照合した。公式文書は3.14.10、検証環境は3.14.9であり、最新版採用や他環境保証ではない。

形の詳細は既存コードを正とする。実行入口は `python3 -m wordfreq`。インストール済みの console script を前提にしない。

```mermaid
flowchart LR
    FILE[Local UTF-8 file] --> READ[Read text]
    READ --> TOKENS[Extract and casefold]
    TOKENS --> COUNTS[Full counts]
    COUNTS --> EXCLUDE[aggregator: new Counter excluding exact keys]
    ARGS[exclude values] --> NORM[tokenizer: whole-value casefold to frozenset]
    NORM --> EXCLUDE
    EXCLUDE --> FILTER[aggregator: new Counter with count >= N]
    FILTER --> MAX[aggregator: new Counter with count <= maximum or all for None]
    MAX --> LENGTH[aggregator: new Counter with len of normalized word >= N]
    LENGTH --> MAXL[aggregator: new Counter with normalized length <= maximum or all for None]
    MAXL --> TOP[Ordered top pairs]
    EXCLUDE -->|only when percent selected| TOTAL[Remaining full count sum before all filters and top]
    TOP --> ORDER[CLI: count unchanged / word ascending]
    ORDER --> REVERSE[CLI: optional final reversal to a new list]
    REVERSE --> FORMAT[Text: optional word-first columns / JSON: unchanged]
    TOTAL -->|CLI only when percent selected| FORMAT
    FORMAT --> OUT[stdout]
    READ -->|InputError via CLI| ERR[stderr and failure exit]
```

配備単位はローカルの Python パッケージと一回の CLI 呼出し。サーバー、クラウド、遠隔ストレージ、環境別の外部基盤は不要。テストもローカルに実行する。認証、秘密管理、監視サービスの新設はない。大容量・ストリーミング・メモリ上限の保証はしない（現状は全入力読込み・全語計数・全件ソート）。

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-1 入力ファイル | sources、CLI | AD-1、AD-3、AD-4 |
| FR-2 単語頻度・上位結果 | tokenizer、aggregator、CLI | AD-1、AD-2、AD-4 |
| FR-3 テキスト・JSON 出力 | formatters、CLI | AD-1、AD-2、AD-3 |
| FR-4 任意の割合表示 | aggregator、CLI、formatters | AD-1、AD-2、AD-4、AD-5、AD-6 |
| FR-5 上位結果の表示順選択 | CLI、aggregator、formatters | AD-1、AD-2、AD-4、AD-7 |
| FR-6 最小出現回数の指定 | CLI、aggregator、formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-8 |
| FR-7 最小単語長の指定 | CLI、aggregator、formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-9 |
| FR-8 複数の指定語の除外 | CLI、tokenizer、aggregator、formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-10 |
| FR-9 最大出現回数の指定 | CLI、aggregator、formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-11 |
| FR-10 最大単語長の指定 | CLI、aggregator、formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-9、AD-12 |
| FR-11 選択済み表示結果の逆順 | CLI、既存aggregator・formatters | AD-1、AD-2、AD-4、AD-5、AD-7、AD-13 |
| FR-12 text単語先頭表示 | CLI、format_text | AD-1、AD-2、AD-4、AD-5、AD-6、AD-13、AD-14 |
| r-90a78ef7 FR-201・FR-202 / RULE-201・RULE-202 / SM-201・SM-202 試験互換性保守（機能追加なし） | tests/test_cli.py、版別の試験外検証記録 | 製品AD-1〜10を維持、保守feature AD-201〜204・採用cli-parser-test-compatibility仕様、Phase08検証 |
| RULE-1 casefold、追加 Unicode 正規化なし | tokenizer、aggregator | AD-2 |
| RULE-2 頻度上位選択と選択後の表示順 | aggregator、CLI、formatters | AD-2、AD-7 |
| RULE-3 入力失敗時の通知・失敗終了 | sources、CLI | AD-3 |
| RULE-4 除外後・全選別/top前の全件分母・未指定互換 | aggregator、CLI、formatters | AD-5、AD-6、AD-10、AD-11 |
| RULE-5 正規化・合算後の包含下限と実回数保持 | aggregator、CLI | AD-8 |
| RULE-6 casefold後の符号位置数の包含下限・既定互換 | aggregator、CLI | AD-9 |
| RULE-7 値全体casefold完全一致・全回数・長さ選別/top前の非破壊除外 | tokenizer、aggregator、CLI | AD-10 |
| RULE-8 合算後の包含上限・省略時上限なし・上下限逆転は空 | aggregator、CLI | AD-11 |
| RULE-9 casefold後の符号位置数の包含上限・省略上限なし・長さ逆転は空 | aggregator、CLI | AD-12 |
| RULE-10 全選別/top/sort後の最終反転・語/回数/割合/構造不変・省略互換 | CLI、formatters | AD-13、AD-5、AD-6、AD-7 |
| RULE-11 値なし・既定無効・完全名限定、text列交換のみ・JSONと行順不変 | CLI、format_text | AD-14、単語先頭feature AD-401〜403 |
| 単語先頭追加PRD FR-401〜405 / RULE-401〜403、help・引数・試験 | CLI、formatters、tests | 単語先頭feature AD-401〜403、採用word-first-output/cli-parser-test-compatibility仕様、Phase15検証とI1限定認可 |
| 逆順追加PRD FR-401〜403 / RULE-401〜404、help・引数・自動試験 | CLI、tests | feature AD-401〜403、採用result-ordering仕様、Phase13検証。製品FR-11/RULE-10と既存RULE-2/4の接続 |
| 最大長追加PRD FR-302 help・FR-303自動試験、FR-301〜303/RULE-301〜303全体 | CLI、aggregator、tests | feature AD-301〜304、採用maximum-word-length仕様、Phase12検証。製品FR-10/RULE-9と既存RULE-2/4/7の接続 |
| 最大回数追加PRD FR-202 help・RULE-203引数・FR-203試験 | CLI、tests | 最大回数feature AD-203・AD-204、採用maximum-word-count仕様、Phase09 CONTEXT D-01〜19 |
| 除外追加PRD FR-102 help・引数境界・FR-103併用 | CLI、tests | 除外feature AD-101〜104、採用word-exclusion仕様、Phase07 CONTEXT D-17〜19の適用優先 |
| 最小単語長PRD FR-102 help・RULE-103引数 | CLI、tests | 最小単語長 feature AD-101、採用 minimum-word-length 仕様。ただし前方一致は下記 G2/I1 を優先 |
| 最小出現回数PRD FR-102 ヘルプ・RULE-105 引数検査 | CLI、tests | 最小出現回数 feature AD-101 と採用済み minimum-word-count 仕様。下記の受入境界 |
| 割合追加PRD FR-103 ヘルプ・FR-104 試験 | CLI、tests | 割合の採用済み OpenSpec のヘルプ・自動試験要求。下記の受入境界 |
| 表示順追加PRD FR-104 ヘルプ・FR-105 引数エラー、MVP scope 試験・回帰 | CLI、tests | 結果表示順 feature AD-102 と採用済み result-ordering 仕様。下記の受入境界 |
| 初回範囲と成果指標 | PRD の MVP scope / Success metrics | 初回は既存機能のみ、割合は r-bf01ce20、表示順は r-eb5d076e、最小出現回数は r-27ff147e、最小単語長は r-4cbf5335、除外語は r-b97b2e06、最大回数は r-6b75f5a5、最大長は r-637e51ee、逆順は r-53a5f190、単語先頭は r-4fa701dc による追加。r-90a78ef7は試験互換性保守。成果指標による受入判定は範囲外、利用者成果は未検証、数値未設定 |

実装の整合は `tests/` の総数・両形式・丸め境界・空・未指定の文字列互換性・ヘルプ・失敗経路の試験で確認する。割合の詳細は feature spine AD-101・AD-102 と採用済み OpenSpec を参照する。追加PRDとfeature spineの「追加前」「設計のみ」は来歴であり、現行状態はコードを正とする。英語helpの説明要素は自動試験で確認されているが、明瞭性は `.planning/phases/01-r-bf01ce20-wordfreq-text-json/01-VERIFICATION.md` の本文と UAT に従い人の受入待ちを維持する。文書確定や試験成功を人の受入の代わりにしない。

最小出現回数の追加範囲は r-27ff147e の FR-6 / RULE-5 と RULE-2 / RULE-4 の接続であり、成果指標の受入除外は維持する。実装の整合は `tests/test_aggregator.py` と `tests/test_cli.py` の包含境界、casefold 合算、新 Counter・元計数不変、選別→top→sort、選別前の割合分母、既定互換、両形式・空・引数検査・help・入力失敗で確認する。Phase 04 の [検証本文](../../../.planning/phases/04-r-27ff147e-wordfreq-min-count-n-n-n-1-n-1-top/04-VERIFICATION.md) は自動機能検証成功と `human_needed` を区別している。英語help・エラーの明瞭性、成果や受入の誤称がないかの人の確認は未実施で、transparency禁止の `unverified` / `flagged` を保持する。UAT の pass・完了表示や本書の final を人の承認に変換しない。

最大回数の追加範囲は r-6b75f5a5 の FR-9 / RULE-8 と、RULE-2・RULE-4・RULE-7への接続である。初回範囲の回答・成果指標の受入除外は変えない。

## Deferred

- **単語先頭の下位契約:** [当該feature AD-401〜403](../../initiative-r-4fa701dc/architecture-r-4fa701dc/architecture-r-4fa701dc.md) と [採用word-first-output](../../../openspec/specs/word-first-output/spec.md)・[試験保守仕様](../../../openspec/specs/cli-parser-test-compatibility/spec.md) の既決を保持する。値なしstore_true・既定False・完全名限定・反復同値・位置引数非消費、両形式で値付きtrue/false/空を入力前終了2とする。全体allow_abbrev無効化やargv先走査をしない。先行helpは値付き指定より優先、先行値付き指定は後続helpより優先し、短縮形とhelpは両順序でhelp終了0。既存短縮形・検査順・入力失敗を保持する。helpの六意味、全34 Scenario、異なる語/回数の固定期待・3.13%境界・JSON生文字列・空/失敗/read有無・非破壊・選別/top/sort/reverse接続、固定6sourceとの省略互換と六故障の検出/同selector復元を固定契約として参照する。旧help4件の限定更新と既存説明比較は維持し、Phase15 I1第3回答が認可したreverse usage23/help3/M5の計27期待だけの例外を併記する。旧target・tracer・変異・証拠検査の削除/skip/弱化や版別製品分岐へ拡張しない。featureの旧差分パスは来歴で、本書は移動後の採用仕様を参照する。局所helperと試験配置のみコード所有で、意味を未決に戻さない。I1第4回答は旧監査をSkip (mark incomplete)して進める指示で、監査成功・受容ではない。

- **逆順の下位契約:** [feature AD-401〜403](../../initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md) と [採用result-ordering仕様](../../../openspec/specs/result-ordering/spec.md) の既決を維持する。値なしstore_true・既定False・完全名限定・反復冪等、値付き完全名の即時解析エラーと短縮形の未認識を区別し、全argv事前拒否や全体allow_abbrev無効化をしない。既存省略形・完全名限定・値境界・help/型/選択肢/値欠落→必須filename→未認識→top→min-count→min-length→指定時max-count→指定時max-length→入力の順序を維持する。helpは値なし・既定無効・完全名限定・全選別/top/sort後・両形式・割合値/分母不変を説明する。全30 Scenarioの固定期待値・変更直前6sourceの固定基準との省略互換、幅20/40/80の新reverseブロックだけの限定比較除外、既存max-lengthと残余説明完全一致、旧試験/target/変異/証拠検査の維持、7故障検出/同node復元はAD-403と採用仕様に従う。反転構文・局所helper・試験名/配置だけをコードへ委ね、意味を未決へ戻さない。現在の最終監査・WR-01・archive後参照不整合は下記の未解消事項であり、この契約の達成済み宣言ではない。

- **最大長の下位契約:** [feature AD-301〜304](../../initiative-r-637e51ee/architecture-r-637e51ee/architecture-r-637e51ee.md) と [採用仕様](../../../openspec/specs/maximum-word-length/spec.md) の既決を維持する。完全名の空白/等号形式、十進int表記・各反復値の変換後に最後だけ下限検査、局所的な負数値分類（両指定Pythonの `-1_0` は-10）を保持し、既存省略形・選択肢・実オプション・引数終端の文法を変えない。解析→top→min-count→min-length→指定時max-count→指定時max-length→入力の順、下限違反 `--max-length must be >= 1`・stdout空・終了2、入力失敗の終了1を維持する。helpはその処理時点で後続検査を行わず終了0、先行する変換失敗/値欠落は終了2を優先する。helpの用途・包含上限・整数1以上・casefold後符号位置数・省略時上限なし・完全名限定を保持する。全31 Scenario、0/-1と-1_0両形式/反復/help順の両版照合、固定追加前との省略互換、旧配線/変異試験維持と8故障の検出・同一試験復元は下位試験契約に従う。製品固有上限・桁数制限解除なし。局所hook・変数・試験配置だけをコードに委ね、意味は未決に戻さない。featureの実装前記述と旧差分仕様パスは来歴として変更しない。

- **最大回数の下位契約:** [feature AD-201〜204](../../initiative-r-6b75f5a5/architecture-r-6b75f5a5/architecture-r-6b75f5a5.md) と [採用仕様](../../../openspec/specs/maximum-word-count/spec.md) の既決を維持する。完全名と等号形式のみ、ASCII `[0-9]+|-[0-9]+` の全体一致・先頭ゼロ許可、各重複値を解析して最後だけ下限検査、解析→top→min-count→min-length→指定時max-count→入力の順と単一通知・stdout空・終了2を変えない。製品固有上限・桁数制限解除なし、正負の整数変換桁数超過は対象名と原因を範囲検査より先に示す。helpは入力不要で包含上限・超過除外・整数1以上・上限なし・`default: none`を示す。省略互換・全33Scenario・7故障/同一試験復元とCONTEXT D-19の単独JSON例は下位試験契約に従う。局所hook・変数・試験分割だけをコードに委ね、意味は未決に戻さない。旧実装前記述と差分仕様パスは来歴として変更しない。

- **試験互換性保守の下位契約:** [保守feature AD-201〜204](../../initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md) と [採用仕様](../../../openspec/specs/cli-parser-test-compatibility/spec.md) を既決として維持する。実施済みのコード差分は `tests/test_cli.py` の境界値 `--min-length -1_0` → `-10` と runtime-exclusion target `test_exclude_parser_tracer` → `test_exclude_parser` の2か所のみ。既存の `--top -５`、省略形・引数終端・入力未読、global/help target、検出先・tracer・変異注入・証拠検査・同じ `sys.executable` を保持し、製品・依存・他試験を変えない。版別の対象6件・全試験前後差集合、runtimeの指定Unicode3失敗名・globalの全角top診断不一致・子終了1・failureあり/errorなし・復元終了0は試験外記録で照合する。起動障害を誤修正検出とせず、削除・skip・期待弱化・製品の版別分岐で通さない。これらの意味は下位へ委譲し直さず、局所実装と証拠ファイル名だけをコード・検証記録に委ねる。下位文書の実装前記述・旧差分仕様パスは来歴で、現在は採用仕様とPhase08記録を参照する。他Python/OS・CI導入や将来の恒久互換性方針は別の承認要求時のみ検討し、今回の両指定ローカル環境の成功で保証しない。

- **除外語の下位契約:** 繰り返しappend・既定空・一意な `--e`/`--ex` と既存 `--t`/`--f`、値欠落・ハイフン値・ASCII負数形・等号形式、helpの説明要素・2語例1つ・トークン非分割折返しと幅20/40/80の検査は除外feature AD-101〜103 と [採用仕様](../../../openspec/specs/word-exclusion/spec.md) の既決に従う。最小回数・長さの完全名限定と既存の検査順は現コードのまま保持する。AD-104や仕様のsort/percent未導入・今回受入外は Phase07 CONTEXT D-17〜19 により現状には適用しない。既存両機能との併用・除外後かつ全回数・長さ選別/top前分母は AD-5・AD-7・AD-10 に従い、旧承認文書は訂正せず再質問しない。局所helperや試験分割だけをコードへ委ねる。

- **最小単語長の下位契約:** 引数の十進 int 表記・重複・下限・help は feature AD-101 と [採用仕様](../../../openspec/specs/minimum-word-length/spec.md) に従う。ただし同ADと仕様81〜94行の省略形受理・曖昧エラーは、[06-CONTEXT](../../../.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-CONTEXT.md) D-07・I1 の明示回答を優先して適用しない。現コードは `--min-length` の完全名のみ受理し、`--min`・`--min-c`・`--min-l` は stdout 空・stderr に `unrecognized arguments`・終了2。既存 min-count と他オプションの文法は変えない。仕様は無訂正という回答を維持し、旧記述を新たな未決・改訂許可へ変換しない。追加PRD・feature AD-103 の sort/percent 未導入は来歴であり、現環境では両者と min-count が導入済みのため AD-5・7・8・9 の併用を適用する。局所実装・試験分割はコードに委ね、両条件・分母・top前選別の意味は委ねない。

- **最小出現回数の下位契約:** feature AD-101・AD-102 と採用済み minimum-word-count 仕様の指定形式・重複・検査順・空・失敗・ヘルプは既決として維持する。古い未実装sort/percentの記述は来歴であり、現在の接続は AD-5・AD-7・AD-8 に従う。別条件の絞り込み、独自の巨大整数保証や桁数制限解除は追加要求が承認された時点で見直す。関数の局所構造・試験名・パーサ内部の実装方法はコードに委ね、既存オプション文法を変えない。

- **表示順の下位契約:** 結果表示順 feature spine AD-101・AD-102 と採用済み result-ordering 仕様が既定/count/word、既定10件、引数検証・重複・優先順、両形式・空・入力失敗・helpを固定している。実装前という追加PRD・feature spineの記述は来歴であり、現行実装はコードを正とする。旧対象外の逆順はr-53a5f190の明示依頼によりAD-13の最終反転に限り解除する。ロケール順・第三の順序・下位語の再選択は引き続き未承認で、別依頼時のみ再検討する。

- **下位で所有する詳細:** 引数の既定値・検証、字句境界・BOM、空出力、書式、エラー文言・終了コード。割合については採用済み OpenSpec と feature spine AD-101・AD-102 が既に固定しており、未決へ戻さない。正規化・共通ペア・順序・通知先・全件分母・共通丸めは上記に従う。他の詳細は現行コードと `tests/` を根拠に下位で採録し、この更新では変更しない。
- **内部の防御と実装手段:** CLI が渡さない不整合な総数への防御は公開 API 要求が生じた時点で決める。通常経路は AD-5 の事前条件に従う。helper の局所変数や試験の配置はコード側に委ねる。
- **出力失敗の扱い:** stdout 書込み失敗への追加保証を求める時点で CLI の要求として決める。入力失敗の RULE-3 を拡張解釈しない。
- **配布・対応環境と運用詳細:** 配布要求が生じた時点で対応 Python / OS、導入方法、リリース方法、更新方針を決める。現状のローカル実行の確認を対応環境全体の保証にしない。
- **追加の非機能・基盤:** 大容量保証、ストリーミング、GUI、ネットワーク、認証、保存、ディレクトリ集計、AI意味解析を必要とする範囲変更が承認された時点で本契約を見直す。現行範囲には導入せず、独立した実装判断を残さない。
- **利用者の成果計測:** PRD の OQ-5 に従い今回は受入範囲外。依頼者が再開を求める時点で PRD Success metrics / OQ-4・OQ-5 に従い作業完了率と誤集計の見逃し率の計測条件を定める。正解の語分割・正規化を RULE-1 と照合し、実装を正解としない。機械検査合格や既存テスト成功で成果を実証したとは扱わない。

最小単語長 FR-7 / RULE-6 は r-4cbf5335 の現行実装を AD-9 として採録した。`tests/test_aggregator.py`・`tests/test_cli.py` で Unicode 包含境界、casefold成長、非破壊、両選別→top→sort、全件分母、既定互換、完全名・重複・整数表記・空・入力失敗・helpを確認する。[Phase06検証本文](../../../.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-VERIFICATION.md) の技術truth15/15は人の受入ではなく、本文の `human_needed` を維持する。人確認3項目（help明瞭性・符号位置単位の誤読防止、不正引数通知の明瞭性、試験成功と受入・利用者成果の区別）は未実施。禁止条件2件の `unverified` / `flagged` を保持し、06-UATのpass・完了表示や本書finalで解除しない。PRD補足前提の実装照合を依頼者の明示承認とはしない。

除外の整合は `tests/test_exclusion.py` と `tests/test_cli.py` の純粋契約・値全体casefold・非破壊・両形式・補充・順序/identity・除外後分母・空・互換・引数境界・helpの試験で確認する。[Phase07検証本文](../../../.planning/phases/07-r-b97b2e06-wordfreq-exclude-word-top/07-VERIFICATION.md) の技術truth12/12でも `human_needed` を保持する。人確認7項目（help理解、エラー修正理解、未分類仮定3件の確認、禁止条件3件の各確認、先行受入の引継ぎ）は未実施。未分類仮定の `unclassified/unresolved/null/flagged` と禁止条件の `unverified/flagged` を保持し、研究A1の解消・試験成功・UATのpass/complete・本書finalを解除や人の承認へ変換しない。先行Phase01/02/04/06の人確認も持ち越す。これらはマージ時の受入項目であり、新しい製品方針の未決ではない。

最大回数の整合は `tests/test_aggregator.py`・`tests/test_cli.py` の包含上限・Noneの独立コピー・入力不変・casefold合算・両形式・選別順/identity・全選別前分母・上下限逆転時の読込み・空・失敗・引数・help・追加前との省略互換・7故障検出/復元で確認する。[Phase09 SUMMARY](../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-03-SUMMARY.md) と [独立VERIFICATION](../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-VERIFICATION.md) の既存実行記録では、両指定Python各4265 passed・10 subtests、技術truth15/15である。本更新自身の全suite再実行とは呼ばない。本文の `human_needed` と人確認7項目（help理解、通知理解、REQ-19/20/21未分類3件、禁止条件1件、先行受入継承）を保持する。未分類は `unclassified/unresolved/null/flagged`、禁止は `unverified/flagged`、先行人確認とPhase06 low security OPEN2も未解除のまま。[09-UAT](../../../.planning/phases/09-r-6b75f5a5-wordfreq-max-count-n-n-n-n-1-min-count/09-UAT.md) のpass/completeはマージ時の人確認への引継ぎであり、現時点の人承認・分類解消・成果実証とはしない。新たな製品方針の未決へも変換しない。

最大長の整合は `tests/test_aggregator.py`・`tests/test_cli.py` の包含境界、casefold後尺度、None/空の独立コピー、入力・実回数・既存API不変、共通順序/identity、全選別前分母、逆転時の読込み、引数/help優先順、固定追加前との省略互換と8故障検出/復元で確認する。[Phase12 SUMMARY](../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-03-SUMMARY.md)・[独立VERIFICATION](../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-VERIFICATION.md) の既存記録は両指定Python各6413 passed・10 subtests、技術truth13/13である。本更新自身の全suite再実行とは呼ばない。検証先頭のpassedより本文 `human_needed` を優先し、人確認7項目（help理解、通知理解、REQ-22/23/24未分類3件、禁止条件1件、先行受入継承）を未実施のまま維持する。未分類は `unclassified/unresolved/null/flagged`（verification/resolution/reasonはnull）、禁止は `unverified/flagged` のまま。低risk OPEN2も未解消・未受容とし、先行Phase01/02/04/06/07/08/09の人確認・未分類/禁止flagを継承する。[12-UAT](../../../.planning/phases/12-r-637e51ee-wordfreq-max-length-n-min-length-casefold-unicode/12-UAT.md) のpass/completeはマージ時の案内への引継ぎであり、人の承認・分類解消・成果実証ではない。Nyquist待時間WARNING・nyquist_compliant:false、source-scope degraded、UI hook skipも解除しない。新たな製品方針の未決へ変換しない。

## Open Questions

単語先頭の現状は [Phase15 SUMMARY](../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-03-SUMMARY.md) と [独立VERIFICATION](../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-VERIFICATION.md) に従う。保存記録はPython3.12の全試験 **12843 passed・既知1 failed・10 subtests passed**、新回帰0、固定省略互換4612件、六故障0/1/0、全34 Scenario。本更新の全suite再実行ではなく、全試験成功でもない。既知1件は旧reverse仕様参照先不在で、I1第2回答どおり本工程では修復・再質問・skipしない。先行333/1の局所結果も以下に当時の記録として保持する。

Phase15本文の **human_needed / 15/17 / FAILED 0** と [15-UAT](../../../.planning/phases/15-r-4fa701dc-wordfreq-word-first-text-tab-tab-percent-t/15-UAT.md) の人確認11項目（help・通知、REQ-30/31/32の未分類3件、禁止2件、旧監査、3.14、先行受入、risk）を未実施のまま保持する。未分類はunclassified/unresolved/null/flagged、禁止はunverified/flagged。旧監査は期待25対旧30+reverse7、pre/post各22 baseline不足、audit exit1の **未完了・未検証**。I1第4回答のskipは受容・成功化でなく、修復・追加計画・同じ問いの再提示はしない。I1第1回答どおりPython3.14はこの環境で確かめられない（未検証）・pytest導入なし。T-15-06 medium OPEN、Phase13 WR-01/medium OPEN1、先行low OPEN2、No accepted risks、Nyquist PARTIAL/nyquist_compliant:false/wave_0_complete:false、source-scope/UI保留と先行人受入を解除しない。UAT pass/complete・文書final・技術確認は人承認、監査完了、利用者成果の実証ではない。これらは新たな方針未決ではない。

逆順の技術証拠は [Phase13独立VERIFICATION](../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-VERIFICATION.md) と [13-03 SUMMARY](../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-03-SUMMARY.md) を区別して採録する。先行公式回帰gateの指定Python3.12全試験7906 passed / 10 subtests passed（789.65秒、終了0）は当時の実行記録であり、本工程の全suite再実行ではない。独立検証は12/13・本文human_needed。人確認9項目、REQ-25/26/27の未分類3件 `unclassified/unresolved/null/flagged`、禁止2件 `unverified/flagged`、最終証拠監査のmanual-only/incomplete/unverified（旧故障母集団の期待25対実在30）、Python3.14全試験未検証を維持する。WR-01（将来の必要param欠落を追跡assertが検出できない）は現在の7故障成功と区別し、未修正・未受容のopen。Nyquist PARTIAL / nyquist_compliant:false / wave_0_complete:false、medium OPEN1（T-13-06）・先行low OPEN2、No accepted risksも未解除。[13-UAT](../../../.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-UAT.md) のpass/completeと本書finalは人の承認・監査完了・要求完了・利用者成果の実証ではない。先行Phase01/02/04/06/07/08/09/12の受入境界を継承する。

本工程の局所Python3.12試験は **333 passed / 1 failed / 1159 deselected（21.07秒）**。失敗は `test_reverse_scenario_traceability` がarchive前の `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` を読み、FileNotFoundErrorとなる参照不整合。採用仕様は `openspec/specs/result-ordering/spec.md`、当時の差分はarchiveに存在する。製品動作不良・WR-01・最終監査とは別の新規試験失敗として引継ぐ。現在の全suite成功を主張せず、試験・仕様は本工程の変更範囲外のため修正しない。修正と再検証は後続品質担当へ渡し、人の受入や方針未決に読み替えない。

試験保守の現状は [Phase08 SUMMARY](../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-01-SUMMARY.md)・[ACCEPTANCE](../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-ACCEPTANCE.md)・[独立VERIFICATION](../../../.planning/phases/08-r-90a78ef7-main-pythonpath-home-yuki-local-lib-python3-12-si/08-VERIFICATION.md) に従う。既存の実行記録では両指定Pythonそれぞれ対象6件、全3437 passed・10 subtests、新規失敗の差集合なし。独立技術truthは6/6で、製品・依存・他試験の不変と故障検出・復元も照合済み。本文は `human_needed` を維持し、人確認4項目（REQ-17・REQ-18の未分類2件、Phase06の人確認3項目・禁止2件、Phase07の人確認7項目・禁止3件と先行受入の引継ぎ）は未実施。`unclassified/unresolved/null/flagged`、先行の `unverified/flagged` と Phase06 low security OPEN2 を保持する。追加PRDの合格未検証・featureの設計のみは作成時点の記録であり、実装済みと衝突する新たな方針未決にはしない。本更新自身の全試験再実行とは称さず、技術成功・UATのpass/complete・本書finalを人の受入・分類解消・利用者成果の実証に変換しない。

今回の文書確定を止める未決・未解消の仮定・過去決定との未解消の衝突はない。PRD の回答済み OQ-1〜OQ-5、割合追加PRDの分母・桁数 OQ-101・OQ-102、表示順の限定改訂 Q-1 は再質問しない。英語helpの明瞭性は既存の人の受入待ちであり、新たな設計上の未決や受入済みとは扱わない。Phase 02 の検証本文・UATは、表示順の英語help明瞭性と、機能試験を利用者成果の実証と誤称していないかの人の確認が未実施とする。frontmatter等の pass を人の承認へ変換しない。分類不能flag、他環境・性能の未保証も本更新で解消しない。
