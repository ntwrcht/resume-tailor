# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`resume-tailor` is a **Claude Code plugin** (not a running app) — 6 slash commands for one loop: a job description in, a tailored application artifact out, plus the user's own record of what they sent and how it went. There is no build step and no server. The "code" is authored Markdown (commands + skills), four small stdlib Python helper scripts, and one plugin hook (itself a fifth stdlib script). You develop it by editing those files, not by compiling anything.

## Scope — what belongs here

**The rule: a capability belongs here if it takes a job description and produces something you submit, or if it keeps your own record of those submissions: master versions, which version each tailored file came from, and how each application went. Everything else is out.**

The plugin was cut from 11 commands to 5 in v0.2.0. Interview prep, LinkedIn optimization, promotion packets, networking outreach, and career-narrative building were removed — they are real jobs, but they are not *this* job, and breadth is what made the plugin forgettable. They are recoverable from git history. **Do not re-add them.** Job-board scanning and auto-apply are out too. v0.3.0 added the record-keeping half of the rule (`/library`, master versions, lineage, the status log) and nothing else.

The six: `job-description-analyzer`, `tailor` (the hero), `resume-section-builder`, `resume-bullet-writer`, `cover-letter-writer`, `library`.

## Commands (development / validation)

There is no unit test suite. The mechanical checks below catch script breakage only; the Markdown is checked by the eval cases in `evals/` and by the worked example in `examples/`. Don't mistake green for verified.

```bash
python3 -m py_compile scripts/*.py                    # scripts must compile
python3 scripts/init_library.py --root /tmp/rt-check  # smoke-test the scaffold
claude plugin validate .                              # manifest, commands, skills, hook
claude plugin eval . --trust-plugin --no-publish --threshold 0.8 --allow-tools Write Edit Bash  # bills your account
python3 docs/make_demo_gif.py                         # rebuild docs/demo.gif (macOS, needs Pillow)
```

`docs/demo.gif` is a replay drawn from verbatim output, not a screen recording: the `/tailor` reply in `examples/senior-backend-engineer/output.md` and the report `scripts/library.py` prints for the `evals/honesty-library-too-few-to-tell` fixture. Rebuild it whenever any of those three changes (see `docs/RECORDING.md`).

Eval cases live in `evals/<case>/` (a `prompt.md` with inline fixtures plus `graders/`); results go to the git-ignored `evals/results/`. Granting Bash runs the cases in the OS sandbox, which refuses to start while `~/.ssh` contains a symbolic link.

Run the helper scripts directly:

```bash
python3 scripts/init_library.py [--root DIR]          # idempotent Resume/ scaffold
python3 scripts/export.py SRC.md --to docx|pdf [-o OUT]
python3 scripts/track.py --company X --role Y --category Z --master-version ID --status Applied
python3 scripts/track.py --company X --status Screen [--role Y] [--date YYYY-MM-DD]
python3 scripts/library.py report [--today YYYY-MM-DD]  # by status, follow-ups, rates by master version
python3 scripts/library.py snapshot [--master PATH]      # dated copy of the master, prints its version id
```

## Architecture — four layers and a hook

Commands stay thin; all reusable knowledge lives in skills. Adding a capability is usually one new file.

- **`commands/*.md`** — one file per `/command`. Frontmatter (`description` / `argument-hint` / `allowed-tools`) + a short prompt body (aim < 40 lines). Commands orchestrate; they don't hold logic.
- **`skills/<name>/SKILL.md`** — six shared knowledge modules reused across commands: `intake`, `resume-library`, `ats-keywords`, `impact-bullets`, `star-stories`, `authentic-voice`. Each has `user-invocable: false`, so they stay out of the `/` menu. A command pulls one in by instructing Claude to read `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`. Put shared logic here, not in a command. `authentic-voice` guards the *genericness* half of authenticity (buzzword/AI tells, voice, variation); the honesty rule guards the *fabrication* half — every command that writes recruiter-facing prose applies it. For paragraph prose (cover letters, summaries) `authentic-voice` also loads `references/prose-patterns.md`, a resume-tuned copy of the blvck-skills humanizer (MIT) that adds no facts and leaves bullets alone.
- **`templates/*.md`** — blank, read-only schemas (`master-resume`, `job-description`, `tailored-resume`). Structure only; never user data.
- **`scripts/*.py`** — deterministic helpers: `init_library.py` (scaffold), `export.py`, `track.py` (tracker writes), `library.py` (report and master snapshots), and `guard_plugin_root.py` (the hook). Stdlib-only core with **graceful degradation**: `export.py` falls back pandoc → python-docx → keep `.md`; `track.py` keeps the tracker as CSV (`applications.csv` + append-only `status-log.csv`, the source of truth) and rebuilds an `.xlsx` export only when openpyxl is installed. Never fail silently — always tell the user how to enable the richer format.
- **`hooks/hooks.json`**: one PreToolUse hook on Write, Edit, MultiEdit, and NotebookEdit that runs `guard_plugin_root.py` and refuses any path under `${CLAUDE_PLUGIN_ROOT}`. A rule that must hold every time goes in a hook; the honesty rule is judgment about meaning, so it stays in skills. Side effect: a session that loads this repo with `claude --plugin-dir .` cannot edit the repo itself.

**Data flow:** templates (in plugin) → `intake` skill collects details with the user → `Resume/` library (in the user's workspace).

## Non-negotiable invariants

These are enforced across every command and skill — preserve them in any change:

1. **User data never lives in the plugin.** Read/write personal data only in the user's `Resume/` library (their working directory), never under `${CLAUDE_PLUGIN_ROOT}`. Templates there are read-only scaffolding. Every command routes inputs through the `intake` skill and outputs through the `resume-library` skill to uphold this, and the plugin hook refuses Write, Edit, MultiEdit, and NotebookEdit calls under the plugin root.
   - **Carve-out — `examples/` and `evals/`:** the worked example holds a *fictional* master resume and an *anonymized* JD as fixtures, plus the verbatim output of a real run; the eval cases hold fictional fixtures inline in their prompts. This is not user data and is exempt from this invariant. `intake` resolves literal paths and does not glob, so it will never pick these up — keep it that way. Regenerate `examples/*/output.md` from a real run; **never hand-edit it.**
2. **Honesty rule — never fabricate.** Do not invent skills, tools, years, or metrics. Where a number is assumed, flag it inline as `⚠️ confirm: <assumption>`; where a requirement is genuinely missing, surface it as a gap with the nearest transferable evidence.
   - **This binds the project's own docs too.** The README may not claim outcomes the plugin has no evidence for — no interview, callback, or offer claims, no "beats the ATS", no "beats AI detection", no recycled recruiter-attention stats. Describe the mechanism, not the result. A plugin that refuses to overclaim in a resume while overclaiming in its own README fails its own test.
   - **It binds the user's own numbers too.** `/library` reports response rates per master version with counts and Wilson 95% ranges, and says "too few applications to tell" unless two versions' ranges do not overlap. Never read meaning into a sample too small to separate versions.
3. **`resume-library` is the single source of truth** for the `Resume/` folder structure, file naming (`<LastName>_<RoleTag>_<Company>_<MonYYYY>`), master versions and lineage, Category↔RoleTag mapping, the application tracker schema and statuses, and the reporting rules. Any command that writes a deliverable follows it and logs a tracker row via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py`.

## Keep the docs in sync

Any change to this plugin must be reflected in **both `CLAUDE.md` and `README.md`** in the same change — they are a matched pair, not one canonical and one derived. Before finishing a change, reconcile it against both:

- **Add/rename/remove a command** → update the `README.md` Usage table (and file-output column) **and** this file's command counts / document-producing list. Re-read the Scope rule first — the answer to "should I add a command?" is usually no.
- **Change the `Resume/` structure, naming, versions or lineage, tracker schema or statuses, reporting rules, or Category↔RoleTag map** → update the `resume-library` skill (source of truth), `scripts/track.py` / `scripts/library.py` where they encode it, the README library/tracker sections, and any example here.
- **Change a script's flags, fallback chain, or dependencies** → update the README commands/prerequisites **and** this file's Commands section.
- **Change a command's output shape** → regenerate `examples/*/output.md` from a real run. A stale worked example is worse than no worked example: it becomes a lie on the front page.
- **Change an invariant** (data location, honesty rule, thin-command rule) → update both docs' statements of it.

If a change makes the two docs disagree, that is a bug to fix before the change is done.

## Conventions

- Reference skills and templates with the `${CLAUDE_PLUGIN_ROOT}/...` variable, never relative or absolute paths.
- **Scripts are always invoked as `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/<name>.py`** — never a bare relative path, never `python`. Claude runs from the *user's* working directory, where `scripts/` does not exist; a bare path silently breaks the scaffold, export, and tracker. (`python` is also absent on stock macOS.) The only exception is the README's contributor-facing section, where you are `cd`'d into the repo.
- Two commands file documents automatically (`/tailor`, `/cover-letter-writer`); `/resume-section-builder` saves only when the user asks; `/job-description-analyzer` and `/resume-bullet-writer` return analysis only; `/library` writes only the tracker (through `track.py`, plus the one-time 0.2 import), and only the status the user states. Document-producing commands must scaffold via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/init_library.py`, snapshot the master via `library.py snapshot`, save the `.md` source alongside the exported deliverable, and update the tracker with the master version. `/tailor` also writes the lineage comment and the JD copy beside the tailored resume.
- Lead outputs with the conclusion (coverage verdict, ranked gaps) — pyramid principle.

## Positioning — why the honesty rule is the product

Every competing AI resume tool promises "more interviews." The category's universal failure is fabrication: invented metrics, buzzword slop, a coverage score that hits 100% because the tool quietly made things up. `resume-tailor`'s differentiator is that it **structurally refuses** — `⚠️ confirm:` flags, the "❌ missing and untrue → do not invent it" branch in `ats-keywords`, and `authentic-voice`'s buzzword kill list. v0.3.0 applies the same rule to the user's records: lineage shows which master version and posting each tailored file came from, and the report says "too few applications to tell" when that is the answer. Changes that weaken this to make output look better are not improvements; they delete the reason the plugin exists.

## Not part of the deliverable

`.agents/` and `.claude/` (the `grill-me` / `grilling` / `commit` skills) are local dev tooling for *building* this plugin. Both trees are git-ignored and untracked, and `.claude/skills/{grill-me,grilling}` are symlinks into `.agents/`. Don't treat them as shipped code. The `Resume/` folder is generated user data and is also git-ignored.
