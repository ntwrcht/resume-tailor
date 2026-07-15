# `/tailor` output — Alex Rivera → Northwind Logistics, Senior Backend Engineer

> **Provenance.** The analysis below was generated 2026-07-15 with Claude Opus 4.8 by
> executing `commands/tailor.md` against `jd.md` and `master-resume.md`, and pasted in
> verbatim. Not hand-edited.
>
> The installed-plugin path was verified the same day against a real `/plugin install`:
> `${CLAUDE_PLUGIN_ROOT}` resolves, the scaffold / export / tracker all run from the
> user's working directory, the deliverable files to the naming convention, and nothing
> is written into the plugin. The remaining difference is argument substitution, not
> output content.
>
> **Your run will differ in wording.** What should not differ: the coverage verdict, and
> which requirements land in the ❌ list.

---

## Coverage verdict

**6/9 must-haves — 67%. Below the ~70% bar. This is a weak application on paper, and you should know that before you spend an evening on it.**

Tailoring moved you 2/9 → 6/9 by surfacing evidence that was already in your master resume and buried. It could not move the other three, because you don't have them: **Go**, **Kubernetes**, and **owning a CI/CD pipeline** are the spine of this role, and no rewrite creates them.

Read that honestly: the four requirements tailoring fixed were never the problem. The three it couldn't fix are what this team is actually hiring for.

### Requirements

| # | Requirement | Weight | Before | After | Evidence / gap |
|---|---|---|:---:|:---:|---|
| 1 | 5+ years production backend | Must | ✅ | ✅ | 6 years (2020–present), payments + claims infrastructure |
| 2 | **Production Go** | Must | ❌ | ❌ | **Genuine gap.** Python only across both roles. Nearest transferable: none — this is a language you either shipped or didn't |
| 3 | **Kubernetes in production** | Must | ❌ | ❌ | **Genuine gap.** You run AWS ECS + Docker. Container orchestration concepts transfer; manifests, pod debugging, and rollouts do not |
| 4 | Distributed systems at scale | Must | ⚠️ | ✅ | Idempotency-key table, SQS backpressure, dead-letter queue, Celery/Redis. Was buried in raw notes; now leads |
| 5 | SQL / Postgres data modeling | Must | ⚠️ | ✅ | Ledger schema, isolation-level fix, covering index, N+1 removal. Was framed as a bug story; now framed as modeling depth |
| 6 | Deep AWS (EC2, RDS, S3, IAM) | Must | ✅ | ✅ | All four named, plus ECS and CloudWatch. Wrote the team's IAM policies |
| 7 | **Owning CI/CD pipelines** | Must | ❌ | ❌ | **Genuine gap.** Your master resume says it plainly: "Deploys go through a Jenkins pipeline the platform team owns." You configure; they own |
| 8 | On-call leadership + postmortems | Must | ⚠️ | ✅ | 3 years on rotation, ~15 blameless postmortems, authored the team's template. Strong evidence, was invisible |
| 9 | Mentoring / raising the bar | Must | ⚠️ | ✅ | 2 mid-level engineers; one now owns payouts outright |
| 10 | Event streaming (Kafka/Kinesis) | Nice | ❌ | ❌ | SQS and Celery/Redis only. Queue semantics transfer; streaming does not |
| 11 | Logistics / supply-chain domain | Nice | ❌ | ❌ | Payments and healthcare claims |
| 12 | OSS infrastructure contributions | Nice | ⚠️ | ✅ | `ledger-fuzz`, ~200 stars — property-based testing for double-entry ledgers |

**Highest-leverage fixes, ranked:**

1. **Nothing on this resume closes #2, #3, or #7.** Ranked first because it's the honest answer: the highest-leverage move here is a decision, not an edit. See Gaps.
2. Lead with idempotency and backpressure (#4) — it's your strongest true match and it was invisible.
3. Surface the postmortem leadership (#8). "Authored the template the team still uses" is senior-scope evidence sitting in a footnote.
4. Put `ledger-fuzz` on the page (#12) — it's the only OSS infrastructure signal you have, and the JD asks.

---

## Tailored resume

### Alex Rivera · Senior Backend Engineer
Austin, TX · remote-friendly · linkedin.com/in/example · github.com/example

#### Summary
Backend engineer, six years, mostly payments infrastructure in Python — queues, idempotency, and the parts of distributed systems that only break at 3am under load. Owned the reconciliation service end to end: schema, backpressure, on-call rotation, and the postmortems afterward.

#### Skills
**Distributed systems:** idempotency, backpressure, eventual consistency, retries, dead-letter queues, SQS, Celery/Redis
**Databases:** Postgres — relational data modeling, isolation levels, indexing, query optimization
**AWS:** EC2, RDS, S3, IAM, ECS, CloudWatch
**Languages:** Python (FastAPI, Django), SQL, Bash
**Operations:** on-call rotation, incident response, blameless postmortems, Docker

#### Experience

**Corvus Payments — Senior Software Engineer (2022–present)**
- Cut duplicate charges from ~12/month to zero, sustained 14 months, by making every reconciliation job idempotent behind an idempotency-key table.
- Held 8k jobs/minute at peak after a Black Friday spike melted the database — added backpressure through SQS visibility timeouts and a dead-letter queue. `⚠️ confirm: master resume says "about 8k jobs/minute"; confirm the exact peak before sending.`
- Traced a phantom-read bug in the ledger balance check to a read-committed isolation level, moved it to serializable, and wrote up the isolation-level reasoning the team still works from.
- Ran ~15 blameless postmortems across 3 years on-call, and wrote the postmortem template the team still uses.
- Mentored 2 mid-level engineers; one now owns the payouts service outright.
- Own the payments reconciliation service end to end — Python (FastAPI), Postgres, SQS, AWS ECS.

**Meridian Health — Software Engineer (2020–2022)**
- Cut p99 on the claims-lookup endpoint from 1.4s to 310ms with a covering index and by killing an N+1 in the serializer.
- Migrated ~40 endpoints off a Rails monolith with zero downtime over 8 months, using a strangler-fig proxy.
- Built the claims-ingestion API on Python/Django with Celery and Redis for async work.
- Ran the team's services on EC2, RDS Postgres, and S3, and wrote the IAM policies for them.

#### Projects
- **`ledger-fuzz`** (~200 GitHub stars) — property-based testing tool for double-entry ledgers. Python + Hypothesis.

#### Education
- B.S. Computer Science, University of Texas at Austin, 2020.

---
_Coverage: 2/9 → 6/9 must-haves (67%). Gaps: Go, Kubernetes, CI/CD ownership — see below._

---

## Tracker

Row written to `Resume/Applications/ApplicationTracker.xlsx`:

| Date | Company | Role | Category | Resume file | Cover letter | JD link | Status | Next action | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 2026-07-15 | Northwind Logistics | Senior Backend Engineer | Engineering | Rivera_SWE_Northwind_Jul2026.pdf | | (posting) | Applied | | 67% must-have coverage; Go/K8s/CI-CD gaps |

Filed at `Resume/Tailored/Engineering/Rivera_SWE_Northwind_Jul2026.pdf` (`.md` source kept alongside).

---

## Gaps to address

Three must-haves are missing and cannot be honestly closed. Listed with the nearest real evidence you have — that's for *your* judgment about whether to apply and what to say, not text to paste onto the resume.

**❌ Production Go** — the hard one. Northwind is Go end to end; you have zero. There's no transferable evidence to surface: you either shipped Go in production or you didn't, and the interview will find out in ten minutes.
*Nearest real thing:* six years of production backend judgment that transfers across languages, and a demonstrated ability to learn a stack deeply enough to argue about isolation levels. That is an argument you can make to a human in a cover letter. **It is not something I will put on your resume as a Go skill.**

**❌ Kubernetes in production** — you run AWS ECS. The concepts overlap honestly: containers, orchestration, rollouts, health checks. What doesn't transfer is exactly what the JD asks for — writing manifests, debugging failing pods, managing rollouts. ECS shields you from most of it.
*Nearest real thing:* ECS + Docker in production at 8k jobs/min. Say "ECS" and let them decide; do not say "container orchestration" and hope it reads as K8s. That's the kind of blur that gets caught.

**❌ Owning CI/CD pipelines** — your own master resume draws this line: *"I write the service config, they own the pipeline itself."* This role explicitly does not want that split — it says you own your deploy path.
*Nearest real thing:* none worth stretching. This is a genuine scope difference, not a wording problem.

**A caveat the requirements table doesn't capture:** the JD describes ~40k events/minute. Your peak is ~8k jobs/minute — a 5x gap. Your distributed-systems evidence is real and it scored ✅, but "at scale" means something different to them than to your current system. Expect that question.

### The honest read

You cover 6/9, and the 3 you miss are the three the role is built on. Coverage math says 67%; the shape of the miss says worse. Two of the three gaps (Go, Kubernetes) are learnable, and neither is learnable between now and this application's deadline.

Tailoring did what it can: your true evidence is now visible instead of buried. That's the ceiling for this posting. If you apply anyway, apply knowing the pitch is "six years of backend judgment, will learn your stack" — which is a real pitch that sometimes works, and is a decision only you can make.

**What I did not do:** add Go to your skills list because you've "seen it," describe ECS as Kubernetes-adjacent, or call configuring a Jenkins job "CI/CD ownership." Every one of those would have moved 67% to 100%, and every one would have fallen apart in the first screen.
