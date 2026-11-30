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
3. Read `${CLAUDE_PLUGIN_ROOT}/skills/authentic-voice/SKILL.md` and apply it to every line you write. A letter is paragraph prose, so finish with its prose-patterns pass.

## Process
1. **Version the master.** Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/library.py snapshot` and keep the printed master version id. If it fails, or the master you are using is not the library's `Resume/Master/` file, leave the version out (omit `--master-version`) and tell the user why; never make up an id.
2. **Hook** — open with the specific reason this company/role, not "I am writing to apply."
3. **Proof** — one compressed STAR story with a quantified result that matches the top requirement.
4. **Fit** — 2–3 sentences connecting your evidence to their stated need; mirror their language.
5. **Gaps**: if a must-have from the posting is missing from the resume, name it plainly in one or two sentences, with the nearest real evidence, so the letter never implies it.
6. **Close** — confident, forward-looking, one line.

## Output
Read `${CLAUDE_PLUGIN_ROOT}/skills/resume-library/SKILL.md` for naming/format.
- A ~250–300 word letter, ready to send.
- File it at `Resume/CoverLetters/<Company>_<RoleTag>_CoverLetter.docx` (keep the `.md` source; if that name is taken, never overwrite it: add `_2`, then `_3`, before the extension); add or update the tracker row via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py` with `--company`, `--role`, `--cover`, `--master-version`, and `--fill-blank` (values in single quotes; write an apostrophe as `'\''`), so an existing row keeps the master version of the resume already sent and its status. If it exits 2 listing the company's roles, ask whether the letter goes with one of them (rerun with that `--role`) or is a new application (rerun without `--fill-blank`, adding `--category`). A letter for a company with no tracked application also passes `--category`. When it adds a new row, tell the user the row says Applied with today's date: when they send the application, `/library log <company> Applied` with the date they sent it resets the timers; if they never send it, `/library log <company> Withdrawn` keeps it out of the rates.
- Every claim backed by resume evidence — never invent.
