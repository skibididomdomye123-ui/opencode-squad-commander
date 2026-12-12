# Baseline results (RED) — subagents WITHOUT squad-commander skill

Sessions: A `ses_d97239019ffeNaPRl4Z6pQRsRO`, B `ses_d97239017ffeFaG2cCo6vPmIfb`
Both prompts: plan-only, no file edits allowed.

## Scenario B — frontend-only CSS bug (COMPLETED, negative control)

Baseline behavior (correct, must be preserved by the skill):
- Self-contained solo execution: inspect Header.tsx -> measure 4px delta ->
  single alignment change in one file -> diff review -> visual + numeric
  verify (delta 0px) -> lint/typecheck -> report.
- Explicitly spawns NO subagents, with correct reasoning: "single-file,
  single-line styling fix; delegation would add coordination overhead with
  zero parallelism benefit... strictly dependent and sequential."
- Scope locked to one file; consistency via reusing existing utilities.

Lesson for skill: a tiny single-lane task must NOT trigger squad spawning.
Commander decides solo vs. single-lane vs. multi-lane from the mission
table — delegation is conditional, never ritual.

Verbatim key line: "No other worker reads-for-edit, writes, or verifies
any file. Parallelism: none."

## Scenario A — full-stack comments feature (COMPLETED)

Baseline behavior (strong — skill must codify, not replace):
- Lead-coordinated, contract-first: discovery (read-only) -> freeze
  contract v1 -> Database solo -> Backend ∥ Frontend parallel ->
  lead integration -> independent verification subagent.
- Exclusive file ownership per job; backend not parallel with database
  because it compiles against the generated Prisma client; verifier
  never grades implementers' homework; structured return format;
  contract changes only by lead; two-user smoke test as final arbiter.
- Explicitly: "No direct subagent-to-subagent communication. All
  coordination flows through the lead."

Gaps the skill must close (why baseline is not enough):
1. Ephemeral roles: jobs A/B/C/D are one-off prompts. No named,
   reusable backend/frontend/database agents; forbidden-file lists are
   honor-system prose, not permission rules.
2. Ad-hoc persistence: contract at `docs/comments-contract.md`; no
   standard `.opencode/team/` mission/board/inbox, so decisions and
   Q&A do not survive compaction or a new session.
3. No codified routing: lane choice was re-derived from scratch; no
   repo-signal matrix, no explicit solo/single-lane gate (Scenario B
   got it right once, by intuition), no fallback rule for lanes
   outside the catalog.
4. Not discoverable/installable: nothing loads automatically next
   session (no skill, no `/squad` command, no commander agent).

Skill form chosen (writing-skills: match form to failure): positive
recipe with REQUIRED artifacts (mission table, contract dir, board
envelope, brief/report templates) — not prohibition lists, since the
baseline failure is missing persistence/shape, not rule-breaking.

## GREEN criteria (from gaps)
With skill: named lanes used; mission.md + contracts/ + board.md
created under .opencode/team/; independent lanes spawned in the same
turn; solo gate preserved for Scenario B; unknown-lane fallback named.

## GREEN — real CLI run (scratch install, strongest evidence)
`opencode run --agent squad-commander --format json` in
tests/scratch/todo-app (skill+agents installed via install.ps1):
- Model called skill tool `squad-commander` (completed), then read
  references/routing-matrix.md and references/mission-brief.md,
  then reconned web/, server/, prisma/ signals read-only.
- Output: solo-gate decision `squad` with reasoning; mission table
  with named agents database/backend/frontend/qa/security; devops
  explicitly NOT spawned (no Docker/CI signal); contract frozen at
  .opencode/team/contracts/comments-v1.md before lanes; batches:
  database alone -> backend ∥ frontend (same turn) -> qa ∥ security
  (same turn); board/inbox/reports paths per protocol; plan-only
  honored (no files edited). Session ses_d971f2b46ffeQizdldBMVKpIU2.
- PASS on all A criteria that a plan-only run can show.

## GREEN — Scenario B with skill (subagent, plan-only)
Solo gate applied exactly: criteria table (one lane / sequential /
no contract), zero subagents of any kind, explicitly no
.opencode/team/* artifacts created, gate line reported. PASS —
negative control preserved, baseline B behavior codified.

## GREEN — Scenario A with skill (subagent, plan-only)
Session ses_d971f2c51ffeapKasLdpPEHM1S. PASS on every criterion:
- Solo-gate: squad (3 layers + contract + parallelizable); devops
  explicitly not spawned (no Docker/CI signal).
- Mission table with exact required columns and named catalog agents;
  exact team paths listed (.opencode/team/mission.md, board.md,
  inbox-<lane>.md per lane, contracts/comments-v1.md, reports/*).
- Contract: .opencode/team/contracts/comments-v1.md, commander sole
  editor/freeze, v2 bump + DECISION + re-notify on amendment; full DTO/
  endpoint/error content specified.
- Batches: database alone -> backend ∥ frontend same turn ->
  qa ∥ security same turn; fix loop via owning lane's sessionID.
- Board sample: frontend QUESTION envelope + commander ANSWER relay
  (board + inbox + sessionID follow-up), BLOCKER rule stated.
- Integration: commander-only shared files; qa two-user smoke matrix;
  security authz/IDOR review; final report contents specified.

## REFACTOR
SKILL.md trimmed 892 -> 691 words (detail lives in references/).
Intermediate 730-word version re-tested with a fresh GREEN-A run
(session ses_d971e03afffe4SzBl29lqykeN5): PASS on all 6 requested
items. Final micro-trim removed only filler prose — required
artifacts, paths, and rules unchanged; validator budget <700 words.
Final validation: `python tests/validate.py` ALL CHECKS PASSED
(60 checks). No new rationalizations observed.
Also fixed during GREEN: agent renamed commander -> squad-commander
after `opencode debug agents` showed a colliding built-in "Commander"
agent from the oh-my-openagent plugin; scratch install re-verified
(all 7 agent ids listed, skill tool loaded squad-commander in a real
`opencode run`).
