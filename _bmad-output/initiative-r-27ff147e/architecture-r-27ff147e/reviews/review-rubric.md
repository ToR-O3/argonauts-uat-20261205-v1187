# Reviewer Gate — rubric walker 独立レビュー

## Verdict

**PASS** — feature / build-substrate として、下位の独立実装が共有すべき契約は固定されており、修正を要する所見はない。

## 上位所見

なし。critical / high / medium / low のいずれも該当なし。

## 対象と方法

- 対象: `_bmad-output/initiative-r-27ff147e/architecture-r-27ff147e/architecture-r-27ff147e.md`（以下 spine）。
- 公式 `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist 全項目を、この担当の独立した文脈で評価した。他担当のレビューは参照していない。
- 照合: `../prd/prd-r-27ff147e.md`、`../../product/architecture-product/architecture-product.md`、`openspec/changes/r-27ff147e/specs/minimum-word-count/spec.md`、`wordfreq/` の全6 Python ファイル、`pyproject.toml`、既存試験の配置・試験名。
- lint は依頼元の「0 findings」を前提とする。本担当では再実行していない。
- 現行コードに新機能がないことは、設計上の欠陥や今回の指摘として扱っていない。

## Good-spine checklist

| チェック | 判定 | 根拠 |
| --- | --- | --- |
| 下位独立実装の分岐防止・実際の分岐点の網羅 | 適合 | spine 27–35行の依存方向、AD-101 の CLI 単独所有、AD-102 の aggregator 所有を固定。解析→top 下限→採用 N 下限→読込み、および正規化・合算→選別→top→整形が明示され、CLI・集計・formatter の別実装でも順序と責務が分岐しない。 |
| 全 AD の Rule が強制可能で、Prevents に対応する | 適合 | AD-101 は完全形・ASCII 全体一致・重複時の各値解析と最後の値採用・通知先・終了コード・ヘルプ条件を観測可能に規定。AD-102 は `Counter[str]` 入出力、非破壊、新規結果、唯一の選別箇所と共通ペア列を規定。CLI 境界試験、純粋関数試験、依存・配線のコード確認で判定可能であり、理念だけの規則ではない。 |
| Deferred に共有契約の穴がない | 適合 | 116–119行で後回しにするのは関数名、実現方法、固定済み条件内の文言・試験配置、および別依頼の機能・非機能。選別の所有者・型・順序と引数文法は本体で確定済み。sort / percent は PRD が明示的に対象外とし、分母条件は保持される。今回相互接続する部品に必要な契約の先送りはない。 |
| 技術の現実確認・現行性 | 適合 | 実機 `python3 --version` は 3.14.9。`pyproject.toml` は wordfreq 0.1.0、実行時依存なし。公式 argparse 文書を取得し、`allow_abbrev` の存在・パーサ全体への作用を再確認した。取得した `/3` は Python 3.15.2 の文書であり、spine はこれを検証環境の版と同一視せず、3.14.9 を観測 seed としている。最新版への移行や最低対応版を誤って拘束していない。 |
| Brownfield と整合し、既存の形を承認する | 適合 | `__main__.py` の配線、`aggregator.py` の Counter と頻度降順・語昇順、`tokenizer.py` の casefold、`sources.py` の InputError、`formatters.py` の text / ASCII-safe JSON と一致。追加点は計数と既存 top の間の純粋な選別段階。既存オプションの省略形まで一括禁止してはならないことも明記され、既存 argparse の文法を守っている。 |
| PRD の全要求を被覆する | 適合 | FR-101 は AD-101/102、FR-102 は AD-101。RULE-101 は既定1・追加前との互換、102 は境界一致、103 は絞り込み後 top、104 は percent 非対象と将来の分母引継ぎ、105 は検査順と終了2で対応。成功判定に必要な試験観点も Deferred に残し、利用者成果の測定を再開しない。 |
| 親 AD を弱めたり矛盾させたりしない | 適合 | Inherited Invariants が親 AD-1〜4 の ID と拘束を維持し、親を read-only と明記。AD-102 は親の計数・順位の所有権内に選別を置き、formatter の再選別禁止を維持。追加正規化・永続化・外部サービス・独自の終了決定は導入しない。 |
| 高度が所有する全構造次元を決定・Deferred・未決のいずれかで扱う | 適合 | 責務・依存・データ契約・状態寿命・実行順・失敗経路・出力・技術構成を扱う。69、80、99、119行と親 AD-4 により、ローカル単一同期プロセス、既存 OS 権限、配備単位、外部基盤なし、運用・対応環境・性能保証の境界も扱われている。運用／環境という次元全体の黙殺はない。 |

## 差分仕様との追加照合

次の各契約はいずれも spine に反映されている。

- 境界一致、casefold 後の合算、既定1と省略時の互換。
- 上位既定10、同数時 Unicode 符号位置順、不足時の補充禁止。
- text / JSON の内容・順序・末尾改行、全除外と空入力の正常出力。
- 新オプションのみ完全形、ASCII 整数表記、先頭ゼロ、各重複値の表記検査、最後の値による下限検査。
- 表記不正・欠落が top 下限検査に先行し、全解析成功後は top 下限、N 下限、読込みの順。
- 引数エラーは stdout なし・stderr・終了2、妥当な引数での読込み／復号失敗は既存経路で終了1。
- 入力ファイルなしのヘルプに指定方法・意味・既定値を表示し、stderr なし・終了0。

## 実確認と限界

`python3 --version` および `PYTHONDONTWRITEBYTECODE=1 python3 -m wordfreq --help` を実行した。後者は既存の filename / top / format を示して終了0。新機能の動作確認としては扱わない。補助的な `python3 -c` 検査は実行ポリシーにより拒否されたため、その結果を根拠にはせず、許可された版表示・既存ヘルプとソース読取りで確認した。試験スイートは実行しておらず、既存43件の成功も本担当が再確認したとは主張しない。

本レビューの書込み対象はこのファイルのみ。spine・親文書・PRD・コードを変更していない。
