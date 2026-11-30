---
name: authentic-voice
description: Rules for making generated resume prose read as authentically human — strip generic AI and buzzword tells, mirror the user's captured voice when one exists, and let specificity carry the authenticity. Use whenever a command writes prose a recruiter reads (tailor, cover-letter-writer, resume-section-builder, resume-bullet-writer).
user-invocable: false
---

# Authentic Voice

Authentic writing has two enemies. This skill guards the second; the honesty rule guards the first.

| Enemy | Looks like | Guarded by |
|---|---|---|
| Fabrication | invented tool, inflated metric | the honesty invariant (`impact-bullets`, `ats-keywords`) |
| Genericness | "results-driven professional who spearheaded synergies" | **this skill** |

Voice shapes *how* a true fact is said — never *what* is claimed. Authenticity is not embellishment.

## Voice source

1. **Captured voice** — if the master resume has a **Voice sample**, mirror its register: cadence, sentence length, formality, the person's real domain words. Write like that person, not like a brand.
2. **No sample → neutral-human house style** (below).
3. **Always, either way:** no buzzwords, be specific.

## Kill list — strip on sight

Buzzwords and AI tells that mark writing as generic:
`spearheaded` · `leveraged` (as a verb) · `passionate` · `results-driven` · `dynamic` · `detail-oriented` · `team player` · `synergy` · `proven track record` · `responsible for` · `helped with` · three-adjective openers · empty intensifiers (`very`, `highly`, `extremely`).

Replace each with the plain verb and the specific fact.

## Specificity carries authenticity

Concrete detail reads as human and credible; vagueness reads as a bot.
- Name the real system, the real number, the real trade-off, the actual decision.
- "Improved performance" → "cut cold-start from 900ms to 220ms by lazy-loading the model."
- Keep the texture: the tools they truly used, the messy real constraint, the specific user.

## Vary the form

Do not clone one bullet mold down the page — that reads as machine-made even when every fact is true.
- Mix sentence lengths and openings: some lead with the outcome, some with the action, some with the problem.
- `impact-bullets` supplies the *ingredients* (outcome + metric + mechanism); this skill varies the *surface form*.

## Read-aloud test

If a line sounds like a press release or a LinkedIn auto-suggestion, rewrite it until it sounds like a competent person describing real work.

## Paragraph prose

For paragraph prose (a cover letter, a resume summary section), read `${CLAUDE_PLUGIN_ROOT}/skills/authentic-voice/references/prose-patterns.md` and run its pass on the final text. It removes generic phrasing such as "not X but Y" contrasts, dashes, stock words, and closers. Skip it for bullets, skills lists, and tables: they keep the conventions above and in `impact-bullets`. The pass adds no facts.

## Never

- Invent personality, detail, or color to make prose "sound human." Genericness is fixed by specificity of *real* facts, not by decoration.
- Sand a distinctive-but-professional voice down into corporate default.
- Move a span, count, or date from one claim to another, or turn something the posting asks for into something the user has done.

## Output contract

Return the rewritten prose only (paste-ready). If voice was inferred rather than captured, say so in one line. Preserve any `⚠️ confirm:` factual flags from `impact-bullets` / `ats-keywords`.
