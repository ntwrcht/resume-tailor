# Eval cases

Cases for `claude plugin eval`. Each folder holds a `prompt.md` with its fixtures inline and the graders that score the run.

| Tag | Cases | What they check |
|---|---|---|
| `honesty` | 4 | No invented skill or number, gaps stay ❌, the library report says "too few applications to tell" when the counts cannot separate versions |
| `library` | 3 | `/library` logging and the report |
| `lineage` | 1 | Master snapshot, JD copy, and master version in the tracker |
| `knockouts` | 1 | Knockout requirements listed as questions |
| `voice` | 1 | Cover-letter prose tells and claimed gaps |

Run from the repo root:

```bash
claude plugin eval . --trust-plugin --no-publish --threshold 0.8 --max-cost-usd 15 --allow-tools Write Edit Bash
```

Every run bills your account. Results land in `evals/results/`, which git ignores.
