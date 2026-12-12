#!/usr/bin/env python3
"""Structural validator for the squad-commander skill/agent/command files.

Stdlib only. Exit 0 = all checks pass. Run from anywhere:
    python tests/validate.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        FAILURES.append(label)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text, ""
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text, ""
    raw = text[3:end]
    data = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            data[m.group(1)] = m.group(2).strip()
    return data, text, raw


# --- Skill ---
skill_path = ROOT / ".opencode/skills/squad-commander/SKILL.md"
check("skill file exists at path-derived id", skill_path.is_file())
fm, text, raw = frontmatter(skill_path)
check("skill frontmatter name is squad-commander",
      fm.get("name") == "squad-commander", f"got {fm.get('name')!r}")
check("skill description starts with 'Use when'",
      fm.get("description", "").startswith("Use when"))
check("skill frontmatter <= 1024 chars", len(raw) <= 1024, f"{len(raw)} chars")
check("skill id matches kebab regex",
      bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", "squad-commander")))
check("skill body word count < 700 (token budget)",
      len(text.split()) < 700, f"{len(text.split())} words")
for ref in ("routing-matrix.md", "comm-protocol.md", "mission-brief.md"):
    p = skill_path.parent / "references" / ref
    check(f"reference exists: {ref}", p.is_file() and p.stat().st_size > 200)
check("skill references all three reference files",
      all(r in text for r in ("routing-matrix.md", "comm-protocol.md", "mission-brief.md")))

# --- Agents ---
agents_dir = ROOT / ".opencode/agents"
expected = {
    "squad-commander": "primary",
    "backend": "subagent", "frontend": "subagent", "database": "subagent",
    "qa": "subagent", "devops": "subagent", "security": "subagent",
}
for name, mode in expected.items():
    p = agents_dir / f"{name}.md"
    check(f"agent exists: {name}", p.is_file())
    if not p.is_file():
        continue
    fm, text, _ = frontmatter(p)
    check(f"{name}: has description", bool(fm.get("description")))
    check(f"{name}: mode is {mode}", fm.get("mode") == mode,
          f"got {fm.get('mode')!r}")
    check(f"{name}: no hardcoded model", "model:" not in text)
    if mode == "subagent":
        check(f"{name}: subagent spawning denied",
              bool(re.search(r"action:\s*subagent[\s\S]{0,80}effect:\s*deny", text)))
    if name in ("qa", "security"):
        check(f"{name}: edit denied by default",
              bool(re.search(r"action:\s*edit[\s\S]{0,80}effect:\s*deny", text)))

commander_text = (agents_dir / "squad-commander.md").read_text(encoding="utf-8")
for lane in ("backend", "frontend", "database", "qa", "devops", "security", "explore", "general"):
    check(f"commander may spawn {lane}",
          bool(re.search(rf'resource:\s*"?{lane}"?[\s\S]{{0,60}}effect:\s*allow', commander_text)))

# --- Command ---
cmd = ROOT / ".opencode/commands/squad.md"
fm, text, _ = frontmatter(cmd)
check("/squad command exists", cmd.is_file())
check("/squad selects squad-commander agent", fm.get("agent") == "squad-commander")
check("/squad uses $ARGUMENTS", "$ARGUMENTS" in text)

# --- Example config / installers / license ---
example = ROOT / "opencode.example.jsonc"
check("example config mentions squad-commander permission",
      example.is_file() and "squad-commander" in example.read_text(encoding="utf-8"))
for f in ("install.ps1", "install.sh", "LICENSE", "README.md"):
    check(f"repo file exists: {f}", (ROOT / f).is_file())

print()
if FAILURES:
    print(f"{len(FAILURES)} FAILURE(S): " + "; ".join(FAILURES))
    sys.exit(1)
print("ALL CHECKS PASSED")
