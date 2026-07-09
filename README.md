# resume-tailor

A career-development Claude Code plugin: **10 slash commands** for the full apply → interview → level-up funnel, tuned for **PM and software-engineering** careers. Explicit `/`-menu invocation, no autonomous firing. Everything it generates is filed into a versioned `Resume/` library in **your** workspace.

## Architecture

Four layers. The plugin ships structure and logic; **your data never lives inside the plugin.**

```
resume-tailor/                        # the installed plugin (read-only to you)
├── .claude-plugin/plugin.json        # manifest
├── commands/                         # LAYER 1 — 10 thin entry points (one file = one /command)
│   ├── tech-resume-optimizer.md
│   └── … 9 more
├── skills/                           # LAYER 2 — shared knowledge, reused across commands (DRY)
│   ├── impact-bullets/SKILL.md       #   quantified XYZ bullets
│   ├── ats-keywords/SKILL.md         #   JD parsing + coverage scoring
│   ├── star-stories/SKILL.md         #   behavioral story bank
│   ├── intake/SKILL.md               #   resolve-or-collect your resume/JD
│   └── resume-library/SKILL.md       #   the Resume/ structure, naming & tracker
├── templates/                        # LAYER 3 — blank schemas the plugin fills WITH you
│   ├── master-resume.md
│   ├── job-description.md
│   └── tailored-resume.md
└── scripts/                          # LAYER 4 — deterministic helpers (scaffold, export, track)
    ├── init_library.py · export.py · track.py
    └── requirements.txt
```

**Data flow:** templates (in plugin) → `intake` collects your info → the `Resume/` library (in **your** working directory). Commands stay ~25 lines because logic lives once in `skills/`; adding a capability touches **one** file.

## Your library (version management)

On first use the plugin scaffolds this in your working directory and files every artifact here:

```
Resume/
├── Master/            <LastName>_Master_Resume.docx        (+ .md source)
├── Tailored/
│   ├── ProductManagement/   <LastName>_PM_<Company>_<MonYYYY>.pdf
│   ├── Engineering/         <LastName>_SWE_<Company>_<MonYYYY>.pdf
│   └── General/             <LastName>_General_Resume.pdf
├── CoverLetters/      <Company>_<RoleTag>_CoverLetter.docx
└── Applications/      ApplicationTracker.xlsx
```

Categories/RoleTags are extensible (add a folder + tag, nothing else). Formats: `.docx` (master, cover letters), `.pdf` (tailored), `.xlsx` (tracker) — see [file generation](#file-generation).

## The 10 commands

| Command | Does | Reuses | Writes to library |
|---|---|---|---|
| `/tech-resume-optimizer` | Rewrite resume to hit a JD (coverage + quantified bullets) | ats-keywords, impact-bullets | Tailored/ + tracker |
| `/resume-bullet-writer` | Raw notes → quantified XYZ bullets | impact-bullets | — |
| `/job-description-analyzer` | Decode a JD into weighted requirements + coverage | ats-keywords | — |
| `/linkedin-profile-optimizer` | Headline / About / experience for recruiter search | ats-keywords, impact-bullets | — |
| `/cover-letter-writer` | Specific, evidence-backed cover letter | ats-keywords, star-stories | CoverLetters/ + tracker |
| `/interview-prep-coach` | STAR bank + SWE system-design / PM product-sense drills | star-stories | — |
| `/promotion-packet-writer` | Map evidence to the next level's rubric | impact-bullets, star-stories | — |
| `/skills-gap-analyzer` | Profile vs target role → ranked, closeable gaps | ats-keywords | — |
| `/networking-outreach-writer` | Referral asks, cold DMs, follow-ups | star-stories | — |
| `/career-narrative-builder` | "Tell me about yourself" arc + throughline | star-stories | — |

## Setup

1. *(Optional)* `pip install -r scripts/requirements.txt` and/or install `pandoc` for the richest `.docx`/`.pdf`/`.xlsx` output. Skip it and everything still works (degrades to `.md`/`.csv`).
2. Run any command. If you have no master resume yet, `intake` interviews you section-by-section, scaffolds `Resume/`, and saves your master resume there. No manual file-filling required.

## Sample prompt — `/tech-resume-optimizer`

Point it at a role; it pulls your master resume from the library and tailors against the JD:

```
/tech-resume-optimizer https://boards.greenhouse.io/acme/jobs/senior-backend-engineer
```

Also accepts a local JD file, or nothing (falls back to `./jd.md` / intake):

```
/tech-resume-optimizer profile-jd.md
/tech-resume-optimizer
```

**What you get:** a before/after must-have coverage ratio, a requirements table (✅/⚠️/❌), a tailored resume filed at `Resume/Tailored/<Category>/<LastName>_<RoleTag>_<Company>_<MonYYYY>.pdf`, a new row in `ApplicationTracker.xlsx`, and an honest gaps list — with any assumed metric flagged `⚠️ confirm:` so you verify before sending.

## File generation

`scripts/export.py` and `scripts/track.py` degrade gracefully so the plugin works for anyone:

| Want | Best (if installed) | Fallback | Last resort |
|---|---|---|---|
| `.docx` / `.pdf` | pandoc (+ PDF engine) | `python-docx` (.docx) | keep `.md` + how-to hint |
| `.xlsx` tracker | `openpyxl` | — | `.csv` |

Tracker updates **merge** — updating a row's status won't wipe the resume/JD you saved earlier.

## Extending it (the design goal)

Adding a capability is **one new command file** — the shared `skills/`, `templates/`, and library layers already exist:

```
# add salary-negotiator
commands/salary-negotiator.md      ← the only new file
# (reuses ats-keywords for leveling signals; add a skills/market-data/ module
#  only if it needs knowledge no existing skill has)
```

No manifest edit, no refactor of the other 10.

## Design notes & known gaps

- **User data is never written into the plugin.** Templates in `templates/` are read-only schemas; all personal data lives in `Resume/` in your workspace. Git-ignore `Resume/` (or `Resume/**/*.md`) if this is a tracked repo.
- **Honesty guardrail is instruction-level.** Commands are told never to fabricate skills/metrics and to flag assumptions; enforced by prompt, not code. Review `⚠️ confirm:` flags before sending.
- **No live market data.** A future `salary-negotiator` needs a data source (WebFetch/MCP) added as its own skill — commands here reason over *your* documents plus fetched JDs, not the open web.
- **PDF needs pandoc.** `python-docx` covers `.docx` without pandoc, but `.pdf` requires pandoc + a PDF engine; otherwise the `.md` source is kept.
