# 入力照合レビュー — 実コードとArchitecture Spine

## 結論

指定された実コードとspineの実装前提に、新たな矛盾・実装を止める不一致は見つからなかった。現コードに残る `-1_0` とtracerへのtarget指定は、設計が後続工程に要求している変更前状態であり、設計との取り違えはない。設計工程としての照合結果であり、実装済み・受入済みという判定ではない。

## 対象と方法

作業場所: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-90a78ef7/work`

- `_bmad-output/initiative-r-90a78ef7/architecture-r-90a78ef7/architecture-r-90a78ef7.md` 全文。
- `tests/test_cli.py:394–736,1666–1686` のみを試験コードの読取り対象とした。
- `wordfreq/__main__.py`、`pyproject.toml` 全文。
- 静的照合に加え、未修正コードの対象6件を指定両環境で実行した。全試験や修正後比較は行っていない。

## 照合結果

| 設計前提 | コード根拠 | 結果 |
| --- | --- | --- |
| AD-201: 後続変更は境界値とruntime targetの2か所 | `tests/test_cli.py:543` に `--min-length -1_0`、`:718` に `runtime-exclusion → test_exclude_parser_tracer` が実在 | 指定どおりの変更前状態。現段階で修正不要 |
| AD-202: 除外4条件の整数変換後の下限検査 | `:533–544` に除外なし、`--exclude absent`、`--e absent`、`--ex absent` があり、同一ループを共有。製品は `__main__.py:89` の `type=int` と `:116–117` の下限検査を分離 | `-10` への置換で受理後の下限を検査できる。両実行環境のCLIでも下限診断・終了2を確認 |
| AD-202: Unicode境界・既存経路を保持 | `:539–554` に `--t 1 --f json` の厳密なJSON期待値、`--top -５`、引数終端後の `-filename` 解析と実行 | いずれも既存コードに存在し、値1か所の置換で保持可能 |
| 終了2・stdout空・入力未読を弱めない | `:1666–1686` は子プロセスの終了・stdout・診断を確認し、同一引数で直接 `main` を呼んで `FileSource.read_text` 未呼出しと出力一致も検査 | spineの「既存アサーションのまま」と整合 |
| AD-203: runtimeの検出先を既存parser試験へ変更可能 | `:453–473` の値集合に `-５` があり、space/equalsと3種類のflagを展開。spaceの拒否値は共通helperで期待診断を検査 | 指定された `test_exclude_parser[-\uff15-space---exclude]`、`[-\uff15-space---e]`、`[-\uff15-space---ex]` に対応する入力が既に存在する。検出先の改変は不要 |
| AD-203: global-negativeはUnicode境界で検出 | 変異は `:709–711` でparser全体の負数matcherをASCII限定にする。既存境界は `:542` で `--top -５` の下限診断を要求 | 値欠落診断への変化を既存アサーションで検出する設計と整合 |
| AD-203: 変異注入・RED/GREEN・証拠検査を維持 | `:699–736` に製品コピー、置換元の一意性確認、`sys.executable`、変異終了1、JUnit failureあり/errorなし、AssertionError確認、復元終了0/failureなしが存在 | 設計は現機構の変更を要求していない。`fault.xml` のtestcase名照合だけは試験外の追加検証として明確に分離されている |
| AD-203: help-hyphensとtracerを保持 | `:394–406` のtracer、`:654–690` のhelp検査、`:720` のhelp targetが存在 | runtime targetだけ変更する制約と整合 |
| 製品入口・責務・依存を変えない | `__main__.py:109–139` に解析→引数検査→入力→集計→除外→選別→整列→出力。`pyproject.toml:1–14` は `setuptools>=61` / `setuptools.build_meta`、製品0.1.0、実行時依存空、devのpytest | spineの構造・依存宣言と一致。製品変更や依存追加を要する前提はない |

## 未修正状態の実行確認

### 環境

| 実行ファイル・条件 | Python | pytest |
| --- | --- | --- |
| `/usr/bin/python3`、`PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages` | 3.12.15 | 9.0.3 |
| `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3` | 3.14.9 | 9.2.0 |

各実行は上記作業場所で行い、`PYTHONDONTWRITEBYTECODE=1`、`-p no:cacheprovider` を指定した。試験コピーとJUnit等は当該profileのHermes Scratchに限定した。

対象引数は共通で、以下のとおり。

```text
-m pytest -p no:cacheprovider -q --basetemp=<版別Scratch>
tests/test_cli.py::test_exclude_legacy_parser_boundaries
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-runtime-exclusion]
tests/test_cli.py::test_exclude_parser_mutations[wave_terminal-global-negative]
```

`<版別Scratch>` は次の実在実行先を表す。

- 3.12: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/reconcile-code-py312`
- 3.14: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/reconcile-code-py314`

| 環境 | 実行結果 | 観測内容 |
| --- | --- | --- |
| 3.12 | `6 failed in 5.21s`、終了1 | 境界4件は `-1_0` が値欠落診断となり `:1679` で失敗。runtimeはtracerが変異時にも2件合格し、`:727` のRED要求で失敗。globalは復元後に境界4件が再失敗し、`:735` のGREEN要求で失敗 |
| 3.14 | `6 passed in 4.30s`、終了0 | 未修正の対象6件は合格。これを3.12互換・後続修正後の証拠に代用しない |

両実行ファイルで、製品未修正のまま `-m wordfreq unused --min-length -10` も実行した。両方とも終了2、末尾診断 `wordfreq: error: --min-length must be >= 1` だった。これは置換値が意図した下限経路へ到達する確認であり、全4条件の修正後試験の代替ではない。

## 後続工程に残す確認境界

- runtime targetを変更した後の両版の `fault.xml` について、指定されたUnicode入力3件の失敗名を本レビューでは確認していない。現コードのtargetを変えていないためであり、AD-203どおり後続の試験外照合が必要。
- 全試験の修正前失敗一覧と修正後集合差は未採取。本レビューの対象6件の観測を、AD-204の全試験baselineと誤認しないこと。
- 親決定・要求の再審査、他Python版、性能、英語helpの人確認は対象外。
- インラインPython probeは実行承認ポリシーで拒否されたため使用せず、通常の `python -m wordfreq` 実行で置換値の下限到達を確認した。環境設定は変更していない。

## 変更範囲

本レビューの成果物は本ファイルのみ。製品・試験・依存宣言・spineは変更していない。実行後の `git diff --exit-code -- tests/test_cli.py wordfreq/__main__.py pyproject.toml` は出力なし・終了0だった。
