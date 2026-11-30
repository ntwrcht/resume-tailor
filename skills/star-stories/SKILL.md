---
name: star-stories
description: Rules for building one specific, quantified STAR proof story mapped to a role's stated need. Use when a command needs a single piece of narrative evidence (cover-letter-writer).
user-invocable: false
---

# STAR Stories

Build one behavioral story that is specific, quantified, and aimed at what the role actually asked for.

## The STAR frame

- **Situation** — context in 1–2 sentences. Enough to set stakes, no more.
- **Task** — *your* specific responsibility and the constraint (deadline, ambiguity, conflict).
- **Action** — what **you** decided and did. First person, singular. This is 60% of the story.
- **Result** — quantified outcome + what you learned. Always land the metric (hand to `impact-bullets`).

Common failure: 80% Situation, 20% everything else. Force the ratio S:T:A:R ≈ 1:1:3:1.

## Pick the story against the role's pain

One story, chosen against the role's #1 stated need (hand to `ats-keywords` for the weighting). A more impressive story that demonstrates nothing they asked for loses to a modest one that demonstrates the top must-have.

## Depth for technical roles

- **SWE:** name the tradeoff (consistency vs availability, latency vs cost), the alternatives rejected, and why. Readers score reasoning, not the happy path.
- **PM:** name the hypothesis, the metric, the experiment, and what you did when it missed. "We shipped it" is not a result; the decision and the number are.

## Output contract

Return the story as **compressed prose** — the S/T/A/R frame is scaffolding for you, not headings on the page. The reader sees a paragraph. Land the quantified result.

Never invent a metric to complete the frame. If a story's number is assumed rather than known, flag it `⚠️ confirm:` and let the user supply it. A story with an honest gap beats a story with a fabricated number.
