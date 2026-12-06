# Phase 02: wordfreq --sort — Research

## User Constraints

以下は CONTEXT の決定・discretion・deferred の逐語転記。根拠: [VERIFIED: .planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-CONTEXT.md:14-35] [VERIFIED: .planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-CONTEXT.md:62-63]

<!-- DATA_e72bcbff_START -->
## Implementation Decisions

### 表示・選択（REQ-05〜REQ-07 / FR-101〜FR-103）
- D-01: --sort の省略と count は従来の頻度降順・同頻度なら casefold 済み語の Unicode 符号位置昇順を維持する。
- D-02: word は選択済みの語と回数だけを Unicode 符号位置昇順に並べる。再正規化、ロケール照合、逆順は追加しない。
- D-03: top_words(count_words(iter_tokens(text)), args.top) による上位選択を先に行う。--top 省略時は10件。同頻度境界を含め、選択集合と回数を表示順で変えない。
- D-04: CLI の形式分岐前の一か所で表示順を決め、両 formatter に同じ列を渡す。aggregator の API と formatter の引数・非ソート契約を変えず、新モジュール・葉間依存を作らない。親AD-2の入力順条項の限定改訂は既存Q-1回答で承認済み、他機能へ一般化しない。
- D-05: text の行順と JSON 配列順の両方へ適用し、既存構造・末尾改行・空結果を保持する。既存の割合表示も回帰させない。入力失敗時の stderr、stdout 空、終了1を保持する。

### 引数・help（REQ-08〜REQ-09 / FR-104〜FR-105）
- D-06: build_parser の argparse へ choices=["count", "word"]、default="count" の単一値 store として追加する。全指定を検証し、有効な重複指定は最後を採用する。独自の先読みやエラー集約を行わない。
- D-07: 不正値（大文字も含む）、値欠落、--sort= の空値、ファイル名の値消費、必須ファイル欠落は仕様どおり stderr/終了2/stdout空で入力取得前に処理する。等号形式と一意な --so を受理する。
- D-08: parse_args 成功→既存 top<1 検査→入力取得の順を維持する。help と選択肢/整数変換エラーは引数順で先に到達したものを優先し、sort不正値はtop範囲検査より先に処理する。help/引数エラーで入力を読まない。
- D-09: --help は入力なしで終了0。count/wordの意味、既定count、既定10件、上位選択後に並べ替える関係、正規化語のUnicode符号位置順でロケール照合でない旨を明示する。

### 検証と変更境界
- D-10: 両形式、既定/count互換、選択境界、既定10件、非ASCII、top過大、空、入力失敗、引数表記・優先順を検証する。仕様の全Scenarioを追跡し、既存試験で回帰確認する。試験を先に失敗させてから実装する計画とする。
- D-11: 抽出・正規化・集計・入力方式・出力構造・既存引数・親文書を変更しない。依存やビルド宣言、外部API、永続化、ネットワーク、配備、移行、AI機能、人向け追加文書を追加しない。
- D-12: 利用者成果の数値や環境・性能・容量の新保証を設定しない。FR-101〜105を一括の変更として届け、追加リリースや将来機能を計画しない。

### Claude's Discretion
関数内変数名、help文の折返し、試験ファイルの局所構成。固定済みの意味・責務・ペア形・順序は変更不可。
<!-- DATA_e72bcbff_END -->

<!-- DATA_accdd31a_START -->
## Deferred Ideas
ロケール順、逆順、第三のsort値、GUI、新入力方式、配布・容量保証、成果計測、追加機能は今回対象外。別依頼時に再検討する。
<!-- DATA_accdd31a_END -->

## Summary

**推奨:** 既存 CLI の選択後・形式分岐前だけで表示用の列を決める。aggregator と formatter の公開契約を変えない。設計の逐語根拠は「CLI はその選択済みペア列に対し、形式分岐より前の一か所だけで表示順を決める」「新モジュール・葉間依存を作らない」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:44-50]

割合機能の導入後なので、CONTEXT の合成呼出しをコードへそのまま戻してはいけない。現行は「counts = count_words(iter_tokens(text))」「total_count = total_words(counts) if args.percent else None」「pairs = top_words(counts, args.top)」である。この単一 counts と全件分母を保存し、選択済み pairs の表示順だけを追加対象にする。[VERIFIED: wordfreq/__main__.py:35-39]

実測ベースラインは「127 passed in 5.11s」。研究中に製品コード・試験・依存宣言を変更していない。scratch の in-memory parser probe で重複・省略形・等号・help とエラー優先順、および既存 formatter に並べ替え済み列を渡せることを確認した。これは製品への sort 実装完了ではない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:11-24]

**Confidence: LOW（取得 provider に対する seam の保守的分類）**。実際に使った webfetch は「"confidence": "LOW"」、計画されたが利用不能の jina は「"confidence": "MEDIUM"」。後者へ結果を付け替えない。ソース自体は公式文書と現行定義の実読であり、未確認の設計判断を推奨しているわけではない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:9-14]

## Architectural Responsibility Map

| Capability | Primary owner | Secondary | 境界と根拠 |
|---|---|---|---|
| 引数・help・終了 | CLI / build_parser・main | argparse | 「build_parser」「main」「choices=["count", "word"]」「default="count"」[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:60-64] |
| 計数・全件総数・頻度上位選択 | aggregator | CLI が同一 counts を共有 | 「return sum(counts.values())」「return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]」[VERIFIED: wordfreq/aggregator.py:11-18] |
| 選択済み結果の表示順 | CLI | 両 formatter に同じ列 | 「選択用 API に表示順を渡さず、formatter にも sort 引数を追加しない」[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:48-50] |
| 文字列化・割合の丸め | formatters | CLI が total_count を別渡し | 「total_count: int | None = None」「q, r = divmod(count * 10000, total_count)」[VERIFIED: wordfreq/formatters.py:5-29] |
| 入力・casefold | sources・tokenizer | CLI のエラー処理 | 「encoding="utf-8"」「except (OSError, UnicodeDecodeError)」「token.casefold()」[VERIFIED: wordfreq/sources.py:17-22] [VERIFIED: wordfreq/tokenizer.py:14-18] |

## Project Constraints

追加 project 指令は discovery で見つからなかった。実測は「ABSENT HERMES.md; ABSENT CLAUDE.md; ABSENT .hermes/HERMES.md; ABSENT .hermes/skills; ABSENT .agents/skills」、agent-skills query は「stdout empty, success」。存在しない指令を補わない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:7-8]

設定の逐語値は「"commit_docs": true」「"branching_strategy": "none"」「"nyquist_validation": true」「"security_enforcement": true」「"security_asvs_level": 1」「"security_block_on": "high"」「"agent_skills": {}」「"claude_md_path": "./.hermes/HERMES.md"」。研究のみ commit 対象とし、branch 変更・公開はしない。[VERIFIED: .planning/config.json:3-14] [VERIFIED: .planning/config.json:21-25] [VERIFIED: .planning/config.json:50-52] [VERIFIED: .planning/config.json:65-66]

graphify status は「"disabled": true」。graph の存在・鮮度は返らなかったため、存在しないとは断定せず、graph 文脈は利用しない。機能を有効化する変更もしない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:6-6]

## Phase Requirements

要求IDの逐語定義: [VERIFIED: .planning/REQUIREMENTS.md:10-14]

<!-- DATA_4f407255_START -->
```text
- [ ] **REQ-05**: r-eb5d076e/FR-101（_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md）
- [ ] **REQ-06**: r-eb5d076e/FR-102（_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md）
- [ ] **REQ-07**: r-eb5d076e/FR-103（_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md）
- [ ] **REQ-08**: r-eb5d076e/FR-104（_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md）
- [ ] **REQ-09**: r-eb5d076e/FR-105（_bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md）
```
<!-- DATA_4f407255_END -->

| ID | 要求 | 調査による支援 |
|---|---|---|
| REQ-05 | 省略/count の従来互換 | 現行順位キーと出力の完全一致を回帰対象へ |
| REQ-06 | 選択済み語の単語順 | CLI のみで順序決定、非ASCII・両形式・空・入力失敗 |
| REQ-07 | top による上位選択後に表示順 | 同頻度境界・既定件数・全語数超過、全件分母の保存 |
| REQ-08 | help | 意味・既定・選択後・Unicode・非ロケールを説明 |
| REQ-09 | argparse の引数エラー | choices、通常 store、help/型/範囲の優先順 |

要求内容の逐語根拠: 「従来の順序で結果を受け取れる」「上位選択された語と回数の組が単語の昇順で出る」「選ばれる語とその回数は変わらない」「Unicode 符号位置の昇順でロケール照合ではない」「終了コード 2」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/prd/prd-r-eb5d076e.md:57-61]

## Standard Stack

| 要素 | 版/宣言 | 用途・扱い |
|---|---|---|
| Python | 実測「Python 3.14.9」 | 現環境の観測値のみ。対応下限の新判断ではない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:3-3] |
| argparse / sorted / collections.Counter / json | Python 標準ライブラリ | argparse の choices/default/store と builtin の文字列比較を使う。[CITED: https://docs.python.org/3.14/library/argparse.html] [CITED: https://docs.python.org/3.14/reference/expressions.html#value-comparisons] |
| wordfreq | 「version = "0.1.0"」「dependencies = []」 | 既存製品のまま。[VERIFIED: pyproject.toml:5-8] |
| pytest | 実測「pytest 9.2.0」、宣言「dev = ["pytest"]」 | 既存開発環境を使う。版固定・install 不要。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:4-4] [VERIFIED: pyproject.toml:10-11] |
| setuptools | 「requires = ["setuptools>=61"]」「build-backend = "setuptools.build_meta"」 | 既存宣言は変更しない。[VERIFIED: pyproject.toml:1-3] |

外部 package の追加・採用判断はないため registry/package-legitimacy gate は非適用。lockfile・新モジュールも作らない。根拠「依存・ビルド宣言を変更しない」「新モジュール・葉間依存を作らない」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:48-68]

## Architecture Patterns

### Data flow

```text
CLI 引数 → argparse
  ├─ help / 型・choices エラー → 終了（入力なし）
  └─ 解析成功 → top 範囲検査 → ローカル入力
       ├─ 取得/復号失敗 → CLI stderr / 失敗終了
       └─ tokenize + casefold → 同一 counts
             ├─ percent 時だけ全件 total_count ───────────┐
             └─ 頻度上位 pairs → CLI 表示順 → formatter ←┘
                                      text / JSON → stdout
```

既存順の逐語根拠は「args = parser.parse_args(argv)」「if args.top < 1:」「text = FileSource(args.filename).read_text()」「pairs = top_words(counts, args.top)」「formatter = format_json if args.format == "json" else format_text」。追加順序の位置だけは承認済み設計に従う。[VERIFIED: wordfreq/__main__.py:25-40] [VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:48-64]

### 同一 counts と表示用列を分ける

割合分母は「上位への絞込みで分母を変えない」。親 AD-5 の「一度計数した同一 counts から総数と上位 pairs を得て、その間 counts を変更しない」を維持する。sort は分母にも丸めにも関与させない。[VERIFIED: _bmad-output/product/prd/prd-product.md:71-74] [VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:65-75]

実測例は、選択「[('zebra', 3), ('beta', 2)]」→表示「[('beta', 2), ('zebra', 3)]」、全件「total= 6」、text「'2\tbeta\t33.33%\n3\tzebra\t50.00%\n'」。表示合計を分母にした割合へ変わらないことを、後続の CLI 試験で確認する。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:15-17]

### 非ロケールの語順

公式定義は「Strings ... compare lexicographically using the numerical Unicode code points」。文字列キーで比較し、casefold は既存 tokenizer にだけ任せる。[CITED: https://docs.python.org/3.14/reference/expressions.html#value-comparisons] 既存正規化の逐語実装は「return (token.casefold() for token in tokenizer(text))」。[VERIFIED: wordfreq/tokenizer.py:14-18]

## Don't Hand-Roll

| 問題 | 作らないもの | 採用するもの・根拠 |
|---|---|---|
| sort 値・重複・省略形・help | argv 先読み、独自 Action、エラー集約 | 通常 argparse。逐語指定「choices=["count", "word"]」「default="count"」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:64-64] |
| 上位選択 | 単語順で全件を絞る別ルート、heap 選択への置換 | 既存「sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]」。[VERIFIED: wordfreq/aggregator.py:16-18] |
| JSON/割合 | JSON 手組み、float による割合再計算 | 既存「json.dumps(items, ensure_ascii=True) + "\n"」および整数 helper を維持。[VERIFIED: wordfreq/formatters.py:5-29] |
| 照合順 | locale、NFC、逆順 | 追加禁止の逐語契約「ロケール照合、追加の Unicode 正規化、逆順を適用してはならない」。[VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:18-19] |

## Common Pitfalls

- **並べ替えが先で選択集合が変わる:** 防止 oracle は「(beta,2),(zebra,3)」「alpha は選ばない」、同頻度境界は「(alpha,1),(zebra,2)」「beta は選ばない」。両形式で選択集合と順序を別々に assert する。[VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:36-44]
- **CONTEXT の合成式へ巻き戻して割合機能を落とす:** 実コードの「total_count = total_words(counts) if args.percent else None」と「formatter(pairs, total_count=total_count) if args.percent else formatter(pairs)」を保つ。[VERIFIED: wordfreq/__main__.py:35-39]
- **formatter が勝手に頻度順へ戻す:** 現行試験は「# Deliberately not frequency-sorted.」「assert [(item["word"], item["count"]) for item in items] == original」を持つ。CLI の新機能を formatter の責務へ移さない。[VERIFIED: tests/test_formatters.py:48-64]
- **help を後処理にしてエラー優先順を固定化:** 仕様の「--help --sort bad」は成功、「--sort bad --help」は不正値。sort と整数でない top は到達順、top の範囲検査は parse 成功後。実測も一致する。[VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:140-158] [VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:22-24]
- **help の折返しや % を壊す:** 現行は「help_text = " ".join(result.stdout.split())」で説明を検証し、「assert help_text.count("%") == 2」を要求する。新 sort 説明のために既存 percent help を書き換えない。argparse help 内の literal % は %% へ escape する。[VERIFIED: tests/test_cli.py:81-95] [CITED: https://docs.python.org/3.14/library/argparse.html#help]
- **空で割合計算を呼ぶ:** 現行試験の「{"total_count": 0}」「helper.assert_not_called()」を維持する。[VERIFIED: tests/test_formatters.py:74-90]
- **新要件を既存試験の緑だけで受入済みとする:** ベースラインは新 sort をまだ持たず、現 parser の定義は「--top」「--format」「--percent」。後続で新しい失敗試験が必要。[VERIFIED: wordfreq/__main__.py:11-22]

## Code Examples

以下は採用済み契約の局所 pattern のみ。製品への完全実装・新 API ではない。

### 標準 store と choices

逐語の採用済み値「--sort」「choices=["count", "word"]」「default="count"」を使う。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:64-64] store は argparse の既定 action。[CITED: https://docs.python.org/3.14/library/argparse.html#action]

```python
parser.add_argument("--sort", choices=["count", "word"], default="count")
```

この一行だけでは説明要件を満たさない。help の逐語契約「既定値 `count`」「10件」「上位選択後」「ロケール照合ではない」を後続で満たすこと。[VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:83-89]

### 既存選択キーの再利用と語キー

既存定義の逐語コードを示す。語がペア先頭なので、同じ語キー部分を選択済み列に適用するのが責務境界に合う（採用済み設計からの推奨）。[VERIFIED: wordfreq/aggregator.py:16-18]

<!-- DATA_19710799_START -->
```python
return sorted(counts.items(), key=lambda wc: (-wc[1], wc[0]))[:n]
```
<!-- DATA_19710799_END -->

ここを変更したり、表示用に全 counts を並べ替え直したりしない。表示側の語キーは既存の「wc[0]」を利用でき、選択済みペアのみを新しい列へする契約である。[VERIFIED: wordfreq/aggregator.py:18-18] [VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:48-48]

### 入力を読まない検証 pattern

既存の逐語 pattern。sort の無効値や help 優先順にもこの monkeypatch/assert pattern を流用する推奨であり、追加済みの試験ではない。[VERIFIED: tests/test_cli.py:120-129]

<!-- DATA_48b5b841_START -->
```python
read = Mock(side_effect=AssertionError("input must not be read"))
monkeypatch.setattr(FileSource, "read_text", read)
with pytest.raises(SystemExit) as exit_info:
    main(list(options))
assert exit_info.value.code == code
read.assert_not_called()
```
<!-- DATA_48b5b841_END -->

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | 実測「pytest 9.2.0」[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:4-4] |
| Config | 既存 pyproject の「dev = ["pytest"]」。新 config/依存導入は不要。既存 CLI helper は「cwd=ROOT, capture_output=True, text=True, timeout=10」。[VERIFIED: pyproject.toml:10-14] [VERIFIED: tests/test_cli.py:15-19] |
| Quick command（推奨） | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-research" tests/test_cli.py tests/test_aggregator.py tests/test_formatters.py -q` |
| Full command（実行済み） | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider --basetemp="$TMPDIR/r-eb5d076e-research" -q` |
| Baseline | 「127 passed in 5.11s」。本環境での結果のみ、将来の実行時間保証ではない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:11-12] |

quick/full は同じ basetemp を削除し得るため同時に走らせず、親と共有するときも実行を直列化する（運用上の推奨）。新しい sort 試験名は未定義なので、存在しない node ID を実在として記載しない。

### Phase Requirements → Test Map

下表の追加項目は試験設計への推奨であって、作成済みではない。列内の automated command は上の Quick command を共通利用する。

| Req | Behavior / type | 既存の根拠 | 追加すべき coverage | Automated command |
|---|---|---|---|---|
| REQ-05 | CLI integration / byte compatibility | 「test_default_text_normalizes_sorts_and_limits_to_ten」「test_json_is_machine_readable_in_frequency_then_word_order」[VERIFIED: tests/test_cli.py:224-262] | 省略/count と従来 oracle の両形式一致、percent有無 | Quick command |
| REQ-06 | CLI integration / ordering | 「test_percent_compatibility_matrix」「test_percent_input_errors」[VERIFIED: tests/test_cli.py:140-193] | 単語順、非ASCII、空、欠落ファイル・不正UTF-8、percent相互作用 | Quick command |
| REQ-07 | CLI integration / boundary | 「test_total_words_nonmutating_full_count」「test_top_words_sorts_frequency_then_word」[VERIFIED: tests/test_aggregator.py:7-16] [VERIFIED: tests/test_aggregator.py:39-45] | 低頻度語除外、同頻度境界、既定10件、top過大、分母不変 | Quick command |
| REQ-08 | CLI help / no-read unit | 「test_percent_help_contract」「test_percent_invalid_before_read」[VERIFIED: tests/test_cli.py:81-95] [VERIFIED: tests/test_cli.py:120-137] | 説明要素・入力なしhelp・優先順、既存説明保持 | Quick command |
| REQ-09 | parser unit + CLI integration | 「test_percent_existing_argument_diagnostics」[VERIFIED: tests/test_cli.py:196-221] | 不正値・大小文字・欠落・消費・重複・等号・省略形・優先順、read未呼出し | Quick command |

### 全 Scenario の追跡観点

以下の文字列は canonical spec の Scenario 見出しの逐語転記。各行を後続の試験へ対応させ、text/JSON が関わる正常系・入力失敗は両形式を確認する。

| Scenario（原文） | Req | coverage 群 |
|---|---|---|
| 既定値と明示 count の一致 | REQ-05 | 互換 |
| 選択済みの語を昇順表示 | REQ-06 | 語順 |
| 非 ASCII 文字も符号位置順に並ぶ | REQ-06 | 語順 |
| 辞書順で早い低頻度語は選ばない | REQ-07 | 境界 |
| 選択境界の同頻度を従来どおり解決 | REQ-07 | 境界 |
| 既定10件を選んでから並べ替える | REQ-06/07 | 境界 |
| 件数が全語数より多い | REQ-07 | 境界 |
| テキストと JSON で同じ語と順序を得る | REQ-05/06/07 | 書式 |
| 空結果の互換性 | REQ-05/06 | 空 |
| 単語順で存在しないファイルを指定 | REQ-06 | 入力失敗 |
| 単語順で UTF-8 復号に失敗 | REQ-06 | 入力失敗 |
| ヘルプだけで順序と選択を区別できる | REQ-08 | help |
| 不正値を入力取得前に拒否 | REQ-09 | 引数 |
| 値の欠落 | REQ-09 | 引数 |
| ファイル名を sort の値として消費 | REQ-09 | 引数 |
| 許容値と同名のファイル名を消費 | REQ-09 | 引数 |
| 最後の有効な値を採用 | REQ-05/06/09 | 引数 |
| 後続の有効値で不正値を隠さない | REQ-09 | 引数 |
| 等号形式の有効値 | REQ-05/06/09 | 表記 |
| 等号形式の空値 | REQ-09 | 表記 |
| 一意な省略形 | REQ-06/09 | 表記 |
| ヘルプが不正な sort より先 | REQ-08/09 | 優先 |
| 不正な sort がヘルプより先 | REQ-08/09 | 優先 |
| 不正な sort と1未満の top | REQ-09 | 優先 |
| 不正な sort と整数でない top | REQ-09 | 優先 |

見出し・値の正は [VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:13-89] [VERIFIED: openspec/changes/r-eb5d076e/specs/result-ordering/spec.md:95-158]。同一 Scenario 内の「--sort name」「--sort COUNT」、両方向の重複・top/error の引数順も片方で代替しない。

### Sampling Rate

- 各 task commit: 上記 Quick command を推奨。
- 各 wave 完了・Phase gate: Full command を推奨。
- 新しい振る舞いは失敗する受入試験を先に確認し、その後の実装で green を確認する。逐語拘束は「試験を先に失敗させてから実装する計画とする」。[VERIFIED: .planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-CONTEXT.md:30-30]

### Wave 0 Gaps

- **追加が必要:** sort 専用の上記 coverage と CLI の percent × sort × format 相互作用。既存 parser はまだ「--sort」を定義しないため、新機能の受入は未検証。[VERIFIED: wordfreq/__main__.py:11-22]
- **追加不要:** framework install、新 test config、新 fixture 基盤。既存 helper「run_cli」、monkeypatch、tmp_path を流用できる。[VERIFIED: tests/test_cli.py:15-19] [VERIFIED: tests/test_cli.py:120-129] [VERIFIED: tests/test_cli.py:224-230]
- 英語 help の明瞭性は機械検査の代替にならない。既存親契約は「英語helpの明瞭性は既存の人の受入待ち」。研究段階で人の受入を代行しない。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:125-138]

## Security Domain

設定は「"security_asvs_level": 1」「"security_block_on": "high"」。本変更の review では high 所見を解消せずに通過させない。[VERIFIED: .planning/config.json:50-52]

**版の注意:** 最新公式案内は「ASVS 5.0.0」「Published 30 May 2025」で、対象を web applications / web services とする。以下の V2/V3/V4/V5/V6 は agent template と対応する **4.0.3 のカテゴリ表記**であり、5.0 の番号と混ぜない。ASVS の全面適合や認証取得の主張ではなく、ローカル CLI に関わる統制を選別する。[CITED: https://owasp.org/www-project-application-security-verification-standard/] [CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x13-V5-Validation-Sanitization-Encoding.md]

| Category（4.0.3 用語） | 適用 | 理由・標準 control |
|---|---|---|
| V5 Input Validation / Output Encoding | 適用 | allow-list を argparse choices へ委譲。型/範囲検査後に read、JSON は既存 json.dumps。sort の不正値を文字列実行しない。公式 V5 は allow-list/strong typing/context encoding を説明する。[CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x13-V5-Validation-Sanitization-Encoding.md] |
| V2 Authentication | 非適用 | 独自認証を追加しない。親の逐語制約「実行ユーザーの OS 権限に従い、独自の認証・認可基盤を追加しない」。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:59-63] |
| V3 Session Management | 非適用 | 「ローカルの単一同期プロセス」「一回の呼出しに限る」。web session は追加対象外。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:63-63] |
| V4 Access Control | 変更非適用 | 既存の OS ファイル権限を維持。アプリ独自の権限系を作らない。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:63-63] |
| V6 Cryptography | 非適用 | 「永続 DB・共有キャッシュ・ネットワーク・外部 provider を導入しない」。暗号や秘密を扱う追加経路なし。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:63-63] |

| Threat / STRIDE 観点（review用） | 推奨 mitigation / validation |
|---|---|
| 不正 CLI 値の受理・早すぎる read / Tampering | choices と型/範囲の標準検証、read 未呼出し assert。逐語 pattern「read.assert_not_called()」。[VERIFIED: tests/test_cli.py:120-129] |
| 失敗時の正常結果混入 / Information disclosure・Integrity | 入力失敗は stdout 空、stderr/終了1。既存「except InputError」「sys.exit(1)」を保存。[VERIFIED: wordfreq/__main__.py:30-34] |
| JSON 手組みによるエスケープ破壊 / Tampering | 既存「json.dumps(items, ensure_ascii=True) + "\n"」維持。[VERIFIED: wordfreq/formatters.py:23-29] |
| 新たな保存・通信・shell 実行境界 / Elevation・Disclosure | 追加しない。境界は「入力読取りのみ、永続化・ネットワークなし」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:37-40] |

DoS/容量の新保証やテキスト形式の全面的 sanitization は今回導入しない。親は「大容量・ストリーミング・メモリ上限の保証はしない」。現行機能から別の非機能保証を推測しない。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:108-108]

## Assumptions Log

| ID | 未確認事項 / 仮定 | リスク・扱い |
|---|---|---|
| A1 | [ASSUMED] 他の Python/OS でも同一の help/診断表示となること | 現環境以外は未検証。pyproject のメタデータ欠落からサポート範囲を推測しない。新しい環境保証を置かない。 |
| A2 | [ASSUMED] 提案する quick subset が将来の追加ケース込みでも短時間で終わること | baseline full は実測したが将来の時間を保証しない。計画時に再実行。 |
| A3 | [ASSUMED] disabled graph の下に既存 graph があるか | status は存在を返していない。graph に依存しないので blocking ではない。 |

設計の locked decisions を新仮定や再質問に戻さない。上記は未確認の互換性・運用情報であり、実装の必須選択ではない。

## Open Questions

- **設計を止める新たな問い:** 発見なし。親入力順との差分は feature の「承認済みの限定改訂」で閉じており、再承認を要求しない。根拠「Q-1 は依頼者の明示回答で解決済み」「以後の別機能へ一般化しない」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:29-29] [VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:100-102]
- **引継ぎ事項:** STATE は「current_phase: 01」「total_phases: 1」「All phases complete」だが ROADMAP は Phase 2 に「REQ-05, REQ-06, REQ-07, REQ-08, REQ-09」「Depends on: Phase 1」を持つ。古い STATE の表示を根拠に Phase 2 を除外しない。研究責務では STATE を修正しない。[VERIFIED: .planning/STATE.md:3-13] [VERIFIED: .planning/STATE.md:24-26] [VERIFIED: .planning/ROADMAP.md:30-35]
- **人の確認:** 既存 help 明瞭性の UAT は残るが、新規の設計質問 gate には到達していない。機械試験成功を人の承認に置き換えない。[VERIFIED: _bmad-output/product/prd/prd-product.md:98-98]

## Sources

### Repository source-of-truth（すべて今回 read_file で実読）

- CONTEXT の逐語決定・参照一覧 [VERIFIED: .planning/phases/02-r-eb5d076e-wordfreq-sort-count-word-2-top-arg/02-CONTEXT.md:14-63]
- 集約入力 PRD/仕様/設計。「## openspec/changes/r-eb5d076e/specs/result-ordering/spec.md」「## _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md」。[VERIFIED: .planning/argonauts/r-eb5d076e-prd.md:100-100] [VERIFIED: .planning/argonauts/r-eb5d076e-prd.md:261-261]
- feature PRD、canonical spec、feature architecture、親 PRD/architecture、requirements/roadmap/state/config は本文の個別行引用を参照。
- 現行 CLI/aggregator/formatters/sources/tokenizer、および CLI/aggregator/formatter 試験は本文の個別行引用を参照。
- scratch 実測記録は一時資料。後続の根拠は repository 定義と再実行を優先する。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:1-28]

### Official documentation（fetch 実施、seam confidence LOW）

- argparse: store、choices、default、help、error、abbreviation。[CITED: https://docs.python.org/3.14/library/argparse.html]
- str 比較: Unicode code points。[CITED: https://docs.python.org/3.14/reference/expressions.html#value-comparisons]
- ASVS 最新版と対象範囲。[CITED: https://owasp.org/www-project-application-security-verification-standard/]
- template の V5 用語と input/output controls の版付き出典。[CITED: https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x13-V5-Validation-Sanitization-Encoding.md]

## Metadata

- **Research date:** 実測「2026-12-05」。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:5-5]
- **Domain:** 既存標準ライブラリ CLI の表示順追加。根拠「上位選択後の表示順」。[VERIFIED: _bmad-output/initiative-r-eb5d076e/architecture-r-eb5d076e/architecture-r-eb5d076e.md:7-7]
- **Confidence breakdown:** stack / architecture / pitfalls の取得 provider tier は **LOW**。query の実測「"confidence": "LOW"」に従う。ローカル契約の discrete values は本セッションの実読・逐語引用で確認済み、argparse 境界は scratch probe で cross-check 済み。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:13-24]
- **Provider deviations:** research-plan は jina を指定したが tool discovery で利用不能。ctx7 も利用不能。web_extract と標準ライブラリ urllib の公式 URL fetch に fallback。部分 extract の不足と -c の安全 hook block は scratch script の実行で解消した。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:9-10] [VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:25-27]
- **Cache:** research-plan の各 key に、actual provider=webfetch、source=curated、confidence=LOW と fallback 理由を付け research-store put で digest 保存。新しい製品永続化機能ではなく調査 cache のみ。
- **Validity:** source/親契約/実行環境が変わったら再確認する推奨。固定的な対応版や性能保証を付加しない。公式ページの「Python 3.14.10 documentation」と実測「Python 3.14.9」を同一版とは扱わない。[VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:3-3] [VERIFIED: /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r-eb5d076e-research-evidence.md:25-25]
