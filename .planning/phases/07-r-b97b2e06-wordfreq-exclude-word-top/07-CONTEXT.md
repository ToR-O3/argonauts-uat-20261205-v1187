# Phase 07: wordfreq 除外語指定 - Context

**Gathered:** 2026-12-07
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-b97b2e06-prd.md)

<domain>
## Phase Boundary

REQ-14 = r-b97b2e06/FR-101、REQ-15 = FR-102、REQ-16 = FR-103。入力ファイルを編集せず繰り返し指定の `--exclude WORD` で単語を除外する。今回の実装対象は FR-101/102 と現行機能に適用できる RULE-101〜103。FR-103 と --sort の併用は別途導入依存の条件付き契約として保持し、今回の新規導入・実行受入にしない。PRD内の要求文書で仕様に委ねていた事項は、同じ入力に含まれる確定した OpenSpec と AD-101〜104 を正とする。
</domain>

<decisions>
## Implementation Decisions

### 繰り返し・比較と純粋処理
- D-01: --exclude WORD は一値 append・既定 []・metavar WORD。双方を Unicode casefold 後に完全一致する全出現を除外する。部分一致・正規表現・意味除外・既定除外語・除外ファイルを追加しない。
- D-02: 指定値を語分割・trim・NFC/NFD追加正規化しない。本文の既存 iter_tokens と \\w+ 抽出を変えない。don't、apple pear、空文字、前後空白は値全体で比較する。NFD cafe + U+0301 は既存分割の cafe のままで NFC café 指定に一致しない。
- D-03: tokenizer が normalize_exclusions(values: Iterable[str]) -> frozenset[str] を所有し、各値全体を casefold する。CLI は解析後に一度呼び、aggregator へ渡す。CLI／集計で別の正規化を持たない。
- D-04: aggregator が exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str] を所有する。元 Counter を変更せず、新 Counter に非一致キーと元の回数を移す。CLI 共通経路は iter_tokens → count_words → exclude_counts → top_words → formatter。除外は計数後・上位選択前に一度。葉同士や葉からCLIへの依存を追加しない。
- D-05: 重複（The/the含む）・不一致値は無通知、stderr 空・終了0、重複は結果不変、不一致のみなら指定なしと同じ。ただし別の引数／入力エラー契約を優先する。除外なしも空集合で同一経路。

### 上位・空結果・既存契約
- D-06: 除外で空いた上位枠を残る語で満たし、頻度降順・同数はcasefold文字列のUnicode符号位置昇順を維持。a a a b b c c d から a を除外し top2 なら b:2,c:2。両形式共通 list[tuple[str,int]] を維持し formatter で再選別しない。
- D-07: 全語除外は text stdout 0バイト、JSON [] と改行、stderr 空・終了0。指定なしの --top/--format、入力取得・復号エラー、既存省略形を維持する。既存 sources/tokenizer/aggregator/formatters の責務、ローカル単一同期呼出し、入力読取りのみを維持。
- D-08: 引数解析と --top >= 1 の検証を入力取得より先に行う。不正top（0,-1）は '--top must be >= 1' を含むstderr・終了2・空stdout。入力取得／UTF-8復号失敗は既存stderr・終了1・空stdout。--exclude の有無双方を検証する。

### 引数境界とhelp
- D-09: 既存 argparse 一経路で --e/--ex の一意前方一致を受理し、曖昧な省略はstderr・終了2。--t 1 --f json の従来動作を除外あり／なしで維持する。独立 argv 書換え経路を作らない。
- D-10: 先頭ハイフン値は --exclude=VALUE で受理するが語への一致とは別。空白区切りで先頭 '-' の値を受理するのは ASCII 全体一致 -(?:[0-9]+|[0-9]*\.[0-9]+) のみ。CLI parser所有の明示判定でPython版差を吸収する。-5,-0,-12,-.5,-0.5は受理、-word,-1e3,-1_000,-0x5,-inf,-1.,-５は空白区切りで引数エラー。等号形式は受理し非一致なら無変更。--exclude単独は値欠落・空stdout・stderr・終了2。--exclude in.txt は値を消費した後のfilename欠落として区別する。
- D-11: help はファイル不要・stderr空・終了0。--exclude WORD、繰り返し、casefold完全一致、非分割値、NFC/NFD非同一視と結合文字の語境界、等号形式と受理／一致の違い、負数形のASCII範囲、-wordと-5の違い、一意省略受理と将来曖昧化のため完全形推奨を説明する。
- D-12: --exclude説明欄に '--exclude the --exclude a' の例を1つと '--exclude=-word' を載せる。空白位置の折返し・字下げは許可、トークン内はハイフン位置も分割禁止。CLI所有formatterが保証する。subprocess envは呼出元を継承しCOLUMNSだけ20,40,80で上書き。説明欄の空白・改行・字下げを単一空白に正規化して両例と2語例1つ、stderr空・終了0を確認する。

### 条件付き要求とスコープ
- D-13: REQ-16/FR-103 は条件付き接合契約として記録する。--percentを今回追加しない。別途導入時、分母は除外後かつtop前の総出現回数、a a a b b cでa除外top1なら b の割合は2/3*100。全語除外・空入力・語なし入力の分母0は理由によらず空結果（text0バイト、JSON[]改行、stderr空、終了0）、0除算／NaN禁止。丸め・書式・受渡しは導入時に定める。今回の整数ペアとformatterは変更しない。
- D-14: --sortを今回追加せず実行受入にしない。別途導入時は頻度上位集合を確定した後に表示順だけ変更する。親AD-2の固定順序を上書きせず、導入工程で親契約の変更・承認を得る。
- D-15: 実行時は既存標準ライブラリのみ、pyproject.tomlは変更しない。DB・共有キャッシュ・ネットワーク・provider・設定ファイル・秘密・常駐サービス・監視を追加しない。試験合格は利用者成果の実証や未指定の対応OS/Python・性能・stdout失敗保証ではない。
- D-16: 規範シナリオの全文は openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md の全Scenarioを保持する。単体試験と実CLI subprocessを実装前に追加し、繰り返し・Unicode/NFD・非分割値・引数境界・上位補充・両形式・空結果・指定なし・入力失敗・helpを覆う。先行フェーズの未確認UAT・prohibitionsを承認済み扱いにしない。

### 再開時の承認済み適用関係（G2回答、D-13/14と旧スコープ記述に優先）
- D-17: `.argonauts-line/framework-answers.json` の G2 Q-1/Q-2 は前回plannerの同じ問いへの回答である。--sort/--percentはPR #1/#2でマージ済みのため、FR-103・D-13/14の導入条件は成立している。既存機能本体の新規実装や再設計は行わず、除外との接続と併用試験を今回の実装・受入に含める。--exclude + --topは除外後に上位、--exclude + --sort wordは頻度上位集合の決定後に表示順だけ変更する。
- D-18: OQ-101の除外後分母を承認済みとして適用する。併用時の分母は「--excludeで外した後で、--min-count・--min-length・--topで外す前の全単語の数」。a a a b b cで--exclude a --top 1 --percentならbは66.67。既存min-count/min-lengthのコード・選別前分母契約、sort/percent本体・書式を変更しない。除外なしの結果は維持する。除外後のCounterからCLIで分母を渡す接続だけを計画する。
- D-19: 承認済みPRD・追加仕様・設計・マージ済みopenspec/specsを訂正しない。旧記述と現行コードの差およびD-17/18の適用関係は計画と.planningにだけ記録する。親AD-5反映は後続の製品設計更新パートに任せる。受入の拡張はD-17の併用試験に限り、先行フェーズの未確認項目は未確認のまま保持する。旧domain/deferredの「併用を受入にしない」は導入前の記録であり、今回の受入にはこの承認を優先する。

### Claude's Discretion
- 新規単体試験のファイル名、fixture、試験分割、内部helperの命名と実装細部。上記規範・API責務と既存契約に反しない範囲に限る。
- 現在の実装と入力文書に差があれば調査結果として明示し、承認なしに公開契約や承認済み仕様を訂正しない。
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### フェーズ範囲と仕様
- `.planning/ROADMAP.md` — Phase07・Phase06依存
- `.planning/REQUIREMENTS.md` — REQ-14〜16とFR対応
- `.planning/argonauts/r-b97b2e06-prd.md` — このCONTEXTのPRD express入力、要求・差分仕様・設計の全文
- `_bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md` — FR-101〜103、RULE-101〜103、OQ-101回答
- `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md` — 全RequirementとScenarioの規範期待値
- `_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md` — AD-101〜104と継承契約

### 継承と現在の実装
- `_bmad-output/product/prd/prd-product.md` — 親要求（番号を再定義しない）
- `_bmad-output/product/architecture-product/architecture-product.md` — 親AD-1〜4（読み取り専用）
- `wordfreq/__main__.py`、`wordfreq/tokenizer.py`、`wordfreq/aggregator.py`、`wordfreq/formatters.py`、`wordfreq/sources.py` — 現行契約は実物を確認
- `tests/test_cli.py`、`tests/test_tokenizer.py`、`tests/test_aggregator.py`、`pyproject.toml` — 現行試験と設定
- `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-UAT.md` — 先行フェーズ未確認項目
</canonical_refs>

<specifics>
## Specific Ideas

Apple apple banana pear から APPLE/banana/apple を除外すると pear:1。Straße STRASSE pear から STRASSE 除外なら 1\tpear\n。全語除外・help・引数境界の期待値は上記仕様のScenario全文に従う。--percentのOQ-101は回答済みで再質問しない。計画完了で停止し、実装・push・PR・次工程を起動しない。
</specifics>

<deferred>
## Deferred Ideas

--sort/--percent本体・併用実行試験・受入は別導入工程。除外ファイル・部分一致・regex・語分割変更は対象外。配布・更新・OS/Python追加保証・大容量／streaming・stdout書込失敗保証は親Deferred再開条件に従う。実利用者成果の計測は今回の受入範囲外。
</deferred>
