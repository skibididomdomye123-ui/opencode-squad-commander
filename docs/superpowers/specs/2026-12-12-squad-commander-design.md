# Squad Commander — Design

Date: 2026-12-12
Status: Approved by user ("Duyệt, làm luôn")

## Problem

OpenCode sessions usually run one agent end-to-end. For full-stack work
(backend + frontend + database) the model improvises: sequential solo work,
no lane ownership, no shared contract, no parallel delegation, and no
record of cross-agent decisions. Users want a commander that inspects the
project, decides which specialist lanes are needed, delegates them in
parallel, and coordinates communication between them.

## Facts this design builds on (OpenCode V2, verified against docs)

- Skills: `.opencode/skills/<id>/SKILL.md`; the skill ID is path-derived
  (lowercase kebab-case). `description` in frontmatter is what makes the
  skill discoverable/auto-invoked. Global source: `~/.config/opencode/skills`.
- Agents: `.opencode/agents/<name>.md`, `mode: primary | subagent | all`.
  Subagents run with fresh context in child sessions, always in the
  background; the parent gets a report when a child goes idle and can send
  follow-ups to the same `sessionID`. The parent's `subagent` permission
  controls which agents it may launch.
- Built-ins: `build` (primary), `plan` (primary), `general` (subagent,
  cannot launch further subagents), `explore` (subagent, read-only).
- Hard limitation: subagents cannot message each other directly. All
  inter-agent communication is commander-relayed or file-based.

## Approach (hybrid)

Catalog of named specialist agents for the core lanes plus a commander
primary agent that **dynamically selects** lanes per project/task, with a
fallback: commander may spawn built-in `general` with an explicit role
brief for a lane not in the catalog. No agent file hardcodes a `model:`
(`provider/model` differs per user); the README shows how to pin one.

## Components

Repo layout (installable globally or per-project by copying `.opencode/`):

```
opencode-squad-commander/
  README.md                     VI + EN install/usage
  LICENSE                       MIT
  install.ps1 / install.sh      copy .opencode/{skills,agents,commands} to target
  opencode.example.jsonc        merge snippet (default_agent + permissions)
  .opencode/
    skills/squad-commander/
      SKILL.md                  commander workflow (the skill proper)
      references/routing-matrix.md
      references/comm-protocol.md
      references/mission-brief.md
    agents/
      squad-commander.md        mode: primary; only agent allowed to spawn squad
                                (id is squad-commander, not commander: avoids collision
                                with the "Commander" agent shipped by oh-my-openagent)
      backend.md                mode: subagent
      frontend.md               mode: subagent
      database.md               mode: subagent
      qa.md                     mode: subagent (read-mostly verify)
      devops.md                 mode: subagent
      security.md               mode: subagent (read-only review)
    commands/squad.md           /squad <request>
  tests/
    scenarios.md                pressure/application scenarios
    baseline-results.md         RED/GREEN evidence
```

## Workflow the skill teaches the commander

1. **Recon** — read the request; scan repo signals (`package.json`,
   `go.mod`, `*.pyproject`, `prisma/`, `migrations/`, `src/api`, `src/ui`,
   Docker/CI files). Read-only `explore` subagents may run in parallel.
2. **Mission table** — commander writes lanes needed, ownership globs,
   dependencies, and success checks to `.opencode/team/mission.md`.
   Lanes with no work are not spawned (no token waste).
3. **Contract freeze** — shared API/DB contract written to
   `.opencode/team/contracts/` *before* dependent lanes start. Database
   drafts schema; backend drafts API; commander approves and freezes.
4. **Parallel delegation** — independent lanes spawned in the same turn
   (multiple `subagent` calls in one message). Dependent lanes run in
   later batches. Each brief is self-contained: ownership, contract path,
   board path, done criteria, report format.
5. **Communication (commander relay + blackboard)** — agents append
   enveloped messages (`[from->to | TYPE | refs]`, TYPE in
   QUESTION/ANSWER/BLOCKER/HANDOFF/DONE) to `.opencode/team/board.md` and
   their `inbox-<agent>.md`; commander reads the board, relays questions
   to the owning session (same `sessionID`), and broadcasts decisions
   back. Agents never edit files outside their lane ownership.
6. **Integration** — commander (only) edits shared/global files
   (package manifests, contract changes), resolves conflicts, then runs
   the `qa` lane to verify, and writes a final summary. Security lane
   reviews when the mission touches auth/secrets/public surface.

## Failure modes covered

- Spawning every lane always (wastes tokens) -> mission table gate.
- Two lanes editing the same file -> ownership globs + commander-only
  integration phase + board HANDOFF messages.
- Lanes inventing incompatible APIs -> contract freeze before batch 2.
- Commander losing context -> mission/board files are the durable memory.
- Subagent nesting explosion -> only commander may spawn; specialists
  have `subagent` denied; built-in `general` cannot spawn anyway.

## Test plan (writing-skills TDD)

- RED: run application scenarios on a fresh `general` subagent WITHOUT
  the skill; record verbatim behavior (solo sequential? no contract? no
  board? spawns blindly?).
- GREEN: same scenarios WITH the skill/agents installed in a scratch
  project; agent must produce mission table, contract-first order,
  parallel same-turn spawns, board envelopes, lane ownership.
- Validate structure with `opencode` itself (agents/skills discovery)
  in the scratch project; run one tiny real `/squad` task end-to-end.
- Negative scenario: frontend-only bugfix must NOT spawn database lane.

## GitHub publish

Local repo + commit first (user chose this). Push happens after the user
creates an empty GitHub repo named `opencode-squad-commander`; README
contains the exact `git remote add` / `git push` commands. No `gh`
required, no token handling by the agent.
