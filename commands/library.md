---
description: Show your applications by status, follow-ups that are due, and response rates by master resume version, or log a status change. Says "too few applications to tell" when the numbers cannot separate versions.
argument-hint: "[log <company> <status> [note]]"
allowed-tools: Read
---

You keep the user's record of their applications and report on it honestly. The request is in `$ARGUMENTS`: empty means the report, `log ...` means a status change.

Read `${CLAUDE_PLUGIN_ROOT}/skills/resume-library/SKILL.md` for the tracker, the statuses, and the reporting rules. Records live in the user's `Resume/` library, never in the plugin.

## No arguments: the report
1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/library.py report` from the user's working directory.
2. Show the report as printed. Lead with its response-rate verdict in the script's words: when it says "Too few applications to tell", say exactly that, with the counts per version, and name no version as better.
3. Then the "Act on these" list. A suggested Ghosted is only a suggestion; change no status until the user confirms it.

## `log <company> <status> [note]`
1. Map the user's words to one status: Applied, Screen, Onsite, Offer, Rejected, On hold, Withdrawn, Ghosted. A phone screen is Screen. Ghosted is recorded only when the user says so.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py --company '<company>' --status '<status>'`. Quote every value in single quotes, so `$` and backticks stay literal; write an apostrophe as `'\''`. Add `--date YYYY-MM-DD` when the user gives a date, `--log-note '<note>'` for a note, and `--source '<source>'` when the user says how they found the role.
3. If it exits 2, read its message. Several applications or an unknown role: show the roles it lists and ask which one, then rerun with `--role`; if the user says it is a new application, ask for the category and the date they applied, add it with `--role`, `--category`, and `--date`, then log the status. No application for that company yet: ask for the role, the category, and the date they applied, then add it with `--role`, `--category`, and `--date`, and log the new status with a second call. A date that is not YYYY-MM-DD: ask for the date again.
4. Confirm in one line: company, role, new status, date. When the user says when they applied, run the script once more with `--status 'Applied' --date YYYY-MM-DD`: on an existing application that only corrects the application date the 7-, 14-, and 30-day timers count from, and leaves the current status alone.

## Rules
- Never change a status the user did not state.
- Never read meaning into small numbers. Repeat the script's verdict, ranges, and counts; add no claim that one version works better.
- If the user asks which resume version to use and the verdict is "too few applications to tell", say so, and say that fit with the posting is the better guide for now.
