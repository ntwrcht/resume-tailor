---
name: ats-keywords
description: Rules for parsing a job description into weighted requirements and scoring resume keyword coverage without stuffing. Use when a command analyzes a JD or aligns a resume to one (job-description-analyzer, tailor, cover-letter-writer).
user-invocable: false
---

# ATS Keywords

Parse a job description into evidence targets, then measure and close coverage honestly.

## Step 1 — Extract and weight requirements

Read the JD and bucket every requirement:

| Weight | Bucket | Signal |
|--------|--------|--------|
| Must-have | Hard requirements | "required", "must", years, named tools/langs |
| Strong | Core responsibilities | repeated themes, the day-job |
| Nice-to-have | Preferred | "bonus", "plus", "nice to have" |

Separate **hard skills** (Python, Kafka, A/B testing, SQL, roadmapping) from **soft/scope signals** (ambiguity, cross-functional, 0→1, staff-level). ATS matches hard skills; humans read scope.

## Step 2 — Normalize terms

Match the JD's exact surface form AND common variants: "K8s"↔"Kubernetes", "A/B testing"↔"experimentation", "PM"↔"product manager". Mirror the JD's spelling in the resume — ATS does literal matching.

## Step 3 — Score coverage

For each must-have and strong requirement, mark:
- ✅ **Covered** — present with evidence in the resume/profile.
- ⚠️ **Weak** — mentioned but no metric or buried below the fold.
- ❌ **Missing** — not present.

Report a coverage ratio: `covered must-haves / total must-haves`. Below ~70% on must-haves = weak application; say so plainly.

## Knockouts

Some requirements are screened with a yes/no question before anyone reads the resume: work authorization or sponsorship, a license, a security clearance, on-site or relocation terms. List them separately as questions the user answers truthfully, and keep them out of the coverage ratio, because no wording changes them. Never suggest wording that sidesteps one.

## Step 4 — Close gaps honestly

- ⚠️ Weak → surface real evidence higher and quantify it (hand to `impact-bullets`).
- ❌ Missing but true → the user has the skill but omitted it; add it.
- ❌ Missing and untrue → **do not invent it.** Flag as a genuine gap and, if relevant, suggest the nearest transferable evidence.

## Never

- Keyword-stuff, use white text, or list skills with no backing evidence. Modern ATS + a human recruiter both penalize it.
- Fabricate tools, years, or metrics.

## Output contract

Return a requirements table (requirement · weight · status · evidence/gap) plus the must-have coverage ratio and a short ranked list of the highest-leverage fixes.
