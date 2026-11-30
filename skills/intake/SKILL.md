---
name: intake
description: Resolve or interactively collect the user's source documents (master resume, target JD) into the plugin's template structures, and keep all user data in the user's workspace. Use at the start of any resume-tailor command that needs the user's resume or a job description.
user-invocable: false
---

# Intake

Resolve the user's source documents — or collect them *with* the user against a template — and keep all user data in the user's workspace, never inside the plugin.

## Where things live

- **Templates (read-only, in the plugin):** `${CLAUDE_PLUGIN_ROOT}/templates/` — structure only, never user data.
- **User data (read/write, in the user's working directory):** the `Resume/` library — see `${CLAUDE_PLUGIN_ROOT}/skills/resume-library/SKILL.md` for its structure, naming, and tracker. The master resume source lives at `Resume/Master/<LastName>_Master_Resume.md`.
- **JD:** an *input*, resolved from an argument, paste, URL, or `./jd.md`. A command that files a tailored resume also saves a copy of it beside that resume (see resume-library, Lineage), and its link goes in the tracker.
- **Hard rule:** never read or write the user's personal data inside `${CLAUDE_PLUGIN_ROOT}`. Templates there are read-only scaffolding.

## Resolving a document

For each needed document (resume or JD), in order — stop at the first hit:

1. **Explicit path/URL** in the command argument → use it (fetch URLs).
2. **Library / working-dir file** — resume at `Resume/Master/<LastName>_Master_Resume.md`, JD at `./jd.md` → use it.
3. **Content already pasted** in the conversation → use it.
4. **Nothing found → collect it** (below).

A command that files a document needs the master as `Resume/Master/<LastName>_Master_Resume.md` so it can record a version. When the master came from a path outside the library (a PDF, a `.docx`, any other file) or from a paste, save it there first as Markdown in the master-resume template's shape, asking first per the rules below, and never inventing what the source does not say. If a master is already there, take a snapshot of it before replacing it, so its edits keep their version.

## Collecting (the intake interview)

Build the missing document with the user against the matching template:

- **Resume →** open `${CLAUDE_PLUGIN_ROOT}/templates/master-resume.md`. Walk it section by section, asking targeted questions one cluster at a time (not a wall of fields). Push for numbers (%, $, users, latency, scale) — the Metrics vault is what later commands quantify from. Also capture a one–two-sentence **voice sample** in the user's own words — how they'd describe their work to a friend — into the template's Voice sample field; `authentic-voice` mirrors it. It's optional: if the user skips it, later commands use a neutral-human default. On first run, scaffold the library (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/init_library.py`); save the assembled resume to `Resume/Master/<LastName>_Master_Resume.md`, take a master snapshot (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/library.py snapshot`), and export the `.docx` per resume-library.
- **JD "from the board or anywhere" →** open `${CLAUDE_PLUGIN_ROOT}/templates/job-description.md`. If given a URL, fetch it; if pasted, parse it; if only a company/role, ask the user to paste the posting. Extract into the template's fields (role, level, category, must-haves, responsibilities, nice-to-haves, full posting). Keep it as a working input; its link goes into the tracker.

## Rules

- Ask before writing a file; offer the default path, let the user redirect.
- Collect only what the calling command needs — don't run a full resume intake just to write one bullet.
- Never fabricate the user's history to fill a template; leave blanks and flag them.
