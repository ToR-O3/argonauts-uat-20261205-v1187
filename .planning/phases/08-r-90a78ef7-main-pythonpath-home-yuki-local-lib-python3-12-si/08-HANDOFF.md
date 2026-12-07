# Phase 08 — 実行結果と学びの引継ぎ

## 実結果

08-01の許可された試験2か所だけを保守した。製品・依存・既存検出先本体・tracer・変異/証拠assertは不変。

- Python3.12.15/pytest9.0.3: preは予定6失敗、post-targetは6 passed、post-fullは3437 passed / 10 subtests、exit0。
- Python3.14.9/pytest9.2.0: preは失敗なし、post-targetは6 passed、post-fullは3437 passed / 10 subtests、exit0。
- 両版全suiteのpost−pre失敗集合は空、error/skip増加なし。両版runtimeの全角負数space3名、globalのtop全角負数診断不一致、故障子exit1/AssertionError/no errorと復元exit0/GREENを照合。
- 固定2置換後の期待全bytesと一致、開始追跡347ファイルの他bytes不変。PRD全8 Scenario、FR-201/202、RULE-201/202、SM-201/202、AD-201〜204をACCEPTANCEで再照合。

証拠root: `/home/Yuki/workspace/argonauts-uat-v111-20261122/home/.hermes/profiles/argonauts-uat-builder/cache/scratch/phase08-execute-M2vhJs`。
生ログ/8run JSON・exit/JUnit・故障コピーはここだけ。`verify-evidence.py --mode final --evidence <root>`で再照合可能。保存原本は `originals/`、hashは `manifest.json`、詳細結果は `verification-final.json`、`final-verify.log`。BASELINE/ACCEPTANCEは同phaseのコミット対象文書。

## Sofia・後続設計への反映材料

1. `-1_0` はargparse版差により値欠落と整数受理が分かれる。下限のoracleには両版で整数受理される固定 `-10` を使い、Unicode `--top -５` を独立した検出境界として残す。
2. 3.14の外側GREENだけでは指定された故障検出能力を証明しない。検出先の実fault.xmlを読み、狙ったUnicode全3名・故障理由・復元を区別する。
3. runtime故障は312で3失敗、314で15失敗だった。総数一致を要求するのではなく、指定3名の必須包含と全失敗名列挙を使う。
4. pytestのname属性にある `\uff15` とPython repr/JSONの追加escapeを混同しない。実体path集合でcurrent symlinkを重複排除し、ディレクトリ番号に依存せず同定する。
5. 追加literal実行の証拠用basetemp/JUnitをPYTEST_ADDOPTSに入れると子へ伝播し、祖先basetemp検査でusage errorとなった。正式8runのようにartifact optionを各親CLIへ明示し、子へ継承させない。補助runはenvからartifact optionを除去して3437 passedへ回復した。詳細と再現exit4はACCEPTANCEと `literal-capture-diagnosis.json` に保存。
6. 全suite30秒超WARNINGは残る。Quick先行は緩和策だけであり、Full省略や警告解除の根拠ではない。

要求本文/承認済み仕様設計の訂正や新しい製品方針はこの作業へ混ぜない。学びは反映材料であり、Sofiaの要求整理・必要な後続設計を先取りしていない。

## 保持した既存文書差・未確認状態

- 既存製品RULE-1〜7、親AD-1〜10は再定義せず、最小単語長の省略形など文書と現行実装の差を訂正済みにしない。Phase06の仕様訂正skipと承認済みOpenSpec無変更の経緯を保持。
- Phase06独立verifierの `human_needed`、人確認3項目とprohibitions2件は未確認。06-UATの機械上passと本文の人判断未実施との不整合も承認済みへ読み替えない。
- Phase07のhelpの明瞭性・受理と一致の区別・エラー修正の理解、実利用価値/成果は未確認。先行Phase01/02/04/06のhuman_neededも保持する。
- Phase07の3 prohibitionは `status=unresolved / flagged-unverified` を保持：
  - 除外指定を恒久的な既定除外・内容の意味判定・入力の書換えへ黙って拡大し、利用者が指定していない語まで隠す道具にしてはならない。
  - helpは受理可能な値と実際に一致する単語を混同させたり、casefoldをNFC/NFD同一視や自然言語の同義語判定として説明してはならない。
  - 自動試験の成功や今回の併用承認を、人の受入・利用者成果の実証・先行phaseの未確認prohibitionsの解除として報告してはならない。
- Phase06 low security OPEN2（T-06-04/07）は独断受容しない。新たな認証/ネットワーク/DB/依存導入はなし。
- 今回REQ-17/REQ-18は双方 `category=unclassified, status=unresolved, verification=null` の **FLAGGED** を保持。分類不能の解消やrequirements完了へ変換しない。Phase07の分類不能edge3件も引き継ぐ。
- 他OS/Python・将来版・大量入力/性能・stdout失敗保証の追加保証なし。

## 変更と権限

`tests/test_cli.py`とBASELINE/ACCEPTANCE/HANDOFF/SUMMARYだけが今回の変更対象。開始時のREQUIREMENTS/config/STATE/state.jsonと未追跡多数は保持しstage/復元しない。STATE/ROADMAP更新は親所有、requirements完了は禁止のまま。kanban lifecycle、push/PR/merge、次phase計画、マイルストーン処理、親task t_85107651のcloseは行っていない。

親が独立post-wave suite/gates/reviewer/verifierを行う。ここで揃えたのは08-01計画内の実行証拠であり、phase-wide受入・人の承認は未実施。
