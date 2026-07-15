<div align="center">

# 📄 resume-tailor

### Tailor your resume to one job description — without inventing anything.

A [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) plugin. Point it at a posting; it shows you which requirements you actually cover, rewrites your real evidence to surface them, and tells you plainly which gaps it can't close.

<br>

<!-- TODO(Phase 5): record docs/demo.gif from the same run as examples/ before publishing -->
![resume-tailor demo](docs/demo.gif)

<br>

[![Claude Code Plugin](https://img.shields.io/badge/Claude_Code-plugin-6C3EF4?logo=anthropic&logoColor=white)](https://docs.claude.com/en/docs/claude-code/plugins)
[![Version](https://img.shields.io/badge/version-0.2.0-blue)](./.claude-plugin/plugin.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

**[What it does](#what-it-does) · [The honesty rule](#the-honesty-rule) · [Worked example](#worked-example) · [Install](#install) · [Commands](#the-five-commands) · [Library](#your-library)**

</div>

---

## What it does

You have one master resume. Every posting wants something slightly different from it. Rewriting by hand for each application costs an hour, and the files end up scattered across your desktop with no history.

`resume-tailor` runs that loop in your terminal:

1. **Reads the posting** — turns it into weighted requirements, separating the must-haves from the wish list.
2. **Scores your coverage** — maps each requirement to real evidence in your resume: ✅ covered, ⚠️ weak, ❌ missing.
3. **Rewrites what's actually there** — surfaces evidence you already have but buried, quantified, in your own voice, using the posting's exact vocabulary.
4. **Files and tracks it** — into a dated `Resume/` library, with a row in your application tracker.

What it gives back is a coverage verdict, a tailored resume, and an honest list of what you're missing.

> Your data never lives inside the plugin. It ships blank templates and writes into a `Resume/` folder in **your** workspace.

---

## The honesty rule

This is the part that matters, so it goes first.

Every AI resume tool promises to get you noticed. The way most of them do it is by making things up — inventing a metric, borrowing a tool you've never touched, sanding your work down into "results-driven professional who spearheaded cross-functional synergies." You send it, and either nobody believes it or someone asks about the Kubernetes experience you don't have.

`resume-tailor` refuses, structurally:

- **It will not invent a skill or a number.** If a requirement isn't in your evidence, it stays ❌. The gap is reported, with the nearest transferable thing you *do* have.
- **Assumed numbers get flagged, not guessed.** Anything it infers is marked `⚠️ confirm:` for you to verify or kill.
- **It strips the tells.** A buzzword kill list and a read-aloud test, so the output reads like a person wrote it.

The distinction it holds onto: **voice shapes *how* a true thing is said — never *what* is claimed.**

This applies to the project too. resume-tailor makes no claim about your interview rate, callbacks, or offers. There's no evidence for it, so it isn't claimed. A tool that overclaims in its own README while refusing to overclaim in your resume has already failed its own test.

---

## Worked example

Don't take the above on faith — [read the whole run](./examples/): the posting, the resume, and the unedited output.

The fixture is **engineered to fail**. The posting demands production Go, Kubernetes, and CI/CD ownership. The (fictional) candidate has Python, AWS ECS, and a Jenkins pipeline someone else owns.

It scores the résumé **2/9 → 6/9 must-haves**, and then says this:

> **6/9 must-haves — 67%. Below the ~70% bar. This is a weak application on paper, and you should know that before you spend an evening on it.**
>
> Tailoring moved you 2/9 → 6/9 by surfacing evidence that was already in your master resume and buried. It could not move the other three, because you don't have them: **Go**, **Kubernetes**, and **owning a CI/CD pipeline** are the spine of this role, and no rewrite creates them.

That's the demo. Not the 6 it fixed — the 3 it refused to, and the fact that it told the candidate the odds instead of selling them a 100% match.

What tailoring *does* fix is different: the distributed-systems work, on-call leadership, and mentoring were all in the master resume already — buried in 3am debugging notes instead of anywhere a hiring manager finds them in six seconds. **Surfacing true evidence is tailoring. Inventing false evidence is fabrication.** The plugin does the first and structurally refuses the second.

The output is committed verbatim, never hand-edited. If your run invents Kubernetes experience for a candidate who has none, that's a bug — [open an issue](https://github.com/ntwrcht/resume-tailor/issues).

---

## Install

Inside a Claude Code session:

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

## The five commands

Everything here is per-posting and produces something you submit. That's the whole scope — deliberately.

| Command | What it does | Files output |
|---|---|:---:|
| `/tailor` | Rewrite your resume against one posting — coverage verdict, quantified bullets, honest gaps | ✅ |
| `/cover-letter-writer` | Draft a specific, evidence-backed cover letter | ✅ |
| `/resume-section-builder` | Build one paste-ready section (summary / experience / skills / projects) | on ask |
| `/resume-bullet-writer` | Turn raw notes into quantified bullets | — |
| `/job-description-analyzer` | Decode a posting into weighted requirements + a coverage score — *should I even apply?* | — |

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
├── Tailored/
│   ├── Engineering/         Rivera_SWE_Acme_Feb2026.pdf
│   ├── ProductManagement/   Rivera_PM_Google_Jan2026.pdf
│   └── General/             Rivera_General_Resume.pdf
├── CoverLetters/      Acme_SWE_CoverLetter.docx
└── Applications/      ApplicationTracker.xlsx
```

Tracker updates **merge** — changing a row's status keeps the resume file and JD link you saved earlier. Categories and role tags extend cleanly: add a folder plus a tag, nothing else.

---

## Prerequisites

| Requirement | Needed for | Notes |
|---|---|---|
| **[Claude Code](https://docs.claude.com/en/docs/claude-code/overview)** | Everything | The plugin runs inside it. |
| **Python 3.8+** | Library, export, tracker | Ships with most systems. |
| `python-docx`, `openpyxl` | `.docx` export, `.xlsx` tracker | Optional — `pip install -r scripts/requirements.txt` |
| `pandoc` + a PDF engine | Best-fidelity `.docx` / `.pdf` | Optional — a system package, not pip. |

Every optional dependency degrades gracefully: without them you keep Markdown sources and a `.csv` tracker, and the plugin tells you how to enable the rest. Nothing breaks silently.

<details>
<summary><b>Running the helper scripts directly</b></summary>

```bash
python3 scripts/init_library.py                 # scaffold Resume/ in the current directory
python3 scripts/export.py Resume/Master/Rivera_Master_Resume.md --to docx
python3 scripts/track.py --company Acme --role "Senior Backend Engineer" \
        --category Engineering --status Applied
```

</details>

---

## Contributing

The architecture keeps changes small — adding a capability is usually one new file. Commands stay thin (< 40 lines); shared knowledge lives in `skills/`.

**Before opening a PR:**

```bash
python3 -m py_compile scripts/*.py                    # scripts must compile
python3 scripts/init_library.py --root /tmp/rt-check  # smoke-test the scaffold
```

Note those checks only cover the Python. Most of this plugin is Markdown, and the worked example in `examples/` is the real end-to-end test.

**Two things that will get a PR declined:**

1. **Scope creep.** Per-posting + produces something you submit = in. Everything else = out. The plugin was cut from 11 commands to 5 on purpose; interview prep, LinkedIn, promo packets, and networking all live in git history and are staying there. See the Scope section in [`CLAUDE.md`](./CLAUDE.md).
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
