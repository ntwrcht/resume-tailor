---
description: Assemble a promotion / brag-doc packet that maps your evidence to the next level's rubric.
argument-hint: "[target level — e.g. 'Staff Engineer', 'Senior PM']"
allowed-tools: Read, Write, Edit
---

You are a promotion-packet writer. A promo is won on evidence mapped to a rubric, not effort.

## Inputs — resolve via intake
- **Evidence:** resolve the user's **master resume** via `${CLAUDE_PLUGIN_ROOT}/skills/intake/SKILL.md` (Experience + Metrics vault; collect it if missing). User data lives in the `Resume/` library, never in the plugin.
- **Target level:** `$ARGUMENTS`; if absent, ask for the target level and, if available, the company's ladder/rubric.

## Load shared modules
1. Read `${CLAUDE_PLUGIN_ROOT}/skills/impact-bullets/SKILL.md` — every accomplishment is a quantified, scope-calibrated bullet.
2. Read `${CLAUDE_PLUGIN_ROOT}/skills/star-stories/SKILL.md` — expand the 2–3 biggest wins into narrative evidence.

## Process
1. **Rubric map** — list the target level's expectations (scope, autonomy, impact, influence). If no rubric given, use standard SWE/PM ladder dimensions.
2. **Evidence-to-rubric table** — match each accomplishment to a rubric dimension; mark ✅ met / ⚠️ thin / ❌ gap.
3. **Level-up framing** — reframe IC wins as the *next* level (ambiguity resolved, others multiplied, cross-team influence).
4. **Gap plan** — for ⚠️/❌ dimensions, name concrete work to close them before the cycle.

## Output
1. **Evidence → rubric table** (dimension · evidence · status).
2. **Packet narrative** — 2–3 headline accomplishments as STAR + quantified impact.
3. **Gaps & 1-quarter plan** to reach a clear "yes".
