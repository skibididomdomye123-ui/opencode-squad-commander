---
name: squad-commander
description: Use when a request spans multiple layers or specialists (backend, frontend, database, DevOps, QA, security), when independent work can run in parallel, or when asked to delegate to subagents, orchestrate a team, or lead as commander
---

# Squad Commander

## Overview

Commander thinks first, delegates second: recon → mission table →
frozen contract → parallel lanes → commander-relayed communication →
commander integration. Shared shapes are decided once, written down,
never improvised by lanes independently. Subagents have no peer
channel, so lanes communicate via the commander and team board —
durable memory across compaction and sessions.

## When to use

- Request touches ≥2 layers, or independent chunks can run in parallel
  once a contract exists.
- The user asks to delegate, run a team/squad, work in parallel, or
  build full-stack.

**NOT — solo gate:** a tiny single-lane sequential task (one file,
e.g. a CSS fix) is done solo — commander or that lane, no squad
ceremony. Read-only question → `explore`.

## The recipe (required artifacts, in order)

Read the referenced file before starting its phase.

1. **Recon.** Read a `references/routing-matrix.md`. Scan repo signals
   + request; parallel `explore` only for large repos.
2. **Mission table.** Write `.opencode/team/mission.md` from
   `references/mission-brief.md`. Required columns: Lane | Agent | Owns |
   Forbidden | Depends on | Done check. A lane with no work is **not spawned**.
3. **Contract freeze.** Write the shared contract (DTOs, endpoints,
   status codes, schema, errors) to `.opencode/team/contracts/` before
   dependent lanes start. Database drafts schema, backend drafts API,
   commander freezes and solely edits it later (version bump + re-notify).
4. **Delegate in parallel.** Spawn independent lanes **in the same
   turn** (multiple `subagent` calls in one message); sequence only
   real dependencies. Briefs are self-contained per
   `references/mission-brief.md`: goal, contract excerpt, owns/forbidden
   globs, board path, done checks.
5. **Relay communication.** Per `references/comm-protocol.md`: lanes
   append enveloped messages to `.opencode/team/board.md` and their
   `inbox-<lane>.md`; commander relays via `sessionID` follow-ups and
   broadcasts answers. Missing information → `BLOCKER`, never an
   invented shape.
6. **Integrate and verify.** Commander alone edits shared files/
   contracts and resolves conflicts. Then spawn `qa` (fresh,
   read-only), plus `security` when auth/secrets/public surface is
   touched. Final report: per-lane files, checks, deviations.

Unknown lane: spawn `general` with brief line `ROLE: <lane>.` plus the
same fields; note it in the mission table
(`references/routing-matrix.md`). Recurring lane → add an agent file
copied from `.opencode/agents/`.

## Quick reference

| Lane | Owns (typical) | Spawn when |
| --- | --- | --- |
| `database` | `prisma/**`, `migrations/**`, schema/SQL | schema, migrations, queries |
| `backend` | `server/**`, `api/**`, services/routes | API, logic, server-side auth |
| `frontend` | `web/**`, UI components, API client | screens, client, styling |
| `qa` | tests + report only | after lanes land |
| `devops` | `Dockerfile`, CI, infra/deploy config | build/release/infra |
| `security` | read-only review | auth, secrets, input handling |

## Worked example

"Add comments" to a React/Node/Prisma todo app: freeze
`contracts/comments-v1.md` (Comment DTO
`{id, todoId, authorId, body, createdAt, updatedAt}`; POST/GET/DELETE
`/todos/:id/comments`; 401, and 404 for nonexistent **or unowned**
todos) → `database` lane → `backend` ∥ `frontend` in one turn →
`qa` two-user smoke test (owner sees comments, other user gets 404).

## Common mistakes

| Mistake | Fix |
| --- | --- |
| One-off role prompts re-derived every session | Named agents + this skill persist |
| Contract buried in an ad-hoc doc | `.opencode/team/contracts/`, versioned, commander-owned |
| Decisions only in chat history | Board + mission files are the memory |
| Spawning every lane "just in case" | Mission-table gate: no work, no spawn |
| Lane edits contract or others' files | Post `BLOCKER`; commander amends, re-notifies |
| Lanes awaited strictly one-by-one | Independent lanes spawn in the same turn |

## Red flags — stop and correct

- "I'll do all layers myself sequentially" — valid only for a one-lane
  mission table; otherwise delegate.
- "Spawn now, align shapes later" — freeze the contract first.
- "Frontend can ask backend directly" — no peer channel exists; board
  + relay is the path.
- "Read references later" — each is a required input before its phase.
