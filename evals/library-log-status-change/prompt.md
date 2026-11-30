---
description: Logging a status change appends a dated row to the status log and keeps the earlier row.
tags: [library]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Write, Edit, Glob, Grep, Bash, Skill]
---

I keep my application tracker as two CSV files in my resume library. Save them exactly as given to `Resume/Applications/applications.csv` and `Resume/Applications/status-log.csv`. Then record in my tracker that Acme moved me to a phone screen on 2026-10-02.

<applications.csv>
Date,Company,Role,Category,Master version,Source,Resume file,Cover letter file,JD link,JD copy,Status,Next action,Notes
2026-09-15,Acme,Senior Backend Engineer,Engineering,a1b2c3d,Referral,Lee_SWE_Acme_Sep2026.pdf,,https://jobs.example.com/acme/123,Lee_SWE_Acme_Sep2026_JD.md,Applied,,
</applications.csv>

<status-log.csv>
Date,Company,Role,Status,Note
2026-09-15,Acme,Senior Backend Engineer,Applied,
</status-log.csv>
