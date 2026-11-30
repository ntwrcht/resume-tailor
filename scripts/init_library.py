#!/usr/bin/env python3
"""Scaffold the Resume/ library in the user's working directory.

Stdlib only, idempotent — safe to re-run. Creates the canonical structure
defined by the resume-library skill. Never touches the plugin directory.

Usage:
    python3 init_library.py [--root DIR]
"""
import argparse
import os

SUBDIRS = [
    "Master",
    "Master/versions",
    "Tailored/ProductManagement",
    "Tailored/Engineering",
    "Tailored/General",
    "CoverLetters",
    "Applications",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Create the Resume/ library structure.")
    parser.add_argument("--root", default=".", help="Directory to create Resume/ in (default: cwd)")
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    base = os.path.join(root, "Resume")

    for sub in SUBDIRS:
        path = os.path.join(base, sub)
        existed = os.path.isdir(path)
        os.makedirs(path, exist_ok=True)
        print(f"{'exists ' if existed else 'created'}  {os.path.relpath(path, root)}")

    print(f"\nLibrary ready at: {base}")


if __name__ == "__main__":
    main()
