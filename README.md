<div align="center">

# 📄 resume-tailor

### Tailor your resume, cover letter, and career story to every role — without leaving your terminal.

A [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) plugin of **11 focused slash commands** that carry you across the whole apply → interview → level-up funnel. Built for **product managers** and **software engineers**.

<br>

[![Claude Code Plugin](https://img.shields.io/badge/Claude_Code-plugin-6C3EF4?logo=anthropic&logoColor=white)](https://docs.claude.com/en/docs/claude-code/plugins)
[![Version](https://img.shields.io/badge/version-0.1.0-blue)](./.claude-plugin/plugin.json)
[![Commands](https://img.shields.io/badge/commands-11-success)](#usage)
[![Scripts](https://img.shields.io/badge/scripts-Python_3.8%2B-3776AB?logo=python&logoColor=white)](./scripts)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](#contributing)

**[About](#-about) · [Prerequisites](#-prerequisites) · [Installation](#-installation) · [Usage](#-usage) · [Contributing](#-contributing) · [License](#-license) · [Contact](#-contact)**

</div>

---

## 📖 About

**Most applications lose before a human reads them** — generic resumes miss the keywords that applicant-tracking systems screen for, and recruiters skim what survives in about six seconds. Tailoring every application by hand costs hours, and the resulting files scatter across your desktop with no version history.

`resume-tailor` turns that grind into a set of terminal commands. Point one at a job description; it pulls your master resume, rewrites the relevant bullets with quantified impact, matches the posting's keywords, files the result into an organized library, and logs the application — all with an honesty rule that **never invents skills or metrics** and flags every assumption for you to confirm.

**What it handles for you:**

- **Beats the 6-second skim and the ATS** — quantified bullets and keyword coverage scoring, grounded in your real evidence.
- **Ends file chaos** — a versioned, dated `Resume/` library organizes every tailored resume, cover letter, and an application tracker.
- **Connects the whole funnel** — the same master resume feeds LinkedIn, interview prep, promotion packets, and networking outreach.
- **Sounds like you, not a bot** — writes in your captured voice (or a clean human default), strips buzzwords, and keeps every claim specific and true.
- **Stays honest** — commands surface real gaps and mark unverified numbers `⚠️ confirm:` instead of fabricating.

> Your personal data never lives inside the plugin. The plugin ships blank templates and writes your resume, tailored versions, and tracker into a `Resume/` folder in **your** workspace.

---

## 🏗️ How it works

Four layers keep commands thin and adding a new capability a one-file change.

```
resume-tailor/                     # the installed plugin (you don't edit this)
├── commands/          # 11 thin slash commands — one file per /command
├── skills/            # 6 shared knowledge modules, reused across commands
│   ├── impact-bullets      # quantified XYZ bullets
│   ├── authentic-voice     # human voice, no buzzwords, real specifics
│   ├── ats-keywords        # JD parsing + coverage scoring
│   ├── star-stories        # behavioral story bank
│   ├── intake              # resolve-or-collect your resume / JD
│   └── resume-library      # the Resume/ structure, naming & tracker
├── templates/         # blank schemas the plugin fills WITH you
└── scripts/           # deterministic helpers: scaffold, export, track
```

**Data flow:** templates (in the plugin) → the `intake` skill collects your details → your `Resume/` library (in your workspace).

---

## ✅ Prerequisites

| Requirement | Needed for | Notes |
|---|---|---|
| **[Claude Code](https://docs.claude.com/en/docs/claude-code/overview)** | Everything | The plugin runs inside Claude Code. |
| **Python 3.8+** | `scripts/` (library, export, tracker) | Ships with most systems. |
| `python-docx`, `openpyxl` | `.docx` export, `.xlsx` tracker | Optional — install via `requirements.txt`. |
| `pandoc` + a PDF engine | Best-fidelity `.docx` / `.pdf` | Optional — a system package, not pip. |

Every optional dependency degrades gracefully: without them, the plugin keeps Markdown sources and a `.csv` tracker, and tells you how to enable the richer formats. Nothing breaks.

---

## 🚀 Installation

### 1. Add the plugin

Inside a Claude Code session, register this repository as a plugin marketplace and install it:

```text
/plugin marketplace add ntwrcht/resume-tailor
/plugin install resume-tailor
```

<details>
<summary><b>Alternative: manual / local install</b></summary>

Clone the repository and add it as a local marketplace:

```bash
git clone https://github.com/ntwrcht/resume-tailor.git
```

```text
/plugin marketplace add ./resume-tailor
/plugin install resume-tailor
```

</details>

### 2. (Optional) Enable rich file formats

```bash
pip install -r scripts/requirements.txt   # python-docx + openpyxl
# For .docx and .pdf fidelity, also install pandoc + a PDF engine (e.g. weasyprint)
```

### 3. First run

Run any command. If you have no master resume yet, the `intake` skill interviews you section by section, scaffolds your `Resume/` library, and saves your master resume there. No manual file editing required.

---

## 🛠️ Usage

Trigger a command from the `/` menu. Every command reads your master resume through `intake`; the four that produce documents file them into your library and update the tracker.

| Command | What it does | Files output |
|---|---|:---:|
| `/tech-resume-optimizer` | Rewrite your resume to hit a specific JD (coverage + quantified bullets) | ✅ |
| `/cover-letter-writer` | Draft a specific, evidence-backed cover letter | ✅ |
| `/resume-bullet-writer` | Turn raw notes into quantified XYZ bullets | — |
| `/resume-section-builder` | Build one attractive, paste-ready section (summary / experience / skills) in your voice | — |
| `/job-description-analyzer` | Decode a JD into weighted requirements + a coverage score | — |
| `/linkedin-profile-optimizer` | Rewrite headline / About / experience for recruiter search | — |
| `/interview-prep-coach` | Build a STAR story bank + drill role-specific answers | — |
| `/promotion-packet-writer` | Map your evidence to the next level's rubric | — |
| `/skills-gap-analyzer` | Compare your profile to a target role → ranked gap plan | — |
| `/networking-outreach-writer` | Draft referral asks, cold DMs, and follow-ups | — |
| `/career-narrative-builder` | Craft your "tell me about yourself" arc and throughline | — |

### Getting started — two paths

Both paths end at the same place: a **master resume** in your library that every command tailors from. You set it up once.

#### A · You already have a resume

Bring your current resume in as the master, then tailor right away. Paste the text, or point Claude at a PDF / Markdown copy:

```text
Use my resume at ~/Downloads/resume.pdf as my master resume.
/tech-resume-optimizer https://boards.greenhouse.io/acme/jobs/senior-backend-engineer
```

Intake scaffolds your `Resume/` library and saves the file as `Resume/Master/<LastName>_Master_Resume.md`, then tailors from it. It also asks for a one-line **voice sample** so the output sounds like you — skip it for a clean, neutral default.

#### B · Starting from scratch

No resume yet? Run any command with no input — `intake` interviews you section by section and builds the master for you:

```text
/resume-section-builder summary
```

With no master on disk, intake collects your basics, experience, metrics, and voice sample against the blank template, scaffolds the library, and hands back a polished, paste-ready section. Build the rest the same way (`experience`, `skills`, `projects`), or run a full tailor pass with `/tech-resume-optimizer`.

### What a tailor pass gives you back

`/tech-resume-optimizer` takes a JD as a URL or a local file — or nothing, falling back to `./jd.md` or intake:

```text
/tech-resume-optimizer ./acme-jd.md
/tech-resume-optimizer
```

You get back a before/after keyword-coverage ratio, a requirements table (✅ covered / ⚠️ weak / ❌ missing), a tailored resume filed in your library, a new tracker row, and an honest gaps list.

### Your library (version management)

The plugin scaffolds and maintains this structure in your workspace:

```text
Resume/
├── Master/            Nguyen_Master_Resume.docx          (+ .md source)
├── Tailored/
│   ├── ProductManagement/   Nguyen_PM_Google_Jan2024.pdf
│   ├── Engineering/         Nguyen_SWE_Acme_Feb2024.pdf
│   └── General/             Nguyen_General_Resume.pdf
├── CoverLetters/      Google_PM_CoverLetter.docx
└── Applications/      ApplicationTracker.xlsx
```

Categories and role tags extend cleanly — add a folder plus a tag, nothing else.

### Helper scripts (run directly if you like)

```bash
python scripts/init_library.py                 # scaffold Resume/ in the current directory
python scripts/export.py Resume/Master/Nguyen_Master_Resume.md --to docx
python scripts/track.py --company Google --role "Senior PM" \
       --category ProductManagement --status Applied
```

Tracker updates **merge**: changing a row's status keeps the resume file and JD link you saved earlier.

---

## 🗺️ Roadmap

- [ ] `salary-negotiator` command (reserved as the reference example for adding a capability)
- [ ] `application-tracker` command to review and advance tracked applications
- [ ] A shared `market-data` skill (compensation bands) behind negotiation and leveling
- [ ] Optional resume theming for exported `.docx` / `.pdf`

Ideas and votes are welcome in [Issues](https://github.com/ntwrcht/resume-tailor/issues).

---

## 🤝 Contributing

Contributions are welcome, and the architecture keeps them small. **Adding a capability is usually one new file.**

**Add a command:**

1. Create `commands/<your-command>.md` with `description` / `argument-hint` / `allowed-tools` frontmatter and a short prompt body.
2. Reuse a shared skill (`impact-bullets`, `ats-keywords`, `star-stories`) instead of repeating logic. Add a new `skills/<name>/SKILL.md` only when no existing module covers the knowledge.
3. Read your resume and JD through the `intake` skill, and file outputs through `resume-library` — never write user data inside the plugin.

**Before you open a PR:**

```bash
python -m py_compile scripts/*.py          # scripts must compile
python scripts/init_library.py --root /tmp/rt-check   # smoke-test the library
```

**Guidelines:**

- Keep command files thin (aim for under 40 lines); push shared logic into `skills/`.
- Preserve the honesty rule — commands must never fabricate skills or metrics.
- Match the existing Markdown style, and keep descriptions concise.
- One focused change per pull request; describe the user outcome it delivers.

New contributors: look for [`good first issue`](https://github.com/ntwrcht/resume-tailor/labels/good%20first%20issue).

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](./LICENSE) for the full text.

---

## 📬 Contact

- **Issues & feature requests:** [github.com/ntwrcht/resume-tailor/issues](https://github.com/ntwrcht/resume-tailor/issues)
- **Maintainer:** [@ntwrcht](https://github.com/ntwrcht)

<div align="center">
<br>
<sub>Built with Claude Code · Tailor once, apply everywhere.</sub>
</div>
