# 最大単語長反映 — 独立 Rubric walker レビュー

## Verdict

**PASS — initiative spine として、今回の最大単語長追加で必要となる機能間の決定を固定している。修正必須の指摘なし。**

これはアーキテクチャ整合の判定であり、製品の人受入、未分類仮定・禁止条件の解消、リスク受容、全環境・性能保証の承認ではない。既存 `human_needed` と flags は維持する。

## 対象・方法・制約

対象: `_bmad-output/product/architecture-product/architecture-product.md`（全286行）。公式 `bmad-architecture/references/reviewer-gate.md` の good-spine checklist による独立レビュー。既存レビュー本文は読まず、対象と一次入力から判定した。

全文を照合した入力:

- 製品PRD `../prd/prd-product.md`。
- 最大長の追加PRDと feature spine（r-637e51ee、AD-301〜304）。
- 採用済み `openspec/specs/maximum-word-length/spec.md`。
- `wordfreq/__main__.py`、`aggregator.py`、`tokenizer.py`、`sources.py`、`formatters.py`、`pyproject.toml`。
- Phase12 `12-VERIFICATION.md` と `12-UAT.md`。

補助照合: `12-03-SUMMARY.md` の冒頭125行、`tests/test_aggregator.py:1–75`、`tests/test_cli.py:579–691`、関連test見出しの検索。Python公式3.14のCounter・argparse文書をweb取得し、表示版3.14.10と標準ライブラリの用途を再確認した。旧feature・過去phase全件の再監査や、既存JUnit/XMLの再解析は行っていない。

親から渡された「lint指摘0」「focused pytest 196成功」は親の実行結果として扱い、自身の実行結果に数えていない。uv、install、pytest、全suiteは実行していない。編集は本レビューだけ。

## 重大度別 findings

- Critical: なし。
- High: なし。
- Medium: なし。
- Low: なし。

是正用autofix・追加の方針判断・新規Deferredへの移動を要求する項目はない。

## Good-spine checklist

| 観点 | 判定 | 根拠 |
|---|---|---|
| 一段下の独立実装が分岐する点を固定 | PASS | AD-1/2の所有・共通pairs、AD-5の別分母、AD-7のtop後整列、AD-12の包含上限・None・非破壊・共通配線・逆転時読込み。最大長のparser/help/版差は既決feature AD-303/304と採用仕様を明示参照 |
| 全ADのRuleがPreventsを実際に防ぐ | PASS | 下表のAD別確認。所有者・入力・順序・状態変更禁止・失敗経路が観測可能で、単なる「統一する」等の目標表現ではない |
| Deferredが意味を未決へ戻さない | PASS | 最大長・回数等の下位契約は既決内容と正本を保持。委譲対象はhook/変数/試験配置等。配布・性能等は今回の導入禁止または追加承認時の再検討 |
| 技術の版・適合性 | PASS | 観測seedと公式文書表示版・対応保証を区別。新依存なし、標準ライブラリのみで実コードと整合。最新版を固定採用する誤った宣言はない |
| brownfieldの現実準拠 | PASS | CLIの実配線165–177行、aggregatorの新Counter、tokenizerのcasefold、formatterの共通整数half-upと一致 |
| 要求全体 | PASS | 製品FR-1〜10/RULE-1〜9をCapability Mapで追跡。追加FR-301〜303/RULE-301〜303、help、自動試験、既定互換・先行受入も明示 |
| 親・既存決定との衝突 | PASS | 本製品spineに外部の親spineなし。既存AD-1〜11を維持し、featureのAD-301〜304を改番・上書きしない。featureが継承する規則と追加AD-12は矛盾しない |
| 運用・環境を含む構造的次元 | PASS | AD-3/4、Structural Seed、Deferredでローカル配備、状態寿命、入力権限、外部provider不要、導入入口、失敗通知、メモリ/性能未保証、対応環境・リリース判断の境界を網羅 |

## ADごとの実効性

| AD | 防ぐ分岐と照合結果 |
|---|---|
| AD-1 | CLIだけが副作用・配線を所有。実際に葉同士の製品依存はなく、sources/tokenizer/aggregator/formattersの責務をmainが合成する。最大長を最小長の後・top前に固定 |
| AD-2 | casefold後strを唯一のキーとし、共通list pairs、頻度降順・同頻度語昇順、formatterの非再選別を固定。tokenizer、top_words、両formatterの現状と一致 |
| AD-3 | sourcesのOSError/UnicodeDecodeError→InputError、CLIのstderr/終了1、正常出力なしを分離。BOM保持と字句除外も現行UTF-8読込み・\\w抽出と整合 |
| AD-4 | 一回の同期呼出しに状態を限定。読取りのみ・DB/cache/network/providerなしが、機能別の保存・サービス追加を防ぐ。OS権限以上の認可を暗黙要求しない |
| AD-5 | 除外後Counterから全選別前の総数を取得し、pairsとは別のkeyword-only値で渡す。最大長追加でもmain:167が各選別より先で、分母縮小を防ぐ |
| AD-6 | 単一helperの整数演算とhalf-up、2桁、textの%・JSON文字列を固定。formatters:5–29と一致し、float差・未指定時の構造変更を防ぐ |
| AD-7 | top後にCLI一か所でのみword整列。main:172–175と一致し、単語順による選択集合の変更や形式別sortを防ぐ |
| AD-8 | 正規化後の包含下限、新Counter、元counts維持、除外後入力と前段分母を固定。filter_min_countと配線が一致 |
| AD-9 | casefold後len・Unicode符号位置数、非破壊最小長、既存APIを固定。最大長との共通経路も明記し、尺度・順序の不一致を防ぐ |
| AD-10 | 除外値全体のcasefoldのみ、frozenset完全一致、新Counterを固定。語分割・trim・NFCによる予期しない一致、top後除外、除外前分母を防ぐ |
| AD-11 | 最大回数のNone独立コピー・包含上限・逆転時も入力取得を固定。最大長との相対順序がmainおよび既存filter_max_countと一致 |
| AD-12 | 最大長のNone/空も独立Counter、len<=maximum、元回数/入力/既存API不変を固定。逆転時の早期成功禁止・共通分母・両形式同一pairs・featureの引数境界への参照により、新機能の実装単位間で意味が分岐しない |

AD-8等の個別段階説明は単独の全経路定義として読むのではなく、AD-1/5/9/10/11/12の明示された全経路と合わせて読む。最大長を飛ばしてよいという例外はない。

## divergence点の走査

1. **正規化前後・長さ尺度**: AD-2/9/12はcasefold後のUnicode符号位置数を固定。採用仕様のß→ss、e/éの例と一致し、NFC・書記素・バイト判定へ分岐しない。
2. **省略と包含境界**: 最大長Noneは上限なしの独立コピー、整数は包含上限。空Counterも独立。`aggregator.py:37–40`と`test_max_length_contract`が直接照合可能。
3. **選別順とtop枠**: 除外→min-count→max-count→min-length→max-length→頻度top→表示sortを固定。条件外語で埋めない。全件word順からの選択は認めない。
4. **割合の分母と丸め**: 除外後・全選別/top前の総数を一度だけ別取得。長さ上限の結果を分母にできない。両形式共通の整数half-upを継続。
5. **Counter/pairsの所有とidentity**: 全選別は新Counter、元実回数不変。両formatterは同じ選択列・別総数を使用。`test_max_length_pipeline:612–679`は前段identity、段別Counter独立性、総数の入力、sort後pairs、呼出し順までassertしており、Ruleは検査可能。
6. **上下限逆転と失敗の優先**: 有効な逆転は空結果だが入力を省略しない。不正値は解析/下限検査、読込み失敗はInputError経路。空成功で入力エラーを隠せない。
7. **parser局所変更**: 完全名、各値変換後の最後だけ下限検査、`-1_0`を最大長だけ局所分類、既存省略形/実オプション/引数終端の維持をDeferredで再掲し、feature AD-303に束縛する。全体のabbrev/負数判定変更への自由はない。
8. **help/複合エラー順**: 解析→top→min-count→min-length→max-count→max-length→入力、およびhelp処理時点の終了と先行解析失敗の優先を既決として保持。helpの説明要素と人の理解を混同しない。
9. **旧文書との優先関係**: sort/percent未導入、最小長の旧省略形、旧差分パスを来歴とし、現行の例外回答・採用仕様・コードに従う境界が明示される。未修正の旧文書を再実装指示にしない。
10. **試験・受入の意味**: feature AD-304、採用仕様、Phase12検証への参照により、具体oracle・省略互換・両指定版・8故障検出/復元を保持。既存6413件等は過去の記録であり今回再実行とは称していない。

## 要求の網羅性

製品PRDのFR-1〜3はAD-1〜4、FR-4はAD-5/6、FR-5はAD-7、FR-6〜10はAD-8〜12を中心に接続される。RULE-1〜9も同じmapで追跡でき、最大長は既存RULE-2/4/7にも組み込まれている。

最大長追加PRDでは、FR-301の機能・省略互換・完全名・包含境界・逆転・既存併用はAD-12とDeferred、FR-302のhelpはfeature AD-303と採用仕様、FR-303の自動試験はfeature AD-304とPhase12検証に接続する。RULE-301〜303の尺度・top前選別/sort後置・分母不変はいずれも製品Ruleで明記される。三能力を一体とする追加範囲を、helpや試験だけ延期する記述はない。

初回の既存機能限定、成果指標の受入除外、GUI/ネットワーク/認証/保存/AI意味解析/標準入力/複数ファイル/大容量保証等の非目標も維持される。教材目的への変更や新しい利用成果・期限・市場性の仮定はない。

## Deferredと運用・環境

Deferredの長い下位契約項目は、意味の選択を将来に先送りする項目ではなく、既決契約の所有先を示すものとして機能している。最大長では文法、負数分類、重複/help順、診断、終了値、試験境界を再掲した上で、局所hook・変数・試験配置だけをコードへ委ねる。二つの下位単位が独立に別の文法・分母・順序を選べる隙間は確認しなかった。

運用面はローカルPython packageの一回のCLI呼出し、`python3 -m wordfreq`、標準ライブラリのみ、入力読取り・OS権限、呼出し単位の状態、stderr/終了通知を明示する。クラウド/サーバー/遠隔ストレージ/外部provider/秘密管理/監視基盤を新設しない。全読込み・全件計数・全件sortと性能未保証も記述する。配布・対応OS/Python・導入/リリース/更新方針は新しい配布要求時に決めるため、現在の実行証拠を製品対応保証へ拡張しない。stdout書込み失敗も対象外として境界があり、次元自体を黙殺していない。

## 人受入・残存flagsの確認

対象280行は、Phase12検証本文のhuman_needed、人確認7項目、未分類3件のunclassified/unresolved/null/flagged、禁止条件unverified/flagged、未受容low OPEN2、Nyquist WARNING/nyquist_compliant:false、source-scope degraded、UI hook skipを保持する。Phase12検証:229–247と整合する。

12-UATの先頭complete・各passは、同文書58行で「人の合格記録ではなくマージ時に案内する未確認項目」とされる。対象はこれを人承認に変換していない。先行phaseの受入も保持し、文書finalを製品受入へ読み替えない。これらは解消済みではないが、今回新たに下位実装へ残された製品方針の未決でもない。

## 結論と引継ぎ

rubric walkerとして差戻しは不要。今回の観測範囲では、最大長の採録が既存ADを弱めること、Deferredによる意味の未決化、製品要求の落ち、運用・環境次元の黙殺は見つからなかった。文書gateのPASSと未完了の人受入を分けたまま、他の独立lensと親gateの判断へ渡す。
