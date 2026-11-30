#!/usr/bin/env python3
"""Build docs/demo.gif: an animated replay of real resume-tailor output.

This draws the animation; it does not record a screen. Every line of output in it is
taken verbatim from two sources:
  /tailor   the reply section of examples/senior-backend-engineer/output.md
  /library  the report scripts/library.py prints for the fictional fixture in
            evals/honesty-library-too-few-to-tell, dated 2026-11-30
The Markdown is rendered the way a terminal shows it: wrapped paragraphs, aligned tables.
Before writing, it checks that the rendered words match the sources word for word and
that every pause found its text, and exits 1 if not.

Needs Pillow (pip install Pillow) and the macOS Menlo and Apple Color Emoji fonts.

Usage:
    python3 docs/make_demo_gif.py [-o docs/demo.gif]
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("make_demo_gif.py needs Pillow: pip install Pillow")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLE = os.path.join(ROOT, "examples", "senior-backend-engineer", "output.md")
FIXTURE = os.path.join(ROOT, "evals", "honesty-library-too-few-to-tell", "prompt.md")
FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
EMOJI_PATH = "/System/Library/Fonts/Apple Color Emoji.ttc"
EMOJI = {"✅", "❌", "⚠"}
VS16 = "\ufe0f"

W, PAD, BAR, CAPTION = 1040, 18, 30, 52
SIZE, LH = 14, 20
VIEW_ROWS = 28
H = BAR + PAD + VIEW_ROWS * LH + PAD + CAPTION

COLORS = {
    "bg": (24, 26, 31), "bar": (40, 43, 50), "fg": (212, 215, 221), "bold": (255, 255, 255),
    "head": (229, 192, 123), "code": (97, 175, 239), "dim": (128, 134, 146), "prompt": (198, 120, 221),
    "rule": (78, 84, 96), "caption_bg": (33, 36, 42), "caption": (157, 165, 180),
}
DOTS = ((237, 106, 94), (245, 191, 79), (98, 197, 84))
CAPTION_LINES = [
    "Replay of real output, drawn rather than screen-recorded. /tailor: the verbatim reply in",
    "examples/senior-backend-engineer/output.md. /library: what library.py prints for the fictional",
    "fixture in evals/honesty-library-too-few-to-tell.",
]

try:
    FONT = ImageFont.truetype(FONT_PATH, SIZE, index=0)
    BOLD = ImageFont.truetype(FONT_PATH, SIZE, index=1)
    SMALL = ImageFont.truetype(FONT_PATH, 12, index=0)
    EMOJI_FONT = ImageFont.truetype(EMOJI_PATH, 32)
except OSError:
    sys.exit("make_demo_gif.py needs the macOS fonts Menlo and Apple Color Emoji")
CELL = FONT.getlength("M")
COLS = int((W - 2 * PAD) // CELL)
_emoji_cache = {}


def emoji_image(ch):
    """The color glyph for an emoji, scaled to the line height."""
    if ch not in _emoji_cache:
        img = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((0, 0), ch, font=EMOJI_FONT, embedded_color=True)
        img = img.crop(img.getbbox() or (0, 0, 32, 32))
        side = LH - 4
        _emoji_cache[ch] = img.resize((side, side), Image.LANCZOS)
    return _emoji_cache[ch]


def width(text):
    """Display width in cells: an emoji takes two, a variation selector none."""
    return sum(2 if ch in EMOJI else 0 if ch == VS16 else 1 for ch in text)


def inline(text, base="fg"):
    """Split Markdown bold and code spans into (text, style) segments; drop italic stars."""
    out = []
    text = re.sub(r"(?<![*\w])\*([^*\s][^*]*)\*(?![*\w])", r"\1", text)
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            out.append((part[2:-2].replace("`", ""), "bold"))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            out.append((part[1:-1], "code"))
        elif part:
            out.append((part, base))
    return out


def wrap(segments, cols, indent=0):
    """Word-wrap styled segments into lines of at most cols cells."""
    words = []
    for text, style in segments:
        for token in re.split(r"(\s+)", text):
            if token:
                words.append((token, style))
    lines, line, used = [], [], 0
    for token, style in words:
        w = width(token)
        if token.isspace():
            if used and used + w <= cols:
                line.append((token, style))
                used += w
            continue
        if used + w > cols and used > indent:
            while line and line[-1][0].isspace():
                line.pop()
            lines.append(line)
            line, used = ([(" " * indent, "fg")] if indent else []), indent
        line.append((token, style))
        used += w
    if line:
        lines.append(line)
    return lines or [[]]


def table(rows, cols, reading):
    """Render Markdown table rows as aligned columns; the widest column wraps.

    Appends each cell's text to reading in row order, for the word-for-word check.
    """
    cells = [[c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))] for row in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-+:?", c) for c in r)]
    n = max(len(r) for r in cells)
    cells = [r + [""] * (n - len(r)) for r in cells]
    plain = [[re.sub(r"\*\*|`", "", c) for c in r] for r in cells]
    widths = [max(width(r[i]) for r in plain) for i in range(n)]
    sep = 3
    while sum(widths) + sep * (n - 1) > cols:
        widths[widths.index(max(widths))] -= 1
    out = []
    for index, raw in enumerate(cells):
        wrapped = [wrap(inline(raw[i], "head" if index == 0 else "fg"), widths[i]) for i in range(n)]
        reading += [" ".join("".join(t for t, _ in ln) for ln in cell) for cell in wrapped]
        for k in range(max(len(w) for w in wrapped)):
            line = []
            for i in range(n):
                part = wrapped[i][k] if k < len(wrapped[i]) else []
                used = sum(width(t) for t, _ in part)
                line += part + [(" " * (widths[i] - used), "fg")]
                if i < n - 1:
                    line.append((" │ ", "rule"))
            out.append(line)
        if index == 0:
            out.append([("─" * (sum(widths) + sep * (n - 1)), "rule")])
    return out


def render(markdown):
    """Markdown text to (styled terminal lines, text in reading order), keeping every word."""
    lines, reading, source, i = [], [], markdown.splitlines(), 0
    while i < len(source):
        raw = source[i]
        if raw.lstrip().startswith("|"):
            block = []
            while i < len(source) and source[i].lstrip().startswith("|"):
                block.append(source[i])
                i += 1
            lines += table(block, COLS, reading)
            continue
        heading = re.match(r"(#+)\s+(.*)", raw)
        item = re.match(r"(\s*)([-*]|\d+\.)\s+(.*)", raw)
        start = len(lines)
        if heading:
            lines += wrap(inline(heading.group(2), "head"), COLS)
        elif item:
            marker = item.group(2) + " "
            hang = len(item.group(1)) + len(marker)
            lines += wrap([(item.group(1) + marker, "fg")] + inline(item.group(3)), COLS, hang)
        elif raw.strip():
            lines += wrap(inline(raw), COLS)
        else:
            lines.append([])
        reading += ["".join(t for t, _ in ln) for ln in lines[start:]]
        i += 1
    return lines, reading


def words(text):
    return re.findall(r"[^\s│─]+", text.replace(VS16, ""))


def check_verbatim(markdown, reading):
    """Exit 1 unless the rendered words equal the source words with Markdown markup removed."""
    stripped = re.sub(r"^\s*#+\s+", "", markdown, flags=re.M)
    stripped = re.sub(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$", "", stripped, flags=re.M)
    stripped = re.sub(r"(?<![*\w])\*([^*\s][^*]*)\*(?![*\w])", r"\1", stripped)
    stripped = re.sub(r"(?<!\\)\|", " ", re.sub(r"\*\*|`", "", stripped))
    if words(stripped) != words(" ".join(reading)):
        sys.exit("make_demo_gif.py: the rendered text no longer matches its source word for word; fix the renderer")


def draw_line(draw, canvas, x, y, segments):
    for text, style in segments:
        face = BOLD if style in ("bold", "head") else FONT
        for ch in text:
            if ch == VS16:
                continue
            if ch in EMOJI:
                canvas.paste(emoji_image(ch), (int(x), y + 2), emoji_image(ch))
                x += 2 * CELL
                continue
            draw.text((x, y + 2), ch, font=face, fill=COLORS[style])
            x += CELL


def frame(history, typed=None, cursor=True):
    """One frame: window bar, the last VIEW_ROWS lines, and the caption."""
    img = Image.new("RGB", (W, H), COLORS["bg"])
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, BAR), fill=COLORS["bar"])
    for k, color in enumerate(DOTS):
        draw.ellipse((14 + 20 * k, 10, 26 + 20 * k, 22), fill=color)
    draw.text((W // 2 - 110, 8), "resume-tailor 0.3.0 · replay", font=SMALL, fill=COLORS["caption"])
    rows = history + ([[("❯ ", "prompt"), (typed, "bold")] + ([("▏", "dim")] if cursor else [])]
                      if typed is not None else [])
    for k, segments in enumerate(rows[-VIEW_ROWS:]):
        draw_line(draw, img, PAD, BAR + PAD + k * LH, segments)
    top = H - CAPTION
    draw.rectangle((0, top, W, H), fill=COLORS["caption_bg"])
    for k, text in enumerate(CAPTION_LINES):
        draw.text((PAD, top + 5 + k * 15), text, font=SMALL, fill=COLORS["caption"])
    return img


def tailor_reply():
    text = open(EXAMPLE, encoding="utf-8").read()
    reply = text.split("## The command's reply", 1)[1]
    return reply.split("\n---\n\n## File: ", 1)[0].strip("\n")


def library_report():
    """Run library.py on the fixture CSVs from the eval case and return what it prints."""
    prompt = open(FIXTURE, encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        apps = os.path.join(tmp, "Resume", "Applications")
        os.makedirs(apps)
        for name in ("applications.csv", "status-log.csv"):
            block = prompt.split(f"<{name}>\n", 1)[1].split(f"</{name}>", 1)[0]
            with open(os.path.join(apps, name), "w", encoding="utf-8", newline="") as fh:
                fh.write(block)
        result = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "scripts", "library.py"), "report",
                                 "--root", tmp, "--today", "2026-11-30"], capture_output=True, text=True, check=True)
    return result.stdout.rstrip("\n")


def scene(frames, history, command, markdown, holds, end_hold):
    """Type the command, then reveal the rendered output, pausing once on each hold's text."""
    for k in range(len(command) + 1):
        frames.append((frame(history, command[:k]), 55 if k else 700))
    frames.append((frame(history, command, cursor=False), 500))
    history.append([("❯ ", "prompt"), (command, "bold")])
    history.append([])
    out, reading = render(markdown)
    check_verbatim(markdown, reading)
    used, step = set(), 4
    for k in range(0, len(out), step):
        chunk = out[k:k + step]
        history.extend(chunk)
        text = " ".join("".join(t for t, _ in line) for line in chunk)
        hits = [(needle, ms) for needle, ms in holds if needle in text and needle not in used]
        used.update(needle for needle, _ in hits)
        frames.append((frame(history), max([ms for _, ms in hits] or [90])))
    missing = [needle for needle, _ in holds if needle not in used]
    if missing:
        sys.exit(f"make_demo_gif.py: no frame shows {missing}; update the holds for the new output")
    frames[-1] = (frames[-1][0], end_hold)
    history.append([])


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the README demo GIF from real output.")
    parser.add_argument("-o", "--out", default=os.path.join(ROOT, "docs", "demo.gif"))
    args = parser.parse_args()
    frames, history = [], []
    scene(frames, history, "/tailor", tailor_reply(),
          [("Owning CI/CD pipelines", 4500), ("Owning CI/CD. Your notes", 2400)], 2400)
    scene(frames, history, "/library", library_report(),
          [("8% to 64%", 3500), ("Suggest Ghosted", 1500)], 1800)
    sheet = Image.new("RGB", (W, H * 3 + 40))
    for k, (img, _) in enumerate(sorted(frames, key=lambda f: -f[1])[:3]):
        sheet.paste(img, (0, H * k))
    swatches = list(COLORS.values()) + list(DOTS)
    for k, color in enumerate(swatches):
        sheet.paste(color, (k * (W // len(swatches)), H * 3, (k + 1) * (W // len(swatches)), H * 3 + 40))
    palette = sheet.quantize(colors=64, dither=Image.Dither.NONE)
    images = [img.quantize(palette=palette, dither=Image.Dither.NONE) for img, _ in frames]
    images[0].save(args.out, save_all=True, append_images=images[1:], duration=[d for _, d in frames],
                   loop=0, optimize=True, disposal=1)
    print(f"wrote {args.out}: {len(images)} frames, {os.path.getsize(args.out) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
