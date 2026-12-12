# Templates — mission table, lane brief, lane report

## `.opencode/team/mission.md` (commander writes at mission start)

```markdown
# Mission: <one-line goal>
Created: <date> | Commander session: <id or "this session">

## Solo-gate decision
<solo | single-lane | squad> — <one line why>

## Mission table
| Lane | Agent | Owns | Forbidden | Depends on | Done check |
| --- | --- | --- | --- | --- | --- |
| database | database | `prisma/**` | `server/**`, `web/**` | contract v1 | `prisma validate` passes, migration generated |
| backend | backend | `server/src/comments/**`, router reg. | `prisma/**`, `web/**` | database | server tests + typecheck green |
| frontend | frontend | `web/src/api/comments.ts`, comment components | `server/**`, `prisma/**` | contract v1 | web tests + build green |
| qa | qa | tests/reports only | all feature code | backend, frontend | acceptance matrix pass/fail evidence |

## Contracts
- contracts/<topic>-v1.md — FROZEN <date> (commander-owned)

## Board log
(commander reads .opencode/team/board.md; pointers only, entries live there)
```

## Lane brief (commander sends verbatim inside the subagent prompt)

```text
ROLE: <lane>. <one-line remit>   (required only for general fallback)
MISSION: <one-line goal> (full mission: .opencode/team/mission.md)
CONTRACT: <path> — relevant excerpt pasted here: <DTOs/endpoints/schema>
YOU OWN (edit only these): <globs>
FORBIDDEN: <globs>; the contract file itself; other lanes' inboxes
BOARD: append enveloped messages to .opencode/team/board.md per
  references/comm-protocol.md; re-read board + inbox-<lane>.md first.
DONE WHEN: <checks with exact commands discovered in recon>
IF BLOCKED: stop, post [ <lane> -> commander | BLOCKER | <refs> ] with
  the exact contradiction. Do not invent shapes.
REPORT: write .opencode/team/reports/<lane>-report.md with the 5 fields
  (status, files changed, deviations, commands+results, open questions)
  and end with a short summary message to commander.
```

## Lane report `.opencode/team/reports/<lane>-report.md`

```markdown
# <lane> report
Status: complete | blocked
Files changed: <exact list>
Contract deviations: none | <list with reasons>
Commands run: <cmd> -> pass/fail (summary lines, not full logs)
Open questions: none | <list; mirrored on board as QUESTION/BLOCKER>
```

## Commander final report (to user)

Per-lane one-liners (files + checks), contract version used, board
pointer (`.opencode/team/board.md`), deviations and how resolved,
verification evidence (qa/security), anything explicitly out of scope.
