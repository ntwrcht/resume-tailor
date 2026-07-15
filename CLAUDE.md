# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`resume-tailor` is a **Claude Code plugin** (not a running app) — 5 slash commands for one loop: a job description in, a tailored application artifact out. There is no build step and no server. The "code" is authored Markdown (commands + skills) plus three small stdlib Python helper scripts. You develop it by editing those files, not by compiling anything.

## Scope — what belongs here

**The rule: per-JD + produces an application artifact = in. Everything else = out.**

The plugin was cut from 11 commands to 5 in v0.2.0. Interview prep, LinkedIn optimization, promotion packets, networking outreach, and career-narrative building were removed — they are real jobs, but they are not *this* job, and breadth is what made the plugin forgettable. They are recoverable from git history. **Do not re-add them.** A capability that doesn't take a JD and doesn't produce something the user submits does not belong here.

The five: `job-description-analyzer`, `tailor` (the hero), `resume-section-builder`, `resume-bullet-writer`, `cover-letter-writer`.

## Commands (development / validation)

There is no test suite. The mechanical checks below catch script breakage only — most of this plugin is Markdown, and they verify none of it. Don't mistake green for verified; the worked example in `examples/` is the real end-to-end test.

```bash
python3 -m py_compile scripts/*.py                    # scripts must compile
python3 scripts/init_library.py --root /tmp/rt-check  # smoke-test the scaffold
```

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
   - **Carve-out — `examples/`:** the worked example holds a *fictional* master resume and an *anonymized* JD as fixtures, plus the verbatim output of a real run. This is not user data and is exempt from this invariant. `intake` resolves literal paths and does not glob, so it will never pick these up — keep it that way. Regenerate `examples/*/output.md` from a real run; **never hand-edit it.**
2. **Honesty rule — never fabricate.** Do not invent skills, tools, years, or metrics. Where a number is assumed, flag it inline as `⚠️ confirm: <assumption>`; where a requirement is genuinely missing, surface it as a gap with the nearest transferable evidence.
   - **This binds the project's own docs too.** The README may not claim outcomes the plugin has no evidence for — no interview, callback, or offer claims, no "beats the ATS", no recycled recruiter-attention stats. Describe the mechanism, not the result. A plugin that refuses to overclaim in a resume while overclaiming in its own README fails its own test.
3. **`resume-library` is the single source of truth** for the `Resume/` folder structure, file naming (`<LastName>_<RoleTag>_<Company>_<MonYYYY>`), Category↔RoleTag mapping, and the application tracker schema. Any command that writes a deliverable follows it and logs a tracker row via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py`.

## Keep the docs in sync

Any change to this plugin must be reflected in **both `CLAUDE.md` and `README.md`** in the same change — they are a matched pair, not one canonical and one derived. Before finishing a change, reconcile it against both:

- **Add/rename/remove a command** → update the `README.md` Usage table (and file-output column) **and** this file's command counts / document-producing list. Re-read the Scope rule first — the answer to "should I add a command?" is usually no.
- **Change the `Resume/` structure, naming, tracker schema, or Category↔RoleTag map** → update the `resume-library` skill (source of truth), the README library/tracker sections, and any example here.
- **Change a script's flags, fallback chain, or dependencies** → update the README commands/prerequisites **and** this file's Commands section.
- **Change a command's output shape** → regenerate `examples/*/output.md` from a real run. A stale worked example is worse than no worked example: it becomes a lie on the front page.
- **Change an invariant** (data location, honesty rule, thin-command rule) → update both docs' statements of it.

If a change makes the two docs disagree, that is a bug to fix before the change is done.

## Conventions

- Reference skills and templates with the `${CLAUDE_PLUGIN_ROOT}/...` variable, never relative or absolute paths.
- **Scripts are always invoked as `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/<name>.py`** — never a bare relative path, never `python`. Claude runs from the *user's* working directory, where `scripts/` does not exist; a bare path silently breaks the scaffold, export, and tracker. (`python` is also absent on stock macOS.) The only exception is the README's contributor-facing section, where you are `cd`'d into the repo.
- Two commands file documents automatically (`/tailor`, `/cover-letter-writer`); `/resume-section-builder` saves only when the user asks; `/job-description-analyzer` and `/resume-bullet-writer` return analysis only. Document-producing commands must scaffold via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/init_library.py`, save the `.md` source alongside the exported deliverable, and update the tracker.
- Lead outputs with the conclusion (coverage verdict, ranked gaps) — pyramid principle.

## Positioning — why the honesty rule is the product

Every competing AI resume tool promises "more interviews." The category's universal failure is fabrication: invented metrics, buzzword slop, a coverage score that hits 100% because the tool quietly made things up. `resume-tailor`'s differentiator is that it **structurally refuses** — `⚠️ confirm:` flags, the "❌ missing and untrue → do not invent it" branch in `ats-keywords`, and `authentic-voice`'s buzzword kill list. Changes that weaken this to make output look better are not improvements; they delete the reason the plugin exists.

## Not part of the deliverable

`.agents/` and `.claude/` (the `grill-me` / `grilling` / `commit` skills) are local dev tooling for *building* this plugin. Both trees are git-ignored and untracked, and `.claude/skills/{grill-me,grilling}` are symlinks into `.agents/`. Don't treat them as shipped code. The `Resume/` folder is generated user data and is also git-ignored.
