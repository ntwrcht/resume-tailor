#!/usr/bin/env python3
"""Report on the resume library, and snapshot master resume versions.

report    Applications by status, follow-ups that are due, applications to mark
          Ghosted, and response rates by master version with Wilson 95% ranges.
          It never changes a status; only `track.py` (via /library log) does.
snapshot  Save a dated copy of the master resume under Resume/Master/versions/
          when its content has no copy yet, and print its 7-character version id.

Stdlib only. Reads the CSV tracker that track.py writes.

Usage:
    python3 library.py report [--root DIR] [--today YYYY-MM-DD]
    python3 library.py snapshot [--root DIR] [--master PATH] [--today YYYY-MM-DD]
"""
import argparse
import glob
import hashlib
import math
import os
import shutil
import sys
from datetime import date, datetime

sys.dont_write_bytecode = True  # keep the plugin folder free of __pycache__ on users' machines
import track  # noqa: E402

HEARD_BACK = {"Screen", "Onsite", "Offer"}
END_STATES = {"Offer", "Rejected", "Withdrawn", "Ghosted"}
COUNT_AFTER_DAYS = 30
FOLLOW_UP_DAYS = (7, 14)
GHOSTED_AFTER_DAYS = 30
Z = 1.96
NOT_RECORDED = "not recorded"
SOURCES = {s.casefold(): s for s in ("Job board", "Referral", "Recruiter", "Company site", "Other")}


def parse_day(text):
    try:
        return datetime.strptime(str(text).strip()[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def wilson(heard: int, n: int) -> tuple:
    """Wilson score interval for heard/n at 95%, as (low, high) fractions."""
    p = heard / n
    denom = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / denom
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def pct(x: float) -> str:
    # Half-up, so 12.5% prints as 13% rather than Python's round-half-even 12%.
    return f"{int(x * 100 + 0.5)}%"


def history(log_rows: list) -> dict:
    """Statuses each application has held, keyed by (company, role), oldest first."""
    seen = {}
    for entry in sorted(log_rows, key=lambda e: e.get("Date", "")):
        seen.setdefault(track.key(entry.get("Company"), entry.get("Role")), []).append(entry)
    return seen


def cell(value) -> str:
    """Text safe inside a Markdown table cell."""
    return str(value).replace("|", "\\|")


def describe(app: dict) -> str:
    role = f", {app['Role']}" if app.get("Role") else ""
    return f"{app.get('Company')}{role}"


def classify(apps: list, log_rows: list, today) -> list:
    """Per application: age, whether it heard back, and whether it counts toward rates."""
    past = history(log_rows)
    out = []
    for app in apps:
        entries = past.get(track.key(app.get("Company"), app.get("Role")), [])
        statuses = [e.get("Status") for e in entries] + [app.get("Status")]
        applied = parse_day(app.get("Date"))
        age = (today - applied).days if applied else None
        heard = any(s in HEARD_BACK for s in statuses)
        status = app.get("Status") or "Applied"
        if status == "Withdrawn" and not heard:
            counted = False
        else:
            counted = status in END_STATES or (age is not None and age >= COUNT_AFTER_DAYS)
        changed = any(s and s != "Applied" for s in statuses)
        out.append({"app": app, "age": age, "heard": heard, "counted": counted,
                    "status": status, "changed": changed})
    return out


def rate_rows(items: list, field: str) -> list:
    """(label, counted, heard back) per value of field, over counted applications."""
    groups = {}
    for item in items:
        if not item["counted"]:
            continue
        label = item["app"].get(field) or NOT_RECORDED
        if field == "Source":
            label = SOURCES.get(label.strip().casefold(), label)
        n, k = groups.get(label, (0, 0))
        groups[label] = (n + 1, k + int(item["heard"]))
    return sorted((label, n, k) for label, (n, k) in groups.items())


def version_verdict(rows: list) -> str:
    rows = [r for r in rows if r[0] != NOT_RECORDED]
    if not rows:
        return ("Too few applications to tell. No counted application records a master version yet. "
                f"An application counts once it is {COUNT_AFTER_DAYS} days old or has reached an end state.")
    if len(rows) == 1:
        label, n, k = rows[0]
        return (f"Too few applications to tell. {label}: {k} of {n} heard back. "
                "Only one master version has counted applications, so there is nothing to compare it with.")
    ranges = {label: wilson(k, n) for label, n, k in rows}
    separated = []
    for a, n_a, k_a in rows:
        for b, n_b, k_b in rows:
            if a < b:
                lo_a, hi_a = ranges[a]
                lo_b, hi_b = ranges[b]
                if hi_a < lo_b or hi_b < lo_a:
                    better, worse = (a, b) if lo_a > hi_b else (b, a)
                    separated.append(f"{better} heard back more often than {worse}")
    counts = "; ".join(f"{label}: {k} of {n} heard back" for label, n, k in rows)
    if not separated:
        return (f"Too few applications to tell. {counts}. Every pair of 95% ranges overlaps, "
                "so the difference could be chance.")
    return (f"{'; '.join(separated)} (their 95% ranges do not overlap). {counts}. "
            "Source mix and timing can still explain a gap; check the source table.")


def report(root: str, today) -> str:
    app_dir = os.path.join(root, "Resume", "Applications")
    apps = track.read_csv(os.path.join(app_dir, track.APPS_FILE), exact=track.COLUMNS)
    log_rows = track.read_csv(os.path.join(app_dir, track.LOG_FILE), exact=track.LOG_COLUMNS)
    notes = []
    imported_log, renames = [], []
    if os.path.isdir(app_dir):
        notes = track.import_legacy(app_dir, apps, imported_log, renames)
        if renames:
            try:
                if imported_log:
                    track.write_csv(os.path.join(app_dir, track.APPS_FILE), track.COLUMNS, apps)
                    log_rows += imported_log
                    track.write_csv(os.path.join(app_dir, track.LOG_FILE), track.LOG_COLUMNS, log_rows)
                track.finish_import(renames)
            except OSError as exc:
                raise track.TrackerError(f"could not write the tracker ({exc.strerror or exc}: {exc.filename}); "
                                         "close the file if a spreadsheet has it open, then run again")
            if imported_log:
                notes.append(track.export_xlsx(app_dir, apps, log_rows))

    lines = [f"# Application library ({today.isoformat()})", ""]
    lines += [f"_{n}_" for n in notes] + ([""] if notes else [])
    if not apps:
        lines.append("No applications tracked yet. /tailor and /cover-letter-writer add them, "
                     "and /library log records status changes.")
        return "\n".join(lines)

    items = classify(apps, log_rows, today)
    versions = rate_rows(items, "Master version")
    lines += ["## Response rate by master version", "", version_verdict(versions), ""]
    if versions:
        lines += ["| Master version | Counted | Heard back | Rate | 95% range |", "|---|---:|---:|---:|---|"]
        for label, n, k in versions:
            lo, hi = wilson(k, n)
            lines.append(f"| {cell(label)} | {n} | {k} | {pct(k / n)} | {pct(lo)} to {pct(hi)} |")
        lines.append("")
    waiting = sum(1 for i in items if not i["counted"] and i["status"] != "Withdrawn")
    lines.append(f"Heard back means the application reached Screen or later. An application counts "
                 f"once it is {COUNT_AFTER_DAYS} days old or at an end state; one withdrawn before any "
                 f"reply is left out. Not counted yet: {waiting}.")
    unknown = [i["app"] for i in items if i["status"] not in track.STATUSES]
    if unknown:
        names = "; ".join(f"{describe(a)} ({a.get('Status')})" for a in unknown)
        lines.append(f"Statuses outside the eight count as no reply until you set them with /library log: {names}.")
    undated = [i["app"] for i in items if i["age"] is None and i["status"] not in END_STATES]
    if undated:
        names = "; ".join(f"{describe(a)} ({a.get('Date') or 'blank'})" for a in undated)
        lines.append(f"Dates not in YYYY-MM-DD form, so these get no follow-ups and count only once they "
                     f"reach an end state: {names}. Set each with `/library log <company> Applied` and the date.")
    sources = rate_rows(items, "Source")
    if sources:
        lines += ["", "### By source (versions are not compared within a source)", "",
                  "| Source | Counted | Heard back | Rate | 95% range |", "|---|---:|---:|---:|---|"]
        for label, n, k in sources:
            lo, hi = wilson(k, n)
            lines.append(f"| {cell(label)} | {n} | {k} | {pct(k / n)} | {pct(lo)} to {pct(hi)} |")

    actions = []
    for item in sorted(items, key=lambda i: -(i["age"] or 0)):
        if item["status"] != "Applied" or item["changed"] or item["age"] is None:
            continue
        app, age = item["app"], item["age"]
        before = len(actions)
        if age >= GHOSTED_AFTER_DAYS:
            role = f" (role: {app['Role']})" if app.get("Role") else ""
            actions.append(f"- Suggest Ghosted: {describe(app)}, applied {app.get('Date')}, {age} days "
                           f"with no reply. Confirm with `/library log {app.get('Company')} Ghosted`{role}; "
                           "if it was never sent, log Withdrawn instead.")
        elif age >= FOLLOW_UP_DAYS[1]:
            actions.append(f"- Second follow-up due: {describe(app)}, applied {app.get('Date')}, day {age}.")
        elif age >= FOLLOW_UP_DAYS[0]:
            actions.append(f"- First follow-up due: {describe(app)}, applied {app.get('Date')}, day {age}.")
        if app.get("Next action") and len(actions) > before:
            actions.append(f"  Next action on file: {app['Next action']}")
    lines += ["", "## Act on these", ""] + (actions or ["Nothing due."])

    lines += ["", "## Applications by status"]
    others = sorted({i["status"] for i in items} - set(track.STATUSES))
    for status in track.STATUSES + others:
        group = [i for i in items if i["status"] == status]
        if not group:
            continue
        title = status if status in track.STATUSES else f"Other: {status}"
        lines += ["", f"### {title} ({len(group)})"]
        for item in sorted(group, key=lambda i: i["app"].get("Date", "")):
            app = item["app"]
            source = SOURCES.get((app.get("Source") or "").strip().casefold(), app.get("Source"))
            extra = ", ".join(x for x in (app.get("Master version"), source) if x)
            lines.append(f"- {app.get('Date')} {describe(app)}" + (f" ({extra})" if extra else ""))
    return "\n".join(lines)


def find_master(root: str, explicit):
    if explicit:
        return explicit
    master_dir = glob.escape(os.path.join(root, "Resume", "Master"))
    found = sorted(glob.glob(os.path.join(master_dir, "*_Master_Resume.md")))
    if len(found) == 1:
        return found[0]
    if not found:
        raise SystemExit("no master resume at Resume/Master/<LastName>_Master_Resume.md; pass --master")
    raise SystemExit("several master resumes found; pass --master: " + ", ".join(found))


def snapshot(root: str, master: str, today) -> str:
    if not os.path.isfile(master):
        raise SystemExit(f"no master resume at {master}")
    if not master.lower().endswith(".md"):
        raise SystemExit(f"{master} is not Markdown. Save the master as "
                         "Resume/Master/<LastName>_Master_Resume.md first, then take the snapshot")
    with open(master, "rb") as fh:
        version = hashlib.sha256(fh.read()).hexdigest()[:7]
    versions_dir = os.path.join(root, "Resume", "Master", "versions")
    existing = glob.glob(os.path.join(glob.escape(versions_dir), f"*_{version}.md"))
    if existing:
        return f"master version {version} (already saved as {existing[0]})"
    if os.path.exists(versions_dir) and not os.path.isdir(versions_dir):
        raise SystemExit(f"{versions_dir} exists but is not a folder; rename it, then take the snapshot")
    os.makedirs(versions_dir, exist_ok=True)
    stem = os.path.basename(master)
    last = stem.split("_Master_Resume")[0] if "_Master_Resume" in stem else os.path.splitext(stem)[0]
    target = os.path.join(versions_dir, f"{last}_Master_{today.isoformat()}_{version}.md")
    shutil.copyfile(master, target)
    return f"master version {version} (saved {target})"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Library report and master snapshots.")
    parser.add_argument("action", choices=["report", "snapshot"])
    parser.add_argument("--root", default=".", help="Directory containing Resume/ (default: cwd)")
    parser.add_argument("--master", default=None, help="Master resume .md (default: the one in Resume/Master/)")
    parser.add_argument("--today", default=None, help="YYYY-MM-DD; for testing")
    args = parser.parse_args(argv)
    root = os.path.abspath(args.root)
    today = parse_day(args.today) if args.today else date.today()
    if today is None:
        raise SystemExit(f"--today must be YYYY-MM-DD, got {args.today!r}")
    if args.action == "report":
        try:
            print(report(root, today))
        except track.TrackerError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
    else:
        print(snapshot(root, find_master(root, args.master), today))
    return 0


if __name__ == "__main__":
    sys.exit(main())
