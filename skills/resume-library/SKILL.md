---
name: resume-library
description: Canonical folder structure, file naming, master versions, lineage, formats, and the application tracker for the user's Resume/ library. Use whenever a command saves a master resume, tailored resume, cover letter, or JD copy, logs an application or status change, or reports on applications.
user-invocable: false
---

# Resume Library

Every artifact this plugin generates is filed into a `Resume/` library in the **user's working directory**, never the plugin. The library keeps dated master versions, links each tailored file to the master version and posting it came from, and tracks every application's status history.

## Canonical structure

```
Resume/
├── Master/
│   ├── <LastName>_Master_Resume.md            # editable source (+ exported .docx)
│   └── versions/
│       └── <LastName>_Master_<YYYY-MM-DD>_<id>.md   # one dated copy per distinct content
├── Tailored/
│   ├── ProductManagement/   <LastName>_PM_<Company>_<MonYYYY>.pdf  (+ .md source, + _JD.md copy)
│   ├── Engineering/         <LastName>_SWE_<Company>_<MonYYYY>.pdf (+ .md source, + _JD.md copy)
│   └── General/             <LastName>_General_Resume.pdf
├── CoverLetters/            <Company>_<RoleTag>_CoverLetter.docx (+ .md source)
└── Applications/
    ├── applications.csv     # source of truth: one row per application
    ├── status-log.csv       # source of truth: append-only, one dated row per status change
    └── ApplicationTracker.xlsx   # export, rebuilt from the CSVs when openpyxl is installed
```

Scaffold it once with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/init_library.py` (idempotent); then place files into it.

## Naming convention

| Artifact | Pattern |
|---|---|
| Master resume | `<LastName>_Master_Resume.md`, exported to `.docx` |
| Master version | `versions/<LastName>_Master_<YYYY-MM-DD>_<id>.md` |
| Tailored resume | `<LastName>_<RoleTag>_<Company>_<MonYYYY>.pdf` (e.g. `Nguyen_PM_Google_Jan2024.pdf`) |
| JD copy | `<LastName>_<RoleTag>_<Company>_<MonYYYY>_JD.md`, beside the tailored resume |
| General resume | `<LastName>_General_Resume.pdf`. **Exception:** not tailored to a posting, so no company, date, or JD copy |
| Cover letter | `<Company>_<RoleTag>_CoverLetter.docx` |
| Tracker | `applications.csv` and `status-log.csv`; `ApplicationTracker.xlsx` is the export |

- `<LastName>` from the master resume Basics; ask once if unknown.
- `<Company>` and `<LastName>` in a file name keep letters and digits only (`Northwind Logistics` → `NorthwindLogistics`), so a name from a posting can never add a folder or leave `Resume/`.
- `<MonYYYY>` = generation month, e.g. `Jan2024`.
- Never overwrite a filed document: if the name is taken, add `_2` (then `_3`) before the extension. The tracker refuses a resume, cover letter, or JD copy that another application already records.
- Keep the `.md` editable source next to each deliverable (git-ignore `*.md` if you only track finals).

## Master versions

A master version id is the first 7 hex characters of the SHA-256 of the master `.md` file's content. Take a snapshot with:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/library.py snapshot
```

It copies the master to `versions/` only when that content has no copy yet, so identical content never makes a second file, and edits the user made by hand get their own version. It prints `master version <id>`. Take a snapshot whenever a command that files a document reads the master, and whenever intake saves it. Only `Resume/Master/<LastName>_Master_Resume.md` is versioned; a master given as a PDF or other file is saved there as Markdown first (intake). Analysis-only commands take no snapshot of their own; intake still takes one if it saves a master it collected during them.

## Lineage

Each tailored resume records the master version and the posting it was built from:

1. The first line of the tailored `.md` source is `<!-- resume-tailor: master <id> · posting <JD copy file name> -->`, followed by a blank line. Exports drop HTML comments, so it never reaches the document an employer sees.
2. A copy of the posting, in the shape of `${CLAUDE_PLUGIN_ROOT}/templates/job-description.md` with the full posting text, is saved beside the tailored resume as `_JD.md`. Postings disappear once they close; the copy keeps what was applied to.
3. The tracker row records the master version and the JD copy.

## Categories and role tags

| Category folder | RoleTag |
|---|---|
| ProductManagement | PM |
| Engineering | SWE |
| General | General |

Extensible: add a folder and a tag (e.g. `DataScience` / `DS`) with no other change. Infer the category from the target JD; ask if ambiguous.

## Formats and export

Deliverable formats: master `.docx`, tailored `.pdf`, cover letter `.docx`. Generate the Markdown source first, then export via `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/export.py`. **If export tooling is unavailable, keep the `.md` and tell the user how to enable exports. Never fail silently.**

## Application tracker

The tracker is plain CSV, the same whatever is installed. `ApplicationTracker.xlsx` is rebuilt from it when `openpyxl` is installed and labeled as an export: edits made in the spreadsheet are overwritten, so status changes go through `/library log`.

`applications.csv` columns: `Date · Company · Role · Category · Master version · Source · Resume file · Cover letter file · JD link · JD copy · Status · Next action · Notes`. `Date` is the application date. `Source` is how the user found the role (Job board, Referral, Recruiter, Company site, Other); record it when the user says, and leave it blank otherwise.

`status-log.csv` columns: `Date · Company · Role · Status · Note`. Every new or changed status appends a row; the plugin never edits or removes a row. To undo an entry logged by mistake, delete that line from `status-log.csv` and set the application's Status cell in `applications.csv` back to its previous status, keeping both headers as they are.

Status ∈ {Applied, Screen, Onsite, Offer, Rejected, On hold, Withdrawn, Ghosted}. Rejected, Withdrawn, Ghosted, and Offer are end states; Withdrawn and Ghosted stay separate from Rejected because they count differently in response rates. A status never changes on its own: only the user confirms one.

Write every change through `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py`. A row is matched by company and role, ignoring case, and only the fields passed change. A new row starts at Applied unless `--status` says otherwise; commands that file documents pass no `--status`, so they never change an existing row's status. `--fill-blank` fills only empty fields of an existing row (the cover letter uses it so the row keeps the master version of the resume already sent). Without `--role`, the company must have one application, or exactly one open one among several; otherwise the script lists the roles and the command asks the user which. Fields that tie a row to a resume (`--category`, `--master-version`, `--resume`, `--cover`, `--jd`, `--jd-copy`) always need `--role`. A status change for a role the company does not have exits with the list of its roles. Once an application has moved past Applied, its master version, resume, and JD copy are what the employer saw, so a call that would change them is refused: applying again is a new application, so rerun with a distinguishing role such as `PM (2026-06)`. `--fill-blank` never creates a row for a role the company does not have; it lists the company's roles instead. On an application that has moved past Applied it leaves the master version, resume, and JD copy blank, because the resume already went out. Company and role names passed to `track.py` that start with `=`, `+`, `-`, or `@` are refused, because spreadsheets run them as formulas. Dates are YYYY-MM-DD and no later than tomorrow; anything else is refused. A master version is exactly 7 lowercase hex characters, as `library.py snapshot` prints it. A bare `--status Applied` on an application that has moved past Applied is refused, because it would undo a reply; pass `--date` to correct the application date instead. `--status Applied --date` on an existing application only corrects its application date and leaves its status alone. Values go in single quotes, so `$` and backticks from a posting stay literal; the same goes for file paths passed to `export.py`, which carry the company name. A CSV whose header is not exactly the one above, in that order (re-saved with `;` as the delimiter, or with a column added, renamed, or moved) is refused and left untouched, never rewritten; extra notes belong in Notes. A row with more or fewer fields than the header (usually an unquoted comma) is refused the same way, with its line number. A 0.2 tracker (`ApplicationTracker.xlsx` or `.csv` with the old columns) is imported the first time it can be read and kept as `ApplicationTracker.v0.2-backup.<ext>`; an `.xlsx` needs openpyxl, and until it is imported every run says so. Imported statuses keep the user's own words; ones outside the eight are listed for the user to set with `/library log`. The status log gets an Applied row on the application date and, when the status was later, a row dated the import day marked "actual date unknown". A workbook the plugin did not write is never overwritten by the export.

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py --company 'Acme' --role 'Senior PM' --category 'ProductManagement' \
    --master-version '3f9a2c1' --resume 'Nguyen_PM_Acme_Jan2024.pdf' --jd 'https://...' \
    --jd-copy 'Nguyen_PM_Acme_Jan2024_JD.md' [--source 'Referral']
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/track.py --company 'Acme' --status 'On hold' [--role 'Senior PM'] [--date YYYY-MM-DD] [--log-note 'recruiter call']
```

## Reporting

`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/library.py report` prints the library report. It never changes a status. Its rules:

- **Heard back** means the application reached Screen or later, at any point in its log. An automated rejection is not a reply.
- An application **counts** toward rates once it is 30 days old or has reached an end state. One withdrawn before any reply is left out.
- Per master version: counted applications, heard back, rate, and a Wilson 95% range. The verdict is **"too few applications to tell"**, with the counts, unless two versions' ranges do not overlap. That includes the common early case of zero or one master version with counted applications. Most individual searches get this verdict, so say it plainly.
- A breakdown by source is shown with the same ranges, and versions are not compared within a source.
- Dates that are not YYYY-MM-DD are listed, because those applications get no follow-ups and count only once they reach an end state.
- A follow-up is due 7 and 14 days after applying when the status has not changed. After 30 days with no reply the report suggests Ghosted; the user confirms with `/library log`.
- A document-filing command records the row as Applied on the day it files. If the user sends it later, `/library log <company> Applied` with that date resets the timers; if they never send it, Withdrawn keeps it out of the rates.
