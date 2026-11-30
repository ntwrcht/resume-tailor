#!/usr/bin/env python3
"""PreToolUse hook: refuse Write and Edit calls that target the plugin's own folder.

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


def main() -> int:
    root = os.environ.get("CLAUDE_PLUGIN_ROOT")
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    path = target_path(payload)
    if not root or not path:
        return 0
    root = os.path.realpath(root)
    if os.path.commonpath([root, path]) != root:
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
    sys.exit(main())
