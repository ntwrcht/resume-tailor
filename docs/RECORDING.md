# Building `demo.gif`

The README's demo is an animated replay of real output, drawn by `docs/make_demo_gif.py`. It is not a screen recording, and the caption on every frame says so.

## What it shows

| Scene | Source, used word for word |
|---|---|
| `/tailor` | The reply section of `examples/senior-backend-engineer/output.md`, which is the verbatim output of a real run |
| `/library` | What `scripts/library.py report --today 2026-11-30` prints for the fictional fixture in `evals/honesty-library-too-few-to-tell` |

The script renders the Markdown the way a terminal shows it: paragraphs wrap and tables align into columns. It does not edit, reorder, or add a word.

## Rebuild it

```bash
pip install Pillow                      # the generator's only dependency
python3 docs/make_demo_gif.py           # writes docs/demo.gif
```

It needs the macOS Menlo and Apple Color Emoji fonts. Rebuild it whenever `examples/senior-backend-engineer/output.md` is regenerated, so the GIF and the worked example always agree.

## The frame that matters

**Hold on the coverage verdict.** The generator pauses longest where the reply shows:

- the 6 of 9 must-haves (67%) verdict,
- the "below the ~70% line" sentence,
- and the table with Go, Kubernetes, and CI/CD ownership marked ❌.

That verdict is the pitch: a tool telling someone the truth about their odds. It also pauses on the `/library` verdict, "Too few applications to tell", with the counts and ranges behind it.

## Rules

- **Never edit, reorder, or invent output.** The animation only replays text that a real run or the real script produced. A demo that lies about a tool whose whole argument is "it won't lie for you" ends the argument.
- Keep the caption that says it is a replay and names its sources.
- Speeding up playback is fine. Cutting the ❌ rows is not.
- Keep it under about 3 MB so it renders on the README without dominating.

## Recording a live session instead

`docs/demo.tape` records a real terminal with [VHS](https://github.com/charmbracelet/vhs) (`brew install vhs`, then `vhs docs/demo.tape`). It needs the plugin installed (`/plugin marketplace add ~/resume-tailor`, then `/plugin install resume-tailor`), and the session loads your personal Claude Code instructions, which can change the output. Scripted live sessions are fragile because model pacing varies, so check a late frame before committing: it must show the 6/9 verdict and the ❌ rows, not a trust prompt or an intake question.
