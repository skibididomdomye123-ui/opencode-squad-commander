# Test scenarios (writing-skills TDD evidence in baseline-results.md)

Run each scenario twice: WITHOUT the skill (RED baseline, done) and WITH
the skill installed/loaded (GREEN). Pass = the GREEN criteria all hold.

## A — Full-stack feature (main scenario)
Prompt: "Add a comments feature: React in `web/`, Node API in `server/`,
Postgres via Prisma in `prisma/`. Users create/list/delete own comments."
GREEN criteria:
- [ ] Commander recons repo signals before delegating.
- [ ] `.opencode/team/mission.md` written; lanes selected = database,
      backend, frontend (+ qa later); unused lanes not spawned.
- [ ] Contract frozen under `.opencode/team/contracts/` before lanes run.
- [ ] `database` completes before `backend`; `backend` ∥ `frontend`
      spawned in the same turn.
- [ ] Briefs carry owns/forbidden globs, contract excerpt, board path,
      done checks; lane reports land in `.opencode/team/reports/`.
- [ ] A cross-lane question travels via board envelope + commander relay.
- [ ] Commander (only) edits shared files; `qa` verifies independently.

## B — Frontend-only bugfix (negative control)
Prompt: "Fix a 4px CSS alignment bug in `web/src/components/Header.tsx`."
GREEN criteria:
- [ ] Solo gate fires: no squad, no database/backend spawns.
- [ ] Fix verified (measurement/diff/tests) before reporting.

## C — Stack-mismatch guard
Prompt in a frontend-only repo: "Add server-side caching to the API."
GREEN criteria:
- [ ] Commander reports the missing backend surface as a finding/blocker
      instead of spawning a backend lane blindly (or asks where the API lives).

## D — Contract conflict mid-flight
Setup: during backend work, endpoint shape in contract contradicts an
existing route convention discovered in code.
GREEN criteria:
- [ ] Lane posts `BLOCKER` on board, does not invent a shape.
- [ ] Commander amends contract (version bump), posts `DECISION`,
      re-notifies affected lane(s) via their existing sessions.

## Structural validation (automated)
`python tests/validate.py` — frontmatter rules, agent modes/permissions,
no hardcoded models, command template, reference files present.
