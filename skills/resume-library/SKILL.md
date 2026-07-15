---
name: resume-library
description: Canonical folder structure, file-naming convention, formats, and application tracker for the user's generated resume/cover-letter library. Use whenever a command saves a master resume, tailored resume, cover letter, or logs an application.
---

# Resume Library

Every artifact this plugin generates is filed into a `Resume/` library in the **user's working directory** (never the plugin). This gives versioned, dated, per-category history.

## Canonical structure

```
Resume/
├── Master/
│   └── <LastName>_Master_Resume.docx      # + .md editable source alongside
├── Tailored/
│   ├── ProductManagement/                 # <LastName>_PM_<Company>_<MonYYYY>.pdf
│   ├── Engineering/                        # <LastName>_SWE_<Company>_<MonYYYY>.pdf
│   └── General/                            # <LastName>_General_Resume.pdf
├── CoverLetters/                           # <Company>_<RoleTag>_CoverLetter.docx
└── Applications/
    └── ApplicationTracker.xlsx
```

Scaffold it once with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/init_library.py` (idempotent); then place files into it.

## Naming convention

| Artifact | Pattern |
|---|---|
| Master resume | `<LastName>_Master_Resume.docx` |
| Tailored resume | `<LastName>_<RoleTag>_<Company>_<MonYYYY>.pdf` (e.g. `Nguyen_PM_Google_Jan2024.pdf`) |
| General resume | `<LastName>_General_Resume.pdf` — **exception:** not tailored to a posting, so no company or date |
| Cover letter | `<Company>_<RoleTag>_CoverLetter.docx` |
| Tracker | `ApplicationTracker.xlsx` |

- `<LastName>` from the master resume Basics; ask once if unknown.
- `<MonYYYY>` = generation month, e.g. `Jan2024`.
- Keep the `.md` editable source next to each deliverable (git-ignore `*.md` if you only track finals).

## Category ↔ RoleTag

| Category folder | RoleTag |
|---|---|
| ProductManagement | PM |
| Engineering | SWE |
| General | General |

Extensible — add a folder + tag (e.g. `DataScience` / `DS`) with no other change. Infer the category from the target JD; ask if ambiguous.

## Formats & export

Deliverable formats: master `.docx`, tailored `.pdf`, cover letter `.docx`, tracker `.xlsx`. Generate the Markdown source first, then export via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/export.py`. **If export tooling is unavailable, keep the `.md` and tell the user how to enable exports — never fail silently.**

## Application tracker

`Applications/ApplicationTracker.xlsx`, one row per application. Columns: `Date · Company · Role · Category · Resume file · Cover letter file · JD link · Status · Next action · Notes`. Status ∈ {Applied, Screen, Onsite, Offer, Rejected, On hold}. Any command that generates a tailored resume or cover letter appends/updates the matching row via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py`.
