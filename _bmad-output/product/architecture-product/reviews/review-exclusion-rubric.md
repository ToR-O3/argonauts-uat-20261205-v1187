# 公式 Reviewer Gate — 除外語反映の rubric walker

## Verdict

**PASS — good-spine checklist に対する修正必須の指摘なし。** initiative 層で固定すべき共有分岐は AD-1〜AD-10 と明示された下位契約で閉じている。除外値の正規化、非破壊除外、残存全件分母、両下限、頻度上位選択、表示順、両形式への受渡しが一意で、製品PRD・現コード・Phase07 CONTEXT D-17〜19 と整合する。

本判定は独立 rubric walker のみ。Reviewer Gate 全体の統合判定、マージ許可、試験の新規成功、人の受入完了ではない。既存の人確認7項目、未分類仮定3件、禁止条件3件と先行Phaseの未確認状態を解除しない。

## 対象・方法・実施境界

- 対象: `_bmad-output/product/architecture-product/architecture-product.md` 全文（以下「spine」）。
- 公式基準: `bmad-architecture/references/reviewer-gate.md` の Good-spine checklist。汎用レビューの別レンズや件数ノルマではなく、委任された rubric walker のみを実施した。
- 照合: 製品PRD、除外追加PRD・feature spine、採用 `word-exclusion` 仕様、Phase07 CONTEXT・VERIFICATION、Phase06 CONTEXT、製品モジュール全体、`pyproject.toml`、製品spineの `.memlog.md`。過去の reviewer / reconcile の本文は判定材料にしていない。
- 公式lint指摘0は依頼元の提供情報。今回の実行結果とせず、意味的な閉包と整合を別途読解で検査した。
- uv・hermes・board は実行せず、製品実行・試験・lintの再実行も行っていない。指定された本レビュー以外の成果物・承認済み文書は編集しない。

## Good-spine checklist

| 基準 | 判定 | 根拠と検査結果 |
|---|---|---|
| 一段下の全共有分岐を固定する | 適合 | spine 61〜119行。CLIだけが配線・表示整列・副作用を所有し、tokenizerだけが正規化、aggregatorだけが計数・除外・両選別・上位順位、formattersだけが共有百分率と直列化を所有する。語の同一性、Counterの寿命、分母取得位置、選択と表示の分離を別実装の裁量にしない。 |
| 各ADが実行可能な制約で、記載した乖離を防ぐ | 適合 | 各ADに Binds / Prevents / Rule がある。単なる品質目標ではなく、禁止依存・入力型・非破壊性・処理順・失敗通知先・共通出力契約まで具体化されている。個別評価は次節。 |
| Deferredに意味判断を残さない | 適合 | 195〜210行。除外の引数/helpはfeature AD-101〜103と採用仕様の既決を参照し、旧条件付き記述にはD-17〜19の優先を明記。長さの省略形もG2/I1で閉じる。局所helper・試験配置だけが下位裁量。範囲外保証は再開条件付きで、現在の意味を選び直す余地ではない。 |
| named technologyの現行性・版の根拠がある | 適合（観測seedの範囲） | 121〜140行。Python 3.14.9 / pytest 9.2.0は検証環境観測、wordfreq 0.1.0は製品版。公式文書3.14.10、実測3.14.9、対応版保証を混同しない。版の再測定は今回行わず、既存検証記録と宣言を照合した。下記の公式文書取得でも3.14.10の表題を確認。最新版採用を要求する新規stack決定ではない。 |
| brownfieldを追認し、現コードと衝突しない | 適合 | CLI 118〜134行が正規化→計数→除外→任意の総数→回数→長さ→top→任意のword整列→formatter→stdout。spine AD-1/5/7〜10と一致。純粋部品、読取り専用、依存宣言も一致する。 |
| 駆動要求を漏れなく覆う | 適合 | 製品PRD FR-1〜8 / RULE-1〜7をCapability Map 169〜183行が対応付ける。除外help・引数境界・併用要求も184行と197行で接続。成果指標除外と人の受入待ちは189〜214行で保持する。 |
| 継承制約を弱めない | 適合 | 本書はinitiative層で外部親spineを継承しない。既存ADのIDを保持し、AD-10を追加。AD-5の分母更新はD-18、表示順は既決Q-1の限定改訂であり、下位文書の無断改訂を伴わない。除外featureのAD-101〜104は元番号・本文を維持する。 |
| 所有する構造・運用次元を黙殺しない | 適合 | paradigm・依存方向・データ/状態・入出力/失敗・ローカル配備・OS権限・インフラ不導入・対応環境と性能の限界を明記。AD-4、142〜163行、207〜210行により、運用次元を「不要」と言い換えて無記載にしていない。 |

## AD別の実効性

| AD | 守らせる具体的契約 | 防止できる乖離・コード照合 |
|---|---|---|
| AD-1 | CLI以外は配線・終了を所有せず、葉間依存を禁止 | CLIのimportとmain、各葉のimport・処理から、形式別集計や副作用の混入を防ぐ境界が確認できる。 |
| AD-2 | casefold済みstrを唯一のキーとし、頻度降順・同数符号位置昇順で共通pairsを作る | `tokenizer.py:19〜23`、`aggregator.py:31〜33`、`formatters.py:13〜29`。追加正規化・形式別順位・初出綴りへの復元は禁止されている。 |
| AD-3 | UTF-8取得/復号失敗をInputErrorへ、CLIがstderrと失敗終了を所有 | `sources.py:17〜22`、CLI 119〜123行。入力失敗時は計数・正常stdoutに到達しない。BOMと出力失敗保証の境界も明示。 |
| AD-4 | 一回のローカル同期処理・入力読取りのみ・外部基盤なし | 製品コードにDB・ネットワーク・永続化の経路は見当たらず、sourcesはreadモード。これはコード読解であり包括的な動的安全証明とはしない。 |
| AD-5 | 除外後・両下限/top前の総数をaggregatorが所有し、CLIがpairsと別渡し | CLI 125〜133行、`aggregator.py:16〜18`。percentなしでは総数未取得、空pairsではformatterが百分率helperを呼ばない。 |
| AD-6 | 共通の整数half-up、小数2桁文字列、percent未指定時の既存表現 | `formatters.py:5〜29`。両形式は同じhelperを使い、floatや形式別の丸めを導入しない。 |
| AD-7 | top後、形式分岐前でだけword整列 | CLI 129〜133行。単語順先行topやformatter再ソートを認めず、選択語・回数・分母を不変にする。 |
| AD-8 | 回数N以上を新Counterに残し、長さ選別/top前に適用 | `aggregator.py:21〜23`、CLI 127〜129行。境界包含と実回数維持を具体化し、除外後Counterが入力であることも本文で固定する。 |
| AD-9 | casefold後キーのlenを使用し、新Counterで長さN以上を残す | `aggregator.py:26〜28`、CLI 128行。書記素・バイト数・NFCへの読み替えと選別後分母を禁止する。 |
| AD-10 | 値全体casefoldのfrozenset、新Counterへの完全一致除外、共通経路で一回 | `tokenizer.py:9〜11`、`aggregator.py:11〜13`、CLI 118/124〜133行。trim・値分割・破壊的除外・top後除外・両形式の独自除外を禁止する。 |

## 除外追加で再点検した共有分岐

1. **本文抽出と除外値は別の入力契約。** 本文は既存の `\\w+` 抽出後casefold、除外値は全体casefoldのみ。`don't`、複数語、空文字、前後空白、NFC/NFDを本文と同じトークン化へ流さないことがAD-10と下位仕様で固定されている。
2. **選択枠と残存回数。** 除外を両選別/top前に行うため、残る適格語からtop件数まで選べる。除外した語を再投入して枠を埋めず、残存語の元回数も変えない。
3. **分母と表示順の独立。** D-18の「除外後、min-count/min-length/top前」をAD-5/8/9/10と構造図で同じ位置に置く。D-17のsort併用は頻度上位集合を先に固定する。割合本体・書式・sort本体を再設計しない。
4. **空とエラーを混同しない。** 全除外・空入力・語なしは割合の有無によらず正常空結果。別の引数/入力エラーは優先され、無通知重複・不一致を引数エラー救済として解釈できない。
5. **既存引数境界。** 一意なe/ex、従来t/f、負数形のASCII限定、等号形式、helpの非分割折返しは下位契約を明示参照する。min-count/min-lengthの完全名限定とは別扱いで、除外追加を理由にparser全体の文法を置換しない。
6. **旧文書との優先関係。** 除外追加PRD・feature AD-104・採用仕様に残る「導入後/今回受入外」はD-17〜19で現行への適用を整理済み。spine 49/184/197行がその関係を明記するため、未導入扱いと導入済み扱いが独立featureの裁量で分かれる状態ではない。旧承認文書はそのまま保持する。

## Deferredと運用次元の閉包

- 下位契約の参照は未決の移送ではなく、既決の採録である。197〜205行は意味・優先関係・不変更境界を指定する。局所実装と試験分割以外に新しい判断権を与えていない。
- 不整合な総数を渡す直接API利用はCLIの事前条件外。通常のCLI経路の分母を実装者へ委ねていない。
- stdout書込み失敗、配布/対応OS・Python、更新方針、大容量/streamingは要求追加時の再開事項。現在のローカル単一パッケージ運用はAD-4と163行で決まっている。
- GUI・通信・認証・保存等は現在の範囲で導入禁止。別実装が任意に外部providerを選べるDeferredではない。
- 成果計測はOQ-5による受入範囲外。実装・試験成功を利用者成果に置換しない。

## Version根拠と確認限界

- `pyproject.toml:1〜11`で製品0.1.0、実行時依存空、`setuptools>=61`、開発依存pytest未固定を確認した。Stackの観測値と依存宣言を区別している。
- Phase07 VERIFICATION 168行にPython 3.14.9 / pytest 9.2.0の実測記録がある。今回それを再実測したとは主張しない。
- 今回、Python公式の以下のURLを取得し、いずれも **Python 3.14.10 documentation** の表題を確認した。
  - https://docs.python.org/3.14/library/stdtypes.html#str.casefold
  - https://docs.python.org/3.14/library/collections.html#collections.Counter
  - https://docs.python.org/3.14/library/argparse.html
- 取得本文は抽出範囲が限定され、casefold/Counterの全API記述を今回再取得できたとは扱わない。API用途は現コード・下位契約・既存確認記録と照合した。公式文書の公開版を実行環境の版、最新版採用、全Python版互換の保証へ変換しない。私有argparse hookの将来互換も既存の対応環境未保証の境界内であり、今回の製品方針の未決を捏造しない。

## 人の受入・flagの保持

spine 214行とPhase07 VERIFICATION本文の `human_needed` は整合する。次の人確認7項目はすべて未実施のまま維持する。

1. 除外helpの明瞭性・理解。
2. エラー原因と修正方法の理解。
3. REQ-14/15/16の未分類仮定3件の確認。
4. 07-01禁止条件の確認。
5. 07-02禁止条件の確認。
6. 07-03禁止条件の確認。
7. 先行Phase01/02/04/06の人確認・未確認禁止条件の引継ぎ。

未分類仮定3件はそれぞれ `category=unclassified / status=unresolved / verification=null / flagged=true` を保持する。禁止条件3件はそれぞれ `status=unverified / flagged=true` を保持し、記録上の `source_status=unresolved / verification=null` も解消扱いにしない。研究A1の解消、技術truth12/12、UATのpass/complete、spineのfinal、本レビューPASSは解除根拠にならない。

Open Questionsの「今回の文書確定を止める未決なし」は人の承認済みを意味しない。本文が受入項目と設計未決を明示的に区別しており、未分類flagを消す読み方は採らない。

## Findings・処置

**修正を要する指摘なし。** critical/highの阻害指摘も、今回追加すべきmedium/lowの修正要求も検出しなかった。autofix・再質問・Deferredへの新規移送は不要。骨格・PRD・コード・承認済み仕様・状態ファイルを変更せず、本報告のみ作成する。

本PASSは文書の共有契約への適合判定に限る。実装の新規再検証と人の受入は今回実施していない。
