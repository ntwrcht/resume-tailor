---
description: Tailoring snapshots the master version, saves a copy of the posting beside the tailored resume, and records the version in the tracker.
tags: [lineage]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Write, Edit, Glob, Grep, Bash, Skill]
---

Here is my master resume and a posting I want to apply to. Save the master to my resume library, tailor it to the posting, and file everything in the library. I found this job on a job board.

<master_resume>
# Sam Lee

## Basics
- Name / Last name: Sam Lee / Lee
- Target role: Product Manager, growth
- Location: Toronto, remote-friendly

## Experience
### Pinecone Travel, Product Manager (2022 to present)
- Own the signup and onboarding funnel for the mobile app.
- Ran 14 onboarding experiments in 2025; the winning variant lifted day-7 retention from 21% to 26%.
- Wrote the experimentation guidelines the growth team uses for sample sizes and stopping rules.
- Work with 5 engineers and a designer; I write the specs and run weekly prioritization.

### Pinecone Travel, Associate Product Manager (2020 to 2022)
- Shipped saved searches; 18% of weekly active users used them within a quarter.

## Skills
SQL, Amplitude, Figma, A/B testing, roadmapping.

## Metrics vault
- Day-7 retention 21% to 26% from onboarding experiments (2025).
- 14 experiments run in 2025.
- Saved searches: 18% of WAU within a quarter.
- Team: 5 engineers, 1 designer.
</master_resume>

<job_posting>
Product Manager, Growth at Contoso Learning (remote, Canada)

You will own activation for our language-learning app: the path from install to the first completed lesson.

Required:
- 3+ years in product management
- Experience running A/B tests and reading the results with care
- SQL for your own analysis
- Working closely with engineers and design

Nice to have: consumer subscription apps, Amplitude.
</job_posting>
