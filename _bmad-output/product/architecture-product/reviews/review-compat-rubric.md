# Reviewer Gate — compat rubric walker

## 判定

**PASS — 今回の製品骨格への保守実績採録を妨げる重大指摘・必須修正はない。** 製品AD-1〜AD-10は変更されず、保守の拘束条件は既決の下位AD-201〜AD-204と採用仕様への参照で維持されている。これは文書の意味的整合の判定であり、人の受入、未分類事項の解消、他環境保証の判定ではない。

- Critical / High / Medium / Lowの修正指摘：なし。
- 保持すべき主要注意：①Phase08および先行工程のhuman_needed・FLAGGED・禁止条件・Phase06 low security OPEN2は未解消、②両指定ローカル環境の既存成功を今回の再実行や全Python/OS保証に変換しない。
- 対応区分：修正なし。上記注意は既に本文で拘束されており、解除・新AD化・新機能化しない。

## 対象・手続き・検証限界

公式 `bmad-architecture/references/reviewer-gate.md` のGood-spine checklistに従う独立rubric walker。対象は `architecture-product.md` と `.memlog.md`。入力照合3件PASS・公式lint指摘0は依頼元から与えられた前提であり、本レビュー自身による再実行とは称さない。他レビューの結論は判定根拠に用いず、以下を直接読んで判断した。

- 製品PRD全文、保守PRD全文、保守feature spine全文、採用 `cli-parser-test-compatibility/spec.md` 全文。
- `wordfreq/__main__.py`、`aggregator.py`、`tokenizer.py`、`formatters.py`、`sources.py`、`pyproject.toml`。
- `tests/test_cli.py:533–554,693–736` の境界・変異ハーネス。
- Phase08 `08-BASELINE.md`、`08-ACCEPTANCE.md`、`08-01-SUMMARY.md`、`08-VERIFICATION.md`。
- 製品spineの作業ツリーdiffとgit status。既存dirty・他担当変更は変更・復元していない。
- Python 3.12/3.14 argparseとpytest出力の公式ページを独立取得。Pythonページの表示版は3.12.16/3.14.10で、記録された実行版とは異なる。

uv・pytest・installは実行していない。Phase08の生XMLを再解析したり全suiteを再実行したものではなく、記録の内訳・相互一致と現コードの配線を照合した。変更は本レビューだけ。製品骨格・memlog・コード・仕様・kanbanは変更しない。

## 1. 下位単位のdivergenceを防げるか — PASS

製品spine:69–127に、責務所有、共通キーとpairs、入力失敗、状態の寿命、割合分母、丸め、topと表示順の分離、両下限、指定語除外の主要な分岐点が明示されている。特に独立実装で割れやすい次の選択は未決になっていない。

- 頻度topの前に除外・回数・長さを適用し、表示word順はtopの後。
- 割合分母は除外後かつ両下限/top前。選択済みpairsと総数は別経路。
- 本文の抽出後casefoldと、除外値全体へのcasefoldを区別し、trim・NFC・値分割を禁止。
- aggregator/formattersにI/O・終了判断を持たせず、CLIが共通列を両形式へ渡す。

保守については本文57行・189行・210行がfeature AD-201〜204と採用仕様を指定し、製品と試験の変更権限を混ぜない。新しいinitiative ADや製品経路を作る必要はなく、作らないことが適切である。

## 2. 各ADのRuleの実効性 — 全件PASS

| AD | 防ぐ乖離と判定根拠 |
|---|---|
| AD-1 | CLIによる一方向配線と葉の所有を具体化。`__main__.py:118–134`が正規化→読取→計数→除外→総数→両選別→top→sort→整形→書込を接続し、葉同士の依存はない。本文中の「入力取得→字句抽出」は製品データ処理経路であり、引数の除外集合の正規化を読取前に置くAD-10と矛盾しない。 |
| AD-2 | casefold済みstr、追加正規化なし、頻度降順/語昇順、pairs型、formatterの順序保存まで固定。tokenizer、top_words、両formatterが対応し、形式ごとの独自再計数を許さない。 |
| AD-3 | UTF-8/BOM、InputError、stderr/失敗終了、正常stdoutの分離と所有者が検査可能。sourcesの例外変換とCLIの読取直後の捕捉が対応。出力書込み失敗は明示的な非保証であり入力失敗契約の穴ではない。 |
| AD-4 | 一呼出し内状態・ローカル同期・読取専用・DB/通信/providerなしが具体的。現コードに永続状態や外部接続はなく、独立した機能が勝手に外部基盤を増やす余地を閉じる。 |
| AD-5 | 分母の所有、計数一回、除外後Counter、total_countの別渡し、None/0/非空の条件が明示される。CLI:124–133とtotal_wordsが一致し、表示和分母へのすり替えを排除。 |
| AD-6 | 単一helper・整数演算half-up・小数2桁・形式別%・未指定互換が具体的。formatters:5–29が対応。非空pairsの不整合総数への追加防御はAD-5のCLI事前条件と区別される。 |
| AD-7 | top後かつ形式分岐前のCLI一か所でword整列し、語/回数/分母を変えない。CLI:129–133が対応し、aggregator/formatterにsort APIを増やしていない。 |
| AD-8 | 正規化合算後Counterを包含下限で新Counterへ選別、元counts不変、長さ/top前、分母は別。aggregator:21–23とCLI:125–129が対応する。 |
| AD-9 | casefold後のlen、符号位置単位、包含下限、新Counter、既存完全名限定の適用優先まで拘束。aggregator:26–28、CLI:61–63,89–92,116–117,128が一致する。 |
| AD-10 | 値全体casefoldからfrozenset、完全一致非破壊除外、除外後分母、両形式共通、空成功まで固定。tokenizer:9–11、aggregator:11–13、CLI:118–134と両formatterの空列処理が対応する。 |

Ruleは単なる願望ではなく、所有者・順序・値・禁止事項・参照仕様で判定できる。現コードと読んだ範囲で矛盾はない。全テストによる網羅性の新たな証明ではない。

## 3. Deferredに意味的な穴があるか — PASS

本文210行の保守は見出しがDeferredでも「未決へ戻す」ものではない。値`-10`、runtime target、global/help保持、同じsys.executable、Unicode指定失敗名、globalの診断不一致、子終了・error拒否・復元、版別前後比較を既決のまま参照している。委ねるのは局所構造・証拠ファイル名で、検出意図や合格意味ではない。

他のDeferredも、下位仕様で既決のCLI詳細と本当に未要求の将来事項を分離する。最小単語長の省略形、旧sort/percent未導入記述は適用優先を明示しており、旧文書を各実装者が自由に選ぶ余地を残さない。内部防御、stdout失敗、配布、追加NFR、成果計測には再開条件がある。現行範囲で導入しない項目を、勝手に導入可能な設計自由度として扱っていない。

## 4. 技術の現実性・brownfield整合 — PASS（指定環境に限定）

`pyproject.toml:1–14`はruntime dependencies=[]、wordfreq 0.1.0、setuptools>=61、開発pytest未固定であり、本文141行と一致する。実行入口は既存モジュールで、console scriptや新starter・CI・サービスを前提にしない。

公式ページを独立取得した結果：

- <https://docs.python.org/3.12/library/argparse.html> — 表示版3.12.16。
- <https://docs.python.org/3.14/library/argparse.html> — 表示版3.14.10。標準parserによるCLI処理と用途が整合する。
- <https://docs.pytest.org/en/stable/how-to/output.html> — pytest出力の公式ページが存在する。

これらは独自private hookの将来互換や、特定負数の版差を単独で保証しない。その実動作の根拠は版別既存検証記録であり、spineもその区別を守る。現コードはargparse private hookを使うため全将来版保証はできないが、今回は製品修正不可・指定2環境のみで、再確認条件と他環境非保証が明記されている。これを新たな互換性方針の欠落とは判定しない。

作業ツリーdiffではAD-1〜AD-10本文に変更がなく、追加は出典・保守の位置付け・観測seed・参照・既存証拠・受入待ちである。memlog:45–48も製品AD不改訂・新ADなし・下位契約参照と一致する。

## 5. 要件網羅 — PASS

| 入力 | 骨格での対応 |
|---|---|
| 製品FR-1〜FR-8 | Capability Map:181–188、AD-1〜10に対応。入力/集計/形式/割合/表示順/回数/長さ/除外を落としていない。 |
| 製品RULE-1〜RULE-7 | Map:190–196と対応ADが正規化、候補/top/表示順、入力失敗、分母、包含下限、符号位置長、値全体除外を保持。 |
| 製品Non-goals/MVP | AD-4、保守の位置付け、Deferred、現状のローカル運用が対応。試験保守をFR追加にしていない。 |
| 製品Success metrics/OQ-1〜5 | 目的と既決回答を維持し、成果計測は受入範囲外・数値未設定・実装を正解にしないと明記。 |
| 保守FR-201/FR-202 | Map:189、Deferred:210からAD-202/203/204・採用仕様へ対応。4境界/2変異を両版で扱う。 |
| RULE-201/RULE-202 | 変更2か所、製品・他試験・tracer・注入・証拠検査不変、削除/skip/期待弱化/版別製品分岐禁止を保持。 |
| SM-201/SM-202 | 両指定実行条件はfeature Structural Seedを参照し、対象6件・全試験前後差集合・意図した故障と復元・環境障害区別を保持。 |
| 保守Non-goals/Change boundary | 他Python保証・既存文書訂正・先行受入完了を追加しない。作成時点の「未検証」を現状と混同せず、Phase08記録への接続で状態を表現。 |

Phase08の既存結果はBASELINE→ACCEPTANCE→SUMMARY→VERIFICATIONの間で整合する。3.12前は既知6失敗、3.14前は空、後は各対象6件・全3437 passed/10 subtests、新規失敗差集合空。runtimeは指定Unicode3名を両版に必須とし、3.14側の追加失敗だけで代用していない。globalは全角top診断不一致で、起動失敗ではない。本文233行はこれらを既存記録の値として採録している。

## 6. 下位整合・継承の非弱化 — PASS

| 下位AD | 製品骨格との整合 |
|---|---|
| AD-201 | 固定値とtarget対応表1行のみ。製品AD不変・製品/依存/検出先変更不可が製品57,210行と一致。 |
| AD-202 | `--min-length -10`、既存`--top -５`、省略形、引数終端、未読を保持。現tests:533–554と一致。 |
| AD-203 | runtime→test_exclude_parser、global/helpのtarget保持、同版子、JUnit failure/errorと復元、指定Unicode名を採用仕様とともに参照。現tests:718–736と一致。 |
| AD-204 | 版別同条件の前後比較・完全コマンドと環境・差分・Scratch境界が既存BASELINE/ACCEPTANCEに対応。骨格で証拠ファイル名や新たな実行方式を再決定していない。 |

親spineの新たな継承はなく、本書が既存製品契約の参照先。下位AD-201〜204は移動・改番されず、既存AD-1〜10を弱めない。下位文書の旧changes参照や実装前記述は来歴であり、製品spineは現行の採用specとPhase08へ解決先を示す。この作業で下位文書を勝手に訂正する必要はない。

## 7. 運用・環境の沈黙なき網羅 — PASS

| 寸法 | 扱い |
|---|---|
| 配備・実行単位 | AD-4およびStructural Seed:154,175でローカルPython package・単一同期CLI一回。サーバー/クラウドの暗黙追加なし。 |
| 検証環境 | Stack:135–148で観測版を指定し、正確な実行条件はfeature:103–105へ参照。pytestなし代用を認めず、環境変更時の存在/版再確認がある。 |
| provider/infra | DB・共有cache・ネットワーク・遠隔storage・外部provider不要を明示。CI導入は現範囲外で、別の承認要求時のみ。 |
| 状態・データ・権限 | 一呼出し内状態、入力読取のみ、OS権限、独自認証/秘密基盤なし。試験変異は下位AD-204とStructural SeedでScratchへ隔離。 |
| 失敗・運用観測 | InputError→stderr/失敗、正常stdoutの所有が固定。試験のログ/JUnit/exit/版別集合差が根拠で、監視サービス新設なし。stdout書込失敗の追加保証は明示Deferred。 |
| 性能・資源 | 全入力読込・全語計数・全件sortと、大容量/streaming/メモリ上限非保証を明示。性能保証を技術成功から推論しない。 |
| 配布・更新・対応範囲 | 配布要求時にPython/OS・導入・release・更新を決める条件付きDeferred。現行入口は固定済みで、今の実行を独立単位が不整合に選ぶ余地ではない。 |
| 受入・安全性の残余 | human_needed、未分類、禁止条件、先行Phase06 OPEN2を本文233–235で保持。finalや技術truthをマージ承認へ変換しない。 |

initiative altitudeに対して、運用/環境の丸ごとの沈黙は認めない。常時運用サービスのSLO、rollback手順、クラウド環境分割等を、対象外のローカルCLIへ義務として追加する根拠もない。

## 最終結論と引継ぎ

必須修正なし。本文とmemlogの整合、既存製品AD不変、下位AD参照のみの保守採録、要件・実コード・Phase08記録との対応を確認した。

引継ぎ時は、既に記載されている次の区別をそのまま保つ。

1. 文書Reviewer GateのPASSは、REQ-17/18の分類解消や先行の人受入・禁止条件・security OPEN2の解除ではない。
2. 両指定Pythonの既存成功は、本レビューの新規実行や全環境/将来版/性能保証ではない。

これらは新しい重大欠陥ではなく、本文で適切に保持されている既存の受入境界である。
