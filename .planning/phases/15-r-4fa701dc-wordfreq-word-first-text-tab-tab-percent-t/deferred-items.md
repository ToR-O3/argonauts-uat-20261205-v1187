## Deferred Items

- Phase14由来の既知reverse traceability失敗（Phase15変更前に再観測）。
  status: open
  **What:** `tests/test_reverse.py::test_reverse_scenario_traceability` が `openspec/changes/r-53a5f190/specs/result-ordering/spec.md` を参照しFileNotFoundError（test_reverse.py:735）。Phase15の許可scope外のため修正・除外・skip・期待緩和なし。
  **Evidence:** `.planning/tmp/phase15-evidence/pre312.{stdout,stderr,meta.json,xml}` および `exact-pre312.{stdout,stderr,meta.json}`。両run実exit1、7905 passed / 1 failed / 10 subtests passed。
  **Gate:** `15-EXECUTION-EVIDENCE.md` の公式verification-failure選択肢を親へ返却。人の選択前に15-01-01のRED/実装へ進めない。Python3.14の今回I1回答とは別matter。
