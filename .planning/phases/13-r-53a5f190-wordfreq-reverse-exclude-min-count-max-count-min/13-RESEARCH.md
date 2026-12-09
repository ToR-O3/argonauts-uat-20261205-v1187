# Phase 13: wordfreq --reverse - Research

**Researched:** 2026-12-09（実行時 `date -I`）
**Domain:** ローカルPython CLI、argparse局所解決、最終表示列、固定oracle・旧版互換
**Confidence:** MEDIUM（外部文書はconfidence seamの `websearch --verified` 判定。内部契約は以下の一次資料・実行証拠で照合）

<!-- DATA_6f32f98e_START -->
<user_constraints>
## User Constraints (from CONTEXT.md)

以下はCONTEXTの固定決定・裁量・延期事項の逐語転記。[VERIFIED: .planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-CONTEXT.md:15-35,59-61]

### 逆順と責務
- D-01: FR-401、RULE-401、AD-402。`--reverse` はstore_true・既定False、完全名限定。反復は冪等。`--reverse=1`・`--reverse=` は引数解析中エラー（stdout空・stderr通知・終了2・入力未取得）。先行helpで終了する場合のみ例外。
- D-02: FR-401、RULE-402、AD-401。除外→min-count→max-count→min-length→max-length→頻度top→sortを既存どおり行い、形式分岐前のCLI一か所で表示列全体を新しいlistとして反転する。省略/count・wordとも適用。同頻度語も反転。選択集合・実回数・元Counter・選択列を変更せず、低頻度語を再選択しない。親AD-1〜AD-12を継承し、葉同士の依存・API拡張・formatter内の反転を追加しない。
- D-03: RULE-403、AD-401。textの行順・jsonの配列順だけを変える。既存構造・改行・エスケープ・percentの整数half-up小数2桁表現を保持。分母は除外後かつ回数/長さ選別・top前の総回数で不変。空・1件は不変、空textは0バイト、jsonは `[]\n`、stderr空・終了0。

### パーサと終了互換
- D-04: RULE-404、AD-402。既存WordfreqParserの局所完全名解決を拡張。全体allow_abbrev=False、全argv事前拒否、既存exclude値・max-length負数の局所分類変更は禁止。`--t`・`--f`・`--s`・`--so`・`--p`・`--e`・`--ex` を維持。回数/長さ上下限の完全名限定も維持。
- D-05: 短縮形 `--r`・`--rev`・`--revers`・`--rev=1` は未認識。解析中の型/選択肢/値欠落/helpの処理位置と優先順を維持。解析後は必須filename→未認識→top→min-count→min-length→指定時max-count→指定時max-length→入力。`--rev --help` と逆順はhelp終了0。`--rev --sort bad` と逆順はsortエラー2。filenameなしの `--rev` / `--rev --top 0` は `the following arguments are required: filename`、未認識/top下限は通知しない。filenameありの `--rev --top 0` と逆順は未認識を先に通知する。
- D-06: `--reverse=1 --help` / `--reverse= --help` は値付きエラー2、help先行は正常help終了0。いずれも入力未取得。`--exclude --reverse`、`--max-length --reverse`、`--exclude --rev` は前オプションの `expected one argument`。`--exclude=--reverse` は除外値であり反転しない。`-- --reverse` はファイル名。入力取得・UTF-8復号失敗は逆転上下限でも隠さずstdout空・stderr通知・終了1。

### helpと試験
- D-07: FR-402、REQ-26。入力なしhelpに値なし・既定無効・完全名限定・全選別/top/sort後の最終反転・両形式・percentの値/分母不変を説明。既存説明とhelp終了優先順を維持する。
- D-08: FR-403、REQ-27、AD-403。仕様差分の全Scenarioを固定期待値で照合。両形式×sort省略/count/word、同頻度・top境界・既定10件、全絞り込み、非ASCII、percent、空/1件、反復、値付き、短縮、help両順序、必須filename、型/選択肢/値欠落、既存省略形・終端・入力/復号失敗を含む。stdout語/回数/順序/割合/構造/改行、stderr、終了コード、入力未取得を検証。出力の存在だけを合格にしない。
- D-09: 省略互換は変更直前の製品コードを固定した基準と比較し、実装後コードを基準にしない。既存 `test_max_length_compatibility[help-columns-*]` の幅20/40/80ではreverseブロックと説明契約を先に検証し、その追加ブロックだけも既存max-lengthと同様に旧版比較から除外。既存max-length確認と残り全説明の正規化後完全一致を維持。既存試験の削除/skip/他期待値の弱化、target対応表/変異注入/証拠検査変更は禁止。
- D-10: top前反転・sort前反転・二重反転・分母変更・短縮受理・一律早期拒否・既存省略形拒否を検出する期待値を設ける。具体oracleは正本差分の全Scenarioから採る（例：top2のbeta2/zebra3、全選別ddd2/cc2、除外後分母8のcc/bb各25.00%、Unicode逆順éclair/ångström/zebra/alpha）。

### 範囲と承認境界
- D-11: 新依存、GUI、ネットワーク入力、DB、永続化、別sortキー/形式、ロケール照合、再計数/正規化、性能保証を追加しない。親文書・既存正本への採録は後続工程で事実照合後に行う。先行human_needed・禁止flags・未分類・低risk OPEN2等を承認済みに読み替えない。利用者成果の数値目標を補完しない。

### Claude's Discretion
- 反転構文、helperの抽出、変数名、試験名/ファイル分割、波とタスク分割。共通list境界・処理位置・非破壊・引数意味・固定期待値は裁量に含めない。

### Deferred Ideas
配布・Python/OS対応範囲・CI・性能保証・親文書/正本への採録・利用者成果の実証・既存の人受入はこの計画工程で実行しない。PRDの過去工程限定の文書編集制限はその工程に限定する。
</user_constraints>

## Summary

**Primary recommendation:** 既存CLIの局所完全名フィルタとsort後・formatter分岐前の共通list境界だけを拡張する。最初の縦切りに値なし登録・完全名限定・最終反転・両形式の固定期待値・既存help比較の限定保守を同梱し、既存回帰を壊したまま次waveへ送らない。次に解析優先順・選別/割合/空結果を広げ、最後に固定した変更直前製品との省略互換と全Scenario追跡を閉じる。これは計画への推奨であり、本研究で製品・試験を実装していない。[VERIFIED: _bmad-output/initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md:63-79; wordfreq/__main__.py:87-89,165-176]

変更は小さいが、最大のリスクは反転アルゴリズムではなく、パーサの解析中終了と解析後検査の順、および旧help比較との結合である。旧比較は `assert sections[0] == sections[1]` を持つため、新ブロックを登録するだけでは比較集合が変わる。現在の全suiteを実行し、`6413 passed, 10 subtests passed in 480.09s (0:08:00)` を得た。これは追加前のPython 3.12環境の健全性であり、reverse実装の合格ではない。[VERIFIED: tests/test_cli.py:96-109; 2026-12-09 terminal full-suite実行]

Python 3.14本体は利用できるが、研究時の `python3 -m pytest --version` は `No module named pytest`。Python 3.12の明示実行環境は動作した。3.14がpytest非対応という意味ではなく、観測した環境への未導入である。G2解決後も各wave末の3.12/3.14 full回帰は必須。3.14の版/pytest前提確認が失敗したら停止し親へ準備不足を返す。無断installをせず、3.12成功で代替しない。親の過去版情報を現環境の証拠にしない。[根拠: 既存interpreter probes; .argonauts-line/framework-answers.json G2 notes]

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale / evidence |
|---|---|---|---|
| 値なしフラグ・完全名・help・終了優先順 | ローカルCLI shell | argparse | `WordfreqParser` と `build_parser`、`main` が所有。[VERIFIED: wordfreq/__main__.py:38-158] |
| 表示列全体の最終反転 | ローカルCLI shell | — | 「形式分岐前の一か所」「新しい `list[tuple[str, int]]`」。formatter/aggregatorへ移さない。[VERIFIED: _bmad-output/initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md:63-67] |
| 計数・除外・上下限・頻度top | 純粋core / aggregator | tokenizer | `top_words` は `(-wc[1], wc[0])` で選択。既存APIを維持。[VERIFIED: wordfreq/aggregator.py:6-45] |
| 割合分母の取得と受渡し | CLI配線 | aggregator/formatters | `total_count = total_words(remaining_counts) if args.percent else None` は全選別前。[VERIFIED: wordfreq/__main__.py:165-176] |
| text/json直列化・整数丸め | 純粋core / formatters | — | `format_text`・`format_json` は入力順保持。`ensure_ascii=True`、`"\n"` を維持。[VERIFIED: wordfreq/formatters.py:5-29] |
| ローカル入力・失敗通知 | sources / CLI shell | OS権限 | `open(..., "r", encoding="utf-8")`、`InputError` → stderr/終了1。[VERIFIED: wordfreq/sources.py:13-22; wordfreq/__main__.py:160-164] |
| 固定oracleと旧版比較 | 自動試験 | 同一interpreterの子CLI | `sys.executable` を保持。[VERIFIED: tests/test_cli.py:1234-1241] |

## Project Constraints (from HERMES.md)

プロジェクト直下の名前検索、設定指定の `.hermes/HERMES.md`、`.hermes/skills`、`.agents/skills` の直接参照では、今回の探索対象に該当ファイルを取得できなかった。従ってHERMES由来の指示を補完しない。`query agent-skills gsd-phase-researcher --skills-only` は空出力。`graphify status` は `"disabled": true` だったため、graphは使用せず、コード・正本を直接参照した。[VERIFIED: 2026-12-09 discovery read/searchおよびGSD query実行]

この委任の作業範囲は `.planning` の研究文書と研究キャッシュのみ。scratchは指定TMPDIR。製品・試験変更、branch/push/PR、board遷移、親文書採録を行わない。既存作業ツリーの変更は保持し、本研究だけを明示commitする。[VERIFIED: 委任TASK; .planning/config.json:3,13-20; CONTEXT:D-11]

<phase_requirements>
## Phase Requirements

| ID | REQUIREMENTSの記述（逐語） | Research Support |
|---|---|---|
| REQ-25 | `r-53a5f190/FR-401（_bmad-output/initiative-r-53a5f190/prd/prd-r-53a5f190.md）` | 最終list・parser拡張、Scenario対応表S01〜S28。[VERIFIED: .planning/REQUIREMENTS.md:37; 該当PRD:55-65] |
| REQ-26 | `r-53a5f190/FR-402（_bmad-output/initiative-r-53a5f190/prd/prd-r-53a5f190.md）` | 入力なしhelp、幅別説明と既存説明維持。[VERIFIED: .planning/REQUIREMENTS.md:38; 該当PRD:58] |
| REQ-27 | `r-53a5f190/FR-403（_bmad-output/initiative-r-53a5f190/prd/prd-r-53a5f190.md）` | 全Scenario、固定期待値、変更直前基準、検出/復元計画。[VERIFIED: .planning/REQUIREMENTS.md:39; 該当PRD:59] |
</phase_requirements>

Phaseの依存は `**Depends on:** Phase 12`、要求は `REQ-25, REQ-26, REQ-27`。STATEの `current_phase: 12`・`status: completed` は既存記録で、今回要求の完了ではない。先行の `human_needed` と `low OPEN2` 等を保持する。[VERIFIED: .planning/ROADMAP.md:136-144; .planning/STATE.md:3-6,58-69]

## Standard Stack

### Core
| 要素 | 版・実測 | 用途 / 採用理由 |
|---|---|---|
| Python標準ライブラリ | 実測3.12.15 / 3.14.9 | argparse、list、reversed、既存jsonを使用。新依存なし。[VERIFIED: terminal probes; pyproject.toml:5-11（`dependencies = []`）] |
| 既存製品 | `name = "wordfreq"` / `version = "0.1.0"` | リポジトリの製品。名前の似た外部PyPIパッケージを導入しない。[VERIFIED: pyproject.toml:5-8] |
| 既存parser | `WordfreqParser` / `ExclusionHelpFormatter` | 既存局所文法・トークン非分割helpを維持。[VERIFIED: wordfreq/__main__.py:30-89] |

### Supporting
| 要素 | 版 | 用途 / 根拠 |
|---|---|---|
| 既存開発用pytest | 実行確認9.0.3（Python3.12の指定PYTHONPATH） | 既存宣言は `dev = ["pytest"]`、版は固定しない。既存環境を利用しインストールしない。[VERIFIED: pyproject.toml:10-11; terminal version/full-suite] |
| Git履歴 | `e6f647f3a1c830c064dbf3ab39de910323cdba5f`（研究時HEAD） | 製品変更直前の不変基準候補。実装前に対象6sourceが本当に変更直前と一致するか再確認してpinする。[VERIFIED: terminal git rev-parse HEAD; tests/test_cli.py:18-28] |

**Alternatives:** 自前parser、新CLIフレームワーク、formatterへのreverse引数は採らない。既存局所フィルタが要求に合致し、全面省略無効化は既存省略形を壊すため。インプレース反転も採らない。最短構文であっても選択列を変更するため。[VERIFIED: CONTEXT:D-02,D-04; wordfreq/__main__.py:87-89; CITED: https://docs.python.org/3.14/tutorial/datastructures.html]

**Installation / Package Legitimacy Audit:** 本phaseで新規パッケージの導入・更新・版固定はしないため、installコマンドとlegitimacy gateの対象はない。pytestは既存dev依存・動作環境の観測であり、新規registry推薦ではない。3.14用の追加導入を後続で選ぶ場合だけ、公式pytest資料・PyPI・`query package-legitimacy check --ecosystem pypi pytest` を確認してから実行する。[VERIFIED: CONTEXT:D-11; pyproject.toml:8-11]

**Version evidence:** Pythonのweb資料の表示patch版はページ間でも異なるため、実行版へ転記しない。上記版はローカル実測。公開日の確認による最新版採用はしていない。[VERIFIED: 2026-12-09 web_extract（argparse 3.14.10、tutorial 3.14.11）およびterminal版確認]

## Architecture Patterns

### Dataflow（概念段階）

```text
argv → 解析（help/型/選択肢/値欠落で終了し得る）
     → 必須filename → 未認識 → 数値下限検証
     → ローカルUTF-8読込み ─失敗→ stderr / 終了1
     → 抽出・casefold → 計数 → 指定語除外 ─────→ 除外後総数（percentのみ）
     → min-count → max-count → min-length → max-length
     → 頻度top → 既定/count維持 または word昇順
     → reverse? 新listで列全体反転 : 既存列維持
     → text / json（同じ最終列、同じ総数） → stdout / 終了0
```

現行の順序・分岐は `main` の配線、追加境界はAD-401/402に従う。外部サービスへの経路を設けない。[VERIFIED: wordfreq/__main__.py:146-178; _bmad-output/initiative-r-53a5f190/architecture-r-53a5f190/architecture-r-53a5f190.md:63-73,96-110]

### Component responsibilities / project structure

| 既存component | 後続実装での操作 |
|---|---|
| `wordfreq/__main__.py` | `build_parser` へフラグ/help、`WordfreqParser._get_option_tuples` の完全名集合拡張、sort後の反転配線。`_parse_optional` の除外値/最大長負数分類は変えない。[VERIFIED: wordfreq/__main__.py:38-89,92-143,172-176] |
| `tests/test_cli.py` | 新reverse試験は裁量で分割可。ただし旧help比較の小変更はこの既存関数に必要。旧変異用target・置換文字列・証拠検査は維持。[VERIFIED: tests/test_cli.py:67-118,120-233; spec delta:161-165] |
| 既存aggregator / formatters / sources / tokenizer | 反転追加のためのAPI拡張や責務移動を計画しない。[VERIFIED: feature architecture:30-57,63-73] |

### Pattern 1: 局所完全名解決

現行 `_get_option_tuples` は `{"--min-count", "--min-length", "--max-count", "--max-length"}` を候補から除いている。ここへ `"--reverse"` を加えることを計画する。完全名自体の登録はargparseが扱い、短縮候補だけを除く既存方式を継承する。全argv事前走査と `allow_abbrev=False` は不要でなく**禁止**である。[VERIFIED: wordfreq/__main__.py:87-89; feature architecture:69-73]

### Pattern 2: 非破壊の最終列

`pairs = top_words(maximum_length_filtered_counts, args.top)` → `args.sort == "word"` の表示整列が済んだ位置に新list作成を挿入する。`total_count` と元Counterを触らず、両形式に同じ最終列を渡す。元選択列とsort済み列をspyで保持し、内容不変とreverse有効時の別identityを検証する。reverse省略時には既存identity検査を維持する。[VERIFIED: wordfreq/__main__.py:165-176; tests/test_cli.py:579-684,1325-1416,3310-3437; feature architecture:67]

### Pattern 3: 変更直前基準と古い基準を分離

既存 `max_length_legacy_repo` は `01868c4398b998b50a87d174fffe99bd16ca996e:` の6sourceを復元する。これは最大長導入**前**であり、reverse導入前の新しい基準に流用しない。旧fixtureは維持し、新reverse省略互換では変更直前のsourceを別にpinする。研究時HEADは上記候補で、`git cat-file -e` による旧オブジェクト参照も成功した。[VERIFIED: tests/test_cli.py:14-29; terminal git probes]

### Anti-patterns

- 回数昇順ソートへの置換、top前反転、sort前反転、formatter別反転は計画しない。同頻度の列反転・上位集合不変・word最終反転を同時に満たさない。[VERIFIED: spec delta:14-17,33-40,84-99,167-169]
- 省略時にも無条件に新listへ置換しない。既存配線試験には `is` 検証がある。[VERIFIED: tests/test_cli.py:1385-1396,3382-3393]
- 新helpの説明で `%` 記号を増やさず `percent` の語で説明することを推奨する。既存 `test_percent_help_contract` に `help_text.count("%") == 2` があるので、その期待値を弱めず維持する。[VERIFIED: tests/test_cli.py:2070-2084; wordfreq/__main__.py:137-141]
- 新reverse helpを既存max-lengthブロックとsortの間に置かないことを推奨する。既存help試験は `split("\n  --max-length N", 1)[1].split("\n  --sort", 1)[0]` で範囲を取るため、reverseを末尾に登録する方が境界を保つ。[VERIFIED: tests/test_cli.py:252-261]

## Don't Hand-Roll

| 問題 | 作らない物 | 使用する物 | 根拠 |
|---|---|---|---|
| 値なし・反復・値付きエラー | トグルAction、argv走査 | `action="store_true", default=False` | 反復も有効のまま。標準parser probeを両版で実行。[CITED: https://docs.python.org/3.14/howto/argparse.html; VERIFIED: terminal stdlib probe] |
| 列反転 | 新sortキー、再計数 | `list(reversed(pairs))` | 新listと既存順序の単純反転。両版で元不変・別identity確認。[VERIFIED: terminal list_probe; feature architecture:67] |
| 割合 | float/独自丸め/選択後分母 | 既存 `total_words` と `_format_percent` | `divmod(count * 10000, total_count)`・`if 2 * r >= total_count` を維持。[VERIFIED: wordfreq/formatters.py:5-10; wordfreq/__main__.py:167] |
| 正解生成 | 製品関数で期待値算出 | specの固定rows・文字列 | 自己照合を避ける。固定rowsだけのテスト側直列化は既存パターン。[VERIFIED: tests/test_cli.py:3144-3161; feature architecture:75-79] |
| parserエラーの独自再実装 | 全体の早期拒否 | 既存parse_argsの経路 | 必須filename、help、型・選択肢・未認識を別段階として維持。[VERIFIED: wordfreq/__main__.py:146-158; spec delta:60-82] |

## Common Pitfalls

1. **helpの旧版比較が直ちに赤になる。** `sections[1]` に新オプションが増える。幅 `20, 40, 80` の各ケースでreverseブロック存在・説明契約を先に検証し、そのブロックだけpopした後、既存max-length検証と辞書完全一致を維持する。usage全体を比較から外す既存処理を拡張して他説明まで除去しない。[VERIFIED: tests/test_cli.py:61,96-109; spec delta:161-165]
2. **未認識と即時エラーを同じ扱いにする。** 値付き完全名は解析中エラー、短縮形は未認識として後で扱う。現在のparserを両版でprobeし、`--rev --help` と逆順はいずれも終了0、filenameなしの `--rev --top 0` は `the following arguments are required: filename`、filenameありは `unrecognized arguments: --rev` を確認した。sort不正との併用はsortが先。実装後に同条件を再検証する。[VERIFIED: terminal parser probes; spec delta:56-82]
3. **入力未取得を存在しないfilenameだけで代用する。** 出力の診断に加え、`FileSource.read_text` を例外sentinelのMockへ置換して `assert_not_called()` する。既存のsubprocess＋同プロセス照合パターンを使う。[VERIFIED: tests/test_cli.py:2888-2908]
4. **上下限逆転を早期空終了する。** 有効な引数でも入力取得・復号は先行する。欠落ファイルと不正UTF-8を両形式で検証する。[VERIFIED: spec delta:145-147; wordfreq/__main__.py:160-176]
5. **Python3.14の引数エラー全文を3.12に固定する。** 実測でsortの候補suffixが3.14では `(choose from 'count', 'word')`、3.12では `(choose from count, word)`。契約が固定する対象・原因と単一通知を照合し、旧版比較は同一interpreterで行う。[VERIFIED: terminal parser probes; tests/test_cli.py:110-114,1237-1241]
6. **全suiteをquick扱いする。** 実測480.09秒。quickは個別node集合、wave/phase gateは全suiteで分け、待時間WARNINGを隠さない。[VERIFIED: terminal full-suite; .planning/STATE.md:69]

## Code Examples

以下は**計画に記載する挿入例**であり、製品変更済みの記録ではない。値 `"--reverse"`・`"store_true"`・`False` はAD-402、既存 `args.sort == "word"`・`wc[0]` は現コード、共通 `list[tuple[str, int]]` はAD-401の逐語値である。[VERIFIED: feature architecture:67,73; wordfreq/__main__.py:172-176]

```python
# build_parser: 既存のpercent登録後など、既存help範囲を分断しない位置
parser.add_argument("--reverse", action="store_true", default=False, help=reverse_help)
# reverse_help は裁量の説明文字列を表す概念名。既存symbolではない。

# main: topとsortの後、formatter選択より前
if args.reverse:
    pairs = list(reversed(pairs))
```

`reverse_help` はこの例のplaceholderであり、実在識別子の主張ではない。説明は値なし・既定無効・完全名限定・全選別/top/sort後・text/json共通・percent値/分母不変を満たす文字列として実装する。[VERIFIED: spec delta:149-155]

固定oracleの最初のtracerには、入力 `zebra zebra zebra beta beta alpha`、`--top 2 --reverse`、text `2\tbeta\n3\tzebra\n` とjson `[{"word": "beta", "count": 2}, {"word": "zebra", "count": 3}]`＋末尾改行、stderr空・終了0を使う。word反転では同じ選択語でも `(zebra,3),(beta,2)` が正解なので、単一の一般反転関係だけでoracleを代替しない。[VERIFIED: spec delta:33-36,105-107]

## State of the Art

| 現在の実装 | 今回の追加 | 影響 |
|---|---|---|
| top後、wordのみCLIで整列 | その後に明示指定時だけ最終列を新listへ反転 | 選択・頻度・formatter APIは不変。[VERIFIED: wordfreq/__main__.py:172-176; feature architecture:67] |
| 上下限の局所完全名限定 | reverseも同じ局所候補除外 | 全体省略形設定は変えない。[VERIFIED: wordfreq/__main__.py:87-89; feature architecture:73] |
| 旧正本では逆順禁止 | 今回の差分だけが明示reverseを追加 | 旧正本/親文書の採録は後続。今回書き換えない。[VERIFIED: openspec/specs/result-ordering/spec.md:18-20; feature PRD:91-97] |

標準APIの置換や非推奨化対応が必要という根拠は得ていない。一般的な最新化ではなく、固定契約に対する機能追加として計画する。[VERIFIED: CONTEXT:D-11; feature architecture:81-90]

## Validation Architecture

設定は `"nyquist_validation": true`、`"security_enforcement": true`。従って両章を必須とする。[VERIFIED: .planning/config.json:21-25,50-52]

### Test Framework / runnable commands

| Property | Value |
|---|---|
| Framework | 実測pytest9.0.3、Python3.12.15。`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest --version` が成功。[VERIFIED: terminal] |
| Config | 開いた `pyproject.toml` 全14行にはpytest設定を宣言していない。設定ファイル名検索では別pytest設定を取得できなかった。試験は既存 `tests/test_cli.py` 等を明示選択する。[VERIFIED: pyproject.toml:1-14; search/read tests] |
| Quick（既存help結合） | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-help-quick" tests/test_cli.py::test_max_length_compatibility -k help-columns`。実測 `3 passed, 1973 deselected in 0.65s`。[VERIFIED: terminal] |
| Quick（既存解析/配線） | 同じ環境prefixで `-q -p no:cacheprovider --basetemp="$TMPDIR/phase13-guards-quick" tests/test_cli.py::test_max_length_help_order tests/test_cli.py::test_sort_help_error_precedence tests/test_cli.py::test_exclude_legacy_parser_boundaries tests/test_cli.py::test_max_length_pipeline`。実測 `26 passed in 1.50s`。[VERIFIED: terminal] |
| Full | `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m pytest -q -p no:cacheprovider --basetemp="$TMPDIR/phase13-full"`。追加前実測 `6413 passed, 10 subtests passed in 480.09s (0:08:00)`。[VERIFIED: terminal] |

nodeの真実はそれぞれ `test_max_length_compatibility`、`test_max_length_help_order`、`test_sort_help_error_precedence`、`test_exclude_legacy_parser_boundaries`、`test_max_length_pipeline`。一時パス末尾は実行ごとに指定する提案であり製品パスではない。`--basetemp` は既存ディレクトリを消去し得るため専用scratchのみを渡す。[VERIFIED: tests/test_cli.py:67,277,579,1733,2643; CITED: https://docs.pytest.org/en/stable/how-to/usage.html]

### Requirement → behavior → automated test map

以下の新試験名は**提案ラベル**であり実在nodeの主張ではない。plannerは実装時のファイル/関数名を確定し、上記実測済み環境prefixと `-m pytest -q -p no:cacheprovider --basetemp=...` を各verifyへ展開すること。新規quickが30秒以内かは作成後に実測する。追加前合格を新要求の合格にしない。[VERIFIED: feature architecture:79,126; spec delta:157-169]

| Req | Behavior | Test type | Automated command（環境prefixは上記） | File exists? |
|---|---|---|---|---|
| REQ-25/27 | 最終反転、両形式×省略/count/word、top/tie/Unicode/全選別/percent/空 | CLI e2e＋配線unit | `-m pytest -q tests/test_cli.py -k reverse_output`（提案） | 既存ファイルあり、新nodeはWave0後に追加 |
| REQ-25/27 | 完全名、反復、値付き、短縮、優先順、未読、入力失敗 | parser unit＋CLI e2e | `-m pytest -q tests/test_cli.py -k reverse_parser`（提案） | 同上 |
| REQ-26/27 | 入力なしhelp、説明要素、幅別と既存説明維持 | CLI integration | `-m pytest -q tests/test_cli.py -k 'reverse_help or (max_length_compatibility and help-columns)'`（新側は提案） | 旧help nodeあり、新側は追加 |
| REQ-25/27 | 変更直前基準との省略互換、旧node保存 | differential regression | `-m pytest -q tests/test_cli.py -k reverse_compatibility`（提案）、最後はfull | fixture/新node追加が必要 |
| REQ-27 | 誤実装検出と復元、Scenario漏れなし | isolated fault / trace audit | `-m pytest -q tests/test_cli.py -k reverse_fault`（提案、waveで全実行） | 新側は追加。旧変異targetは無変更 |

### 全Scenario → 試験node計画対応

S番号は本研究の追跡ラベルで、specのIDを改変する物ではない。表のScenario名は正本差分から逐語転記、行番号は `openspec/changes/r-53a5f190/specs/result-ordering/spec.md`。右列は新規試験の提案ラベル（既存nodeではない）。各行を実装時に具体的node IDへ置換して追跡を閉じる。[VERIFIED: openspec/changes/r-53a5f190/specs/result-ordering/spec.md:9-169]

| ID | Scenario（逐語）/ 正本行 | 予定node群 / 固定oracle・必須観測 |
|---|---|---|
| S01 | 既定値と明示 count の一致 / 9-12 | reverse_compatibility：`(zebra,3),(alpha,2),(beta,2)`、両形式 |
| S02 | 既定順と count の最終反転 / 14-17 | reverse_output：`(beta,2),(alpha,2),(zebra,3)`、省略/count×両形式 |
| S03 | 選択済みの語を昇順表示 / 23-26 | reverse_compatibility：`(alpha,1),(beta,2),(zebra,3)` |
| S04 | 非 ASCII 文字も符号位置順に並ぶ / 28-31 | reverse_compatibility：`alpha,zebra,ångström,éclair` |
| S05 | 単語順の反転と上位選択の分離 / 33-36 | reverse_output：`(zebra,3),(beta,2)`、alphaなし、両形式 |
| S06 | 非 ASCII の逆順 / 38-40 | reverse_output：`éclair,ångström,zebra,alpha`、jsonのASCIIエスケープも照合 |
| S07 | 反復は一度の指定と同じ / 48-50 | reverse_parser/output：`(a,1),(z,2)`、反復でも一度だけ反転 |
| S08 | 等号形式の値を拒否 / 52-54 | reverse_parser：`--reverse=1` / `--reverse=`、stdout空・stderr原因・終了2・read未呼出し |
| S09 | 値付き指定とhelpは処理順による / 56-58 | reverse_parser：両値×help両順序、先行値は2、先行helpは0、未読 |
| S10 | 一意な短縮形も拒否 / 64-66 | reverse_parser：`--r`・`--rev`・`--revers`・`--rev=1`、未認識2・未読 |
| S11 | 短縮形があってもhelpは終了できる / 68-70 | reverse_parser：filenameなし、help両順序、help0・stderr空・未読 |
| S12 | 選択肢エラーが短縮形より優先 / 72-74 | reverse_parser：sort bad両順序、sort原因だけ・2 |
| S13 | 短縮形とファイル名欠落 / 76-78 | reverse_parser：top0ありなし、`the following arguments are required: filename`、他診断なし |
| S14 | 短縮形が数値下限より優先 / 80-82 | reverse_parser：filenameあり、top0両順序、未認識・2 |
| S15 | 全絞り込みとの共通部分を先に選ぶ / 88-90 | reverse_output：`(ddd,2),(cc,2)`、補充なし、全上下限と除外 |
| S16 | 同頻度の選択境界を変えない / 92-94 | reverse_output：`(alpha,1),(zebra,2)`、betaなし |
| S17 | 既定件数で選んだ列だけを反転 / 96-99 | reverse_output：k→bの10語・各2、aなし |
| S18 | 両形式の具体出力 / 105-107 | reverse_output：text `2\tbeta\n3\tzebra\n`、json固定文字列＋末尾改行 |
| S19 | 割合は絞り込みや反転で変わらない / 109-111 | reverse_output：分母8、`2\tcc\t25.00%\n2\tbb\t25.00%\n`、json percent文字列 |
| S20 | 空結果を変えない / 113-115 | reverse_output：空/記号/全除外/条件外/上下限逆転×両形式×percent、text0byte/json `[]\n` |
| S21 | 1件結果を変えない / 117-119 | reverse_output：top1、z2だけ、両形式 |
| S22 | 省略時の回帰照合 / 125-127 | reverse_compatibility：変更直前pin、形式×percent×sort×除外×回数/長さ上下限×top、3stream/code比較 |
| S23 | 既存省略形と完全名限定 / 129-131 | reverse_parser/output：既存短縮の有効結果z/aと66.67/33.33、上下限短縮は2。追加で既存`--s`も固定 |
| S24 | 値の位置の逆順指定は値欠落 / 133-135 | reverse_parser：3引数列、前optionの `expected one argument`、2・未読 |
| S25 | 逆順名と同じ除外値は等号で渡す / 137-139 | reverse_parser/output：`--exclude=--reverse`、`2\treverse\n1\tpear\n`、反転しない |
| S26 | 引数終端後はファイル名 / 141-143 | reverse_parser/output：scratchの`--reverse`ファイル、`-- --reverse`、`1\tpear\n` |
| S27 | 入力失敗を空結果で隠さない / 145-147 | reverse_parser：欠落/不正UTF-8×両形式、長さ逆転でもstdout空・stderr・終了1 |
| S28 | 入力なしで逆順の用途を読む / 153-155 | reverse_help：`--help` / `--reverse --help`、全説明要素・未読・0 |
| S29 | 既存help互換比較の限定保守 / 161-165 | reverse_help＋旧 `test_max_length_compatibility[help-columns-*]`、幅20/40/80、両ブロック検査後の残余完全一致 |
| S30 | 具体的な期待値で誤りを検出 / 167-169 | reverse_fault：top前/sort前/二重/分母/短縮/早期拒否/既存省略拒否の各誤りを固定期待値で検出 |

上表に加え、型/選択肢/値欠落/helpが先に処理される混在例をD-08どおり追加する。新出力関係だけで済ませず、語・回数・順序・割合・構造・改行・stderr・整数終了code・入力未取得を照合する。配線spyではsort済み列を保持し、反転後のlistが新規で元選択列とCounter不変であることを検証する。[VERIFIED: CONTEXT:D-02,D-08; feature architecture:67,79]

### Sampling / Wave 0 gaps

- **Per task:** 当該新規nodeの最小固定oracle＋既存help quick＋既存parser quick。新nodeは実装時にcollectionと実行時間を記録し、30秒超ならoracleを削らずquick/wave selectorを分ける。[VERIFIED: terminal quick timings; CONTEXT:D-08,D-09]
- **Per wave:** 新規node全体＋既存full suite。全suiteの480.09秒はquick基準を満たさないため、wave/phase gateとして明示する。[VERIFIED: terminal full-suite]
- **Phase gate:** 要求3件・全Scenario→実node対応・旧node非減少・全回帰green・変更直前比較・指定故障のAssertionErrorと同一node復元green。人受入/先行flagsとは別扱い。[VERIFIED: feature architecture:75-79,129; spec delta:157-169]
- **Wave0:** 製品変更直前の6sourceをpinし、baseline取得成功を確かめる。現行旧fixtureを置換しない。新reverse試験node/固定oracle/追跡表は未実装なのでタスク化する。既存framework/configの新設は不要。3.14 fullは必須だがpytest未導入の観測を保持し、各waveのautomatedに版/pytest前提確認を含める。環境不足なら停止して親へ返し、無断install・新PLANを追加しない。[根拠: 既存probes; CONTEXT:D-09,D-11とG2解決]

### Latency evaluation（G2解決）

G2 choice=1のnotesは「短時間の確かめと、全回帰の関所を別々に評価する」案を明示選択した。30秒目標はこの依頼の試験範囲の局所確認だけに適用し、製品性能保証ではない。各wave末のPython3.12/3.14 full regressionは別評価の必須gateとして保持する。追加前3.12 fullの実測480.09秒とfullの30秒超WARNINGは明示了承済みで、隠蔽/高速化達成/全試験合格を意味しない。新局所selectorは未作成・未計測なのでVALIDATIONの`status: draft`・`nyquist_compliant: false`は維持する。高速化調査・新PLANを追加せず、全30 Scenario・oracle・全回帰の実行数を削らない。[根拠: .argonauts-line/framework-answers.json G2 notes; CONTEXTのG2明示解決]

実行担当は各taskの新node作成後、下記の短時間候補を当該taskの完全verifyより先に計測して併用する。候補は未計測であり30秒以内とは主張しない。paramが多い場合はcollect-onlyからexact qualified param nodeを選び、固定期待値・stderr/code・未読等のassertを一切削らず、選択node一覧をTMPDIRに保存する。短時間候補のGREENはtask完了条件を代替しない。

| Task | 短時間候補（pytestへ渡すselector） | 必須の完全gate / 例外の対象 |
|---|---|---|
| 13-01-01 | `tests/test_reverse.py::test_reverse_tracer` | tracer/help/旧help3幅の全条件とwave1 full |
| 13-01-02 | `tests/test_reverse.py::test_reverse_existing_arguments` | parser/既存引数/旧guardの全条件とwave1 full |
| 13-02-01 | `tests/test_reverse.py::test_reverse_composition` | tracer/S15/S19両形式の全条件とwave2 full |
| 13-02-02 | `tests/test_reverse.py::test_reverse_pipeline` | 出力/空/入力失敗/配線の全条件とwave2 full |
| 13-03-01 | `tests/test_reverse.py::test_reverse_compatibility -k 'not wave_terminal'` | 全互換直積のtask完了前実行とwave3 full |
| 13-03-02 | `tests/test_reverse.py::test_reverse_scenario_traceability` | 7故障の同node 0/1/0、全Scenarioとwave3 full |

上記selectorは各PLANと同じ3.12環境prefix・pytestオプションで実行し、実行ごとに専用basetemp/JUnitをTMPDIRに置く。既存help/guard quickも従来どおり実行する。収集0件、必要param欠落、skip/xfail、非0終了、assert不一致は短時間側でも失敗であり、30秒以内の失敗を成功扱いしない。

各runの実argv/cwd/interpreter版/start/elapsed/exit/選択node/結果/log/JUnitを記録する。候補が30秒を超えたらその実時間を残して、同じassertを持つより小さいexact param node集合を次回の短時間候補にする。除いたcaseは完全gateで全件実行し、未実行のままtask完了にしない。単一不可分nodeでも30秒を超える場合は待時間例外へ登録し、短時間oracleがまだ得られていないことを明記する。healthyな長時間gateや故障証拠runを30秒timeoutで中断しない。

実行担当は各PLANのSUMMARYへ区分別台帳（局所確認/必須完全gate、対象task、版、実時間または未計測、30秒超の理由、短時間selectorと実時間、必須完全gate結果、full超過のG2了承/局所未達の別）を記録し、VALIDATIONの再評価へ引継ぐ。既知のwave1/2/3 fullは追加前3.12の480.09秒を参照値とし、追加後は両版を各waveで実測する。互換全直積・7故障とその他の完全verifyは時間未計測のため長時間候補として管理し、短時間局所selectorの実測と全条件完走を別々に証明する。G2はfull超過だけの了承で、局所未達や環境不足・未実行試験への包括承認ではない。現時点で速度改善、新試験の実測完了、独立checker合格、3.14 pytest利用可能とは宣言しない。

## Security Domain

これはASVSカテゴリを利用した**適用範囲整理**であり、ASVS認証や新しい準拠要件を宣言しない。対象はローカル・一呼出し・読取りのみ。サーバー認証等を追加しない。[VERIFIED: product architecture:104-108; feature architecture:110; .planning/config.json:50-52]

| ASVS Category | Applies | 本phaseの実在control / 境界 |
|---|---|---|
| V2 Authentication | 新設しない | ローカルCLI、独自認証基盤を追加しない。[VERIFIED: product architecture:104-108] |
| V3 Session Management | 新設しない | 一回の同期CLI呼出しで集計状態終了。[VERIFIED: product architecture:104-108] |
| V4 Access Control | OS境界のみ | 実行ユーザーのOS権限で `open`、昇格・独自許可制を追加しない。[VERIFIED: wordfreq/sources.py:17-22; product architecture:108] |
| V5 Input Validation | 適用 | argparseの型/choices/必須/値欠落、局所完全名、既存数値検査、復号例外。[VERIFIED: wordfreq/__main__.py:13-27,38-89,94-158; wordfreq/sources.py:17-22] |
| V6 Cryptography | 新設しない | 新保存・通信・秘密情報機能を追加しない。[VERIFIED: feature architecture:110,128] |

| Threat pattern | STRIDE | 標準的な緩和を本phaseへ適用 |
|---|---|---|
| 引数値をoptionと誤解釈 / 省略形の誤受理 | Tampering | parserの局所完全名と等号/終端の既存意味を保持、未読を検証。[VERIFIED: spec delta:60-82,129-143] |
| 不正UTF-8や入力失敗を正常空出力と混同 | Tampering / Information disclosure | `InputError`、stdout空・単一stderr・終了1、tracebackを出さない既存試験を保持。[VERIFIED: wordfreq/sources.py:17-22; tests/test_cli.py:2254-2260,2310-2317; spec delta:145-147] |
| 全件読込みによる資源消費 | Denial of service | 既存境界として記録。新しい性能上限/巨大入力保証は追加しない。[VERIFIED: wordfreq/sources.py:19-20; feature architecture:110,128] |
| scratch試験が本体/入力を書換え | Tampering | 隔離copyでのみ故障注入し原本byte不変・復元を検証。旧証拠検査は変更しない。[VERIFIED: tests/test_cli.py:120-189; CONTEXT:D-09] |

## Environment Availability

| Dependency | 実測結果 | Fallback / 計画上の扱い |
|---|---|---|
| Active `python3` | Python3.14.9、pytest import失敗 | 製品のread-only parser probeは成功。3.14 suite実行は未確認。[VERIFIED: terminal] |
| `/usr/bin/python3` | Python3.12.15、通常pytest7.4.3、指定PYTHONPATH時pytest9.0.3 | 本研究で実行した9.0.3コマンドを採用。[VERIFIED: terminal] |
| 別3.14実行ファイル | `/home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/bin/python3.14: No module named pytest` | この候補も未導入。3.14全試験greenと称さない。[VERIFIED: terminal] |
| Git旧オブジェクト | 既存fixtureのpin参照成功、help差分3件成功 | 差分比較は実行可能。[VERIFIED: terminal; tests/test_cli.py:18-28] |
| Context7 MCP/CLI | 呼出可能なContext7 toolは本環境に露出せず、`command -v ctx7` でpathを取得できなかった | research-planの指示providerからweb_search/web_extractによる公式文書へfallback。勝手にinstallしない。[VERIFIED: tool catalog; terminal discovery] |

実際の失敗出力（Python互換性の否定ではなく、環境不足の証拠）：

```text
Python 3.14.9
.../venv/bin/python3: No module named pytest
/home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/bin/python3.14: No module named pytest
```

[VERIFIED: 2026-12-09 terminal version probes。先頭行のパスは表示簡略、エラー文字列は逐語]

追加前3.14全suiteの実行証拠は不足し、新reverseの両版全suiteも未実行。3.12の実在経路は研究の根拠として使えるが、各wave末に必須の両版fullを代替しない。G2解決は版対応保証の追加でなく、必須回帰を保持した待時間評価の分離である。3.14前提確認失敗は実行停止・親への準備不足返却とし、無断installせず合格を宣言しない。[根拠: 既存terminal full-suite; CONTEXT:Deferred IdeasとG2明示解決]

## Assumptions Log

本研究は新しい製品方針・版互換保証・性能/準拠要件を仮定していない。新node名・変数名・scratch名は明示的に**計画提案/placeholder**として記載し、既存識別子や確定制約の主張と区別した。確認を要するASSUMEDな技術事実はない。3.14の未導入は上記実測不足として扱い、互換性推定には変換していない。[VERIFIED: 委任TASK; CONTEXT:D-11; terminal probes]

| # | ASSUMED claim | Section | Risk / confirmation |
|---|---|---|---|
| — | なし | — | 未検証版対応・人受入を自動で承認しない |

## Open Questions (RESOLVED)

ここでのRESOLVEDは計画開始前の「扱い」の確定だけを表す。実装・変更直前照合・新試験の実測・人の受入を実施済みとはしない。以下は採用済みPLANとの対応を記録した研究側の解決記録である。

- **実行準備 — RESOLVED（扱いのみ）:** 局所確認は実行確認済みPython3.12環境（`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3`）を使い、各wave末は両Python full必須とする。各PLANのautomatedに3.14の版/pytest前提確認とfullコマンドを明示。3.14候補2件のpytest未導入は環境不足として残し、失敗時は停止して親へ返す。3.12も前提不足なら停止する。無断install・版対応保証・3.12だけでの合格は採用しない。環境が整備済み/試験済みというRESOLVEDではない。[根拠: Environment Availabilityの既存実測; 13-01/02/03-PLAN.md; CONTEXT:D-11とG2解決]
- **変更直前pin — RESOLVED:** 候補 `e6f647f3a1c830c064dbf3ab39de910323cdba5f` を13-01-01の製品変更前に全6sourceとgit diffで照合し取得可能性を確認する手順を採用した。一致時のみREVERSE_BASELINE_COMMITとして不変pinを使い、不一致/取得不能なら停止して基準を再確定する。13-03-01は同pinを使い、現HEADや実装後sourceへのfallbackを禁止する。照合自体の完了はまだ主張しない。既存dirtyな計画文書をまとめてcommitしない。[根拠: 13-01-01 action; 13-03-01 action/verify; CONTEXT:D-09]
- **先行受入 — RESOLVED（未解除のまま引継ぐ扱い）:** `human_needed`、未分類3件、禁止2件、低risk `OPEN2` は本phaseの技術成功から独立した未解消状態として保持する。13-01のassumptions/prohibitions、各PLANのhuman-check、13-03-02とoutputに対応する。既存人受入・flags自体をRESOLVED/承認済みに変更せず、期末の人確認へ返す。人gateの選択はしていない。[根拠: .planning/STATE.md:58-69; 13-01/02/03-PLAN.md; CONTEXT:D-11]

## Sources

### Primary（内部契約・実行で照合）

- `.planning/phases/13-r-53a5f190-wordfreq-reverse-exclude-min-count-max-count-min/13-CONTEXT.md:15-35,59-61` — 固定決定・裁量・延期事項。[VERIFIED: 当セッションread]
- `.planning/argonauts/r-53a5f190-prd.md:1-418` — full PRD、差分、feature spineを全文読了。[VERIFIED: 当セッションread]
- `openspec/changes/r-53a5f190/specs/result-ordering/spec.md:1-169` — 全Scenario・固定出力・診断の規範。[VERIFIED: 当セッションread]
- `openspec/changes/r-53a5f190/proposal.md:8-28`、feature PRD:55-101、feature architecture:26-133 — 境界・責務・承認。[VERIFIED: 当セッションread]
- product architecture:84-156,251-286、product PRD:78-149、旧result-ordering spec:9-158 — 継承契約と先行受入境界。[VERIFIED: 当セッションread]
- `wordfreq/__main__.py:1-182`、`aggregator.py:1-45`、`formatters.py:1-29`、`sources.py:1-22`、`tests/test_cli.py:1-3496`、`pyproject.toml:1-14` — 現symbol、旧help結合、試験戦略。[VERIFIED: 当セッションread]
- 当日terminal — Python/pytest版、両版parser/std store_true/list probe、旧help quick、guard quick、3.12 full-suite、Git pin確認。[VERIFIED: 実行結果]

### Secondary（公式web、confidence seam: MEDIUM）

- https://docs.python.org/3.14/howto/argparse.html — `store_true` は値なし、指定True、省略False。[CITED: 同URL]
- https://docs.python.org/3.14/library/argparse.html — parse_args・型/choices・error終了2・help。[CITED: 同URL]
- https://docs.python.org/3.14/tutorial/datastructures.html — `list.reverse()` はin-place。非破壊listの必要性をprobeと照合。[CITED: 同URL]
- https://docs.pytest.org/en/stable/how-to/usage.html — node選択・keyword選択・version確認。[CITED: 同URL]

### Tertiary / limitations

一般webのパッケージ推薦は使っていない。builtins functionsページの初回抽出では必要なreversed本文を取得できず、別URLも抽出途中だったため、その抜粋だけで意味を断定せず、listの公式文書と両版の直接probeを根拠にした。raw GitHubドキュメント候補はHTTP404で、根拠に採用しなかった。[VERIFIED: web_extract結果; terminal list_probe]

## Metadata

| Area | Confidence | 根拠 |
|---|---|---|
| Standard Stack | MEDIUM | seamによる公式web照合階層。実際の版/実行可否はローカル測定で限定 |
| Architecture | MEDIUM | locked ADと現symbolを対応付け、既存配線試験を実行 |
| Pitfalls / Validation | MEDIUM | 旧help3件・guard26件・既存full6413件＋10 subtestsを実行。追加reverse実装は未検証 |
| 3.14 full-suite readiness | 不足を実測 | pytest import不可。Python/pytestの一般的非対応を意味しない |

confidence seamは `query classify-confidence --provider websearch --verified` → `"confidence": "MEDIUM"`。未登録provider `webfetch` はLOWを返したため、高く読み替えていない。research-planは3問ともContext7を返したが実行provider不足のため公式web fallbackを実施し、digest3件を `query research-store put`（web / websearch / MEDIUM / docs）で保存した。明示 `--research` に従い旧RESEARCHを再利用せずrefreshした。[VERIFIED: 当日GSD seam実行]

**Research date:** 2026-12-09。**Valid until:** 日数保証ではなく、実装開始時にsource pin・interpreter・quick/full実行条件を再確認するまで。仕様・parser内部・旧help試験が変わった場合は即更新する（運用推奨）。

**Quality check:** domain、負の主張の証拠、公式文書とprobeの相互照合、全Scenario、helpの隠れた `%` 件数結合、元列identity、3.14環境不足、先行承認境界を検討済み。研究成果は計画入力だけで、製品完成・人受入ではない。[VERIFIED: 上記各証拠; CONTEXT:D-08〜D-11]
<!-- DATA_6f32f98e_END -->
