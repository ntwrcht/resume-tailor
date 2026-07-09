# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`resume-tailor` is a **Claude Code plugin** (not a running app) — a career-development toolkit of 11 slash commands. There is no build step and no server. The "code" is authored Markdown (commands + skills) plus three small stdlib Python helper scripts. You develop it by editing those files, not by compiling anything.

## Commands (development / validation)

There is no test suite. Before opening a PR, run the same checks the README documents:

```bash
python3 -m py_compile scripts/*.py                    # scripts must compile
python3 scripts/init_library.py --root /tmp/rt-check  # smoke-test the scaffold
```

Note: this machine has `python3`, not `python` (the README/skills say `python`). Use `python3` when running scripts locally.

Run the helper scripts directly:

```bash
python3 scripts/init_library.py [--root DIR]          # idempotent Resume/ scaffold
python3 scripts/export.py SRC.md --to docx|pdf [-o OUT]
python3 scripts/track.py --company X --role Y --category Z --status Applied
```

## Architecture — four layers

Commands stay thin; all reusable knowledge lives in skills. Adding a capability is usually one new file.

- **`commands/*.md`** — one file per `/command`. Frontmatter (`description` / `argument-hint` / `allowed-tools`) + a short prompt body (aim < 40 lines). Commands orchestrate; they don't hold logic.
- **`skills/<name>/SKILL.md`** — six shared knowledge modules reused across commands: `intake`, `resume-library`, `ats-keywords`, `impact-bullets`, `star-stories`, `authentic-voice`. A command pulls one in by instructing Claude to read `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`. Put shared logic here, not in a command. `authentic-voice` guards the *genericness* half of authenticity (buzzword/AI tells, voice, variation); the honesty rule guards the *fabrication* half — every command that writes recruiter-facing prose applies it.
- **`templates/*.md`** — blank, read-only schemas (`master-resume`, `job-description`, `tailored-resume`). Structure only; never user data.
- **`scripts/*.py`** — deterministic helpers (scaffold, export, track). Stdlib-only core with **graceful degradation**: `export.py` falls back pandoc → python-docx → keep `.md`; `track.py` falls back `.xlsx` → `.csv`. Never fail silently — always tell the user how to enable the richer format.

**Data flow:** templates (in plugin) → `intake` skill collects details with the user → `Resume/` library (in the user's workspace).

## Non-negotiable invariants

These are enforced across every command and skill — preserve them in any change:

1. **User data never lives in the plugin.** Read/write personal data only in the user's `Resume/` library (their working directory), never under `${CLAUDE_PLUGIN_ROOT}`. Templates there are read-only scaffolding. Every command routes inputs through the `intake` skill and outputs through the `resume-library` skill to uphold this.
2. **Honesty rule — never fabricate.** Do not invent skills, tools, years, or metrics. Where a number is assumed, flag it inline as `⚠️ confirm: <assumption>`; where a requirement is genuinely missing, surface it as a gap with the nearest transferable evidence.
3. **`resume-library` is the single source of truth** for the `Resume/` folder structure, file naming (`<LastName>_<RoleTag>_<Company>_<MonYYYY>`), Category↔RoleTag mapping, and the application tracker schema. Any command that writes a deliverable follows it and logs a tracker row via `scripts/track.py`.

## Keep the docs in sync

Any change to this plugin must be reflected in **both `CLAUDE.md` and `README.md`** in the same change — they are a matched pair, not one canonical and one derived. Before finishing a change, reconcile it against both:

- **Add/rename/remove a command** → update the `README.md` Usage table (and file-output column) **and** this file's command counts / document-producing list.
- **Change the `Resume/` structure, naming, tracker schema, or Category↔RoleTag map** → update the `resume-library` skill (source of truth), the README library/tracker sections, and any example here.
- **Change a script's flags, fallback chain, or dependencies** → update the README commands/prerequisites **and** this file's Commands section.
- **Change an invariant** (data location, honesty rule, thin-command rule) → update both docs' statements of it.

If a change makes the two docs disagree, that is a bug to fix before the change is done.

## Conventions

- Reference skills and templates with the `${CLAUDE_PLUGIN_ROOT}/...` variable, never relative or absolute paths.
- Four commands produce filed documents (`tech-resume-optimizer`, `cover-letter-writer`, and the master/tailored resume paths); the rest only return analysis. Document-producing commands must scaffold via `init_library.py`, save the `.md` source alongside the exported deliverable, and update the tracker.
- Lead outputs with the conclusion (coverage verdict, ranked gaps) — pyramid principle.

## Not part of the deliverable

`.agents/` and `.claude/` (the `grill-me` / `grilling` skills) are local dev tooling for *building* this plugin, pinned in `skills-lock.json` and git-ignored. Don't treat them as shipped code. The `Resume/` folder is generated user data and is also git-ignored.
