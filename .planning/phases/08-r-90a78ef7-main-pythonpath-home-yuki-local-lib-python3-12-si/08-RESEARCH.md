# Phase 08: CLI試験のPython 3.12・3.14互換性 — Research

<user_constraints>
## User Constraints (from CONTEXT.md)

出典: `08-CONTEXT.md:14-39,78-80`。以下は原文引用。DATA_acf20cea_START

## Implementation Decisions

### 変更権限（RULE-201、RULE-202、AD-201）
- D-01: コード差分は tests/test_cli.py の test_exclude_legacy_parser_boundaries 内の --min-length の値 -1_0 を -10 にする変更と、test_exclude_parser_mutations のtarget対応表の runtime-exclusion を test_exclude_parser_tracer から test_exclude_parser に変える1行だけとする。
- D-02: global-negative → test_exclude_legacy_parser_boundaries、help-hyphens → test_exclude_help を保持する。検出先・tracer・変異注入・証拠検査・他試験・wordfreq/・依存宣言は変更しない。試験削除・skip・期待弱化・版別製品分岐は禁止。

### 境界4条件（REQ-17、FR-201、AD-202）
- D-03: 除外なし、--exclude absent、--e absent、--ex absent の4条件で --min-length -10 が整数変換後に --min-length must be >= 1 を示し、終了2、stdout空、入力未読となる既存アサーションを保つ。値欠落や整数変換失敗を代用しない。
- D-04: --top -５ の行は、--top must be >= 1、終了2、stdout空、入力未読を保つ。--t 1 --f json と入力 a a b の出力 [{"word": "a", "count": 2}]＋末尾改行・stderr空を保持し、引数終端 -- 後の -filename をファイル名として解析し、内容 pear から 1\tpear\n を出す検査を保持する。

### 変異の検出（REQ-18、FR-202、AD-203）
- D-05: runtime-exclusion の if False 変異を test_exclude_parser で検出する。両版の fault.xml の失敗testcase名を試験コード外で列挙し、test_exclude_parser[-\uff15-space---exclude]、test_exclude_parser[-\uff15-space---e]、test_exclude_parser[-\uff15-space---ex] の3件すべてを照合する。別値の失敗だけでは合格にしない。
- D-06: global-negative のASCII限定正規表現への変異を、既存 --top -５ の下限診断不一致のAssertionErrorで両版とも検出し、fault.xml の失敗testcase名と失敗内容を試験外の記録で照合する。
- D-07: 親と同じ sys.executable による既存子プロセス実行、変異時の終了1・JUnit failureあり/errorなし・AssertionError、復元後の終了0/failureなしを維持する。pytest不在・起動失敗・JUnit errorを変異検出成功にしない。

### 版別の受入証拠（SM-201、SM-202、AD-204）
- D-08: 変更前に同じ作業場所で各Python版の全試験失敗一覧を基準採取し、変更後は同じ版別条件で対象6件と全試験を実行する。対象は境界 exclusion0〜exclusion3 と変異 wave_terminal-runtime-exclusion・wave_terminal-global-negative。両版の対象6件合格、全試験の前後失敗集合差で新規失敗なしを確認し、既存失敗は別記する。
- D-09: 3.12は PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q。3.14は /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3 -m pytest -q を使う。実行ファイルとPython/pytestの存在・版を再確認し、pytestのない別Pythonを代用しない。
- D-10: 実行ファイル・Python/pytest版・cwd・環境・コマンド・終了コード・ログ・JUnit照合を版別に関連付ける。差分でD-01〜02を確認する。一時コピー・JUnit原本・試行scriptはHermes Scratch、または未追跡 .planning/tmp/ に置きコミットしない。

### 継承と非対象
- D-11: 親AD-1〜AD-10と既存製品PRD RULE-1〜RULE-7を再定義せず保持する。集計・並び順・割合・除外・公開API・製品引数解析を変えない。先行工程の人確認待ちと既存文書差は解消済みにしない。
- D-12: 新オプション・新依存・他Python版保証・CI基盤・性能保証・DB・外部サービスを追加しない。修正後はPRD再照合と実行結果・学びの引継ぎを計画するが、要求文書や製品の差分範囲を緩めない。

### Claude's Discretion
- 局所作業の分割・順序と試験コード外の検証記録名。変更値・target・JUnit照合の意味・版別比較条件は変更不可。

## Deferred Ideas
他Python版・配布・CI基盤、既存文書差の解消、先行受入、性能・保存・認証・外部provider・新リリース単位は対象外。依頼者判断の未決事項はない。

DATA_acf20cea_END
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description（原文） | Research Support |
|---|---|---|
| REQ-17 | `r-90a78ef7/FR-201（_bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md）` | 整数変換前の分類と下限検査の区別、境界4条件、版別実測 |
| REQ-18 | `r-90a78ef7/FR-202（_bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md）` | 現行tracerの見逃し、既存検出先、変異時/復元時のJUnit証拠 |

[VERIFIED: .planning/REQUIREMENTS.md:26-27] 上表Descriptionは引用。FR本文は「既存の短縮形と負の値の境目を確かめる4件が両版で合格すること」「誤った修正を見つける能力を保った2件が両版で合格すること」。[VERIFIED: _bmad-output/initiative-r-90a78ef7/prd/prd-r-90a78ef7.md:57-61]
</phase_requirements>

## Summary

**推奨:** 固定済みの2か所だけを後続工程で変更し、既存の試験外証拠を両版で採取する。新しいparser・試験・依存は設計しない。「`--min-length` の値 `-1_0` を `-10` にする変更」と「`runtime-exclusion` 1行だけ」という権限を維持する。[VERIFIED: _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md:49-65]

変更前の全試験を同一worktreeで実行した結果、3.12は **6 failed, 3431 passed, 10 subtests passed**、3.14は **3437 passed, 10 subtests passed**。対象だけの再実行はそれぞれ **6 failed / 6 passed**。これは修正前の観測であり、変更後の受入成功ではない。[VERIFIED: E1/E2/E3/E4（実行ログ・JUnit、下記Evidence Ledger）] 特に3.14で現状合格しても、Unicode境界で変異を検出する条件は未達のままである。現行runtime変異の3.14側失敗は `test_exclude_parser_tracer[reject-scientific]` だけだった。[VERIFIED: E6]

`-10` は両実行環境で整数に変換され、製品の下限診断まで到達することを、ファイル読取りをMockで禁止して全4条件で実測した。全角負数も別の行で下限へ到達した。[VERIFIED: E5] 調査では試験・製品・依存・要求文書を変更していない。変更後のruntime検出先と復元GREENは未実行であり、後続で検証すべき事項である。[VERIFIED: E7; tests/test_cli.py:718-736]

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale / provenance |
|---|---|---|---|
| 負数形の分類→整数変換→下限検査 | ローカルCLI / 標準parser（変更禁止） | 入力取得 | `type=int`、`parser.error("--min-length must be >= 1")`、読取りはその後。[VERIFIED: wordfreq/__main__.py:66-91,109-120] |
| 境界入力の保守 | 既存試験 | 実CLI子プロセス | `test_exclude_legacy_parser_boundaries` の既存アサーションを利用。[VERIFIED: tests/test_cli.py:533-554] |
| 誤修正の検出 | 既存mutation harness / 隔離コピー | 既存検出先 | `repo = tmp_path / "product-copy"` を作り、子は `sys.executable`。[VERIFIED: tests/test_cli.py:699-725] |
| 合否・退行判定 | 試験コード外の版別検証記録 | JUnit・Git差分 | 「修正前後の全試験失敗一覧の集合差で新規失敗なし」。[VERIFIED: _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md:67-73] |

製品から試験への逆依存は追加しない。親の配線・純粋計算・ローカル同期の責務を維持する。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:61-83; _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md:73]

## Standard Stack

既存環境の観測値であり、最新版採用・対応版全体・パッケージ公開日を意味しない。インストール、レジストリ照会による更新選定、版固定の変更は不要・禁止。[VERIFIED: 08-CONTEXT.md:16-18,34-36; E5]

| Component | このセッションの版 | 用途 | 根拠 |
|---|---|---|---|
| Python / 標準argparse | `3.12.15` | 指定の旧版実行 | E5のsys.version・実行ファイル |
| pytest（3.12環境） | `9.0.3` | 親/子pytest | E5のimport結果 |
| Python / 標準argparse | `3.14.9` | 指定の新版実行 | E5のsys.version・実行ファイル |
| pytest（3.14環境） | `9.2.0` | 親/子pytest | E5のimport結果 |
| wordfreq | `version = "0.1.0"` | 現行ローカル製品 | [VERIFIED: pyproject.toml:5-11] |
| ElementTree / subprocess / Mock | 各Python標準ライブラリ | XML解析、隔離実行、入力未読検査 | `import xml.etree.ElementTree as ET`、`subprocess.run`、`from unittest.mock import Mock`。[VERIFIED: tests/test_cli.py:697,721-736,1666-1686] |

依存宣言の原文: `requires = ["setuptools>=61"]`、`build-backend = "setuptools.build_meta"`、`dependencies = []`、`dev = ["pytest"]`。[VERIFIED: pyproject.toml:1-11] Python対応メタデータの欠如から互換性を推論しない。互換性の主張は指定実行環境の観測に限る。[VERIFIED: E1-E5]

### Package Legitimacy Audit

新規外部パッケージ導入はなく、対象外。既存pytestをそのまま使う。正当性検査用のダウンロードや更新も追加しない。[VERIFIED: 08-CONTEXT.md:18,36]

## Architecture Patterns

### データフロー（既存経路）

```text
版別Python + argv
  → 標準argparseの候補分類 + 除外値だけの限定hook
  → 整数変換成功？ ─ No → stderr / exit 2（入力を読まない）
  → 下限を満たす？ ─ No → stderr / exit 2（入力を読まない）
  → ローカル入力読取り → 集計・選別・整形 → stdout / exit 0

既存mutation harness → Scratch内コピーに既存変異を注入
  → 同じPythonの検出先pytest → REDとfault.xmlを保存
  → コピーを復元 → 同じ検出先pytestでGREEN
試験外検証 → 版別fault.xmlの名前・失敗理由 + 全試験前後集合差
```

[VERIFIED: wordfreq/__main__.py:31-59,109-135; tests/test_cli.py:699-736] 上図は読み取った既存責務であり、製品経路を変更する提案ではない。

### 1. 分類・変換・業務下限を混同しない

実装は `"--min-length", type=int` の解析後、`if args.min_length < 1:` → `parser.error("--min-length must be >= 1")` → 入力読取りの順。[VERIFIED: wordfreq/__main__.py:88-91,109-120] 値がオプション扱いされて欠落すると下限検査に到達しない。下記の実測がこの区別を確認した。[VERIFIED: E5]

| 入力 | 3.12標準parser | 3.14標準parser | 現行製品の観測 |
|---|---|---|---|
| `-1_0` | 終了2 / `expected one argument` | 整数 `-10` | 3.12は欠落、3.14は下限違反 |
| `-10` | 整数 `-10` | 整数 `-10` | 両版の全4条件で終了2・stdout空・下限診断・read_calls=0 |
| `-５` | 整数 `-5` | 整数 `-5` | topの全4条件で終了2・stdout空・下限診断・read_calls=0 |
| `-1e3` | `expected one argument` | `invalid int value: '-1e3'` | 下限検査の代用不可（比較probeのみ、変更候補ではない） |

[VERIFIED: E5（両版probe.log:3-18）] これらの試験入力の原文は `("--min-length", "-1_0", "--min-length must be >= 1")`、`("--top", "-５", "--top must be >= 1")`。[VERIFIED: tests/test_cli.py:542-544] 固定後の値は `--min-length -10`。[VERIFIED: openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:16-18]

実行環境の標準ライブラリ自体も開いて照合した。引用: DATA_2428de78_START

```python
# /usr/lib64/python3.12/argparse.py:1412-1413
self._negative_number_matcher = _re.compile(r'^-\d+$|^-\d*\.\d+$')
# /home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/lib/python3.14/argparse.py:1464-1465
self._negative_number_matcher = _re.compile(r'-\.?\d')
```

DATA_2428de78_END

[VERIFIED: 上記各stdlibファイルの行範囲] 両版ともそのmatcherの `.match(arg_string)` が分類に使われる。[VERIFIED: /usr/lib64/python3.12/argparse.py:2351-2356; /home/Yuki/.hermes/tools/python-3.14.9+20261021-linux-x64/lib/python3.14/argparse.py:2465-2470] この内部APIを製品で新たに修正しない。公式文書は負数らしい値とオプションの曖昧さを説明するが、この実行版の細かな受理範囲は上記probeを根拠とする。[CITED: https://docs.python.org/3.12/library/argparse.html#arguments-containing; https://docs.python.org/3.14/library/argparse.html#arguments-containing]

### 2. 広域matcherではなく除外値だけの現行境界を観察する

現行hookは `if pending and arg_string.startswith("-") and (` のときだけASCII文法 `r"-(?:[0-9]+|[0-9]*\.[0-9]+)"` への全体一致を検査する。それ以外は標準分類を維持する。[VERIFIED: wordfreq/__main__.py:39-59] 正常検出先は `EXCLUDE_REJECTED_NEGATIVES = ("-word", "-1e3", "-1_000", "-0x5", "-inf", "-1.", "-５")` を持ち、空白区切りを既存の未読helperへ渡す。[VERIFIED: tests/test_cli.py:453-473] この検出先の全72ケースは両版の変更前full JUnitでfailure/errorなしだった。[VERIFIED: E6]

### 3. 既存の隔離RED→復元GREENをそのまま利用する

`fault.xml` の生成元は `shutil.copy2(report, tmp_path / "fault.xml")`。`result.xml` は復元実行で上書きされるので、変異の失敗理由は前者を読む。[VERIFIED: tests/test_cli.py:717-736] 外側テストの合格だけでは、要求されたUnicodeの失敗名照合の代わりにならない。[VERIFIED: openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:37-50]

## Don't Hand-Roll

| Problem | 作らない物 | 使う物 / provenance |
|---|---|---|
| Python版差の吸収 | parser修正、版別期待、数値の再選定 | 固定値のみ。原文 `--min-length -10`。[VERIFIED: openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:16-18,69] |
| 変異注入と復元 | 新しいmutation runner、検出先改造 | 既存 `test_exclude_parser_mutations`。[VERIFIED: tests/test_cli.py:693-736] |
| 入力未読判定 | 実入力を削除して副作用を推測 | 既存 `read.assert_not_called()`。[VERIFIED: tests/test_cli.py:1666-1686] |
| 証拠取得 | pytestプラグイン・JUnit writer追加 | 既存JUnit出力と標準ElementTree。[VERIFIED: tests/test_cli.py:697,721-736; CITED: https://docs.pytest.org/en/stable/how-to/output.html#creating-junitxml-format-files] |
| ローカル受入 | 新CI、配布変更、依存更新 | 指定2環境で前後比較。[VERIFIED: 08-CONTEXT.md:29-36] |

## Common Pitfalls

1. **3.14の現状合格を完了とする。** 変更前の対象は3.14で6 passedだが、runtime故障の失敗名は指数表記tracerだけ。指定された全角負数3件の証拠ではない。[VERIFIED: E4/E6; openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:45]
2. **境界値だけを直す。** 3.12ではruntime故障の検出先が変異中にも `2 passed`、外側が `assert 0 == 1` で失敗した。target行の変更も必要。[VERIFIED: E1の312-summary.json:64-69; tests/test_cli.py:718-727]
3. **global故障を検出したら十分とする。** 3.12は故障時にtopの全角境界でREDになる一方、復元後は旧最小長入力の欠落でREDのまま。外側は `tests/test_cli.py:735: AssertionError`。故障検出と復元成功は別条件。[VERIFIED: E1の312-baseline.log:530-549; E6]
4. **JUnitの番号ディレクトリを固定・重複集計する。** pytestの一時名の省略や `current` symlinkを観測した。実際のmutation・failure内容で対応付け、symlinkを別実行と数えない。外側のbasetempは版・全体/対象・前後ごとに分離する。[VERIFIED: E6; CITED: https://docs.pytest.org/en/stable/how-to/tmp_path.html]
5. **一つの終了コードをすべての意味に使う。** 既存の故障子は `fault.returncode == 1`、`failure` あり/`error` なし、全failureに `AssertionError`、復元は `restored.returncode == 0`。pytest不在やJUnit errorは成功扱い不可。[VERIFIED: tests/test_cli.py:727-736; openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:54,64-65]
6. **生ログをリポジトリや共有basetempへ置く。** 今回は全script・JUnit・ログをScratch内に分離した。`--basetemp` を既存証拠の親ディレクトリに向けない。必要な抜粋だけ検証記録に移す。[VERIFIED: E0; CITED: https://docs.pytest.org/en/stable/how-to/tmp_path.html; 08-CONTEXT.md:32]
7. **全試験の計数を読み違える。** コンソールの通常テストに加えsubtest分がJUnit testcase数に含まれ、今回のfull testsuiteは両版とも `tests="3447"`。failed集合はclassname/nameで別途抽出し、件数だけで比較しない。[VERIFIED: E1/E2のsummary.json:23-33; E6]
8. **既存受入待ちを消す。** STATEは `human_needed` や禁止条件の未検証を明記。Phase08の試験保守で解除しない。[VERIFIED: .planning/STATE.md:51-61; _bmad-output/product/prd/prd-product.md:110-122]

## Code Examples

以下は**現行ソースの原文抜粋**。適用用patchでも新規実装でもない。後続の変更許可は冒頭の固定2か所だけ。[VERIFIED: tests/test_cli.py:533-544,718-736]

DATA_a6c01f27_START

```python
# tests/test_cli.py:542-544 — 現状。値だけを固定仕様に従い後続で保守する
    for flag, value, diagnostic in (("--top", "-５", "--top must be >= 1"),
                                     ("--min-length", "-1_0", "--min-length must be >= 1")):
        assert_min_count_no_read([str(path), *exclusion, flag, value], 2, diagnostic, monkeypatch, capsys)

# tests/test_cli.py:718-723 — 現状のtarget対応表と実行方法
    target = {"runtime-exclusion": "test_exclude_parser_tracer",
              "global-negative": "test_exclude_legacy_parser_boundaries",
              "help-hyphens": "test_exclude_help"}[mutation]
    command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "-q",
               "--basetemp=" + str(tmp_path / "nested"), "--junitxml=" + str(report),
               "tests/test_cli.py::" + target]
```

DATA_a6c01f27_END

固定後の対応は原文「`runtime-exclusion` → `test_exclude_parser`」「`global-negative` → `test_exclude_legacy_parser_boundaries`」「`help-hyphens` → `test_exclude_help`」。[VERIFIED: _bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md:65] 抜粋内の他の値や子実行方法は変えない。

DATA_18991026_START

```python
# tests/test_cli.py:727-736 — 既存証拠の所有と復元
    assert fault.returncode == 1, fault.stdout + fault.stderr
    assert evidence.findall(".//failure") and not evidence.findall(".//error"), fault.stdout
    assert all("AssertionError" in (failure.text or "") for failure in evidence.findall(".//failure"))
    shutil.copy2(report, tmp_path / "fault.xml")
    (tmp_path / "fault.log").write_text(fault.stdout + fault.stderr, encoding="utf-8")
    path.write_text(original, encoding="utf-8")
    restored = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True, timeout=30)
    (tmp_path / "restored.log").write_text(restored.stdout + restored.stderr, encoding="utf-8")
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert not ET.parse(report).getroot().findall(".//failure")
```

DATA_18991026_END

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| — | 新しい依頼者判断を必要とする仮定なし。変更後の試験成功は未実測なので主張しない | 全体 | 後続で両版実行と証拠照合が必要 |

出典・実測と未実施事項を区別した。メタデータ欠如や訓練記憶を互換性の根拠にした `[ASSUMED]` 項目はない。seamのLOWという機械的評価と「未検証の推測」は同義にしていない（Metadata参照）。[VERIFIED: E1-E7; 本セッションclassify-confidence結果]

## Open Questions

- **依頼者への必須質問なし。** 原文「依頼者判断の未決事項はない。」[VERIFIED: 08-CONTEXT.md:80]
- **未実測の受入証拠:** target変更後のruntime故障で全角負数3件が両版とも失敗すること、変更後の復元GREEN・対象6件GREEN・全試験の新規失敗なし。これは選択待ちではなく、後続実装/検証の責務。調査中は変更を行わない。[VERIFIED: 08-CONTEXT.md:10,25-32; E7]
- **基準の鮮度:** 本調査の前提と同一でなくなった場合は実装直前に再採取する。STATEの先行完了表示だけでPhase08や人の受入を完了にしない。[VERIFIED: .planning/STATE.md:3-13,51-61; .planning/ROADMAP.md:94-102]

## Environment Availability

| Dependency | Required By | Available / version | Fallback |
|---|---|---|---|
| 指定Python3.12 + pytest | 両要求 | ✓ `3.12.15` / `9.0.3` | 指定PYTHONPATHが必要。別Pythonへ置換しない |
| 指定Python3.14 venv + pytest | 両要求 | ✓ `3.14.9` / `9.2.0` | 指定venv以外へ置換しない |
| Node | GSD公式seam | ✓ `v26.12.1` | 不要 |
| Git | 変更境界・research単体commit | ✓ `2.52.0` | branch/switch/pushしない |
| Context7 MCP / ctx7 CLI | 文書調査 | この実行環境では利用経路を発見できず、CLIもPATH上になし | websearch + 公式URLのweb_extractへ降下、インストールしない |

[VERIFIED: E5; 環境確認terminal・tool discovery結果] 必須実行環境の欠落なし。Context7はresearch-plan seamが指示したが、利用不可のため公式文書直接取得で補った。rootのHERMES.md、設定が指す `.hermes/HERMES.md`、project skillsディレクトリは今回見つからず、agent-skills queryも追加指定なしだった。これは互換性の根拠ではない。[VERIFIED: discovery terminal/read_file結果; .planning/config.json:65-66]

実行条件の正本の原文:

- `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3 -m pytest -q`
- `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3`

[VERIFIED: .planning/argonauts/r-90a78ef7-prd.md:98-100] 実行版と、取得した公式文書の表示版（3.12.16 / 3.14.10）は区別する。[CITED: https://docs.python.org/3.12/library/argparse.html; https://docs.python.org/3.14/library/argparse.html]

## Validation Architecture

有効設定は `"nyquist_validation": true`、`"security_enforcement": true`。[VERIFIED: .planning/config.json:21-25,50-52]

### Test Framework / command convention

- Framework: 上表の版別pytest。設定は既存 `pyproject.toml`、pytest専用設定は今回のファイル探索では発見しなかった。新設不要。[VERIFIED: pyproject.toml:1-14; search_files結果; E1/E2]
- 下記の `P312` / `P314` は説明用の呼出し記法。P312は正本のPYTHONPATH付き実行、P314は正本venvの実行とする。共通で `PYTHONDONTWRITEBYTECODE=1`、`TMPDIR` はHermes Scratch。`PYTEST_ADDOPTS` / `PYTEST_DISABLE_PLUGIN_AUTOLOAD` / `COLUMNS` / `NO_COLOR` は未設定、`TERM=dumb`、3.14の `PYTHONPATH` は未設定だった。環境の全秘密値は記録せず、これら関連条件だけを前後維持する。[VERIFIED: E5の両版probe.log:1]
- 共通pytest引数は `-m pytest -q -p no:cacheprovider --basetemp="$B" --junitxml="$J"`。B/JはScratch内の**版・前後・実行単位で異なる名前**を選び、同じbasetempを並行実行しない。既存子の `-p no:cacheprovider` / `--basetemp=` / `--junitxml=` と整合する。[VERIFIED: tests/test_cli.py:721-725; E0; CITED: https://docs.pytest.org/en/stable/how-to/tmp_path.html]
- Full suite command: 上記共通引数のみ。Quick command: 上記に次の3 node selectorを追加（境界関数は4件を展開する）。今回の実時間は3.12約4.53秒、3.14約3.99秒だった。[VERIFIED: E3/E4]

DATA_3ca09458_START

```text
tests/test_cli.py::test_exclude_legacy_parser_boundaries
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]
```

DATA_3ca09458_END

selectorの関数名・param値は原文 `def test_exclude_legacy_parser_boundaries`、`["runtime-exclusion", "global-negative", "help-hyphens"]`、`ids=lambda value: "wave_terminal-" + value`。[VERIFIED: tests/test_cli.py:533-534,693-695] 上記コマンドはE0のrunnerでそのまま実行済み。修正後成功を表す例ではない。

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated command（両版） | File Exists? |
|---|---|---|---|---|
| REQ-17 | 4条件の下限・省略形・引数終端・未読 | subprocess + in-process integration | 共通引数 + 境界関数selector | ✓ 原文と全アサーション [VERIFIED: tests/test_cli.py:533-554,1666-1686] |
| REQ-18 | runtime故障・復元 | 隔離mutation integration | 共通引数 + runtime selector | ✓ [VERIFIED: tests/test_cli.py:693-736] |
| REQ-18 | ASCII限定global故障・復元 | 隔離mutation integration | 共通引数 + global selector | ✓ 同上 |
| 両要求 / 退行 | 対象外に新規失敗なし | full regression + failure集合比較 | 共通引数の全試験、同一版の前後を比較 | ✓ [VERIFIED: openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:58-61] |
| REQ-18 / 証拠精度 | faultの失敗名・内容の照合 | 試験外XML解析 | 下記必須照合。テストコードには追加しない | ✓ fault生成済み [VERIFIED: tests/test_cli.py:730-736] |

### 変更前の実測基準

| 版 | Full結果 / exit / 実時間 | Target結果 / exit | 失敗集合 |
|---|---|---|---|
| 3.12 | `6 failed, 3431 passed, 10 subtests passed` / 1 / 140.59秒 | `6 failed` / 1 | 下記6件 |
| 3.14 | `3437 passed, 10 subtests passed` / 0 / 182.95秒 | `6 passed` / 0 | 空集合 |

[VERIFIED: E1-E4] Fullのerror/skippedは両版とも0。3.12の6件以外の既存失敗はこの実行ではなかった。これは将来の環境障害を免除する宣言ではない。[VERIFIED: E1/E2]

3.12のfull/target失敗集合（同一）: DATA_69c49eb6_START

```text
tests/test_cli.py::test_exclude_legacy_parser_boundaries[exclusion0]
tests/test_cli.py::test_exclude_legacy_parser_boundaries[exclusion1]
tests/test_cli.py::test_exclude_legacy_parser_boundaries[exclusion2]
tests/test_cli.py::test_exclude_legacy_parser_boundaries[exclusion3]
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]
```

DATA_69c49eb6_END

[VERIFIED: E1の312-baseline.log:543-549; E3; E6の集合解析] 後続は各版ごとに `post_failures - pre_failures` が空であることを検証する。名前だけでなくerror種別・新たなskipや期待弱化も差分で確認する。[VERIFIED: 08-CONTEXT.md:18,30; tests/test_cli.py:727-736]

### 必須JUnit照合（試験コード外）

runtimeの**変更後**faultから全失敗名を列挙し、次の原文3件が各版にすべて含まれることを確認する: `test_exclude_parser[-\uff15-space---exclude]`、`test_exclude_parser[-\uff15-space---e]`、`test_exclude_parser[-\uff15-space---ex]`。[VERIFIED: openspec/changes/r-90a78ef7/specs/cli-parser-test-compatibility/spec.md:41-45] XML parserが返すname属性と、Python/JSON表示の追加エスケープを混同しない。必要なら値のreprと元属性を併記する（検証記録の表現の提案）。

globalのfaultは両版とも境界 `exclusion0`〜`exclusion3` が失敗することを既に観測。各failureに以下の実出力がある。[VERIFIED: E6]

DATA_0878f068_START

```text
AssertionError: assert 'wordfreq: er... one argument' == 'wordfreq: er... must be >= 1'

  - wordfreq: error: --top must be >= 1
  + wordfreq: error: argument --top: expected one argument
```

DATA_0878f068_END

[VERIFIED: E6のglobal fault.xml解析] ただし3.12の復元成功は現状未達。runtimeの新targetでの上記3件はまだ実測していないため、調査結果から成功と認定しない。現行証拠と変更後の必要証拠を別欄に記録する。[VERIFIED: E1/E3/E6; tests/test_cli.py:718-736]

### Sampling Rate / Wave 0 Gaps

- 各変更確認では両版のQuick、最終gateでは両版のFull＋JUnit照合＋差分を使う。一般テンプレートの「full greenのみ」ではなく、固定条件の「対象6件GREEN、新規失敗なし、既存失敗別記」を適用する。[VERIFIED: 08-CONTEXT.md:30-32]
- 新しいテストファイル・fixture・依存の不足はない。試験外の版別記録とXML照合作業だけを後続で確保する。既存test/helperを増設・改造しない。[VERIFIED: tests/test_cli.py:533-554,693-736,1666-1686; 08-CONTEXT.md:17-18]
- Fullの並行実行でも2〜3分の所要を観測した。Quickの30秒以内とは分けて時間予算を確保する。子の既存 `timeout=30` は変更しない。[VERIFIED: E1-E4; tests/test_cli.py:725,733]

## Security Domain

本件はローカルCLI試験保守。新しいネットワーク・認証・永続DBを持ち込まない。ASVS分類は既存のV2〜V6表記による適用性整理であり、全ASVS認証・監査済みという主張ではない。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:79-83,163; 08-CONTEXT.md:36]

| ASVS Category | Applies | このphaseの既存control / provenance |
|---|---|---|
| V2 Authentication | 新設しない | ローカルOSユーザー権限の既存境界。[VERIFIED: _bmad-output/product/architecture-product/architecture-product.md:83] |
| V3 Session Management | 新設しない | 一呼出し内の状態のみ。[VERIFIED: 同上:79-83] |
| V4 Access Control | OS権限を継承 | 入力は読取りのみ、検証コピーはScratch。[VERIFIED: 同上:83; 08-CONTEXT.md:32] |
| V5 Input Validation | 該当 | 整数変換・下限・除外限定ASCII文法、未読検査を保持。[VERIFIED: wordfreq/__main__.py:39-59,109-120; tests/test_cli.py:1666-1686] |
| V6 Cryptography | 新設しない | 暗号・資格情報機能を追加しないローカル試験保守。[VERIFIED: 08-CONTEXT.md:34-36; _bmad-output/product/architecture-product/architecture-product.md:163] |

| Threat pattern | STRIDE | 維持する境界 |
|---|---|---|
| parser全体のASCII限定化でUnicode契約が退行 | Tampering | 全角top境界と既存global変異。[VERIFIED: tests/test_cli.py:542-544,709-711] |
| 起動失敗を変異検出成功と誤認 | Spoofing / Repudiation | 既存の終了・failure/error・AssertionError・復元証拠。[VERIFIED: tests/test_cli.py:727-736] |
| 一時ディレクトリ混用で証拠上書き | Tampering | 版別/前後別の専用basetemp、原本は非commit。[VERIFIED: 08-CONTEXT.md:32; CITED: https://docs.pytest.org/en/stable/how-to/tmp_path.html] |
| シェル文字列実行への拡張 | Tampering | 既存はargvリストの `subprocess.run(command, cwd=repo, env=env, ...)`。この境界を変更しない。[VERIFIED: tests/test_cli.py:721-725] |

外部文書は技術根拠として扱い、そこに記載された別製品導入やコマンドを無条件に実行しない。環境証拠は関連変数だけで、秘密情報の全env dumpを行わない（調査・検証運用上の指示）。

## Sources

### Evidence Ledger — このセッションの実測（原本はScratch、コミットしない）

共通ディレクトリ **E = `$TMPDIR/phase08-research-evidence`**。実際のTMPDIRは `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch`。Eの生成元は本セッションで作成し実行した `phase08-research-run.py` の `dest=scratch/'phase08-research-evidence'; dest.mkdir(exist_ok=True)`。この名前は新規の調査証拠名で、製品ファイル配置の主張ではない。[VERIFIED: E0; E5]

| ID | 原本 / 観測 |
|---|---|
| E0 | `$TMPDIR/phase08-research-run.py`、`phase08-probe.py`。前者が固定2環境を同じcwdで実行、コマンド/exit/時間をsummaryへ保存。後者はstdlibと現行mainのprobeのみ（ソース編集なし） |
| E1 | `E/312-baseline.log:543-549`、`E/312-full.xml`、`E/312-summary.json:10-78`。修正前full |
| E2 | `E/314-baseline.log:49`、`E/314-full.xml`、`E/314-summary.json:10-35`。修正前full |
| E3 | `E/312-target.log`、`E/312-target.xml`、`E/312-summary.json:80-152`。対象6件 |
| E4 | `E/314-target.log`、`E/314-target.xml`、`E/314-summary.json:37-65`。対象6件 |
| E5 | `E/312-probe.log:1-18`、`E/314-probe.log:1-18`。sys.executable、Python/pytest版・import元、cwd・環境・分類と未読probe |
| E6 | `$TMPDIR/phase08-evidence-inspect.py` の実行出力。E1〜E4の失敗集合を解析、fullの既存検出先72件を照合。`E/{312,314}-target-temp/test_exclude_parser_mutations_1/fault.xml` はglobal、`E/314-target-temp/test_exclude_parser_mutations_0/fault.xml` は旧runtime、3.12旧runtimeはfailureなしのresult.xmlのみ |
| E7 | 初期および試験後の `git status --short` と `git diff -- tests/test_cli.py wordfreq pyproject.toml`。製品/試験/依存diffなし。既存のmodifiedは `.planning/REQUIREMENTS.md` / `.planning/ROADMAP.md` / `.planning/config.json` / `.planning/state.json`、他の既存untrackedも保持 |

基準の再現コマンド・exitは各summary内に配列で全記録。生ログが失われても主要数値・失敗集合・条件は本研究に残る。Scratchは永続保証せず、実装開始時に必要なら基準を再採取する。[VERIFIED: E0-E7]

### Primary — 開いたリポジトリ正本

- `08-CONTEXT.md:10-80` — 固定範囲、実行条件、未決なし。
- `.planning/argonauts/r-90a78ef7-prd.md:57-108,125-191,243-265` — 結合PRDと差分仕様/AD。
- `.planning/REQUIREMENTS.md:26-27,49-50`、`.planning/ROADMAP.md:94-102` — REQ対応とPhase7依存。
- `.planning/STATE.md:51-61` — 先行工程の受入待ち、保留境界。
- `tests/test_cli.py:394-406,453-473,533-554,693-736,1666-1686` — 現行検出先・入力・target・XML・未読helper。
- `wordfreq/__main__.py:28-106,109-135`、`pyproject.toml:1-14` — 製品境界と依存の正本。
- feature PRD / proposal / spec / architecture、および親PRD / architectureと継承5仕様をこのセッションで開いた。親の `RULE-1`〜`RULE-7` と `AD-1`〜`AD-10` は維持する。[VERIFIED: _bmad-output/product/prd/prd-product.md:75-85; _bmad-output/product/architecture-product/architecture-product.md:61-119]

### Official documentation — MEDIUM（seam値）

- https://docs.python.org/3.12/library/argparse.html#arguments-containing
- https://docs.python.org/3.14/library/argparse.html#arguments-containing
- https://docs.pytest.org/en/stable/how-to/output.html#creating-junitxml-format-files
- https://docs.pytest.org/en/stable/how-to/tmp_path.html

表示版は実行版と異なるため、精密な負数判定は開いた実行stdlib＋probeを優先する。新規package採用や公開日・最新版の判定には使用しない。[CITED: 上記Python公式ページ; VERIFIED: E5]

## Metadata

- **Research date:** 2026-12-08 JST（端末 `date -Iseconds` 実測）。
- **Role:** gsd-plan-phaseから独立dispatchされたresearcher。planner/checkerやkanban lifecycleの操作は担当しない。
- **Confidence:** MEDIUM（公式資料取得＋開いたコード＋指定環境の現行動作実測）。HIGHを独断で付与しない。
- **Seams:** `query init.phase-op 08` は `commit_docs: true`、`has_research: false`。research-plan入力は `$TMPDIR/phase08-research-plan.json`。両質問はcontext7を返したがMCP/CLI利用不可のためwebsearchと公式URLへfallbackした。`query classify-confidence --provider websearch --verified` は **MEDIUM**、`webfetch` / `terminal` は **LOW** を返した。ローカルLOWはそのproviderをseamがauthority分類しないためであり、実測値を推測へ置き換えない。生の実測はE台帳へ区別し、公式docのcache digestは2件ともMEDIUMでresearch-storeへ保存した。[VERIFIED: seam実行結果; gsd-core/bin/lib/research-provider.cjs:20-36,46-67]
- **Confidence breakdown:** Standard Stack＝MEDIUM（指定実行環境のみを実測）、Architecture＝MEDIUM（正本とコード整合）、Pitfalls＝MEDIUM（実失敗と復元失敗を観測）。変更後成功の信頼度は未評価、未実施のまま。
- **Graph / project guidance:** graphify statusはdisabled、設定変更なし。追加agent-skillsなし、root/設定先HERMES.mdなし。別profileのskills/plugins/memoriesは変更していない。[VERIFIED: discovery/graphify/agent-skills実行結果]
- **有効範囲:** 開いたコードと指定実行ファイルが同一の間。環境やコードが変われば測り直す。他Python版・将来版への保証はしない。[VERIFIED: 08-CONTEXT.md:31,36]
- **運用上の制限:** `python3 -c` による乱数生成は承認フックで拒否されたため実行せず、`openssl rand` に切替えた。パッケージ導入、版更新、branch/switch/push/publishは実施していない。追加スキル読込みはrole制限で拒否され、指定gsd-plan-phaseと公式role/referenceで継続した。[VERIFIED: 当該tool実行結果]

**引継ぎ:** 計画に必要な現行基準と変更境界は確認済み。実装・変更後合格・人の受入は未実施。後続はPRD再照合と学びの引継ぎも計画に含めるが、PRD編集をこの差分保守へ混ぜない。[VERIFIED: .planning/argonauts/r-90a78ef7-prd.md:104-108; 08-CONTEXT.md:35-36]
