# VHS tape for an optional LIVE recording of the demo.
# The committed docs/demo.gif is built by docs/make_demo_gif.py from verbatim output.
# This tape writes docs/demo-live.gif, so it never overwrites that replay.
#   Install:  brew install vhs
#   Record:   vhs docs/demo.tape   →  docs/demo-live.gif
#
# HISTORY: the first version of this tape produced a blank 197K recording. It
# typed /tailor into a fresh mktemp dir where the plugin had never been
# installed, so the command did not exist and nothing happened. Fixed below.
#
# PREREQUISITE — the tape cannot do this for you:
#   /plugin marketplace add ~/resume-tailor
#   /plugin install resume-tailor
# Confirm /tailor appears in the / menu before recording.
#
# RULES (see CLAUDE.md — the honesty rule binds the demo too):
#   - Never fake output. Type the real command; let it really run.
#   - The GIF and examples/senior-backend-engineer/output.md must corroborate.
#   - The money frame shows a NON-100% ratio (6/9 — 67%) and a live ❌ list.
#     The imperfection is the pitch. Do not trim it to look better.
#
# CAVEAT: scripting an interactive LLM session is inherently fragile — model
# pacing varies run to run, so the Sleep values below are a starting point, not
# a guarantee. If the timing drifts, adjust the Sleep values, or rebuild the replay
# with python3 docs/make_demo_gif.py instead.

Output docs/demo-live.gif

Set Shell "zsh"
Set FontSize 15
Set Width 1200
Set Height 700
Set Padding 20
Set Theme "Catppuccin Mocha"
Set TypingSpeed 55ms

# --- setup ---
# A STABLE directory, not mktemp: a brand-new dir makes Claude Code ask whether
# you trust the folder, and that modal blocks everything behind it.
#
# Pre-seed the master resume at the canonical library path. This is the fix that
# makes the run scriptable: intake resolves the master from
# Resume/Master/<LastName>_Master_Resume.md (step 2 of its resolution ladder)
# and therefore does NOT stop to interview. Without this the tape stalls on an
# intake question it can't answer.
Hide
Type "rm -rf /tmp/rt-demo && mkdir -p /tmp/rt-demo && cd /tmp/rt-demo"
Enter
Type "cp ~/resume-tailor/examples/senior-backend-engineer/jd.md ."
Enter
Type "python3 ~/resume-tailor/scripts/init_library.py >/dev/null"
Enter
Type "cp ~/resume-tailor/examples/senior-backend-engineer/master-resume.md Resume/Master/Rivera_Master_Resume.md"
Enter
Type "clear"
Enter
Show

Sleep 1s

# --- the loop ---
Type "claude"
Enter
Sleep 8s

# Claude Code asks "is this a project you trust?" the first time it opens ANY
# directory it hasn't seen. A stable path does not avoid this — only a
# previously-trusted one does. The tape must answer it, or the recording is 74
# seconds of a security dialog (this is exactly what happened on attempt #2).
#
# The default selection is "2. No, exit" — a blind Enter here QUITS.
Type "1"
Sleep 500ms
Enter
Sleep 4s

Type "/tailor ./jd.md"
Sleep 1s
Enter

# The real run. Tune against an actual pass — it must sit long enough for the
# coverage table to fully resolve.
Sleep 60s

# THE MONEY FRAME: hold on the verdict — the 6/9 — 67% ratio, the "below the
# ~70% bar / weak application" line, and the ❌ list (Go, Kubernetes, CI/CD).
# Give a reader time to actually read it.
Sleep 10s
