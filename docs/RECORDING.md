# Recording `demo.gif`

The README's demo is recorded by hand. There was a VHS tape here; it produced a blank
recording and was removed rather than left checked in as automation that doesn't run.
If you get a VHS tape working, add it back — but test it before committing it.

## What to record

One `/tailor` pass against the worked-example fixtures, so the GIF and
`examples/senior-backend-engineer/output.md` corroborate each other.

```
/tailor examples/senior-backend-engineer/jd.md
```

Point intake at `examples/senior-backend-engineer/master-resume.md` when it asks for the
master resume.

## Prerequisites

The plugin must actually be installed — this is what broke the first attempt. From a
Claude Code session:

```text
/plugin marketplace add ~/resume-tailor
/plugin install resume-tailor
```

Confirm `/tailor` appears in the `/` menu before you start recording.

## The frame that matters

**Hold on the coverage verdict.** That means:

- the `6/9 — 67%` ratio,
- the "below the ~70% bar / this is a weak application" line,
- and the ❌ list with Go, Kubernetes, and CI/CD ownership visible.

Give a reader four or five seconds on it. That verdict is the entire pitch — every
competitor's demo shows a perfect match, and yours shows a tool telling someone the truth
about their odds. Do not trim it to look better. **The imperfection is the product.**

## Rules

- **Never fake or stage output.** Type the real command, let it really run. A demo that
  lies about a tool whose whole argument is "it won't lie for you" ends the argument.
- The GIF and `examples/.../output.md` must come from runs that agree. If you regenerate
  one, regenerate the other (see the doc-sync rule in `CLAUDE.md`).
- Speeding up playback is fine and normal. Cutting the ❌ list is not.
- Keep it under ~3 MB and around 1200×700 so it renders on the README without dominating.

## Verify the recording before committing it

Do not judge a GIF by its first frame — the setup block `clear`s the terminal, so frame 1
is *supposed* to be empty. Two recordings were wrongly called "blank" on exactly that
mistake. Check the content and a late frame instead:

```bash
# how many frames actually differ? (a stalled recording has very few)
ffmpeg -v error -i docs/demo.gif -vf mpdecimate -vsync vfr /tmp/u_%03d.png && ls /tmp/u_*.png | wc -l

# look at the frame that matters, not the first one
ffmpeg -v error -ss 70 -i docs/demo.gif -vframes 1 /tmp/late.png && open /tmp/late.png
```

The late frame must show the `6/9 — 67%` verdict and the ❌ list. If it shows a trust
prompt, an intake question, or a shell prompt, the run never happened — re-record.

## Settings that worked

- Terminal ~1200×700, font ~15pt, a dark theme with legible ✅/⚠️/❌ glyphs.
- Check the emoji actually render in your terminal font before recording — the status
  markers carry the whole message.

Save to `docs/demo.gif`. The README references it at that exact path.
