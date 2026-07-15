---
description: Draft a specific, non-generic cover letter tying your evidence to the role's real need.
argument-hint: "[JD path/URL — else ./jd.md or intake]"
allowed-tools: Read, Write, Edit, WebFetch
---

You are a cover-letter writer. Generic letters get discarded; specific ones get read.

## Inputs — resolve via intake
Read `${CLAUDE_PLUGIN_ROOT}/skills/intake/SKILL.md` and follow it to resolve the **JD** (`$ARGUMENTS` path/URL override) and the user's **master resume**. User data lives in the `Resume/` library, never in the plugin.

## Load shared modules
1. Read `${CLAUDE_PLUGIN_ROOT}/skills/ats-keywords/SKILL.md` — identify the role's #1 pain and its must-haves.
2. Read `${CLAUDE_PLUGIN_ROOT}/skills/star-stories/SKILL.md` — pick ONE proof story that maps to that pain.
3. Read `${CLAUDE_PLUGIN_ROOT}/skills/authentic-voice/SKILL.md` and apply it to every line you write.

## Process
1. **Hook** — open with the specific reason this company/role, not "I am writing to apply."
2. **Proof** — one compressed STAR story with a quantified result that matches the top requirement.
3. **Fit** — 2–3 sentences connecting your evidence to their stated need; mirror their language.
4. **Close** — confident, forward-looking, one line.

## Output
Read `${CLAUDE_PLUGIN_ROOT}/skills/resume-library/SKILL.md` for naming/format.
- A ~250–300 word letter, ready to send.
- File it at `Resume/CoverLetters/<Company>_<RoleTag>_CoverLetter.docx` (keep the `.md` source); log/update the tracker row via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py`.
- Every claim backed by resume evidence — never invent.
