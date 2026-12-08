# 最大単語長統合 — 独立 adversarial gate review

## Verdict

**PASS — 指定された「全ADを守る下位2単位が、なお非互換になる」反例は確認できない。修正要求なし。**

これは製品spineの整合性に限る判定である。実装の再検証、全gateの合格、人の受入、未分類仮定・禁止flagの解除を意味しない。

## 適用したlensと範囲

- 対象：`_bmad-output/product/architecture-product/architecture-product.md`（以下「製品spine」）。
- 公式設定：`bmad-architecture` の解決済み `workflow.finalize_reviewers` にある次のlensを単独実行した。
  > Attack the spine as an adversary: construct two units one level down that each obey every AD to the letter yet still build incompatibly — clashing shared-data shapes, two owners of one entity, conflicting state-mutation paths. Every pair you find is a hole to close with a new or tightened AD.
- 単位の解釈：initiative高度の製品spineが拘束するfeature単位。主に「最大長feature」と「既存の除外・回数/最小長・割合・表示順feature」の独立設計を衝突させた。実装モジュール境界も、その衝突が表れる接点として照合した。
- 採用基準：両単位が製品spineの**全ADと明示的な参照先契約**を守るのに接続不能・結果不一致となること。単独ADの読み飛ばし、既存契約への違反、局所実装の違いだけではfindingにしない。
- 本依頼は公式設定のplain-text reviewerの委譲であり、一般的な `bmad-review` の全lensレビューではない。一般adversarial lensの件数目標で指摘を水増ししない。他reviewerの結果は参照していない。

## 照合入力

すべて現行作業ツリーから直接読んだ。

- 製品PRD：`_bmad-output/product/prd/prd-product.md`、特にFR-10、RULE-2/4/7/9、Change boundary。
- 追加PRD：`_bmad-output/initiative-r-637e51ee/prd/prd-r-637e51ee.md`、FR-301〜303、RULE-301〜303、Change boundary。
- feature spine：`_bmad-output/initiative-r-637e51ee/architecture-r-637e51ee/architecture-r-637e51ee.md`、AD-301〜304。
- 採用仕様：`openspec/specs/maximum-word-length/spec.md`。
- 現コード：`wordfreq/__main__.py`、`aggregator.py`、`tokenizer.py`、`formatters.py`、`sources.py`。
- 試験の静的照合：`tests/test_aggregator.py:10–32` の最大長純粋契約と、`tests/test_cli.py:579–682` の最大長込み配線・引数・identity・分母・選択後表示順の検査。

公式設定の解決は、禁止されたuvを使わず既存resolverを `python3 -B` で実行し、指定lensの存在を確認した。以下の攻撃は静的契約レビューであり、試験実行結果として報告しない。

## 下位2単位の構成実験

### 単位A：最大長featureの独立担当

- CLIに完全名 `--max-length`、既定None、検証順の末尾を追加する。
- aggregatorの `filter_max_length(Counter[str], int | None) -> Counter[str]` を使い、最小長結果から新Counterを得る。
- 計数・既存選別・割合・formatterの公開契約を変えない。

### 単位B：既存featureの独立担当

- casefold後の単語をCounterで合算し、指定語除外後のCounterを割合の総数取得元にする。
- 最小/最大回数、最小長の結果を順に接続し、最大長結果から頻度topを選ぶ。
- top後だけCLIで表示整列し、共通pairsと別渡しの総数を既存formatterへ渡す。

この両者はAD-1/2/5/7〜12とAD-301〜304の拘束を満たす限り、同じ共有データ形・責務所有者・更新規則・配線へ収束する。局所helper、変数名、内包表記の選択は異なってよいが、feature間の非互換にはならない。

## 攻撃台帳

以下は**成立したfindingではなく、反例候補と棄却根拠**である。位置は製品spineの行番号。

| 攻撃 | 独立担当A/Bに選ばせる非互換候補 | 反例が成立しない根拠 |
|---|---|---|
| P01 共有データ形 | 最大長側は辞書/遅延iteratorを返し、既存側はCounterと共通pairsを要求する | AD-12（152–156行）が入出力をCounterに固定し、AD-2（92–96行）がformatter接点を `list[tuple[str, int]]` に固定する。別形を公開する側が違反する。 |
| P02 所有者の二重化 | tokenizerが長さで除外し、aggregatorも独自に最大長を適用する | AD-1（86–90行）が抽出・正規化と長さ選別の所有者を分離し、AD-12が最大長をaggregatorの単独所有とする。tokenizer側の選別は不可。 |
| P03 元Counterの破壊 | 最大長側はその場でキーを削除し、割合側は同じCounterを総数取得に使う | AD-5（110–114行）とAD-12が元計数不変を要求する。最大長結果は独立した新Counterでなければならない。 |
| P04 省略時のalias | 最大長省略時だけ入力Counterをそのまま返し、別段階が結果を更新する | AD-12はNoneでも空でも新Counterを要求する。AD-301とも一致し、None経路を例外として借用する余地がない。 |
| P05 長さの尺度 | 最大長側は初出綴り/書記素数、最小長側はcasefold後の符号位置数で判定する | AD-2/9/12がcasefold済みの同じキーとUnicode符号位置数を指定する。NFC・書記素・バイト数の導入も明示禁止。採用仕様の `ß s SS` も同契約。 |
| P06 除外語の再解釈 | 最大長featureが除外値をtrim/分割してから長さ条件に接続する | AD-10（140–144行）が値全体のcasefoldと完全一致、frozenset接点を固定する。最大長追加はこの契約を変えない。 |
| P07 分母の縮小 | 最大長側は選別後総数を渡し、割合側は除外後・全選別前総数を要求する | AD-5/10/12とStructural Seed（193–205行）が総数の取得元を除外直後に固定する。最大長結果を分母にする側が違反する。 |
| P08 top前後の逆転 | 既存側が先にtopを切り、最大長側が選択済みpairsを減らす | AD-1/9/11/12が最小回数→最大回数→最小長→最大長→topの順を明記する。AD-12は条件外での補充も禁止する。 |
| P09 表示順との競合 | 最大長側が単語順の候補からtopを選び、表示順featureは頻度top後の整列を行う | AD-2/7/12が頻度選択と表示整列を分離する。sort所有者はCLI、formatterは再ソートしない。 |
| P10 形式ごとの再選別 | text側は共有pairs、JSON側は最大長を再適用して独自集計する | AD-1/2/5/12が共通計数・共通pairs・共通総数とformatter非選別を要求する。formatterへ最大長引数を追加することも禁止する。 |
| P11 逆転時の早期成功 | 最大長側が上限＜最小長を検知して空出力し、入力担当は未読ファイルのエラーを返す | AD-12は有効な逆転でも取得・復号を必須とする。AD-3の入力失敗が優先し、正常空結果への短絡は不可。 |
| P12 引数文法の一括変更 | 最大長対応側が全体の省略形/負数認識を変え、既存側が従来の除外値・省略形を維持する | AD-12末尾とDeferred「最大長の下位契約」（253行）がAD-303/採用仕様を拘束先として示す。最大長だけの局所分類・完全名限定・既存文法維持が既決である。 |
| P13 エラー/helpの優先順 | 最大長側がhelp前に全下限を検査し、既存側が解析時点のhelp終了を使う | 同Deferredが解析→top→min-count→min-length→指定時max-count→指定時max-length→入力と、helpの処理時点終了・先行変換/欠落エラー優先を固定する。AD-303とも一致する。 |
| P14 状態寿命と依存の逸脱 | 最大長側が前回結果を共有キャッシュし、既存側が呼出しごとに新計数する。または葉が別の葉を直接呼ぶ | AD-4（104–108行）は呼出し単位状態と共有キャッシュ禁止、Design Paradigm/AD-1は葉同士・葉からCLIへの依存禁止を明記する。 |

## 既存規則との接続判定

- **RULE-1/6/9：接続済み。** AD-2/9/12が同じ正規化キーと長さの尺度を共有し、既存最小長APIを維持する。最大長は独立した包含上限である。
- **RULE-2：接続済み。** AD-1/7/12が全選別→頻度top→任意の表示整列を固定する。長い高頻度語が枠を消費する実装や、sortで選択集合を変える実装は適合しない。
- **RULE-4：接続済み。** AD-5/12の総数は指定語除外後・全回数/長さ選別前。共通pairsを拡張せず `total_count` を別渡しする既存契約を保持する。
- **RULE-7：接続済み。** AD-10が除外と正規化の所有者を維持し、最大長を含む全選別より前へ接続する。
- **RULE-3/8：弱化なし。** AD-11/12は上下限逆転を引数エラーにせず、入力失敗を早期空成功で隠さない。
- **AD-301〜304：取り込み整合。** AD-12が純粋API・新Counter・尺度・配線・入力失敗を採録し、DeferredとCapability Mapがparser/help/版別試験の既決詳細を参照する。旧実装前記述・旧差分パスを現行状態へ誤適用しない優先関係も74行・253行にある。

## 現コードとの静的整合

- `wordfreq/aggregator.py:37–40` は最大長を新Counterとして実装し、Noneでも同じ内包表記を通す。
- `wordfreq/__main__.py:165–176` は計数→除外→条件付き総数→最小回数→最大回数→最小長→最大長→top→sort→選択formatterの順である。
- 同 `149–161` は既存下限の後に最大長を検査し、その後に入力を取得する。上下限逆転による読込み前returnはない。
- 同 `52–89` は最大長の値分類を局所化し、既存の完全名限定と省略形処理を分離する。
- `tests/test_cli.py:579–682` はこの順序だけでなく、前段の返値identity、Counterの独立性、除外直後の総数、表示整列へのtop返値identityを具体的に検査する。契約と異なる古い配線が唯一の検査根拠になっている状態ではない。

以上は読取りによる照合であり、今回の実行成功の証拠ではない。

## Findings

```json
[]
```

ADを締め直す必要のある成立反例はない。AD-8の局所説明で全経路を省略している点、AD-5等のBinds一覧に後続FRをすべて重複列挙していない点は、AD-1/5/9/10/11/12およびCapability Mapを合わせて読むと拘束が失われないため、非互換の穴としては扱わない。

## 境界・実行上の制約

- uv、install、全suiteは実行していない。対象suiteの再実行も行っていない。
- 既存Phase12等のpassed件数・故障注入成功を、本レビューの実行結果として追認していない。
- 製品spineの280行にある `human_needed`、未分類/禁止flag、OPEN2、Nyquist・source-scope・UI hookの未解消記録はそのまま維持する。本文のfinalや本lensのPASSで解除しない。
- 初回の補助的な環境確認コマンドは `python3 -c` を含むため承認制約で実行前にブロックされた。設定変更や回避はせず、`python3 --version` と既存resolverの `python3 -B` 実行で必要な確認を行った。レビュー判断のための情報欠落はない。
- 作業ツリーには開始時から他工程の変更がある。本担当はそれらを変更せず、このレビューMarkdownだけを作成した。
