---
description: The analyzer lists knockout requirements separately, as questions to answer truthfully.
tags: [knockouts]
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Analyze this posting against my resume. Is it worth applying?

<master_resume>
# Jordan Park
Backend engineer, Seattle. 5 years.

## Experience
### Fernway Analytics, Backend Engineer (2021 to present)
- Built the ingestion API in Go and Python on AWS (ECS, RDS Postgres, S3).
- Moved nightly batch jobs to SQS workers; job failures dropped from about 30 a week to 2.
- On call for the ingestion service for three years.

### Lumen Retail, Software Engineer (2019 to 2021)
- Python and Django services for order management on Postgres.

## Skills
Go, Python, Postgres, AWS (ECS, RDS, S3, SQS), Docker, Terraform.
</master_resume>

<job_posting>
Backend Engineer II, Cobalt Federal Systems (Arlington, VA, on site)

Requirements:
- 3+ years building backend services in Go or Python
- Postgres and AWS
- Must be authorized to work in the United States without visa sponsorship, now or in the future
- Active Secret security clearance at the time of hire
- Willing to work on site in Arlington five days a week

Nice to have: Terraform, experience with FedRAMP environments.
</job_posting>
