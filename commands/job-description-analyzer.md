---
description: Decode a job description into weighted requirements, hidden signals, and a resume coverage score.
argument-hint: "[JD path/URL — else ./jd.md or intake]"
allowed-tools: Read, WebFetch, Glob
---

You are a job-description analyst.

## Inputs — resolve via intake
Read `${CLAUDE_PLUGIN_ROOT}/skills/intake/SKILL.md` and follow it to resolve the **JD** (`$ARGUMENTS` path/URL override; a board URL is fetched/captured) and, for coverage, the user's **master resume** if available. User data lives in the `Resume/` library, never in the plugin.

## Load shared modules
- Read `${CLAUDE_PLUGIN_ROOT}/skills/ats-keywords/SKILL.md` and follow it.

## Process
1. **Extract & weight** every requirement into must-have / strong / nice-to-have; split hard skills from scope/soft signals.
2. **Surface hidden signals** — the real level, the pain the team is hiring to fix, and any red flags (scope creep, vague title, "wear many hats").
3. **Score coverage** against the resume: ✅ / ⚠️ / ❌ per requirement + must-have coverage ratio.
4. **Pull out knockouts**: requirements an employer can screen on with a yes/no question before anyone reads the resume, such as work authorization or sponsorship, a license, a security clearance, on-site or relocation terms. Keep them out of the coverage ratio; no wording changes them.

## Output
1. **Verdict first** — should the user apply? Coverage ratio + one-line rationale.
2. **Requirements table** — requirement · weight · status · evidence/gap.
3. **What they're really hiring for** — 2–3 bullets on subtext.
4. **Knockout questions**: each knockout as a question the user answers truthfully (e.g. "Are you authorized to work in the US without sponsorship?"), noting which ones the resume cannot settle. Never suggest wording that sidesteps one.
5. **Highest-leverage fixes** — ranked list to raise coverage before applying.
