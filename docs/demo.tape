# VHS tape for the README demo GIF.
#   Install:  brew install vhs
#   Record:   vhs docs/demo.tape   →  docs/demo.gif
#
# Checked in so the GIF is RE-RECORDABLE when the UI drifts, rather than a
# one-off nobody can reproduce.
#
# RULES (see CLAUDE.md — the honesty rule binds the demo too):
#   - Never fake output in this tape. Type the real command; let it really run.
#   - The GIF and examples/senior-backend-engineer/output.md must corroborate:
#     same run, same numbers.
#   - The frame that matters shows a NON-100% coverage ratio and a live ❌.
#     The imperfection is the pitch — do not trim it out to look better.

Output docs/demo.gif

Set Shell "zsh"
Set FontSize 15
Set Width 1200
Set Height 700
Set Padding 20
Set Theme "Catppuccin Mocha"
Set TypingSpeed 55ms
Set PlaybackSpeed 1.0

# --- setup: a clean workspace with the example fixtures in reach ---
Hide
Type "cd $(mktemp -d) && cp -r ~/resume-tailor/examples/senior-backend-engineer ./jd-example"
Enter
Type "clear"
Enter
Show

Sleep 1s

# --- the loop ---
Type "claude"
Enter
Sleep 4s

Type "/tailor ./jd-example/jd.md"
Sleep 1s
Enter

# Let the real run happen. Tune this once you've timed an actual pass —
# it needs to sit long enough to show the coverage table resolve.
Sleep 45s

# Hold on the verdict: the ratio, the ✅/⚠️/❌ table, and the ❌ gaps.
# This is the money frame. Give a reader time to actually read it.
Sleep 8s

# Scroll back to the gaps list if the verdict has scrolled off.
Sleep 3s
