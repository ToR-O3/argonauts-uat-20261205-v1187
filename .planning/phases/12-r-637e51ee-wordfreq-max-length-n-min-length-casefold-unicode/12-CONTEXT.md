# Phase 12: 最大単語長 - Context

**Gathered:** 2026-12-08
**Status:** Ready for planning
**Source:** PRD Express Path (.planning/argonauts/r-637e51ee-prd.md)

<domain>
## Phase Boundary
wordfreqの最大単語長指定（FR-301 / REQ-22）、help（FR-302 / REQ-23）、自動試験と互換性（FR-303 / REQ-24）を一括で計画する。本工程は計画のみ。実装・公開・次工程への自動進行は行わない。
</domain>

<decisions>
## Implementation Decisions

### D-01 正規化後の包含上限
`--max-length N` は現行字句抽出・casefold後のUnicodeコードポイント数で `len(word) <= N` を残す。境界一致を残し、元回数と抽出・正規化を維持する。NFC・書記素・バイト判定を加えない。

### D-02 省略互換と純粋API
省略時はNoneで上限なし。`filter_max_length(counts: Counter[str], maximum: int | None) -> Counter[str]` はNoneでも空でも独立した新Counterを返し入力を変えない。既存filter_by_length、count_words、top_wordsのAPIを変更しない。

### D-03 完全名と既存文法
完全名 `--max-length N` / `--max-length=N` のみ。`--max-l`、`--max-len=2`、`--max` を拒否。既存の完全名限定min-count/max-count/min-length、その他の省略形 `--t --f --p --s --e`、未知引数・実オプション・`--` の分類を維持する。allow_abbrev全体無効化・負数判定一括緩和は禁止。

### D-04 整数変換・反復
Python十進int規則（Unicode十進数字、前後空白、符号、数字間の単一下線）。小数・指数・十六進・桁数超過・欠落は入力前の終了2、stdout空。全反復値を変換し最後だけ下限検査。途中のabcは救済しないが0の後の2は成功。`--max-length -1_0` と `--max-length=-1_0` はPython3.12/3.14とも整数-10として受理し、途中なら後続2を採用、最後なら下限診断。局所的な最大長値境界の分類だけを追加する。独自上限・変換桁数制限解除は禁止。

### D-05 検査・helpの優先順
解析失敗は範囲検査前。解析後はtop→min-count→min-length→指定時max-count→指定時max-length。最大長1未満は `--max-length must be >= 1` をstderr、stdout空、終了2で入力前に通知。0と-1を両Python版で必須試験し、-1_0や値欠落で代用しない。help処理時は後続変換・必須ファイル・全下限・入力前に終了0、先行変換失敗/欠落は終了2でhelpを出さない。両順序を両版で試験する。

### D-06 共通pipeline
計数→指定語除外→percent指定時のみ除外後総数取得→最小回数→最大回数→最小長→最大長→頻度top→表示sort→共通formatterを各一度接続。各条件はAND。最大長省略もNoneで同経路。最大長が最小長未満でも引数エラー・補正・早期空終了にせず入力を取得/復号する。topの既定10・頻度降順/同頻度Unicode語順を維持し、条件外で補充しない。sortは選択済みの表示だけ。

### D-07 割合と出力
分母は指定語除外後、全回数/長さ選別とtop前の総回数。half-up小数2桁、textの%列、JSONの%なし文字列、構造・順序を維持。formatterへ最大長引数/独自選別を追加しない。空textは0バイト、JSONは `[]\n`、stderr空、終了0。NaN・仮行・ゼロ除算なし。有効引数で入力/UTF-8失敗はstdout空、stderr通知、終了1、上下限逆転でも隠さない。

### D-08 help
ファイル名なしのhelpはstdout、stderr空、終了0。`--max-length N` の用途、整数1以上、casefold後Unicodeコードポイント数、境界一致を残す、省略時上限なし、完全名限定を説明し既存help契約を維持。

### D-09 全シナリオ・独立照合
PRD同梱の変更仕様の全Scenarioを具体的な語・回数・順序・割合・改行・stdout/stderr・終了コードへ対応付ける。境界、ßのcasefold、éと結合文字、整数表記/桁数上限、反復、完全名/省略形/終端、複合エラー、上下限、除外/回数AND、top/sort、割合、空、入力失敗、helpを落とさない。追加前コードと最大長省略時の両形式・既存引数の一致を比較しhelp/usage追加以外の差を許さない。Python3.12/3.14で0/-1、-1_0単独/反復/両指定形式、helpと下限/変換/欠落の両順序を実行する。

### D-10 既存試験と故障検出
既存配線identity・呼出し順試験を最大長込みへ移し、旧配線文字列依存の変異試験の注入点を更新し同じ試験の故障検出/復元成功を維持。削除・skip・期待値弱化は禁止。既存全試験を実行。境界一致除外、casefold前判定、top後除外、sort選択集合変更、最大長後分母、ゼロ正常扱い、省略時有限上限、help欠落の8故障を検出する具体期待値を置く。

### D-11 既存契約と受入境界
親AD-1〜11とfeature AD-301〜304を継承。CLIが副作用/配線、aggregatorが非破壊選別を所有し葉同士/葉からCLIの依存禁止。標準ライブラリ・ローカル同期単一プロセス・呼出し単位状態・入力読取りのみ。新依存、DB、ネットワーク、provider、保存、認証、監視を加えない。先行human_needed・未分類仮定・禁止flag・未確認事項を保持し、試験成功を人承認/利用成果にしない。歴史的仕様の省略形/sort/percent未導入記述へ戻さない。

### Claude's Discretion
AD-303の局所parser hook、内部変数、試験配置・小さなtask分割は実装詳細。ただし上記固定契約を再選択しない。標準のtracer-first、reversibility gatesを有効とする。
</decisions>

<canonical_refs>
## Canonical References
**Downstream agents MUST read these before planning or implementing.**
- `.planning/argonauts/r-637e51ee-prd.md` — PRD・変更仕様全Scenario・feature architecture全文の統合入力。各項目は全てlocked。
- `.planning/ROADMAP.md` — Phase12、REQ-22〜24、Phase9依存。
- `.planning/REQUIREMENTS.md` — 要求割当。
- `_bmad-output/initiative-r-637e51ee/prd/prd-r-637e51ee.md` — FR-301〜303 / RULE-301〜303。
- `_bmad-output/initiative-r-637e51ee/architecture-r-637e51ee/architecture-r-637e51ee.md` — AD-301〜304。
- `openspec/changes/r-637e51ee/specs/maximum-word-length/spec.md` — 追加仕様全シナリオと具体期待値。
- `_bmad-output/product/prd/prd-product.md` — 現行契約・先行確認事項。
- `_bmad-output/product/architecture-product/architecture-product.md` — 親AD-1〜11。
- `openspec/specs/minimum-word-length/spec.md`
- `openspec/specs/minimum-word-count/spec.md`
- `openspec/specs/maximum-word-count/spec.md`
- `openspec/specs/result-ordering/spec.md`
- `openspec/specs/word-exclusion/spec.md`
- `openspec/specs/word-frequency-percentage/spec.md`
- `openspec/specs/cli-parser-test-compatibility/spec.md`
- `wordfreq/__main__.py`, `wordfreq/aggregator.py`, `wordfreq/tokenizer.py`, `pyproject.toml`, `tests/test_cli.py`, `tests/test_aggregator.py` — 既存実装/試験接点。
</canonical_refs>

<specifics>
## Specific Ideas
仕様の `ß s SS` 上限1はsだけ、`é e\u0301` 上限1はe/é各1、除外THE後の `long long long bb bb a` ではbb2回の割合33.33%（分母6）。全詳細期待値は統合PRDと変更仕様を正とし全Scenarioを監査する。
</specifics>

<deferred>
## Deferred Ideas
書記素・追加正規化・語分割変更、入力経路/出力形式/他フィルタ追加、大容量/性能目標、配布/リリース/全OS・Python保証、CI基盤、stdout失敗追加保証・公開API防御は範囲外。親PRDの最大長Non-goalの更新は後続製品文書工程へ。先行人確認は解除しない。
</deferred>
