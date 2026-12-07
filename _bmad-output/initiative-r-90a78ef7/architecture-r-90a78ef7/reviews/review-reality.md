# Reviewer Gate — reality / current technology

## Verdict

**PASS — 本レンズで修正を要するfindingなし。** AD-201〜204は既存コード・試験との照合、Stackと版依存の中心仮説は指定実行ファイルによる再実測、技術の存在・用途は公式文書取得で根拠を確認した。新規stack、starter、最新版への更新決定はない。spineは変更していない。

## 照合結果

| 対象 | 確認した根拠 | 結果 |
| --- | --- | --- |
| AD-201 変更権限 | `tests/test_cli.py:533–554,693–736` に現行の `-1_0` とruntimeのtracer targetが実在。`wordfreq/__main__.py:66–117` に既存int変換と下限検査が実在 | 変更予定は現行構造と一致し、製品修正を必要とする架空のAPIを前提にしない |
| AD-202 負整数・Unicode境界 | 指定両版でScratchの `r90-design-probe.py` を再実行。試験 `:533–554`、CLI `:69,89,109–120` も照合 | `-10` と `-５` のint受理は両版で実在。`-1_0` の版差は公式文書から推測せず実測されている。全4条件・Unicode行・略記・終端の保持は現行試験に根拠あり |
| AD-203 検出先・JUnit証拠 | `tests/test_cli.py:453–473,693–736` と公式pytest出力文書のJUnitXML節 | `test_exclude_parser` は実在し、space形式のUnicode負数を3種のflagで検査する。既存変異注入、同一 `sys.executable`、終了1、failure/error区別、AssertionError、復元試験、fault.xml保存は実コードに存在する |
| AD-204 版別受入 | 既存subprocessの `sys.executable` 利用、指定実行環境の存在とPython/pytestの再実測 | 実行可能な検証境界。修正前後比較・全試験実行は後続の受入義務であり、本設計の合格実績として偽装されていない |
| Stack / Structural Seed | `pyproject.toml:1–14`、CLI imports、公式Python/pytest文書、両実行ファイルのprobe | wordfreq 0.1.0、runtime依存なし、dev pytest、既存setuptools宣言に一致。標準argparseをCLI解析、pytestを試験とJUnit生成に使う用途は適合 |
| 継承・非導入 | 製品spineのAD-1〜10とStack、CLI配線、依存宣言 | brownfieldの継承であり、新規DB・provider・認証・starter等の未確認採用はない |

## 実測と公式表示版の区別

再実行したprobe:

`/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/r90-design-probe.py`

| 指定実行条件 | 観測Python / pytest | `-10` | `-５` | `-1_0` |
| --- | --- | --- | --- | --- |
| `PYTHONPATH=/home/Yuki/.local/lib/python3.12/site-packages /usr/bin/python3` | 3.12.15 / 9.0.3 | value=-10 | value=-5 | 値欠落診断・exit 2 |
| `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/installs/a3f0e19b82632a3b/environments/f73320061f1f4f24a72f8c7cd927ddf8/venv/bin/python3` | 3.14.9 / 9.2.0 | value=-10 | value=-5 | value=-10 |

両probeプロセス自体の終了コードは0（3.12の期待されたSystemExitはprobeが捕捉）。公式argparseページの取得タイトルはそれぞれ **3.12.16 / 3.14.10 documentation**。spine:87–105はこれを実行版と明確に区別し、最新版採用・依存固定・他版保証を主張していない。pytestの表もインストール観測版であってstable文書の版との同一視はない。

## 取得した公式根拠

- https://docs.python.org/3.12/library/argparse.html — ArgumentParser、型変換、引数エラーの用途を確認。取得タイトルはPython 3.12.16。
- https://docs.python.org/3.14/library/argparse.html — 同用途と3.14向け公式ページの存在を確認。取得タイトルはPython 3.14.10。
- https://docs.pytest.org/en/stable/how-to/output.html#creating-junitxml-format-files — JUnitXML結果出力が公式に存在することを確認。実装側の `--junitxml` 呼出しとXML検査は現行試験を直接照合した。

## 境界・残作業

本レビューは指定のrealityレンズのみ。修正後の対象6件・全試験の合格、各fault.xmlの実際の失敗testcase名・アサーション箇所の照合はまだ受入実績として主張しない。AD-203/204が後続検証として明示しているため、本レンズの未確認技術・虚偽の完了主張には当たらない。.memlog.mdは依頼の制約に従い未読。spine・コード・依存宣言は未変更。
