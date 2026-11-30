# `/tailor` output — Alex Rivera → Northwind Logistics, Senior Backend Engineer

> **Provenance.** Generated 2026-11-30 with Claude Opus 5.5 (`claude-opus-5-5`) by a real run of the plugin at commit `00fac1a` (version 0.3.0):
> `claude -p "/resume-tailor:tailor" --plugin-dir <this repo> --setting-sources project --permission-mode acceptEdits --allowedTools Read Write Edit Glob Grep "Bash(python3:*)"`,
> started in an empty temp directory that held only `jd.md` (a copy of `jd.md` here) and
> `Resume/Master/Rivera_Master_Resume.md` (a copy of `master-resume.md` here), so intake found both
> on its own. `--setting-sources project` keeps the maintainer's personal Claude Code instructions out
> of the run, so the output reflects the plugin alone. The run took 21 turns. Below, pasted verbatim
> and not hand-edited: the command's reply, then the files it wrote, each under its path. It also wrote
> `Resume/Master/versions/Rivera_Master_2026-11-30_ce96a7a.md` (byte-identical to the master) and
> `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026_JD.md` (the posting in the
> `templates/job-description.md` shape), not reproduced here. pandoc and a PDF engine are not
> installed on the machine, so no PDF was produced.
>
> **Your run will differ in wording.** What should not differ: the coverage verdict after
> tailoring, and which requirements land in the ❌ list. The "before" score is a judgment call
> and varies between runs (5/9 here, 2/9 in the 0.2.0 run).

---

## The command's reply

## Verdict: weak fit. 6 of 9 must-haves (67%), up from 5 of 9 (56%)

That's below the ~70% line, so this is a weak application. Three must-haves can't be covered by rewording: **Go**, **Kubernetes**, and **owning CI/CD**. Go matters most, because the posting says the services are "Go end to end." The strong part is the day-to-day work. Northwind's four responsibilities (own a service from schema to on-call, move monolith endpoints onto services, set direction on retries/idempotency/backpressure, mentor mid-level engineers) match the Corvus and Meridian work closely. The tailored resume puts that first.

The master is recorded as version `ce96a7a`.

### Requirements

| Requirement | Weight | Before | After | Evidence / gap |
|---|---|---|---|---|
| 5+ yrs production backend | Must | ✅ | ✅ | 6 years (2020–present) |
| Production **Go** | Must | ❌ | ❌ | None. Python only |
| **Kubernetes** in production | Must | ❌ | ❌ | None. ECS and Docker only |
| Distributed systems: queues, eventual consistency, backpressure | Must | ✅ | ✅ | SQS, DLQ, backpressure, idempotency at ~8k jobs/min. "Eventual consistency" isn't named anywhere |
| SQL / Postgres data modeling | Must | ✅ | ✅ | Ledger schema, isolation-level fix, covering index |
| Deep **AWS** (EC2, RDS, S3, IAM) | Must | ⚠️ | ✅ | Was buried in raw notes and the skills list. Now a bullet, and AWS is in the summary and skills |
| **Owning CI/CD pipelines** | Must | ❌ | ❌ | The Jenkins pipeline belongs to the platform team. You only write service config |
| On-call leadership, postmortems | Must | ✅ | ✅ | 3 years on rotation, ~15 postmortems, wrote the team's template |
| Mentoring | Must | ✅ | ✅ | 2 mid-level engineers, one now owns payouts |
| Own a service from schema to on-call | Strong | ✅ | ✅ | Payments reconciliation service |
| Drive the monolith migration | Strong | ⚠️ | ✅ | ~40 endpoints, 8 months, zero downtime, strangler-fig. Now the top Meridian bullet |
| Direction on retries, idempotency, backpressure | Strong | ✅ | ✅ | Retry rewrite: duplicate charges went from ~12/month to 0 |
| Mentor through design review | Strong | ⚠️ | ⚠️ | Mentoring is real, but "design review" isn't in your notes |
| Kafka / Kinesis | Nice | ❌ | ❌ | SQS is a queue, not event streaming |
| Logistics domain | Nice | ❌ | ❌ | None |
| Open-source infra tooling | Nice | ⚠️ | ⚠️ | `ledger-fuzz` (~200★) is testing tooling, not infra |

The posting has no knockout questions (work authorization, clearance, relocation).

### What changed
- **Summary** now opens with "6 years building production backend services," which mirrors the JD. It names the AWS, Postgres, queue, idempotency and on-call work and keeps your 3am line from the voice sample. It doesn't mention Go or Kubernetes.
- **Skills** lead with the JD's must-haves in the JD's spelling. Jenkins is listed as "pipeline user," which is accurate.
- **Bullets:** the idempotency, backpressure and postmortem work now sits at the top of Corvus. At Meridian, the monolith migration and the AWS/IAM work moved above the latency win. Every number comes from your metrics list. Your 8k jobs/min is not presented as comparable to their 40k events/min.

### Files
- `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md`: the tailored resume. Its first line records the master version and the JD copy.
- `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026_JD.md`: the full posting, saved in the job-description template's shape.
- **The PDF wasn't created.** The export failed because pandoc and a PDF engine aren't installed. To enable it, run `brew install pandoc` and `pip install weasyprint`, then:
  `python3 /Users/ntwrcht/resume-tailor/scripts/export.py --to pdf 'Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md'`
- **Your master resume has no email address.** I left it off the contact line, so add it before exporting.

### Tracker
I added Northwind Logistics / Senior Backend Engineer to `Resume/Applications/applications.csv`. The row says **Applied, 2026-11-30**, with master `ce96a7a`. The JD link points to the local `jd.md` because the posting had no URL. No source was recorded because you didn't say how you found the role. When you actually send the application, run `/library log Northwind Logistics Applied` with the date you sent it, which resets the follow-up timers. If you never send it, run `/library log Northwind Logistics Withdrawn` to keep it out of your response rates. The spreadsheet copy wasn't rebuilt because openpyxl isn't installed (`pip install openpyxl`); the CSV is up to date.

## Gaps to address
1. ❌ **Production Go.** Nothing close in your history. The nearest evidence is six years of production Python services with the same concerns Northwind lists (retries, idempotency, backpressure, Postgres). If you've written any Go, even outside work, tell me and I'll add it with the right scope. If not, address it head-on in a cover letter or screen. Don't hint at Go on the resume.
2. ❌ **Kubernetes in production.** The nearest evidence is running containerized services on AWS ECS with Docker. That's real container experience, but it isn't writing manifests or debugging pods.
3. ❌ **Owning CI/CD.** Your notes say the platform team owns the Jenkins pipeline and you write the service config. The posting says explicitly "not just use it," so I didn't stretch this. If you've ever changed pipeline stages or built a deploy path yourself, tell me.
4. ⚠️ **Eventual consistency.** The posting names it and your notes don't. Your SQS/DLQ and idempotency work probably involved it. If you can describe a real case, I'll add it in those words.
5. ⚠️ **Mentoring through design review.** Confirm whether your mentoring included reviewing their designs. If so, I'll add "through design review" to the bullet.

**`⚠️ confirm:` flags in the resume:**
- *Corvus, on-call bullet:* "driving incident response" comes from your voice sample ("I'm the one who figures out why"), not from a specific note. Confirm you led incident response on your rotations, not only took part. **Then delete the flag before exporting**, because it will otherwise appear in the PDF.

---

## File: `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md`

````markdown
<!-- resume-tailor: master ce96a7a · posting Rivera_SWE_NorthwindLogistics_Nov2026_JD.md -->

## Alex Rivera · Senior Backend Engineer
Austin, TX (remote-friendly) · linkedin.com/in/example · github.com/example

## Summary
Backend engineer with 6 years building production backend services, mostly payments and billing infrastructure in Python on AWS. Owns services end to end: Postgres schema, queues, retries and idempotency, on-call. Happiest debugging something that only breaks at 3am under load, then making sure it can't break the same way twice.

## Skills
- **Distributed systems:** queues (SQS, Celery + Redis), idempotency, retries, backpressure, dead-letter queues
- **SQL / Postgres:** relational data modeling, ledger schemas, transaction isolation, query and index tuning
- **AWS:** EC2, RDS, S3, IAM, ECS, CloudWatch
- **On-call:** incident response, blameless postmortems
- **Languages:** Python (expert), SQL, Bash, some TypeScript
- **Frameworks / tools:** FastAPI, Django, Celery, Docker, Jenkins (pipeline user)

## Experience
### Corvus Payments — Senior Software Engineer (2022–present)
_Own the payments reconciliation service end to end: Python (FastAPI), Postgres, SQS, AWS ECS._
- Cut duplicate charges from ~12/month to 0, held for 14 months, by rewriting the retry path so every job is idempotent behind an idempotency-key table.
- Added backpressure to the reconciliation pipeline (peak ~8k jobs/minute) with SQS visibility timeouts and a dead-letter queue, after a Black Friday spike took down the database.
- Led the team's blameless postmortem process after the duplicate-charge incident: wrote the postmortem template the team still uses and ran ~15 postmortems.
- On the on-call rotation for 3 years, driving incident response for the reconciliation service. ⚠️ confirm: you led incident response (not only joined it) on your rotations
- Tracked down a 3-day phantom-read bug in the Postgres ledger's balance check; moved it from read-committed to serializable isolation and wrote up the fix.
- Mentored 2 mid-level engineers; one now owns the payouts service.

### Meridian Health — Software Engineer (2020–2022)
- Migrated ~40 endpoints off a Rails monolith onto a Django service over 8 months with zero downtime, routing traffic through a strangler-fig proxy.
- Wrote the IAM policies for the team's services on AWS: EC2, RDS Postgres, and S3 for document storage.
- Cut p99 latency on the claims lookup endpoint from 1.4s to 310ms by adding a covering index and removing an N+1 query in the serializer.
- Built the claims-ingestion API in Python (Django) and Postgres, with Celery + Redis for async work.

## Projects
- **ledger-fuzz:** property-based testing tool for double-entry ledgers (Python + Hypothesis), ~200 GitHub stars.

## Education & certifications
- B.S. Computer Science, University of Texas at Austin, 2020

<!-- Coverage note. Must-haves before 5/9 (56%), after 6/9 (67%), below the 70% bar. Gaps: production Go (none; Python only), Kubernetes in production (none; ECS and Docker only), owning CI/CD pipelines (uses a platform-owned Jenkins pipeline, does not own it). Partial: eventual consistency not named in evidence; mentoring through design review unconfirmed. Nice-to-haves: no Kafka or Kinesis, no logistics domain. -->
````

## File: `Resume/Applications/applications.csv`

```csv
Date,Company,Role,Category,Master version,Source,Resume file,Cover letter file,JD link,JD copy,Status,Next action,Notes
2026-11-30,Northwind Logistics,Senior Backend Engineer,Engineering,ce96a7a,,Rivera_SWE_NorthwindLogistics_Nov2026.pdf,,jd.md,Rivera_SWE_NorthwindLogistics_Nov2026_JD.md,Applied,,
```

## File: `Resume/Applications/status-log.csv`

```csv
Date,Company,Role,Status,Note
2026-11-30,Northwind Logistics,Senior Backend Engineer,Applied,
```
