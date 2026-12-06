# Phase 07: wordfreq 除外語指定 — Research

**Researched:** 2026-12-07 JST（依頼の観測日）
**Domain:** ローカル Python CLI、Unicode 完全一致除外、既存選別・割合の接合
**Confidence:** MEDIUM（公式資料の confidence seam 分類。リポジトリ観測・baseline は今回再検証済み）

<user_constraints>
## User Constraints (from CONTEXT.md)

出典はこのディレクトリの `07-CONTEXT.md:16-47,78-80`。以下は原文の転記。旧 deferred より後日の D-17〜19 を優先する。

<!-- DATA_6bf81094_START -->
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

## Deferred Ideas

--sort/--percent本体・併用実行試験・受入は別導入工程。除外ファイル・部分一致・regex・語分割変更は対象外。配布・更新・OS/Python追加保証・大容量／streaming・stdout書込失敗保証は親Deferred再開条件に従う。実利用者成果の計測は今回の受入範囲外。
<!-- DATA_6bf81094_END -->
</user_constraints>

## Summary

**追補の来歴:** このファイルは初回研究を保持し、今回の追補は A1 Resolution とその参照箇所を更新した。A1節で「今回／追補」と明示するsource・probe・pytestが本追補の再検証対象であり、他節の初回研究のVERIFIED・full suite出力を本追補で全再検証したとは主張しない。D-01〜19と裁量・deferredの原文は維持する。

[VERIFIED: 07-CONTEXT.md:40-43; .argonauts-line/framework-answers.json:6-19,22-35] **前回 G-01/C-1〜3 の範囲 checkpoint は回答済み。再質問しない。** D-17〜19 は既存の sort/percent との接続・併用試験を今回に含め、承認済み文書の訂正は禁じる。回答の要点は「--sort・--percent そのものの実装は変えず、新しい機能も足さないでください。」「--min-count・--min-length のコード、マージ済みの openspec/specs は変えないでください。」である。旧 PRD と feature AD-104 の未導入記述を機能不在や未承認の証拠として使わない。

[VERIFIED: wordfreq/__main__.py:27-79] 現行には `"--sort", choices=["count", "word"], default="count"`、`"--percent", action="store_true", default=False`、`"--min-count"`、`"--min-length"` がある。現在の分母取得は `total_count = total_words(counts) if args.percent else None`。**除外を計数直後へ一度挿入し、除外後 Counter を既存 total_words と既存回数選別へ共通で渡す。** min-count→min-length→top→sort→formatter を消さず、各関数本体・割合書式も変えない。この接合で D-18 の除外後／下限選別前の分母を満たせる。これは計画用の接合提案であり実装済みという主張ではない。

[VERIFIED: 初回研究の pytest と実CLI実行結果（前段記録）] baseline は **1551 passed, 10 subtests passed in 66.65s**。除外呼出しは `wordfreq: error: unrecognized arguments: --exclude a`、終了2。既存 green と除外対応の完了は異なる。**追補研究で A1 は解消した。** 現物 build_parser を使うメモリ内 subclass の局所分類方式で **852 checks / 0 failures**、現行CLIの関連回帰は **111 passed, 1391 deselected in 7.72s**。追補では前段の full suite を再実行しておらず、その数値を追補の結果とは扱わない。具体手段・観測範囲は「A1 Resolution」を参照。既存 pipeline identity 試験の更新はなお製品実装時の試験作業である。

**Primary recommendation:** 既存 shell/core の責務内で除外の純粋 API と CLI 接合を試験先行で扱い、REQ-16 を自動 subprocess 受入へ含める。承認済み製品文書・既存選別本体の編集は計画対象にしない。

## Architectural Responsibility Map

[VERIFIED: feature architecture:25-27,54-76; wordfreq/__main__.py:57-80] tier は Web ではなくローカル CLI shell と純粋 core。feature architecture の略記は Sources で定義する。

| Capability | Primary Tier | Secondary Tier | Rationale |
|---|---|---|---|
| 引数・help・終了・入力前検証 | CLI shell | argparse/textwrap | AD-101、一経路で既存文法を保持 |
| 指定値全体の casefold | tokenizer core | CLI は一回だけ呼ぶ | AD-102、本文の抽出とは別 API |
| 非破壊の除外 | aggregator core | CLI が順序を配線 | AD-103、残存回数をそのまま新 Counter へ |
| 除外後かつ下限前の総数接合 | CLI shell | 既存 aggregator total_words | D-18、formatter は算出対象を選ばない |
| min-count/min-length/top | 既存 aggregator core | CLI | 本体無変更、既存順序保持 |
| 上位集合の表示整列 | 既存 CLI shell | — | 選択後だけ、sort 本体変更なし |
| UTF-8取得・直列化 | 既存 sources / formatter | CLI stdout | 読取りのみ、同じ整数ペアと既存総数引数 |

[VERIFIED: gsd-tools graphify status 出力] `"disabled": true`、`"graphify is not enabled"` のため graph query/freshness は非適用。設定は変更せず一次ソースから責務を確認した。

<phase_requirements>
## Phase Requirements

[VERIFIED: .planning/REQUIREMENTS.md:22-24,43-45] ID 原文は `REQ-14` → `r-b97b2e06/FR-101`、`REQ-15` → `r-b97b2e06/FR-102`、`REQ-16` → `r-b97b2e06/FR-103`、追跡値は `Pending`。機能説明は追加 PRD:63-65 を参照。

| ID | Description | Research Support |
|---|---|---|
| REQ-14 | 繰り返し --exclude WORD で複数指定語を除く | casefold集合、非破壊Counter、top前除外、既存選別維持、sort併用、引数・空・失敗の全境界 |
| REQ-15 | --helpで指定法・繰り返し・比較規則・2語例を確認 | CLI所有の非分割formatter、説明欄の意味と幅別subprocess |
| REQ-16 | 除外と既存 --percent を併用し残る語の割合を確認 | D-17/18で実行受入対象。除外後／両下限・top前総数、既存丸め、分母0、除外なし回帰 |
</phase_requirements>

## Project Constraints (from HERMES.md)

[VERIFIED: 今回の read_file 存在確認] ルート HERMES.md と設定参照先 .hermes/HERMES.md は not_found。project skill discovery の .hermes/skills と .agents/skills も not_found。これを未知の対応環境の制約へ一般化しない。

[VERIFIED: .planning/config.json:3,25,50-52,65-66] 設定原文は `"commit_docs": true`、`"nyquist_validation": true`、`"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`、`"agent_skills": {}`、`"claude_md_path": "./.hermes/HERMES.md"`。agent-skills query も空。追加 project directives は取得されなかった。

依頼の実行境界：研究のみ、実装・PLAN生成・branch切替・push・PR・Kanban遷移なし。canonical research 一ファイルだけを明示して commit する。既存 dirty ファイル・承認済み文書は保存する。

## Standard Stack

| Library / Tool | Version / declaration | Purpose / provenance |
|---|---|---|
| Python | 実測 3.14.9 | 今回 python3 --version と probe で確認。対応版全体の保証ではない |
| wordfreq | `version = "0.1.0"` | [VERIFIED: pyproject.toml:5-8] ローカル製品 |
| argparse / re / collections / textwrap | 同梱標準ライブラリ | parser、ASCII判定、Counter、help。既存CLI/aggregatorと公式資料参照 |
| pytest | 実測 9.2.0、宣言 `dev = ["pytest"]` | [VERIFIED: pyproject.toml:10-11; pytest --version] 既存開発試験 |
| setuptools | 宣言 `requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"` | [VERIFIED: pyproject.toml:1-3] 既存ビルドのみ、installed version 未確認 |

[VERIFIED: pyproject.toml:8; 07-CONTEXT.md:37] `dependencies = []`。追加外部パッケージも install も不要。pyproject は変更禁止。Package Legitimacy Audit は新規外部依存がないため非該当で、既存開発依存の最新版への更新を推薦しない。代替 CLI ライブラリや Unicode 正規化ライブラリは locked decisions の対象外。

[CITED: https://docs.python.org/3.14/library/argparse.html; https://docs.python.org/3.14/library/textwrap.html] 今回取得した文書見出しはそれぞれ Python 3.14.10 と 3.14.3、実測は 3.14.9。追従文書と実行 patch の一致や、未測定 Python/OS 互換性を主張しない。公開日が表示されないページの日付は推定しない。

## Architecture Patterns

### Data flow（提案、除外段階のみ未実装）

```text
argv -> existing parser + exclusion argument -> existing validation
           | help -> stdout / success; argument error -> stderr / exit2
           +-> normalize exclusion values once (planned)
UTF-8 file -> read -> existing extract/casefold -> count once
                                                   |
                                      exclude matching keys once (planned)
                                                   |
                            +----------------------+-------------------+
                            |                                          |
                      total_words if percent                     min-count
                            |                                          |
                            |                                     min-length
                            |                                          |
                            |                                     frequency top
                            |                                          |
                            |                              count unchanged / word sort
                            +---- total_count ----> text / JSON <------+
                                                         |
                                                    stdout / exit0
read/decode failure -> InputError -> CLI stderr / exit1 / no normal stdout
```

[VERIFIED: wordfreq/__main__.py:57-80; feature architecture:62-68; 07-CONTEXT.md:41-43] 既存経路へ planned 除外を入れた図。外部依存はローカルファイルと OS stdout/stderr のみ。分母は top や選別出力から再計算しない。

### Component Responsibilities / evidence

以下の引用は今回開いた定義の原文（パスはモジュールの所在であり新規生成先の主張ではない）。

<!-- DATA_450115b9_START -->
- [VERIFIED: wordfreq/tokenizer.py:6,14-18] `_WORD_RE = re.compile(r"\w+", re.UNICODE)`、`return (token.casefold() for token in tokenizer(text))`。本文 tokenizer は変更しない。
- [VERIFIED: feature architecture:62] planned 契約は `normalize_exclusions(values: Iterable[str]) -> frozenset[str]`。各値全体の casefold を tokenizer が単独所有する。
- [VERIFIED: feature architecture:68] planned 契約は `exclude_counts(counts: Counter[str], excluded: frozenset[str]) -> Counter[str]`。正規化済みキーを完全一致で選び新 Counter を返す。
- [VERIFIED: wordfreq/aggregator.py:11-28] `return sum(counts.values())`、`return Counter({word: count for word, count in counts.items() if count >= minimum})`、`return Counter({word: count for word, count in counts.items() if len(word) >= min_length})`、`return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]`。既存関数は保持する。
- [VERIFIED: wordfreq/formatters.py:13,23-29] `total_count: int | None = None`、`items = [{"word": word, "count": count} for word, count in pairs]`、`item["percent"] = _format_percent(item["count"], total_count)`、`return json.dumps(items, ensure_ascii=True) + "\n"`。整数ペアと別渡し総数を保持する。
- [VERIFIED: wordfreq/sources.py:17-22] `with open(self._path, "r", encoding="utf-8") as source:`、`except (OSError, UnicodeDecodeError) as error:`、`raise InputError(f"{self._path}: {error}") from error`。変更不要。
<!-- DATA_450115b9_END -->

### 承認回答による時点差の解消

| 旧記録 / 現在の観測 | 今回の扱い |
|---|---|
| 追加PRD:36,67,83 と feature architecture:76 は sort/percent 未導入として記述 | D-17により導入条件成立。接合と併用試験を今回に含める。本体を再導入しない |
| product architecture:82,100,106 の元全件総数と追加仕様の除外後分母 | D-18により除外後かつmin-count/min-length/top前で接合。既存下限の分母契約・関数は維持 |
| 旧 G-01 は人の範囲判断待ちだった | .argonauts-line/framework-answers.json:14,30 が回答。新 checkpoint に戻さない |
| 親 AD-5 は今回の適用関係をまだ反映していない | D-19で親製品設計の後続更新へ委任。研究・計画へだけ記録 |

[VERIFIED: 上表の開いた一次資料; 07-CONTEXT.md:40-43] 上表は文書訂正の許可でも、過去 UAT の承認でもない。

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Source |
|---|---|---|---|
| 繰り返し・省略・欠落 | argv独立再走査／書換え、第二parser | 既存WordfreqParser + append | feature architecture:54-56、argparse公式 |
| 大文字小文字 | lower、独自Unicode表、NFC | 値全体のstr.casefold | feature architecture:62、casefold公式 |
| 結果の除外 | formatterごとのフィルター、top後削除 | aggregatorの非破壊Counter変換 | feature architecture:68 |
| 百分率の再計算・書式 | float丸め、追加percentデータ型 | 既存total_words + keyword総数 + formatter | 現行CLI:72-79、formatters:5-29 |
| helpトークン保持 | 文字数による手動切断 | CLI所有formatterとtextwrap非分割設定 | textwrap公式、D-12 |
| 除外語の保存・取得 | DB・設定・provider | 呼出し内frozenset | feature architecture:106、D-15 |

表は開いた source と公式 docs に根拠を持つ提案であり、追加 dependency を要しない。

## Common Pitfalls

1. **append を足すだけでは負数境界を満たさない。** [CITED: https://docs.python.org/3.14/library/argparse.html] 3.14は科学表記・underscore等の負数判定を拡張している。[VERIFIED: 今回 .planning/tmp/07-refresh-probe.py 実行] 現物 parser に一時 append を加えた観測は `default append '-1e3' OK ['-1e3']`、`default append '-1_000' OK ['-1_000']`、`default append '-0x5' OK ['-0x5']`、`default append '-1.' OK ['-1.']`、`default append '-５' OK ['-５']`。仕様上は空白区切りで拒否すべき値であり明示的な parser 判定が必要。
2. **全 parser の負数文法を狭めない。** [VERIFIED: wordfreq/__main__.py:12-24,30-39; 追補probe] 既存 top と min-length は `type=int`、実物は `--top -５` を `top: -5`、`--min-length -1_0` を `min_length: -10` として解析した。全体 matcher のASCII化は既存のlower-bound診断への到達を変える。除外に局所化し、既存下限のコード・raw値・文法を維持する。**A1 Resolution の既存走査内 `_parse_optional` 局所分類を採用する。** 全体matcher差替え／後段一括検証は採用しない。
3. **既存前方一致の例外を消さない。** [VERIFIED: wordfreq/__main__.py:19-24] `return [item for item in candidates if item[1] not in {"--min-count", "--min-length"}]` が既存の完全名限定を所有する。除外の `--e`/`--ex` を追加するためにこの例外や一意省略を全面無効化しない。曖昧省略試験は一時parser fixtureで作り、製品へ架空のoptionを追加しない。
4. **helpは空白正規化だけでトークン破断を隠せない。** [CITED: https://docs.python.org/3.14/library/textwrap.html] break_long_words と break_on_hyphens の既定は共に真。CLI所有formatterで双方を明示的に偽にする形を使い、説明欄の両例を幅別に検証する。RawTextだけで全面の既存整形を変える必要はない。
5. **値を本文 tokenizer へ通さない。** [VERIFIED: spec:31-37; tokenizer.py:6-18; 今回probe] 原文値は `don't`、`apple pear`、`""`、`" apple "`、NFD `cafe\u0301` と NFC `café`。実測tokensは `['strasse', 'strasse', 'cafe', 'café']`。trim・再分割・追加正規化は規範違反。
6. **除外前・下限後・top後の総数を使わない。** [VERIFIED: 07-CONTEXT.md:42] 分母原文は「--excludeで外した後で、--min-count・--min-length・--topで外す前の全単語の数」。非破壊除外Counterからtotal_wordsを呼ぶ位置をCLI試験で固定する。既存percent本体・formatterを修正する必要はない。
7. **空 pairs へ百分率演算を足さない。** [VERIFIED: wordfreq/formatters.py:5-29] `_format_percent` は `divmod(count * 10000, total_count)` だが空pairsは現行の反復が0回。新たな全件割合の先行演算を入れず、分母0の空結果を既存formatterで維持する。
8. **既存 identity spy は新Counterを許容しないまま。** [VERIFIED: tests/test_cli.py:819-854,1350-1413] 原文は `self.assertIs(counts, values["counts"])`、`assert counts is values["full"] and counts == full`、`assert calls == ["count", "total", "min-count", "min-length", "top", "sort", "formatter"]`。非破壊除外を常に挟むとidentityと順序の期待更新が要る。新段階のidentity・内容・元不変を追加し、既存出力oracleや両下限前分母のassertionを弱めない。
9. **前回のValidationファイルを現行承認と誤認しない。** [VERIFIED: 07-VALIDATION.md:12,41,47,58] 旧記述には「接合の未承認事項は人のcheckpointで停止する。」「checkpointのみ、実行組合せは承認までdeferred」が残る。D-17〜19で解消済み。本研究の検証表が更新根拠。planner側で同期し、この研究役は別ファイルを変更しない。
10. **人の受入を自動greenへ混ぜない。** [VERIFIED: 06-UAT.md:17-27,40; .planning/STATE.md:50-52] UATの `result: pass` に対し本文は「人の明瞭性・受入・成果の判断は未実施。」。STATEも `human_needed` を保持。先行の未確認・prohibitionsを今回の併用承認で解除しない。

## A1 Resolution — 実物parserで実証した除外action限定分類

**Disposition: RESOLVED（追補研究、製品未実装）。** [VERIFIED: `.planning/tmp/07-a1-localized-probe.json:2-26`; 今回の実行終了0] 原文の結果は `"total": 852`、`"failed": 0`、実行版は `"3.14.9 (main, Oct 21 2026, 17:48:02) [Clang 23.1.3 ]"`。以下は研究probeとして採用する仕組みであり、実装担当に実現可能性探索を残すものではない。

### 採用する仕組みと優先順を保つ理由

[VERIFIED: `wordfreq/__main__.py:19-30`; `.planning/tmp/07-a1-localized-probe.py:19-57`] 実物の `WordfreqParser` を継承する `ExclusionOnlyParser` をメモリ内で定義し、現物 `build_parser` のグローバル参照だけ一時差替えした。`parser = OriginalBuild()` の後に `parser.add_argument("--exclude", action="append", default=[], metavar="WORD")` を追加する。既存オプション定義を別parserへ書き直していない。製品ファイルを変更せず、現物 `main` の `build_parser` も試験呼出し中だけ差替えた（probe:84-96）。

[VERIFIED: 実測ランタイムの `/home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/lib/python3.14/argparse.py:2073-2099,2125-2155,2202-2223,2395-2415,2434-2478`] 原文には `option_tuples = self._parse_optional(arg_string)`、`pattern = 'A'`、`pattern = 'O'`、`arg_count = match_argument(action, selected_patterns)`、`raise ArgumentError(action, msg)`、`return [(None, arg_string, None, None)]` がある。既存argparseはまず左から一度だけoption分類し、その後actionを引数順に消費する。**分類hook内ではエラーを送出せず、除外の次トークンだけ A/O を選ぶ。** これにより先行helpや先行型エラーを追い越さず、値欠落は既存 `_match_argument` がそのactionの消費時に診断する。

[VERIFIED: `.planning/tmp/07-a1-localized-probe.py:21-49`] 原文の判定は `ASCII_NEGATIVE = re.compile(r"-(?:[0-9]+|[0-9]*\.[0-9]+)")`、`action is self._option_string_actions.get("--exclude")`、`explicit is None`、`ASCII_NEGATIVE.fullmatch(raw)`。採用規則は次の通り。

1. `_parse_known_args` の入口で `_pending_exclusion` を偽にし、`super()` を呼び、`finally` で以前の状態へ戻す。再利用／例外後へ状態を漏らさない。
2. `_parse_optional` では直前のpendingを取り出して解除し、まず既存 `super()._parse_optional(arg_string)` を呼ぶ。既存 `_get_option_tuples` のmin完全名限定もそのまま継承する。
3. 直前が**一意に解決された除外actionで、等号の明示値なし**の場合だけ、次の先頭ハイフン値をASCII全体一致で分類する。受理値は `None`（A）、拒否値は既存未知optionと同じ `[(None, raw, None, None)]`（O）。raw自体は書換えない。
4. 実在のoptionへ解決されたトークン（help、繰返しexcludeなど）・曖昧候補は元の解決を保持する。未知option／もともと位置引数扱いだった値だけを局所補正する。次回pendingは**action objectの同一性**と明示値なしで設定し、文字列prefixの自前解決はしない。`--e`/`--ex`も既存解決の結果で扱う。
5. 等号値は分類しない。`--exclude=-1e3` は一トークン内の明示値として既存appendへ渡る。`--` は既存argparseの停止規則に任せる。ほかのoption／filenameの負数分類はすべて元の処理。

独立argv再走査・argv置換・二つ目のparse・グローバル `_negative_number_matcher` 変更・parse後の値再検証を追加しない。`07-02-PLAN` の仮helper名 `_validate_exclusion_values` は方式の根拠ではない。plannerは上記分類時方式を採用済みとして記述し、実装時に方式探索を要求しない。

### 再現経路と集計済み証拠

[VERIFIED: `.planning/tmp/07-a1-localized-probe.py:218-221,282-290`] 一時fixtureの生成は `fixtures = Path(__file__).with_suffix("")`、`fixtures.mkdir(exist_ok=True)`、`bad = fixtures / "invalid-utf8"`、結果生成は `evidence = Path(__file__).with_suffix(".json")`、`evidence.write_text(...)`。これらはprobe自身の `.planning/tmp` 配下だけを使う。再現commandは今回実行した `PYTHONDONTWRITEBYTECODE=1 python3 .planning/tmp/07-a1-localized-probe.py`。完全なargv・raw変換入口値・stdout・stderr・終了値・assert結果は `.planning/tmp/07-a1-localized-probe.json` にある（この所在は上記生成行と今回の `EVIDENCE .planning/tmp/07-a1-localized-probe.json` 出力を照合）。scratchはcommitしない。

[VERIFIED: probe JSON:7-26; probe:111-280] 各groupの原文名・実測数：

| group | checks | 確認内容 |
|---|---:|---|
| `exclusion-boundary` | 72 | 完全形/e/ex × 承認された12値 × 空白/等号 |
| `verbatim-value` | 14 | 非分割・空文字・前後空白・Unicode、空白/等号でraw保持 |
| `missing-help-order` | 11 | 値欠落／filename欠落／help前後／--境界、入力未読 |
| `legacy-parser` | 5 | filename、--t/--f/--so/--perc、既存Namespace一致 |
| `legacy-raw-numeric` | 114 | top/min-count/min-lengthの19原綴り×空白/等号、raw値・変換結果・診断一致 |
| `legacy-full-name` | 26 | 両minの全短縮prefixを空白/等号で拒否、旧診断一致 |
| `legacy-priority-pairs` | 576 | 型/欠落/help/下限を順序付き組合せ、除外なし/通常値/等号/省略負数の比較 |
| `lower-bound-no-read` | 6 | top→min-count→min-lengthの下限優先順、除外有無とも入力未読 |
| `ambiguous-fixture` | 2 | probeだけに--extraを追加しe/ex曖昧診断 |
| `parser-reuse` | 3 | 失敗後の同一parser再利用 |
| `help-width-input-free` | 3 | COLUMNS 20/40/80、help終了0・空stderr・入力未読 |
| `input-error-equivalence` | 3 | missing/invalid-utf8/directory、既存mainでstderr完全一致・終了1 |
| `negative-control-default` | 1 | appendだけだと範囲外負数を受理する反例 |
| `negative-control-global` | 1 | 全体matcher制限が旧min-length診断を壊す反例 |
| `mixed-exclusion-priority` | 7 | 除外を前に置いた旧負数／型不正／top下限、順序による診断 |
| `append-and-separator` | 1 | 繰返し値保持と--以後の先頭ハイフンfilename |
| `combined-abbreviations` | 3 | --t/--fと完全形/e/exの併用、値・既存解析結果を保持 |
| `top-before-missing-input` | 4 | missing入力のtop 0/-1、除外有無とも下限先行・入力未読 |

### 具体的な観測oracle（値を修正・正規化していない）

<!-- DATA_b8f3a2c9_START -->
- [VERIFIED: probe:111-120; JSON `exclusion-boundary`] 空白で受理する原文値は `"-5", "-0", "-12", "-.5", "-0.5"`。拒否値は `"-word", "-1e3", "-1_000", "-0x5", "-inf", "-1.", "-５"`。拒否時は `argument --exclude: expected one argument`、終了2・空stdout。等号では全12値が同じ文字列のまま `exclude` に入る。完全形・`--e`・`--ex`すべて同じ。
- [VERIFIED: probe:122-145] `"don't", "apple pear", "", " apple ", "café", "cafe\u0301", "Straße"` は値全体を保持。`--exclude in.txt` は `the following arguments are required: filename`、単独 `--exclude` は `argument --exclude: expected one argument`。両者とも終了2・空stdoutで区別できた。
- [VERIFIED: probe:72-80,157-167; wordfreq/__main__.py:12-16,30-39] raw値は `_get_values` 入口の `list(strings)` を記録し、元parserと完全一致をassertした。旧min-lengthの `"２", " 2", "2 ", "+2", "0_2", "02"` は現在の `type=int` で受理される。`--min-length -1_0` は解析値 `-10` から既存 `--min-length must be >= 1`、`--top -５` は解析値 `-5` から `--top must be >= 1` に至る。`--min-count -５` は既存 `expected an ASCII integer`。除外のASCII判定を既存min-lengthへ転用していない。
- [VERIFIED: probe:128-145,177-195,243-261] `--help --exclude -1e3` は終了0・空stderr・入力未読、`--exclude -1e3 --help` は除外値欠落。`--exclude -1e3 --min-count abc` は除外値欠落だが逆順では `argument --min-count: expected an ASCII integer`。`--top 0 --exclude -1e3` はparse失敗が下限検証に先行して除外値欠落。既存のparse順序とpost-parse下限順序を混同しない。
- [VERIFIED: probe:229-241; 今回の反証実行] default appendの `--exclude -1e3` は不適合に受理された。全体matcherをASCII全体一致へ制限すると `--min-length -1_0` は `argument --min-length: expected one argument` へ変わり既存lower-bound契約を壊した。最初の反証用regexに終端を付けなかった試行はprefix `.match` のためこの反例を再現せずassert失敗した。その後反証だけを `re.compile(ASCII_NEGATIVE.pattern + r"\Z")` に直して再現し、最終852件はすべて再実行して成功した。採用方式は最初から `.fullmatch(raw)` を使っている。
<!-- DATA_b8f3a2c9_END -->

### Validation Architecture / security / 証拠の限界

[VERIFIED: 今回のpytest出力; `.planning/config.json:25,50-52`] 既存関連試験を今回 `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider --basetemp "$TMPDIR/07-a1-legacy-tests" tests/test_cli.py -k 'usage_errors or help_error_order or exact_option_names or existing_grammar or help_error_precedence or argument_diagnostics or help_contract'` で実行し、**`111 passed, 1391 deselected in 7.72s`**。これは現行製品のsubprocess回帰であり、除外実装のgreenではない。852件は別プロセスで実行した研究probe内の実parser／実mainであり、製品 `python -m wordfreq` へ除外機能を追加したとは主張しない。parserレベルの受理とtokenizerへの一致も別である。

今回のhelp幅probeは構文追加後の入力不要／優先順だけを確認した。D-11/12の説明・2語例・トークン非分割formatterは今回作っておらず、恒久試験・製品実装が必要。ASVS設定の原文 `"security_asvs_level": 1`、`"security_block_on": "high"` を維持する。argvは文字列として分類するだけでeval/shell/regex評価対象にせず、固定正規表現との照合のみ。入力前失敗のno-readとstderr/stdout分離を確認した。新しいhigh findingを実証していないが、ASVS適合認証ではない。

[CITED: https://docs.python.org/3.14/library/argparse.html; https://github.com/python/cpython/issues/124693] 公式文書と上流議論を追補で再取得した。後者の公開日は `2024-09-27T18:09:18Z`、更新日は `2024-10-09T22:20:16Z` と表示。negative heuristicの変更がfalse-positive/negativeを起こし得る注意を踏まえ、現物stdlib sourceと上記反証を優先した。Context7/ctx7は利用できず公式検索／取得へfallback。今回seamの `classify-confidence --provider websearch --verified` は `MEDIUM`。private hookの4要素tupleと左からの走査順は実測3.14.9のsourceに根拠を持つが、未測定Python/OS互換性は保証しない。

## Code Examples

これは完成実装やPLANではなく、今回開いた既存の再利用可能な形だけを示す。各コードブロックは直前の引用と同じ値を使う。

<!-- DATA_c4b41259_START -->
### 既存非破壊選別の形

[VERIFIED: wordfreq/aggregator.py:16-18] 原文：`return Counter({word: count for word, count in counts.items() if count >= minimum})`。

```python
return Counter({word: count for word, count in counts.items() if count >= minimum})
```

planned exclusion は AD-103 の別APIにし、上記既存関数を改名・置換しない。

### 既存実CLI境界

[VERIFIED: tests/test_cli.py:43-47] 原文：`[sys.executable, "-m", "wordfreq", *map(str, args)]`、`cwd=ROOT, capture_output=True, text=True, timeout=10`。

```python
return subprocess.run(
    [sys.executable, "-m", "wordfreq", *map(str, args)],
    cwd=ROOT, capture_output=True, text=True, timeout=10,
)
```

[VERIFIED: spec:121-123; tests/test_cli.py:424] 既存例に `env = os.environ.copy()` がある。幅別新規試験では継承後 `COLUMNS` だけ `20`、`40`、`80` へ上書きする（これらは仕様の原文値）。helpのusage全体ではなく除外説明欄を抽出し、空白を単一空白へ正規化して2語例1個と等号例を確認する。
<!-- DATA_c4b41259_END -->

## State of the Art

[CITED: https://docs.python.org/3.14/library/argparse.html] 旧来の「負数は整数・小数のみ」というランタイム任せの理解を現行3.14に適用しない。ASCII全体一致の製品契約をparser局所で維持する。

[VERIFIED: 07-CONTEXT.md:40-43; wordfreq/__main__.py:41-79] 旧追加仕様の「将来」は機能不存在を意味しない。今回の承認により条件成立時の接合を実施するが、sort/percentを再設計したり元文書の来歴を書換えたりしない。

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| — | 未解決の仮定なし。旧 A1 は追補の現物parser probeで解消（A1 Resolution参照） | Pitfalls / Validation | private API の実行確認は Python 3.14.9 に限定。未測定版の動作保証ではない |

仕様承認待ちを仮定で埋めていない。A1を実装フェーズへ先送りしない。回答済みOQ-101/G2を再質問しない。

## Open Questions

**製品範囲・分母についての未決はない。** [VERIFIED: 07-CONTEXT.md:41-43; framework-answers.json:14,30] 前回 G-01/C-1〜3 はD-17〜19へ反映済み。再checkpoint不要。

A1 の parser 局所方式は追補の実測で解消した。研究範囲で未解決の技術質問はない。**07-02-PLAN.md:21-25,50,82 の未実証／実装時に方式を探す記述はこの追補以前の状態であり、plannerが同期する必要がある。** 本研究はPLANを変更しない。親AD-5の文言更新は後続の製品設計更新責務であり、本phaseの実装前ブロッカーへ戻さない。

## Environment Availability

[VERIFIED: 今回のcommand出力] Python 3.14.9、pytest 9.2.0 が利用可能。Context7 MCPは可視toolに存在せず、ctx7も command -v で得られない。seamのcontext7/jina指定を直接実行できないため、公式ドメインのweb_search/web_extractへfallbackした。新規インストールなし。code-onlyのローカル追加で外部サービス依存はない。

Runtime State Inventory は省略する。名称変更・refactor・データ移行のphaseではなく呼出し内の除外追加であり、永続DB・service・OS登録を追加する要求もない（D-15）。ホスト全体の永続状態不存在を調査したという意味ではない。

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | pytest 実測9.2.0 + 既存unittest.TestCase |
| Config file | pyproject.tomlの既存dev宣言、専用pytest設定sectionは開いた全文にない |
| Quick unit | `python3 -m pytest -q -p no:cacheprovider tests/test_tokenizer.py tests/test_aggregator.py` |
| Quick existing shell | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k 'help_contract or existing_grammar or argument_diagnostics'` |
| Full suite | `python3 -m pytest -q -p no:cacheprovider --basetemp "$TMPDIR/07-refresh-pytest-full"` |

[VERIFIED: tests/test_cli.py:10-47; tests/test_aggregator.py:5-22; pyproject.toml:1-14; 今回実行] quick unit **15 passed, 4 subtests passed in 0.02s**、quick shell **10 passed, 1492 deselected in 0.75s**、full **1551 passed, 10 subtests passed in 66.65s**。fullは30秒を超える。個別feedbackはtargetedで30秒以内を目標とし、新規試験の時間は実行時に測定する。新規試験がない現状の-kフィルタを合格証拠にしない。

### Phase Requirements → Test Map

以下は**提案する新規ケース命名**。既存3ファイルの所在は本セッションで全文確認したが、除外ケースは未追加。指定commandの0 collected／全deselected／想定ケース未収集は失敗扱いとする。

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| REQ-14 | 値全体casefold、Iterable、重複、空値、非分割、NFD | unit | `python3 -m pytest -q -p no:cacheprovider tests/test_tokenizer.py -k normalize_exclusions` | 既存file、ケースWave0 |
| REQ-14 | 新Counter、元不変、回数保持、空集合、不一致、全除外 | unit | `python3 -m pytest -q -p no:cacheprovider tests/test_aggregator.py -k exclude_counts` | 既存file、ケースWave0 |
| REQ-14 | 繰返し、両形式、top補充、空、指定なし回帰 | real subprocess | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_outputs` | 既存file、ケースWave0 |
| REQ-14 | 全負数境界、等号、e/ex/t/f、欠落、filename消費、曖昧省略 | parser + subprocess | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_parser` | ケースWave0 |
| REQ-14 | 入力/復号失敗、top下限を入力前に検証、除外有無 | subprocess + no-read spy | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_errors` | ケースWave0 |
| REQ-15 | help意味要素、説明欄の2語例1個/等号例、全幅、ファイル不要 | real subprocess + no-read guard | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_help` | ケースWave0 |
| REQ-14/16 | 除外後top→sort word、下限選別前の分母、両形式、除外なし互換 | real subprocess + pipeline spy | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_integration` | ケースWave0、**今回実行対象** |
| REQ-16 | 既存丸めで66.67、全除外/空入力/語なしの分母0、NaNなし | real subprocess | `python3 -m pytest -q -p no:cacheprovider tests/test_cli.py -k exclude_percent` | ケースWave0、**今回実行対象** |

### Normative Scenario Coverage Ledger

[VERIFIED: spec:15-173] 下記は各Scenario名の原文とsource範囲。元WHEN/THEN全文はspecを併読する。D-17〜19の承認で最後の条件付きScenarioも今回の実行受入に含む。

| spec lines | Scenario（原文） | Proposed group |
|---|---|---|
| 15-17 | 複数語と重複指定 | outputs |
| 19-21 | Unicode casefold による一致 | unit + outputs |
| 23-25 | 正規化後の重複と不一致語は無通知 | outputs、両形式stderr/exit |
| 27-29 | 不一致語だけの指定は結果を変えない | outputs |
| 31-33 | 指定値を語分割しない | unit + outputs |
| 35-37 | NFD 入力と NFC 指定を同一視しない | unit + outputs |
| 45-47 | 除外で空いた順位を残る語で満たす | outputs |
| 55-57 | 全語を除外する | outputs |
| 59-61 | 除外指定なし | baseline compatibility |
| 69-71 | 入力取得と復号の失敗 | errors、除外有無 |
| 73-75 | 不正な上位件数は入力取得より先に失敗する | errors、除外有無 |
| 83-85 | help の確認 | help + no-read |
| 87-89 | 先頭がハイフンの値 | parser + outputs |
| 91-93 | 除外語の欠落 | parser |
| 95-97 | 空白区切りの先頭ハイフン値 | parser |
| 99-101 | 空白区切りの負数形の値 | parser + outputs |
| 103-105 | ファイル名を除外語として消費する | parser、診断区別 |
| 107-109 | 空白区切りで受理する負数形の境界 | parser、全列挙値 |
| 111-113 | 負数形の範囲外は等号形式で指定する | parser、両構文 |
| 121-123 | 幅によらず両方の除外例を確認する | help |
| 131-133 | 一意な省略形の受理 | parser + outputs |
| 135-137 | help で完全形を推奨する | help |
| 139-141 | 既存オプションの省略形を維持する | parser、除外有無 |
| 149-152 | 表示順で上位の集合を変えない | integration、今回対象 |
| 160-163 | 除外後の分母を上位選択で減らさない | percent、今回対象 |
| 165-168 | 割合の分母が0になる | percent、今回対象 |
| 170-173 | 空入力と語のない入力の割合 | percent、今回対象 |

### 接合の固定oracle

[VERIFIED: spec:149-173; 07-CONTEXT.md:41-42; wordfreq/formatters.py:5-29] 次の入力・指定は規範引用を根拠にする。除外機能未実装のため成功を実測したとは主張しない。

- 原文 `a a a b b c` + `--exclude a --top 1 --percent` → `b` の割合は原文 `66.67`。text/JSONの既存percent書式を保持。
- 原文 `a a a z z z z b b c`、a除外・top2・語順 → 選択は原文 `z`（4回）と `b`（2回）、表示は `b`、`z`。
- **追加提案oracle（計算例、未実装）**：既存試験入力の `a a a a zebra zebra zebra beta beta cc cc d`（tests/test_cli.py:1403）からa除外、min-count2/min-length3/top1/percentとする。分母は残る8、zebraは37.50。min-countで落ちるd、min-lengthで落ちるccを分母から消さない。この値は今回の独立probeで `denominator=8, zebra=37.50% PASS` と計算照合した（除外実装の実CLI成功ではない）。
- 全除外・空・記号だけはtext0バイト／JSON `[]\n`／stderr空／終了0。NaN、0除算、percent項目だけの空行を出さない。

### Sampling Rate / Phase Gate

- 各task commit：変更層quick + 新規targeted。実装前に新規試験のREDを記録する。
- waveごと：full suite。除外なしの全既存機能・丸め・文法回帰を保持。
- phase gate：full green + 全Scenario対応 + D-17/18の接合ケース + 既存選別本体/承認済み文書無変更。技術成功を先行UAT承認に置換しない。

### Wave 0 Gaps

- [ ] 上表の純粋API・実CLI試験は未追加。既存ファイルへ追加してREDを先に記録する。
- [x] A1のparser局所probe、既存のtop/min-length負数表記・raw値・完全名限定・help順序を研究で実測（852 checks、A1 Resolution）。
- [ ] 採用済み局所分類方式の恒久的な製品試験を追加しRED/GREENを記録する。研究probeの成功を製品試験の代わりにしない。
- [ ] help説明欄の抽出・幅別env継承・2語例1個・非分割トークンのfixtureを用意する。
- [ ] 既存pipeline spyは新除外Counterと総数取得位置を表現するよう最小更新し、元不変と両下限前分母oracleを保持する。
- [ ] 除外+sort/percentの実行試験、分母0、両下限前の総数を検証するケースを追加する。旧G-01をcheckpointとして再追加しない。
- [ ] 入力不変・副作用境界を除外ありで拡張する。既存frameworkで足り、新規外部依存・conftestの必須化は不要。
- [ ] planner側で旧07-VALIDATION.mdの未承認/deferred行をD-17〜19へ同期する。本研究は同ファイルを編集しない。

## Security Domain

[VERIFIED: .planning/config.json:50-52] 原文 `"security_enforcement": true`、`"security_asvs_level": 1`、`"security_block_on": "high"`。high findingsを実証した場合はblockingとする。本研究はASVS適合認証や包括的侵入試験ではない。

### Applicable ASVS Categories

[CITED: https://cheatsheetseries.owasp.org/IndexASVS.html] 今回の公式indexはV2をValidation and Business Logic、V6をAuthentication、V7をSession Managementとして分類する。以下はその現行分類を使い、旧版の番号対応を混在させない。適用判断は sources:17-22、CLI:57-80、feature architecture:106 とD-15のローカル境界に基づく。

| Current ASVS category | Applies | Local control |
|---|---|---|
| V1 Encoding and Sanitization | 部分適用 | 指定値をコード/regex/shellへ評価しない。JSONは既存serializer |
| V2 Validation and Business Logic | 適用 | argparse、一値append、ASCII境界、入力前検証、正規化責務 |
| V3 Web Frontend / V4 API and Web Service | 非該当 | Web/APIを新設しない |
| V5 File Handling | 部分適用 | 単一UTF-8ファイル読取り、入力不変試験 |
| V6 Authentication / V7 Session Management | 非該当 | ローカル単一呼出し。新規認証基盤なし |
| V8 Authorization | OS境界のみ | 実行ユーザー権限。未承認sandbox/allowlist追加なし |
| V9 Self-contained Tokens / V10 OAuth and OIDC | 非該当 | token/OAuthを導入しない |
| V11 Cryptography / V12 Secure Communication | 非該当 | 暗号・通信追加なし |
| V13 Configuration / V14 Data Protection | 部分適用 | 秘密・永続保存・telemetryなし、入力内容を新規診断に追記しない |
| V15 Secure Coding and Architecture | 適用 | 標準ライブラリ、非破壊core、葉依存禁止 |
| V16 Security Logging and Error Handling | 部分適用 | stderr/exit、正常stdoutとの分離、logging service追加なし |

### Threat patterns / verification

| Pattern | STRIDE | Mitigation / verification |
|---|---|---|
| 除外値のコード・正規表現・shell評価 | Tampering / Elevation | casefold集合完全一致のみ、実CLIはargv配列でshellなし |
| Counter破壊・分母汚染 | Tampering | 新Counter・元不変、除外後/両下限前分母spy、固定oracle |
| 不正引数でファイルへ到達 | Information disclosure | parser/no-read guard、help入力不要、top先行 |
| 入力/復号失敗で正常出力 | Integrity | InputError既存経路、stdout空・stderr・終了1 |
| 入力変更・外部送信 | Tampering / Disclosure | read-only維持、除外ありの入力bytes/作業tree不変試験、依存追加なし |
| 巨大入力・大量指定の資源消費 | Denial of service | 現行全読込み/計数の限界を記録。未承認の上限・streaming・性能保証は追加しない |

[VERIFIED: tests/test_cli.py:404-445,1416-1449; sources.py:17-22; D-15] 上表は既存安全境界を今回に適用する研究提案。新しいhigh脆弱性は今回の限定観測では実証していない。既存low指摘や先行受入を独断で受容・解消扱いにしない。

## Sources

### Repository primary sources（初回研究で確認、追補の再確認範囲はA1節）

- `07-CONTEXT.md:16-47,78-80` — D-01〜19、裁量・deferred。本文の同名略記は本phaseディレクトリのファイル。
- `.argonauts-line/framework-answers.json:6-35` — G2の前回checkpoint回答。
- `.planning/argonauts/r-b97b2e06-prd.md:30-121,128-300,324-434` — scope入力の要求・仕様・設計全文。
- **追加PRD** = `_bmad-output/initiative-r-b97b2e06/prd/prd-r-b97b2e06.md:34-36,63-73,83-117`。
- **feature architecture** = `_bmad-output/initiative-r-b97b2e06/architecture-r-b97b2e06/architecture-r-b97b2e06.md:25-27,54-76,106,122-131`。
- **spec** = `openspec/changes/r-b97b2e06/specs/word-exclusion/spec.md:9-173`。原文Scenarioは変更しない。
- **product architecture** = `_bmad-output/product/architecture-product/architecture-product.md:54-106,170-193`。
- `_bmad-output/product/prd/prd-product.md:63-82,106-116` — 現行機能・既存人受入境界。
- `.planning/REQUIREMENTS.md:22-24,43-45`、`.planning/ROADMAP.md:74-82`、`.planning/STATE.md:48-52`。
- **06-UAT.md** = `.planning/phases/06-r-4cbf5335-wordfreq-min-length-n-n-n-1/06-UAT.md:17-40`。
- **07-VALIDATION.md** = 本phaseディレクトリの同名既存ファイル:12,35-58（旧checkpoint記述の同期が必要）。
- `wordfreq/__main__.py:12-80`、`tokenizer.py:6-18`、`aggregator.py:6-28`、`formatters.py:5-29`、`sources.py:17-22`。
- `tests/test_cli.py:43-47,404-445,786-856,980-1092,1329-1449`、`tests/test_tokenizer.py:1-60`、`tests/test_aggregator.py:1-138`、`pyproject.toml:1-14`。
- 今回のprobe、pytest、CLIエラー出力。前回RESEARCHの実行結果を今回の観測に流用していない。

### Official documentation（MEDIUM via seam）

- https://docs.python.org/3.14/library/argparse.html — negative-number matchingの3.14変更、formatter_class、等号、prefix。append/prefixは公式検索でも照合。
- https://docs.python.org/3/library/argparse.html — 公式検索でallow_abbrev・曖昧省略の説明を補足。追従版を実環境patchの保証としない。
- https://docs.python.org/3.14/builtins/stdtypes.html#str.casefold — 公式検索で ß→ss、lowerとの差を確認。
- https://docs.python.org/3.14/library/textwrap.html — 両break設定の既定が真。
- https://cheatsheetseries.owasp.org/IndexASVS.html — 現行ASVSカテゴリー。版未固定のconfigを適合認証へ拡張しない。

### Research seam / confidence provenance

[VERIFIED: 今回gsd-tools出力] research-planへ3件のquestionsを渡し、docsはcontext7、scrapeはjinaのfetchを得た。cache hitによる省略はしていない。provider不在につきweb_search/web_extractの公式資料へfallbackした。最初の限定argparse検索は空だったため直接公式URLと広い公式検索で再取得した。

`classify-confidence --provider websearch --verified` の戻りは `MEDIUM`、`--provider curated --verified` は `LOW`。後者をrepository観測の信頼度として使ったり、providerをcontext7と偽記したりしない。総合・公式資料のtierはMEDIUM、リポジトリの定義と実測は各VERIFIEDタグで観測根拠を示す。

research-store putでdigestをsource=web/provider=websearch/confidence=MEDIUMとして格納した。今回のcache実行cwdは `.planning/tmp` とし一時生成物を許可範囲内に保持した。seam実装 `research-store.cjs:66-70,100-106` の原文は `node_path_1.default.join(cwd, '.planning', 'research', '.cache')`。したがって本番既定cacheへ保存したとは主張しない。canonical成果物以外はcommitしない。

## Metadata

- Standard stack: MEDIUM（公式seam）。実行版・宣言値は今回VERIFIED。
- Architecture: MEDIUM。一次資料とD-17〜19で接合範囲・分母を解消。製品範囲の承認待ちはない。
- Pitfalls: MEDIUM。default parserの規範不適合と全体matcherの回帰を現物で再現し、局所分類方式は852 checksで実証。A1解消。
- Security: MEDIUM。公式分類とローカル安全境界の対応に限定。
- What might have been missed: 別OS/Python、全色付け設定、大容量性能、stdout書込失敗は未検証。deferredを再開しない。
- Research date: 2026-12-07 JST。再利用目安は安定部分30日、CONTEXT/親仕様/CLI変更時は即見直し（研究上の提案、対応保証ではない）。
- Ready for planning: REQ-14/15/16の計画修正が可能。A1の方式探索を実装へ遅延させる必要はない。製品実装・PLAN編集・branch/PR/push・Kanban操作なし。
