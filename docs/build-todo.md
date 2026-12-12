# Build checklist — squad-commander skill (writing-skills TDD)

## RED — baseline without skill
- [x] Scenario A (full-stack feature): strong baseline (contract-first, parallel B∥C) but ephemeral roles, ad-hoc contract path, no durable board, no routing/solo-gate codification, nothing installable
- [x] Scenario B (frontend-only bugfix): baseline CORRECT solo (no spawn) — negative control; skill must not force delegation on tiny single-lane tasks
- [x] Baseline failures identified → skill form = positive recipe with REQUIRED artifacts (mission table, contract dir, board envelope, brief/report templates)

## GREEN — write minimal skill + agents
- [x] Skill id `squad-commander` (lowercase kebab), frontmatter name + description starting "Use when..." (triggers only, no workflow summary)
- [x] Keywords: delegate, parallel, multi-agent lanes, commander, full-stack, backend/frontend/database, /squad
- [x] SKILL.md: overview, solo gate, 6-step recipe, quick-reference table, worked example, common mistakes, red flags (691 words)
- [x] references/: routing-matrix.md (signals→lane, dependencies, solo gate, unknown-lane fallback), comm-protocol.md (board/inbox envelope + relay loop), mission-brief.md (templates)
- [x] agents/: squad-commander (primary, spawns only catalog+explore+general; named squad-* to avoid oh-my-openagent "Commander" collision), backend/frontend/database/qa/devops/security (subagent, spawn denied; qa/security edit-denied)
- [x] commands/squad.md (/squad → agent squad-commander, $ARGUMENTS), opencode.example.jsonc, install.ps1 + install.sh, README (VI+EN), LICENSE MIT
- [x] Scenarios WITH skill verified: real `opencode run --agent squad-commander` (skill tool load + recon + mission batches), GREEN-A subagent, GREEN-B solo gate — all PASS

## REFACTOR — close loopholes
- [x] Rationalization table + red flags in SKILL.md (from baseline gaps, not hypotheticals)
- [x] Trimmed 892 → 691 words; intermediate version re-tested PASS; final validator ALL PASS (60 checks)
- [x] Collision fix: renamed agent file commander.md → squad-commander.md everywhere; scratch reinstall + `opencode debug agents` re-verified

## Quality checks
- [x] Quick-reference table + common mistakes in SKILL.md; no narrative storytelling
- [x] Paths inside skill are relative to skill dir (references/...), verified in real skill load
- [x] Discovery validated with real OpenCode in scratch project (install.ps1 → debug agents → opencode run)

## Deployment
- [x] git init + commit in Documents\opencode-squad-commander
- [ ] Push to GitHub — waiting on user: create empty repo `opencode-squad-commander`, then `git remote add` + `git push` (exact commands in README)
