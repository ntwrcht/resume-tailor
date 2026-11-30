#!/usr/bin/env python3
"""PreToolUse hook: refuse Write, Edit, MultiEdit, and NotebookEdit calls inside the plugin folder.

User data belongs in the user's Resume/ library, never under ${CLAUDE_PLUGIN_ROOT}.
Claude Code passes the tool call as JSON on stdin; this prints a deny decision when
the target path resolves inside the plugin root, and allows everything else.
Stdlib only.
"""
import json
import os
import sys


def target_path(payload: dict):
    tool_input = payload.get("tool_input") or {}
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not path:
        return None
    base = payload.get("cwd") or os.getcwd()
    return os.path.realpath(os.path.join(base, os.path.expanduser(path)))


def inside(path: str, root: str) -> bool:
    """True when path is root or below it.

    Compares real files rather than spellings, so a different letter case on a
    case-insensitive disk still counts as inside.
    """
    if os.path.commonpath([root, path]) == root:
        return True
    current = path
    while True:
        if os.path.exists(current) and os.path.samefile(current, root):
            return True
        parent = os.path.dirname(current)
        if parent == current:
            return False
        current = parent


def main() -> int:
    # The plugin root is this script's parent folder when Claude Code does not pass it.
    root = os.environ.get("CLAUDE_PLUGIN_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    path = target_path(payload)
    if not path:
        return 0
    root = os.path.realpath(root)
    if not inside(path, root):
        return 0
    reason = (f"resume-tailor: {path} is inside the plugin folder ({root}). "
              "Save resumes, cover letters, and tracker files in the Resume/ library "
              "in the user's working directory instead.")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        # A malformed payload must not break every write; the hook allows the call.
        sys.exit(0)
