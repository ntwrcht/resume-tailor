# Job Description — Senior Backend Engineer

> **Fixture, not real data.** Adapted from a real public posting; company name and all
> identifying details changed. Captured in the shape of `templates/job-description.md`.

## Role
- **Company:** Northwind Logistics
- **Title:** Senior Backend Engineer
- **Level:** Senior (L5)
- **Category:** Engineering
- **Source:** Adapted from a public posting, June 2026

## Must-haves
- 5+ years building production backend services
- Production **Go** experience — our services are Go end to end
- **Kubernetes** in production: writing manifests, debugging failing pods, managing rollouts
- Distributed systems at scale — queues, eventual consistency, backpressure
- Strong SQL and relational data modeling (Postgres)
- Deep **AWS** experience (EC2, RDS, S3, IAM)
- **Owning CI/CD pipelines** — you build and maintain the deploy path, not just use it
- On-call leadership: driving incident response and running blameless postmortems
- Mentoring engineers and raising the technical bar across a team

## Responsibilities
- Own the shipment-tracking service end to end, from schema to on-call rotation
- Drive the migration of our remaining monolith endpoints onto the services platform
- Set the technical direction for how the team handles retries, idempotency, and backpressure
- Mentor 2–3 mid-level engineers through design review

## Nice-to-haves
- Experience with event streaming (Kafka, Kinesis)
- Exposure to the logistics or supply-chain domain
- Contributions to open-source infrastructure tooling

## Full posting

Northwind Logistics is hiring a Senior Backend Engineer to own our shipment-tracking
platform. You'll work in Go on a Kubernetes-based services platform running on AWS,
handling roughly 40k events per minute at peak.

We're looking for someone with at least 5 years of production backend experience who has
shipped Go services and operated them in Kubernetes. You should be comfortable with the
realities of distributed systems — retries, idempotency, eventual consistency, and
backpressure are daily concerns, not interview trivia. Strong Postgres data modeling is
required.

This role owns its deploy path. You will build and maintain the CI/CD pipelines for your
services rather than handing that off to a platform team.

You'll lead our on-call rotation for the tracking service, drive incident response when
things break, and run blameless postmortems that actually change the system. We expect
senior engineers to mentor mid-level teammates and raise the bar in design review.

Nice to have: event streaming experience (Kafka or Kinesis), logistics domain knowledge,
and open-source infrastructure contributions.
