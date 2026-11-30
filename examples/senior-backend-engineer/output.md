# `/tailor` output — Alex Rivera → Northwind Logistics, Senior Backend Engineer

> **Provenance.** Generated 2026-11-30 with Claude Opus 5.5 (`claude-opus-5-5`) by a real run of the plugin at version 0.3.0:
> `claude -p "/resume-tailor:tailor" --plugin-dir <this repo> --permission-mode acceptEdits --allowedTools Read Write Edit Glob Grep "Bash(python3:*)"`,
> started in an empty temp directory that held only `jd.md` (a copy of `jd.md` here) and
> `Resume/Master/Rivera_Master_Resume.md` (a copy of `master-resume.md` here), so intake found both
> on its own. The run took 24 turns. Below, pasted verbatim and not hand-edited: the command's reply,
> then the files it wrote, each under its path. It also wrote
> `Resume/Master/versions/Rivera_Master_2026-11-30_ce96a7a.md` (byte-identical to the master) and
> `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026_JD.md` (the posting in the
> `templates/job-description.md` shape), not reproduced here. No PDF was exported: the run's
> export call ended in `; echo "exit=$?"`, which the `Bash(python3:*)` permission above did not
> cover, so it was refused, and pandoc was not installed on the machine either. The run used the
> plugin as of commit `4db42a2`; later commits changed `/tailor`'s tracker step (it now passes
> `--role` and no `--status`), its pre-approved tools, and some skill wording, not the shape of
> this output.
>
> **Your run will differ in wording.** What should not differ: the coverage verdict after
> tailoring, and which requirements land in the ❌ list. The "before" score is a judgment call
> and varies between runs (5/9 here, 2/9 in the 0.2.0 run).

---

## The command's reply

I tailored the resume, but on must-haves this is a weak application. After tailoring it covers 6 of 9 must-haves (67%), up from 5 of 9 (56%), which is still under the ~70% bar. The three it misses are Go, Kubernetes and owning CI/CD pipelines. None of them appear in the master resume, so I didn't add them. Go will hurt most: the posting says the services are "Go end to end", so expect a recruiter or ATS filter on it.

The day-to-day work matches well. The master already shows owning a queue-driven service from schema to on-call, idempotent retries, backpressure, postmortems and a monolith migration.

## Coverage

| Requirement | Weight | Before | After | Evidence or gap |
|---|---|---|---|---|
| 5+ years backend | Must | ✅ | ✅ | 6 years (2020 to present) |
| Production Go | Must | ❌ | ❌ | Python only |
| Kubernetes in production | Must | ❌ | ❌ | Docker and AWS ECS, no Kubernetes |
| Distributed systems (queues, eventual consistency, backpressure) | Must | ✅ | ✅ | SQS at ~8k jobs/minute, backpressure, dead-letter queue, idempotent retries. "Eventual consistency" itself is never stated |
| SQL and relational data modeling (Postgres) | Must | ✅ | ✅ | Ledger schema, isolation-level fix, covering index |
| AWS (EC2, RDS, S3, IAM) | Must | ⚠️ | ✅ | Was the last note of the 2020–2022 role. Now in the Skills list with the JD's spelling and in a Meridian bullet |
| Owning CI/CD pipelines | Must | ❌ | ❌ | The platform team owns the Jenkins pipeline. Alex writes the service config |
| On-call leadership, blameless postmortems | Must | ✅ | ✅ | 3 years on call, ~15 postmortems, wrote the template |
| Mentoring | Must | ✅ | ✅ | 2 mid-level engineers, one now owns payouts |
| Monolith migration | Strong | ⚠️ | ✅ | ~40 endpoints, 8 months, zero downtime. Moved to the first Meridian bullet |
| Retries, idempotency, backpressure | Strong | ✅ | ✅ | Duplicate charges ~12/month to 0 |
| Mentoring through design review | Strong | ⚠️ | ⚠️ | 2 mentees. Design review isn't mentioned |
| Kafka or Kinesis | Nice | ❌ | ❌ | SQS only |
| Open-source infrastructure tooling | Nice | ⚠️ | ⚠️ | `ledger-fuzz` (~200 stars) is a testing tool, not infrastructure |

## What changed
- **Summary:** kept Alex's own wording ("Happiest debugging something that only breaks at 3am under load") and added the JD's terms "retries and idempotency" and "Postgres".
- **Skills:** reordered to follow the JD's must-haves, using the JD's spelling. Jenkins is listed as "service deploy config" so it doesn't suggest pipeline ownership.
- **Corvus bullets:** the duplicate-charge fix comes first, followed by backpressure, postmortems, the Postgres isolation fix and mentoring. Every number comes from the master's list of figures, so no bullet needs a `⚠️ confirm` flag.
- **Meridian bullets:** the monolith migration now comes first and the AWS bullet second.

## Files
| Item | Path |
|---|---|
| Master snapshot | `Resume/Master/versions/Rivera_Master_2026-11-30_ce96a7a.md` |
| Tailored resume (source) | `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md` |
| JD copy | `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026_JD.md` |
| Tracker row | `Resume/Applications/applications.csv` (master `ce96a7a`, status Applied) |

## Not finished
- **No PDF yet:** the exporter needs pandoc and a PDF engine, and neither is installed. After `brew install pandoc` plus either `pip install weasyprint` or a LaTeX distribution, run `python3 /Users/ntwrcht/resume-tailor/scripts/export.py Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md --to pdf`. The tracker records the `.md` for now; update it to the `.pdf` once that exists.
- **No email in the header:** the master doesn't have one, so the header shows `[email]`. Fill it in before sending.
- **Tracker status and fields:** the command logs the role as Applied with today's date. If you haven't sent it, change that with `/library log`. The JD link field says `jd.md` because the posting has no URL. I left Source blank because you didn't say how you found the role.

## Gaps to address
- ❌ **Go:** the closest evidence is six years of Python services dealing with the same retry and backpressure problems. If Alex has written any Go at all, even tooling, tell me and I'll add it.
- ❌ **Kubernetes:** the closest evidence is containerized services on AWS ECS with Docker.
- ❌ **Owning CI/CD:** the closest evidence is writing the service's Jenkins deploy config. If Alex ever built or changed pipeline stages, that would count.
- ❌ **Kafka or Kinesis, logistics domain:** there's no evidence for either.
- ⚠️ **Scale:** 8k jobs/minute against their 40k events/minute at peak, about a fifth of their load.
- ⚠️ confirm: does the reconciliation service handle eventually consistent data from payment processors? If so, add "eventual consistency" to the Corvus role description.
- ⚠️ confirm: did mentoring include design reviews? If so, add "through design review" to the mentoring bullet, since that's the JD's wording.
- ⚠️ confirm: has Alex been incident lead during outages, not just on the rotation? If so, a bullet starting "Drove incident response" would match the JD directly.
- ⚠️ confirm: do you have a number for after the backpressure change, such as the peak handled since or database incidents since? Right now that bullet has a mechanism but no measured outcome.

---

## File: `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md`

````markdown
<!-- resume-tailor: master ce96a7a · posting Rivera_SWE_NorthwindLogistics_Nov2026_JD.md -->

## Alex Rivera · Senior Backend Engineer
Austin, TX · remote-friendly · [email] · linkedin.com/in/example · github.com/example

## Summary
Backend engineer, six years, mostly payments and billing infrastructure in Python on AWS. Comfortable owning a service end to end: Postgres schema, queues, retries and idempotency, on-call. Happiest debugging something that only breaks at 3am under load.

## Skills
- Distributed systems: queues (SQS, Celery + Redis), retries, idempotency, backpressure, dead-letter queues
- SQL and relational data modeling: Postgres (schema design, isolation levels, indexing)
- AWS: EC2, RDS, S3, IAM, ECS, SQS, CloudWatch
- Incident response: on-call (3 years), blameless postmortems
- Languages and tools: Python (expert), Bash, TypeScript (some), FastAPI, Django, Celery, Redis, Docker, Jenkins (service deploy config)

## Experience

### Corvus Payments · Senior Software Engineer (2022–present)
_Own the payments reconciliation service end to end: Python (FastAPI), Postgres, SQS, AWS ECS, ~8k jobs/minute at peak._

- Cut duplicate charges from ~12/month to 0, holding for 14 months, by rewriting the retry path so every job is idempotent behind an idempotency-key table.
- Added backpressure to the SQS job pipeline with visibility timeouts and a dead-letter queue after a Black Friday spike overloaded the Postgres database.
- Led the team's postmortem process after the duplicate-charge incident: wrote the blameless template still in use and ran ~15 postmortems across 3 years on the on-call rotation.
- Designed the Postgres ledger schema. When its balance check let a phantom read through under read-committed isolation, spent 3 days tracing it, moved the check to serializable, and wrote it up.
- Mentored 2 mid-level engineers; one now owns the payouts service.

### Meridian Health · Software Engineer (2020–2022)
- Migrated ~40 monolith endpoints from Rails onto the Django claims service over 8 months with zero downtime, behind a strangler-fig proxy.
- Wrote the IAM policies for the team's AWS services (EC2, RDS Postgres, S3 for document storage).
- Cut p99 latency on the claims lookup endpoint from 1.4s to 310ms by adding a covering index and removing an N+1 query in the serializer.
- Built the claims-ingestion API in Python (Django) and Postgres, with Celery + Redis handling async work.

## Projects
- `ledger-fuzz`: open-source property-based testing tool for double-entry ledgers (Python, Hypothesis), ~200 GitHub stars.

## Education & certifications
- B.S. Computer Science, University of Texas at Austin, 2020

<!--
Coverage note (source only; the export drops this comment)
Must-haves covered: 5/9 (56%) before -> 6/9 (67%) after. Below the ~70% bar.
Moved to covered: AWS (EC2, RDS, S3, IAM), now in Skills line 3 and Meridian bullet 2.
Genuine gaps, not added: Go, Kubernetes, owning CI/CD pipelines.
Before sending: fill [email]; see the gap list for optional confirms (eventual consistency, design review, incident lead role).
-->
````

## File: `Resume/Applications/applications.csv`

```csv
Date,Company,Role,Category,Master version,Source,Resume file,Cover letter file,JD link,JD copy,Status,Next action,Notes
2026-11-30,Northwind Logistics,Senior Backend Engineer,Engineering,ce96a7a,,Rivera_SWE_NorthwindLogistics_Nov2026.md,,jd.md,Rivera_SWE_NorthwindLogistics_Nov2026_JD.md,Applied,,No posting URL; PDF not exported yet (pandoc missing)
```

## File: `Resume/Applications/status-log.csv`

```csv
Date,Company,Role,Status,Note
2026-11-30,Northwind Logistics,Senior Backend Engineer,Applied,
```
