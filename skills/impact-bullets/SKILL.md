---
name: impact-bullets
description: Rules for writing quantified, high-signal resume bullets from raw experience. Use when a command needs to turn work into achievement bullets (resume-bullet-writer, tailor, resume-section-builder).
user-invocable: false
---

# Impact Bullets

Turn raw work into achievement bullets that survive a 6-second skim and an ATS pass.

## The XYZ ingredients

A strong bullet holds three things — **outcome [X], measured by [Y], by doing [Z]** — but this is a checklist of ingredients, not a template to clone. Lead with the outcome; the reader wants the result first (pyramid principle). Vary the surface form across bullets so they don't all read identically — voice and variation are `authentic-voice`'s job.

- Weak: "Responsible for the checkout API."
- Strong: "Cut checkout p95 latency 40% (2.1s→1.3s) by sharding the orders table and adding a read replica."

## Non-negotiables

1. **Start with a strong past-tense action verb.** Shipped, cut, drove, scaled, led, automated, migrated. Never "responsible for", "helped with", "worked on".
2. **Quantify from real numbers.** %, $, time, count, scale (QPS, users, rows), taken from the user's material and Metrics vault. When the material has no number, either use a proxy the user's own material supports (e.g. "for ~50k MAU" when the notes say the app has about 50k monthly users) and flag it, or leave a bare placeholder such as `[N]` or `[X min]` and ask for the figure. A placeholder never carries a sample number: write `[N%]`, not `[99%+]`. A question asking for a figure offers no example figure either, so the user answers from memory, not from yours.
3. **Show the mechanism.** The "by doing Z" is what proves *you* did it, not your team.
4. **One achievement per bullet.** Split compound bullets.
5. **Front-load keywords.** The scannable first 5–7 words carry the signal.

## Seniority calibration

- **IC / junior:** scope = the task and its direct metric.
- **Senior / staff:** scope = ambiguity resolved, systems designed, other engineers unblocked, cross-team influence.
- **PM:** scope = user outcome + business metric (NSM / L1). Frame as problem → decision → measured result, not feature shipped.
- **Manager / lead:** scope = team outcomes, hiring, process, and the multiplier effect.

## Domain angles

- **Software engineering:** latency, throughput, cost, reliability (SLO/error budget), incident reduction, test coverage, build time, migration blast radius.
- **Product management:** activation, retention, conversion, revenue, NSM movement, experiments run, decisions made under uncertainty (JTBD framing).

## Anti-patterns to strip

- Adjective soup ("dynamic, results-driven"). Delete.
- Duties copied from a job description.
- Metrics with no baseline ("improved performance" → improved *from what to what*).
- Two facts merged into one span or count that the source keeps apart ("led 12 launches across 4 years" when the notes give the 12 launches and the 4 years separately).
- First person ("I"), articles clutter, and passive voice.

## Output contract

Return bullets as a plain list. For each rewritten bullet that holds an assumed number or a placeholder, end **the bullet's own line** with `⚠️ confirm: <assumption>`, so the flag can never be read apart from the number it covers. Run every line through `authentic-voice` — strip buzzwords, keep the person's real voice, don't clone one mold.
