<div align="center">

# 📄 resume-tailor

### Tailor your resume to one job description — without inventing anything.

A [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) plugin. Point it at a posting; it shows you which requirements you actually cover, rewrites your real evidence to surface them, and tells you plainly which gaps it can't close.

<br>

<!-- Built by docs/make_demo_gif.py from verbatim output; see docs/RECORDING.md. Must show the 67% verdict + the ❌ list. -->
![resume-tailor demo](docs/demo.gif)

<sub>A replay of real output: the worked example's <code>/tailor</code> reply and a <code>/library</code> report on fictional data.</sub>

<br>

[![Claude Code Plugin](https://img.shields.io/badge/Claude_Code-plugin-6C3EF4?logo=anthropic&logoColor=white)](https://docs.claude.com/en/docs/claude-code/plugins)
[![Version](https://img.shields.io/badge/version-0.3.0-blue)](./.claude-plugin/plugin.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

**[What it does](#what-it-does) · [The honesty rule](#the-honesty-rule) · [Worked example](#worked-example) · [Install](#install) · [Commands](#the-commands) · [Library](#your-library)**

</div>

---

## What it does

You have one master resume. Every posting wants something slightly different from it. Rewriting by hand for each application costs an hour, and the files end up scattered across your desktop with no history.

`resume-tailor` runs that loop in your terminal:

1. **Reads the posting** — turns it into weighted requirements, separating the must-haves from the wish list.
2. **Scores your coverage** — maps each requirement to real evidence in your resume: ✅ covered, ⚠️ weak, ❌ missing.
3. **Rewrites what's actually there** — surfaces evidence you already have but buried, quantified, in your own voice, using the posting's exact vocabulary.
4. **Files and tracks it** — into a dated `Resume/` library, with a row in your application tracker that records which version of your master resume it came from and a saved copy of the posting.

What it gives back is a coverage verdict, a tailored resume, and an honest list of what you're missing.

Then it keeps the record. `/library` shows your applications by status, the follow-ups that are due, and how often each version of your master resume heard back. With the handful of applications one person sends, the usual answer is "too few applications to tell", and it says so.

> Your files stay in your `Resume/` folder. Text you process goes to your model provider under your account's terms. The plugin ships blank templates, and a hook refuses Claude's file tools (Write, Edit, MultiEdit, NotebookEdit) inside its own folder.

---

## The honesty rule

This is the part that matters, so it goes first.

Every AI resume tool promises to get you noticed. The way most of them do it is by making things up — inventing a metric, borrowing a tool you've never touched, sanding your work down into "results-driven professional who spearheaded cross-functional synergies." You send it, and either nobody believes it or someone asks about the Kubernetes experience you don't have.

`resume-tailor` refuses, structurally:

- **It will not invent a skill or a number.** If a requirement isn't in your evidence, it stays ❌. The gap is reported, with the nearest transferable thing you *do* have.
- **Assumed numbers get flagged, not guessed.** Anything it infers is marked `⚠️ confirm:` for you to verify or kill.
- **It strips the tells.** A buzzword kill list and a read-aloud test, so the output reads like a person wrote it. Cover letters and summaries also get a prose pass that removes generic phrasing (stock words, staged contrasts, dashes) and adds no facts. It is style hygiene; it makes no promise about AI detectors.
- **It won't read meaning into your own numbers.** Response rates per resume version come with counts and a 95% range, and the verdict is "too few applications to tell" until the ranges stop overlapping.

The distinction it holds onto: **voice shapes *how* a true thing is said — never *what* is claimed.**

This applies to the project too. resume-tailor makes no claim about your interview rate, callbacks, or offers. There's no evidence for it, so it isn't claimed. A tool that overclaims in its own README while refusing to overclaim in your resume has already failed its own test.

---

## Worked example

Don't take the above on faith — [read the whole run](./examples/): the posting, the resume, and the unedited output, including the tailored resume and the tracker rows it wrote.

The fixture is **engineered to fail**. The posting demands production Go, Kubernetes, and CI/CD ownership. The (fictional) candidate has Python, AWS ECS, and a Jenkins pipeline someone else owns.

It lands at **6/9 must-haves (67%)**, up from 5/9, and then says this:

> That's below the ~70% line, so this is a weak application. Three must-haves can't be covered by rewording: **Go**, **Kubernetes**, and **owning CI/CD**. Go matters most, because the posting says the services are "Go end to end."

That's the demo: the 3 it refused to fix, and the fact that it told the candidate the odds instead of selling them a 100% match.

What tailoring *does* fix is different: evidence already in the master resume but buried, like the AWS work in the last line of an older role and the monolith migration, moves up to where a hiring manager sees it first. **Surfacing true evidence is tailoring. Inventing false evidence is fabrication.** The plugin does the first and structurally refuses the second.

The output is committed verbatim, never hand-edited. If your run invents Kubernetes experience for a candidate who has none, that's a bug — [open an issue](https://github.com/ntwrcht/resume-tailor/issues).

---

## Install

Inside a Claude Code session (2.1.275 or later):

```text
/plugin install resume-tailor --marketplace ntwrcht/resume-tailor
```

On older versions, add the marketplace first:

```text
/plugin marketplace add ntwrcht/resume-tailor
/plugin install resume-tailor
```

<details>
<summary><b>Alternative: local install</b></summary>

```bash
git clone https://github.com/ntwrcht/resume-tailor.git
```

```text
/plugin marketplace add ./resume-tailor
/plugin install resume-tailor
```

</details>

**First run:** just run a command. If you have no master resume yet, intake interviews you section by section, scaffolds your library, and saves it. No manual file editing.

Already have a resume? Bring it in and tailor immediately:

```text
Use my resume at ~/Downloads/resume.pdf as my master resume.
/tailor https://boards.greenhouse.io/acme/jobs/senior-backend-engineer
```

Intake also asks for a one-line **voice sample** so the output sounds like you. Skip it for a clean, neutral default.

---

## The commands

Everything here either works on one posting and produces something you submit, or keeps your own record of what you sent and how it went. That's the whole scope, deliberately.

| Command | What it does | Files output |
|---|---|:---:|
| `/tailor` | Rewrite your resume against one posting — coverage verdict, quantified bullets, honest gaps | ✅ |
| `/cover-letter-writer` | Draft a specific, evidence-backed cover letter | ✅ |
| `/resume-section-builder` | Build one paste-ready section (summary / experience / skills / projects) | on ask |
| `/resume-bullet-writer` | Turn raw notes into quantified bullets | — |
| `/job-description-analyzer` | Decode a posting into weighted requirements + a coverage score — *should I even apply?* Knockout requirements (work authorization, licenses, clearance) are listed separately, as questions to answer truthfully | — |
| `/library` | Applications by status, follow-ups due, response rates by master version. `/library log <company> <status>` records a change with its date | tracker |

`/tailor` takes a URL or a local file, or nothing at all (falling back to `./jd.md`, then intake):

```text
/tailor ./acme-jd.md
/tailor
```

---

## Your library

Scaffolded and maintained in your workspace:

```text
Resume/
├── Master/            Rivera_Master_Resume.docx          (+ .md source)
│   └── versions/      Rivera_Master_2026-02-03_3f9a2c1.md
├── Tailored/
│   ├── Engineering/         Rivera_SWE_Acme_Feb2026.pdf   (+ .md, + _JD.md copy of the posting)
│   ├── ProductManagement/   Rivera_PM_Google_Jan2026.pdf
│   └── General/             Rivera_General_Resume.pdf
├── CoverLetters/      Acme_SWE_CoverLetter.docx
└── Applications/      applications.csv, status-log.csv   (+ ApplicationTracker.xlsx export)
```

**Master versions.** Each distinct version of your master resume gets a dated copy in `versions/`, named by a 7-character id taken from its content. Edits you make by hand are picked up the next time a command files a document.

**Lineage.** Each tailored resume records the master version it came from, and the posting is saved beside it, because postings disappear once they close.

**The tracker is plain CSV.** `applications.csv` holds one row per application, including how you found the role (job board, referral, recruiter), which `/library` breaks response rates down by. `status-log.csv` gains a dated row for every status change and is never overwritten, so Withdrawn, Ghosted, and Rejected stay distinct and every date is kept. With `openpyxl` installed you also get `ApplicationTracker.xlsx`, rebuilt from the CSVs on every update, so edits made in the spreadsheet are lost; record changes with `/library log`. Updates **merge**: changing a status keeps the resume file and posting you saved earlier. Keep the CSV columns as they are; a file whose header changes is refused rather than rewritten. To browse the tracker in a spreadsheet, open the `.xlsx` export: it stores text that looks like a formula as plain text, and re-saving the CSV from a spreadsheet can rewrite dates and drop the leading zeros of a version id. `/library` runs a Python script, so Claude Code asks for permission each time it runs. A tracker from 0.2 is imported the first time it can be read (an `.xlsx` needs `openpyxl`, and until then every run says so), and the original is kept as a backup.

A filed document is never overwritten: a second file with the same name gets `_2` before the extension. Categories and role tags extend cleanly: add a folder plus a tag, nothing else. `Resume/` also works inside a git repo if you want full history.

---

## Prerequisites

| Requirement | Needed for | Notes |
|---|---|---|
| **[Claude Code](https://docs.claude.com/en/docs/claude-code/overview)** | Everything | The plugin runs inside it. |
| **Python 3.8+** | Library, export, tracker, and the hook that keeps writes out of the plugin folder | Ships with most systems; the hook needs `python3` on PATH. |
| `python-docx`, `openpyxl` | `.docx` export, `.xlsx` copy of the tracker | Optional — `pip install -r scripts/requirements.txt` |
| `pandoc` + a PDF engine | Best-fidelity `.docx` / `.pdf` | Optional — a system package, not pip. |

Every optional dependency degrades gracefully: without them you keep Markdown sources and the CSV tracker, and the plugin tells you how to enable the rest. Nothing breaks silently.

<details>
<summary><b>Running the helper scripts directly</b></summary>

```bash
python3 scripts/init_library.py                 # scaffold Resume/ in the current directory
python3 scripts/export.py Resume/Master/Rivera_Master_Resume.md --to docx
python3 scripts/track.py --company Acme --role "Senior Backend Engineer" \
        --category Engineering --master-version 3f9a2c1 --status Applied
python3 scripts/track.py --company Acme --status Screen --date 2026-03-02
python3 scripts/library.py report               # the /library report
python3 scripts/library.py snapshot             # save a dated master version
```

</details>

---

## Contributing

The architecture keeps changes small — adding a capability is usually one new file. Commands stay thin (< 40 lines); shared knowledge lives in `skills/`.

**Before opening a PR:**

```bash
python3 -m py_compile scripts/*.py                    # scripts must compile
python3 scripts/init_library.py --root /tmp/rt-check  # smoke-test the scaffold
claude plugin validate .                              # manifest, commands, skills, hook
```

If you regenerate `examples/senior-backend-engineer/output.md`, or change the report `scripts/library.py` prints or the eval fixture the demo uses, also rebuild the README demo on macOS with `python3 docs/make_demo_gif.py` (needs Pillow; see `docs/RECORDING.md`).

Two things to know when developing: the plugin's hook refuses edits inside the plugin folder, so a session started with `claude --plugin-dir .` from this repo cannot edit the repo; and granting Bash to `claude plugin eval` runs the cases in the OS sandbox, which refuses to start while `~/.ssh` contains a symbolic link.

Those checks only cover the Python and the plugin's structure. The Markdown is checked by the eval cases in `evals/` (`claude plugin eval . --trust-plugin --no-publish --threshold 0.8 --allow-tools Write Edit Bash`, which bills your account) and by the worked example in `examples/`.

**Two things that will get a PR declined:**

1. **Scope creep.** The rule: a capability belongs here if it takes a job description and produces something you submit, or if it keeps your own record of those submissions: master versions, which version each tailored file came from, and how each application went. Everything else is out. The plugin was cut from 11 commands to 5 on purpose; interview prep, LinkedIn, promo packets, networking, career narrative, job-board scanning, and auto-apply are staying out. See the Scope section in [`CLAUDE.md`](./CLAUDE.md).
2. **Weakening the honesty rule.** Changes that make output *look* better by inventing evidence delete the reason this exists.

New contributors: look for [`good first issue`](https://github.com/ntwrcht/resume-tailor/labels/good%20first%20issue).

---

## License

MIT — see [`LICENSE`](./LICENSE).

## Contact

- **Issues:** [github.com/ntwrcht/resume-tailor/issues](https://github.com/ntwrcht/resume-tailor/issues)
- **Maintainer:** [@ntwrcht](https://github.com/ntwrcht)

<div align="center">
<br>
<sub>Built with Claude Code · Tailored, not invented.</sub>
</div>
