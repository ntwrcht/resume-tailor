# `/tailor` output — Alex Rivera → Northwind Logistics, Senior Backend Engineer

> **Provenance.** Generated 2026-11-30 with Claude Opus 5.5 (`claude-opus-5-5`) by a real run of the plugin at commit `a654efd` (version 0.3.0):
> `claude -p "/resume-tailor:tailor" --plugin-dir <this repo> --setting-sources project --permission-mode acceptEdits --allowedTools Read Write Edit Glob Grep "Bash(python3:*)"`,
> started in an empty temp directory that held only `jd.md` (a copy of `jd.md` here) and
> `Resume/Master/Rivera_Master_Resume.md` (a copy of `master-resume.md` here), so intake found both
> on its own. `--setting-sources project` keeps the maintainer's personal Claude Code instructions out
> of the run, so the output reflects the plugin alone. The run took 22 turns. Below, pasted verbatim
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

## Verdict: weak fit, 6 of 9 must-haves covered (67%)

Before tailoring, the resume covered 5 of 9 must-haves (56%). After tailoring it covers 6 of 9 (67%), which is still under the ~70% line. Your true evidence can't go higher than 6/9. The three missing must-haves are **Go**, **Kubernetes** and **owning CI/CD pipelines**. They are the core of this job ("Go end to end", "this role owns its deploy path"), not side requirements. Your strengths line up closely with the rest: idempotency, backpressure, Postgres, postmortems and the monolith migration. That's a good story for a cover letter or a referral, but expect an ATS or recruiter filtering on Go or Kubernetes to screen you out.

### Requirements table

| Requirement | Weight | Before | After | Evidence / gap |
|---|---|---|---|---|
| 5+ yrs production backend | Must | ✅ | ✅ | 6 years (2020–present) |
| Production **Go** | Must | ❌ | ❌ | Python only. Real gap |
| **Kubernetes** in production | Must | ❌ | ❌ | ECS and Docker only. Real gap |
| Distributed systems (queues, backpressure) | Must | ✅ | ✅ | SQS, DLQ, visibility-timeout backpressure, 8k jobs/min |
| SQL / Postgres data modeling | Must | ✅ | ✅ | Ledger schema, isolation-level fix, covering index |
| **AWS** (EC2, RDS, S3, IAM) | Must | ⚠️ buried in 2nd role | ✅ | Moved into the Skills header and a Meridian bullet |
| **Owning CI/CD pipelines** | Must | ❌ | ❌ | Platform team owns the Jenkins pipeline; you write service config |
| On-call leadership + postmortems | Must | ✅ | ✅ | Led postmortem process, ~15 postmortems, wrote the template |
| Mentoring / raising the bar | Must | ✅ | ✅ | 2 mid-level engineers; one now owns payouts |
| Own a service end to end | Strong | ✅ | ✅ | Payments reconciliation, schema to on-call |
| Monolith → services migration | Strong | ⚠️ | ✅ | ~40 endpoints, 8 months, zero downtime, strangler-fig. Now the top Meridian bullet |
| Retries / idempotency / backpressure direction | Strong | ✅ | ✅ | Duplicate charges ~12/mo → 0 over 14 months |
| Mentor via design review | Strong | ⚠️ | ⚠️ | Mentoring yes; design review isn't mentioned in the master |
| Kafka / Kinesis | Nice | ❌ | ❌ | SQS is a queue, not a stream |
| Logistics domain | Nice | ❌ | ❌ | none |
| OSS infra tooling | Nice | ⚠️ | ⚠️ | `ledger-fuzz` (~200★) is testing tooling, not infra |

No knockout questions (sponsorship, clearance, relocation) are stated in the posting.

## Tailored resume

**Saved:** `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md`. Its first line is the lineage comment (master `ce96a7a`).

**Changes from the master:**
- **Summary:** rewritten toward the posting's language (production backend services, AWS, end-to-end ownership). Your "3am under load" line is kept.
- **Skills:** reordered to follow the JD (AWS, Postgres, distributed systems first). Jenkins is listed honestly as "service deploy config".
- **Corvus:** the idempotency and backpressure bullets come first. The postmortem bullet and the on-call bullet are kept separate, so the ~15 postmortems and the 3 years on rotation aren't merged into one claim.
- **Meridian:** the monolith migration moved to the top because it matches "drive the migration of our remaining monolith endpoints". AWS and IAM are now their own bullet.
- **Not added:** Go, Kubernetes, Kafka or pipeline ownership.

No bullet relies on a guessed number, so none needs a `⚠️ confirm:` flag.

**⚠️ The PDF export failed:** pandoc and a PDF engine aren't installed. The Markdown source is saved. To get the PDF, run `brew install pandoc weasyprint` (or install a LaTeX distribution), then:
`python3 /Users/ntwrcht/resume-tailor/scripts/export.py --to pdf 'Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md'`

**⚠️ There's no email address in the master's Basics,** so the header has none. Add one before you send it.

## JD copy
**Saved:** `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026_JD.md`, with the full posting text.

## Tracker
- **Row added:** Northwind Logistics, Senior Backend Engineer, Engineering, master `ce96a7a`, status **Applied, dated 2026-11-30** (today).
- **File not created yet:** the row's resume entry points to the `.pdf` name, which won't exist until you install the export tools and rerun the command above.
- **When you actually send it:** run `/library log Northwind Logistics Applied` with the date you sent it, so the follow-up timers start from that date.
- **If you never send it:** run `/library log Northwind Logistics Withdrawn` so it stays out of your response rates.
- **No spreadsheet copy:** openpyxl isn't installed, so only the CSV was updated.

## Gaps to address
1. **❌ Production Go.** You have no Go experience to point to. The closest evidence is your Python service ownership at similar scale (8k jobs/min against their ~40k events/min). If you've written any Go, even outside work, add it to the master and rerun. Otherwise it's best to say plainly in a cover letter that you'd be learning it.
2. **❌ Kubernetes in production.** The closest evidence is running containers in production on AWS ECS, plus Docker. Don't describe ECS as Kubernetes.
3. **❌ Owning CI/CD pipelines.** The closest evidence is writing the service deploy config for the Jenkins pipeline. The posting rules out handing the pipeline to a platform team, so expect an interview question here.
4. **⚠️ confirm: incident response.** The master says you led postmortems, not incidents. If you've been incident commander or run the response during an incident, add that to the master. It would strengthen the on-call row.
5. **⚠️ confirm: design review.** If your mentoring included reviewing designs, add it to the master. It would move the "mentor via design review" row to ✅.
6. **❌ Nice-to-haves:** Kafka/Kinesis and logistics are missing. `ledger-fuzz` partly counts as open-source tooling.

---

## File: `Resume/Tailored/Engineering/Rivera_SWE_NorthwindLogistics_Nov2026.md`

````markdown
<!-- resume-tailor: master ce96a7a · posting Rivera_SWE_NorthwindLogistics_Nov2026_JD.md -->

## Alex Rivera · Senior Backend Engineer
Austin, TX (remote-friendly) · linkedin.com/in/example · github.com/example

## Summary
Backend engineer with six years building production backend services, mostly payments and billing infrastructure in Python on AWS. I own services end to end: the Postgres schema, the queues, retries and idempotency, the on-call rotation and the postmortems. Happiest debugging something that only breaks at 3am under load.

## Skills
- **AWS:** EC2, RDS, S3, IAM, ECS, CloudWatch
- **SQL / Postgres:** relational data modeling, ledger schemas, isolation levels, query and index tuning
- **Distributed systems:** SQS, dead-letter queues, backpressure, idempotency, retries, Celery + Redis
- **Languages:** Python (expert), SQL, Bash, some TypeScript
- **Frameworks:** FastAPI, Django
- **Containers & deploy:** Docker, Jenkins (service deploy config)
- **Operations:** on-call, incident response, blameless postmortems, mentoring

## Experience
### Corvus Payments — Senior Software Engineer (2022–present)
- Own the payments reconciliation service end to end, from Postgres schema to on-call, running about 8k jobs/minute at peak on Python (FastAPI), SQS, and AWS ECS.
- Took duplicate charges from ~12/month to 0, held for 14 months, by rewriting the retry path so every job is idempotent against an idempotency key table.
- Added backpressure with SQS visibility timeouts and a dead-letter queue after a Black Friday spike melted the database.
- Led the team's blameless postmortem process after the duplicate-charge incident: wrote the template still in use and ran ~15 postmortems.
- On the on-call rotation for 3 years.
- Traced a phantom-read bug in the ledger balance check (3 days to find) to read-committed isolation; moved the check to serializable and wrote up the fix.
- Mentored 2 mid-level engineers; one of them now owns the payouts service.

### Meridian Health — Software Engineer (2020–2022)
- Migrated ~40 endpoints off a Rails monolith onto the Django service in 8 months with zero downtime, routing traffic through a strangler-fig proxy.
- Ran the team's services on AWS (EC2, RDS Postgres, S3 for document storage) and wrote their IAM policies.
- Cut p99 latency on the claims lookup endpoint from 1.4s to 310ms with a covering index and by removing an N+1 query in the serializer.
- Built the claims-ingestion API in Python (Django) and Postgres, with Celery + Redis for async work.

## Projects
- `ledger-fuzz`: property-based testing tool for double-entry ledgers (Python + Hypothesis), ~200 GitHub stars.

## Education & certifications
- B.S. Computer Science, University of Texas at Austin, 2020.

---
<!-- Coverage note. Must-haves before 5/9 (56%), after 6/9 (67%); ceiling with true evidence is 6/9. Below the 70% line. Genuine gaps: production Go, Kubernetes in production, owning CI/CD pipelines (Jenkins pipeline is owned by the platform team). Partial: on-call leadership (postmortems led, incident command not stated), mentoring through design review (design review not stated). Nice-to-haves missing: Kafka or Kinesis, logistics domain. No email in master Basics; add one before sending. -->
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
