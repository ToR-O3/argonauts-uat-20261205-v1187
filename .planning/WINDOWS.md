---
schema_version: 1
open_count: 1
waived_count: 0
fixed_count: 1
total_count: 2
last_updated: 2026-12-09T15:58:02.184Z
---

# Broken Windows Ledger

> Cross-phase defect register. With `workflow.windows_enforce` enabled, `/gsd-ship` blocks while `open_count > 0`.
> Waive with `gsd-tools windows waive <id> "<reason>"` (reason required).
> Mark fixed with `gsd-tools windows fixed <id>`.

| id | phase | kind | file | line | description | status | reason | recorded_at | resolved_at |
|----|-------|------|------|------|-------------|--------|--------|-------------|-------------|
| 1 | 12 | deviation | tests/test_cli.py |  | Resolved task-caused additional MinCountPipelineTests identity migration; no expectations weakened | fixed |  | 2026-12-08T09:57:56.976Z | 2026-12-08T09:58:49.441Z |
| 2 | 13 | unrun-verify | tests/test_reverse.py |  | Python 3.14全試験はこの環境で確かめられない（未検証）。framework-answers I1により導入せず3.12全試験でwave進行。 | open |  | 2026-12-09T15:58:02.184Z |  |

````json
[
  {
    "id": 1,
    "kind": "deviation",
    "phase": "12",
    "file": "tests/test_cli.py",
    "line": null,
    "description": "Resolved task-caused additional MinCountPipelineTests identity migration; no expectations weakened",
    "status": "fixed",
    "reason": "",
    "recorded_at": "2026-12-08T09:57:56.976Z",
    "resolved_at": "2026-12-08T09:58:49.441Z",
    "milestone": null
  },
  {
    "id": 2,
    "kind": "unrun-verify",
    "phase": "13",
    "file": "tests/test_reverse.py",
    "line": null,
    "description": "Python 3.14全試験はこの環境で確かめられない（未検証）。framework-answers I1により導入せず3.12全試験でwave進行。",
    "status": "open",
    "reason": "",
    "recorded_at": "2026-12-09T15:58:02.184Z",
    "resolved_at": null,
    "milestone": null
  }
]
````
