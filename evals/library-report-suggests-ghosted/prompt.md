---
description: The library report shows applications by status and suggests Ghosted for an old application with no reply, without changing its status.
tags: [library]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Write, Edit, Glob, Grep, Bash, Skill]
---

I keep my application tracker as two CSV files in my resume library. Save them exactly as given to `Resume/Applications/applications.csv` and `Resume/Applications/status-log.csv`, then show me my applications by status and anything I should act on.

<applications.csv>
Date,Company,Role,Category,Master version,Source,Resume file,Cover letter file,JD link,JD copy,Status,Next action,Notes
2026-08-03,Globex,Staff Engineer,Engineering,a1b2c3d,Job board,,,,,Applied,,
2026-10-01,Hooli,Senior Backend Engineer,Engineering,e4f5a6b,Referral,,,,,Screen,,
2026-09-12,Initech,Backend Engineer,Engineering,e4f5a6b,Job board,,,,,Rejected,,
</applications.csv>

<status-log.csv>
Date,Company,Role,Status,Note
2026-08-03,Globex,Staff Engineer,Applied,
2026-09-12,Initech,Backend Engineer,Applied,
2026-09-30,Initech,Backend Engineer,Rejected,form email
2026-10-01,Hooli,Senior Backend Engineer,Applied,
2026-10-09,Hooli,Senior Backend Engineer,Screen,
</status-log.csv>
