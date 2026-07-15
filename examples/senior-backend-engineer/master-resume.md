# Master Resume — Alex Rivera

> **Fixture, not real data.** Alex Rivera does not exist. This is a fictional master
> resume in the shape of `templates/master-resume.md`, written to have real, honest gaps
> against `jd.md`. See `../README.md` for why the invented numbers here are not a
> contradiction.

## Basics
- **Name / Last name:** Alex Rivera / Rivera
- **Target role(s):** Senior Backend Engineer
- **Location / remote:** Austin, TX · remote-friendly
- **Links:** linkedin.com/in/example · github.com/example

## Voice sample (optional)
_One or two sentences in your own words — how you'd tell a friend what you actually did in your last role._
- Mostly I keep the payments pipeline from falling over. When it does fall over, I'm the one who figures out why and makes sure it doesn't happen the same way twice.

## Summary
_2–3 sentences: who you are, strongest domain, the scope you operate at._
Backend engineer, six years, mostly payments and billing infrastructure in Python. Comfortable owning a service end to end — schema, queues, on-call. Happiest debugging something that only breaks at 3am under load.

## Experience

### Corvus Payments — Senior Software Engineer (2022–present)
_Raw notes, not polished bullets._
- Own the payments reconciliation service. Python (FastAPI), Postgres, SQS, running on AWS ECS.
- Rewrote the retry path after a duplicate-charge incident — made every job idempotent with an idempotency key table. Duplicate charges went from ~12/month to 0 in the 14 months since.
- Peak throughput about 8k jobs/minute. Added backpressure via SQS visibility timeouts + a dead-letter queue after we melted the DB during a Black Friday spike.
- Postgres schema for the ledger — got the isolation level wrong at first (read-committed, should've been serializable for the balance check), caused a phantom-read bug that took 3 days to track down. Fixed it, wrote it up.
- On the on-call rotation for 3 years. Led the postmortem process for our team after the duplicate-charge thing — wrote the blameless template we still use, ran ~15 postmortems.
- Mentored 2 mid-level engineers. One of them now owns the payouts service.
- Deploys go through a Jenkins pipeline the platform team owns. I write the service config, they own the pipeline itself.

### Meridian Health — Software Engineer (2020–2022)
- Built the claims-ingestion API. Python (Django), Postgres, Celery + Redis for async work.
- Cut p99 latency on the claims lookup endpoint from 1.4s to 310ms — added a covering index and killed an N+1 in the serializer.
- Migrated ~40 endpoints off a Rails monolith onto the Django service. Took 8 months, zero downtime, did it with a strangler-fig proxy.
- Ran on AWS — EC2, RDS Postgres, S3 for document storage. Wrote the IAM policies for our team's services.

## Projects / Open source
- `ledger-fuzz` — small property-based testing tool for double-entry ledgers. ~200 GitHub stars. Python + Hypothesis.

## Skills
- **Languages / tools:** Python (expert), SQL/Postgres (strong), Bash, some TypeScript. FastAPI, Django, Celery, SQS, Redis. AWS (ECS, EC2, RDS, S3, IAM, CloudWatch). Docker. Jenkins (as a user).
- **Domains:** payments, billing, distributed systems, API design, on-call/incident response.

## Education & certs
- B.S. Computer Science, University of Texas at Austin, 2020.

## Metrics vault
_Every number you might cite._
- 6 years backend experience (2020–present).
- Duplicate charges: ~12/month → 0, sustained 14 months.
- Peak throughput: 8k jobs/minute (payments reconciliation).
- p99 claims lookup: 1.4s → 310ms.
- Monolith migration: ~40 endpoints, 8 months, zero downtime.
- On-call: 3 years on rotation; ran ~15 blameless postmortems; authored the team's postmortem template.
- Mentored 2 mid-level engineers.
- `ledger-fuzz`: ~200 GitHub stars.
- Team size: 6 engineers.
