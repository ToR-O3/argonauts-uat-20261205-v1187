# Reviewer Gate — reverse / rubric walker

## Verdict

**PASS（製品spineの文書整合性に限定）**。good-spine checklistに照らした新規の修正必須指摘はない。新AD-13はfeature間で分岐し得る反転位置・所有者・非破壊・共通出力境界を固定し、AD-1〜12のIDと既存契約を保持する。ただし現在の全試験成功、機能要求全体の完了、最終証拠監査完了、人の受入を認定するものではない。

対象: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-53a5f190/work/_bmad-output/product/architecture-product/architecture-product.md`

方法: 公式 `bmad-architecture/references/reviewer-gate.md` のrubric walker。指定された独立評価のみを実施し、別レビュー担当の結論を根拠にはしない。コード・対象文書は変更しない。

## 機械検査

公式スクリプトをuvなしで直接実行した。

```text
python3 -B /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/skills/bmad-architecture/scripts/lint_spine.py --workspace /home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/plugin-data/agent-plugin-argonauts-55aeafc7/line/r-53a5f190/work/_bmad-output/product/architecture-product
```

実結果: exit 0、`ok: true`、`total_findings: 0`、`findings: []`。機械検査は意味上の完全性・人受入を保証しない。uv・pytestは実行していない。

## Good-spine checklist

| 独立評価項目 | 判定 | 根拠と判断 |
|---|---|---|
| initiative下位の実分岐を固定し、必要な分岐点を落とさない | PASS | AD-1/2/7/13（93〜169行）は、全選別→頻度top→sort→任意反転→共通formatterの順を固定。頻度昇順への置換、top前の低頻度語再選択、形式別反転、同頻度語だけ非反転という相互非互換な実装を排除する。引数と試験の詳細は既決feature AD-402/403に明示接続しており、initiativeが局所構文を再決定しない。 |
| 全ADのBinds / Prevents / Ruleが実行可能な規則として対応 | PASS | AD-1〜13を確認。責務・依存方向、共通型と順位、入力失敗経路、状態寿命、総数の別渡し、整数half-up、各非破壊フィルタ、最終反転の所有を、検査可能な順序・型・不変条件で拘束している。特にAD-13は新list、形式分岐前一か所、元列と総数不変、省略/空/1件互換をRuleに持ち、Preventsを実際に防止する。 |
| 製品PRDの全要求への対応 | PASS | 製品PRD FR-1〜11 / RULE-1〜10はCapability Mapの232〜253行に対応。FR-11/RULE-10だけでなく、既存RULE-2の上位選択とRULE-4の除外後・全選別/top前分母を維持する。Non-goals、初回/追加範囲、成果指標受入除外もAD-4、Structural Seed、Deferredに残す。 |
| 今回feature PRDの全要求への対応 | PASS | FR-401: AD-13。FR-402: Map 254行とDeferred 272行からfeature AD-402・採用仕様へ接続。FR-403: 同箇所からAD-403の固定期待値・変更直前基準・旧help限定保守・故障検出へ接続。RULE-401は値なし/完全名/既定無効、402は最終反転、403は語・回数・構造・割合不変、404は省略/文法/終了互換に対応。PRDにあった値付き・反復・help混在・短縮形の後続仕様化事項は、既決下位契約として採録されている。未解消の検証事項を要求達成済みにしない。 |
| brownfield整合 | PASS | `wordfreq/__main__.py:143〜148,165〜185`のstore_true、除外後総数、選別→top→word時sorted→reverse時list(reversed)→形式選択と一致。aggregator各関数は新Counter、topは頻度降順/語昇順。formattersは共通pairsの順序保存と別total_count、tokenizerはcasefold、sourcesはUTF-8/InputErrorであり責務移動はない。pyprojectの実行依存は空。 |
| 親の不変条件を弱めない／既存AD保持 | PASS | 本書に外部親spineはないため、外部親継承の項目自体は非該当。代わりにgit HEADとの差分とfeature Inherited Invariantsを照合。AD-1〜12のIDを保持し、AD-1/2/7の最終反転接続とAD-4の適用範囲拡張以外に既存Ruleを弱めていない。AD-3/5/6/8〜12のRuleは差分上不変。新AD-13はAD-401と同じ境界であり、feature AD-401〜403の改番も行わない。旧逆順対象外の解除は明示依頼の最終反転だけに限定。 |
| Deferredに独立実装の不整合を許す事項がない | PASS | 272行は引数・help・反復・失敗優先順・試験意味を既決として維持し、委ねるのは反転構文/helper/試験名配置のみ。286行も旧逆順禁止を限定解除し、他の順序を未承認として残す。旧フィルタADの簡略配線はAD-7を参照し、AD-7/13と全体図が最終反転を定めるため、反転を省略してよい別契約ではない。 |
| 配備・環境 | PASS | AD-4とStructural Seed 226行はローカルPython package・単一同期CLI・一呼出しを決定し、サーバー/環境別外部基盤不要を明記。Deferred 291行は対応Python/OS・導入/配布/更新をリリース要求時の決定にする。指定ローカル版の観測値と全環境保証を区別しており、環境という次元全体の黙殺はない。 |
| infra/provider・運用・セキュリティ | PASS | AD-4はDB/共有cache/network/providerなし、入力読取りのみ、OS権限、呼出し限りの状態を固定。226行は認証/秘密管理/監視基盤の追加なしと全読込み/全件処理の性能未保証を明記。stdout書込み失敗はAD-3とDeferred 290行で保証外。必要でない運用基盤を未決のまま各featureに選ばせない。 |
| named technologyの現行確認 | PASS（観測seed） | 新技術・新規版固定はない。公式argparseと組込み関数文書を取得し、現行表示はPython 3.14.11だった。Stackは観測値であり最新版/対応下限ではないとの173行・196行の限定に整合。過去pytest版を現在の導入事実にしていない。 |
| 未解消事項・人受入を弱めない | PASS | 305〜309行は過去の全試験記録と今回局所失敗を分け、human_needed、最終監査未完了、WR-01、3.14全試験未検証、未分類/禁止flags、先行リスクを保持。311行の「文書確定を止める未決なし」は設計方針の未決を意味し、305/307行にある検証上の未解消を消す宣言ではない。 |

## 上位引継ぎ事項（新規spine欠陥ではない）

### 1. archive後の試験参照不整合を後続品質担当へ渡す

- 根拠: spine 307行、`tests/test_reverse.py:730〜737`。試験は旧 `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` を直接読む。git状態では当該旧パスは削除、archive先は存在し、採用済み正本も別に存在する。
- 提供された既知局所試験記録は **333 passed / 1 failed / 1159 deselected（21.07秒）**。失敗は `test_reverse_scenario_traceability` のFileNotFoundError。本レビューでは再実行しておらず、新たな実行結果として扱わない。
- 処置: **範囲外として後続へ引継ぎ**。試験担当が追跡対象の意味を保った参照修正を判断し、追跡試験・影響回帰を再検証する。見出し数/照合を削ったり採用正本へ機械的置換するだけで成功扱いにしない。現在の全suite成功は主張できない。対象spineは既にこの境界を正しく記録しているため、文書への追加修正は要求しない。

### 2. WR-01・最終監査・版別未検証・人受入を継続保持

- 根拠: spine 305行、Phase13 VERIFICATION 49〜66、74、82〜84、104〜108行。独立検証は12/13、本文human_needed。過去の3.12全7906 passed / 10 subtestsは当時の記録のみ。
- WR-01の必要param欠落検出不足、旧故障母集団期待25対実在30のmanual-only/incomplete/unverified最終監査、3.14全試験未検証は別々の未解消事項。archive参照修正でまとめて解消したことにしない。
- 処置: **未解消状態のまま後続品質・人受入へ引継ぎ**。人確認9項目、未分類3件、禁止2件、medium OPEN1・先行low OPEN2、Nyquistの未達を機械検査や文書finalで解除しない。

## 確認範囲と限界

製品spine全文、製品PRD全文、今回feature PRD/spine全文、採用result-ordering仕様全文、関連製品6source、pyproject、git差分、試験の旧参照箇所、Phase13独立VERIFICATIONの関連本文、公式Python文書を照合した。本レビューはrubricの文書・静的整合性評価であり、全Scenarioの再実行や全過去証拠の再監査ではない。

書込み先は本レビューのみ。製品spine、PRD、feature文書、コード、試験、仕様は変更していない。
