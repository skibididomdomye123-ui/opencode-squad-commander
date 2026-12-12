# Routing matrix — decide lanes from project signals

Commander fills the mission table from two inputs: the request text and
repo signals found in recon. A lane is spawned only if at least one
signal or request clause maps to it.

## Repo signals → lane

| Signal found in repo | Lane(s) |
| --- | --- |
| `prisma/`, `migrations/`, `alembic/`, `*.sql`, `schema.prisma`, ORM config | `database` |
| `server/`, `api/`, `src/routes`, `go.mod`, `pom.xml`, `requirements.txt` + app entrypoint, Express/Fastify/Nest/FastAPI/Django/Rails config | `backend` |
| `web/`, `package.json` with react/vue/svelte/angular, `src/components`, templates/CSS app code | `frontend` |
| `tests/`, `__tests__/`, `*.test.*`, `*.spec.*`, CI test steps (as verification target) | `qa` (verify phase) |
| `Dockerfile`, `docker-compose*`, `.github/workflows/`, `k8s/`, `terraform/`, deploy scripts | `devops` |
| Auth/session code, secrets handling, dependency manifests with network exposure | `security` (review phase) |

Request keywords also map: "endpoint/API/logic" → backend;
"page/screen/component/button" → frontend; "table/migration/index/
query" → database; "deploy/CI/Docker" → devops; "audit/vulnerability"
→ security; "test/verify" → qa.

Stack detection examples: `web/package.json` + `server/package.json` +
`prisma/schema.prisma` = full-stack, spawn database first, then backend
∥ frontend. A repo with only `web/` spawns frontend (+ qa if tests
exist) and never database/backend.

## Dependency rules (what must precede what)

- Frozen contract precedes every lane that consumes a shared shape.
- `database` precedes `backend` when backend compiles against a
  generated client/migrations; otherwise backend may start from the
  contract alone.
- `frontend` needs only the frozen contract (mock the example payloads).
- `qa` runs after implementers land; `security` review runs before
  final report when the mission touched its signals.
- `devops` is independent unless a lane changes build inputs; then it
  runs after that lane's report.

## Solo gate — when NOT to delegate

Do it solo (commander or one lane, no squad) when ALL hold:
- one lane's ownership covers the whole change;
- steps are strictly sequential (diagnose → edit → verify same files);
- no shared contract is needed because nothing crosses a boundary.

Typical solo cases: single-file bugfix, CSS tweak, one-function change,
read-only question (use `explore`). Report the gate decision in one
line in the final summary ("single-lane task: no delegation").

## Unknown lane fallback

If recon shows a real specialty with no catalog agent (mobile,
data/ML, docs, game engine code):
1. Spawn built-in `general` with brief line 1: `ROLE: <specialty>. <one-line remit>`.
2. Give it the same fields as any lane brief (owns/forbidden/contract/
   board/done checks) — role prompt never replaces the brief.
3. Record `agent: general (ROLE: <specialty>)` in the mission table.
4. If the same specialty recurs across missions, tell the user to add
   `.opencode/agents/<name>.md` (copy `backend.md`, adjust description
   and body) so permissions and remit persist.
