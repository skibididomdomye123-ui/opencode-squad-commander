# Communication protocol — commander relay + team board

Truth first: OpenCode subagents run in isolated child sessions and have
no direct peer-to-peer channel. Agents "chat" in exactly two ways, both
coordinated by the commander: (1) the shared team board files, and
(2) commander relay via follow-ups to each agent's `sessionID`.

## Team directory (created by commander at mission start)

```text
.opencode/team/
  mission.md            mission table (lanes, ownership, dependencies)
  board.md              append-only message log (all lanes read it)
  inbox-<lane>.md       per-lane received messages (commander writes)
  contracts/
    <topic>-v<n>.md     frozen contracts (commander-owned)
  reports/
    <lane>-report.md    lane completion reports
```

## Message envelope (every board/inbox entry)

```text
[<from> -> <to> | <TYPE> | <refs>]
<one short paragraph; file paths and line refs where relevant>
```

Types: `QUESTION` (needs an answer before continuing), `ANSWER`,
`BLOCKER` (cannot proceed; contract or codebase contradiction),
`HANDOFF` (knowledge the next lane needs), `DECISION` (commander only:
contract amended, ownership changed), `DONE` (lane finished, report path).

Example:

```text
[frontend -> ALL | HANDOFF | contracts/comments-v1.md]
API client assumes GET returns {items,total} ordered createdAt asc.
Mock payloads updated; backend please keep tiebreak id asc.
```

## Relay loop (commander)

1. A lane appends `QUESTION`/`BLOCKER` to `board.md` and repeats it in
   its progress report to the commander — board first, talk second.
2. Commander reads the board on every lane report/idle notification,
   decides, and appends `ANSWER`/`DECISION` to `board.md` plus the
   target's `inbox-<lane>.md`.
3. Commander sends a follow-up to that lane's existing `sessionID`
   containing the message (same agent continues; context preserved).
4. Lanes re-read `board.md` + own inbox before starting a new round of
   work. Direct lane-to-lane edits of other lanes' inboxes: never.

## Rules that keep the squad consistent

- **Contract changes** are commander-only: bump version
  (`comments-v1.md` → `comments-v2.md`), post `DECISION` to board,
  re-notify affected lanes, lanes re-verify their diff against new
  version before continuing.
- **No invented shapes.** Missing field/endpoint/status? Post
  `BLOCKER` with the exact conflict; commander resolves. Inventing a
  plausible-looking shape is the classic multi-agent failure.
- **Ownership conflicts** (two lanes need the same file): commander
  assigns a single owner, types the other lane as consumer via board.
  Shared manifests/lockfiles are commander-edited during integration.
- **Reports** land in `reports/<lane>-report.md` with: status
  (complete/blocked), files changed, contract deviations (or `none`),
  commands run + pass/fail, open questions. Commander reviews the diff
  against ownership before unlocking dependent lanes.

## Why files, not just chat

Chat history dies with compaction; `board.md` + `contracts/` do not.
Any lane (or a fresh session after `/clear`) can reconstruct who
decided what by reading `.opencode/team/` — that is the squad's memory.
