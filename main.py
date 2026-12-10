#!/usr/bin/env python3
"""Write the competition entry line to entry.txt.

Resolves the output location in this order:
1. MAKEFUN_OUTPUT_DIR env var -> <dir>/entry.txt
2. OUTPUT_PATH env var -> that exact path
3. First or second command-line argument, in two passes: first, an existing
   directory -> <dir>/entry.txt; only if neither names an existing directory,
   the first argument as a file path -> that path
4. Default: /output/entry.txt

Writes exactly one line, no trailing newline. Standard library only.
Never overwrites the script file itself.
"""

import os
import sys

ENTRY_LINE = (
    "Call me when you get there, not a text, because last time your text "
    "said 'here' and I spent forty minutes thinking 'here' was the ditch "
    "on Route 9."
)


def resolve_output_path():
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    script_path = os.path.abspath(__file__)
    # First pass: an existing directory wins, whichever argument names it.
    for arg in sys.argv[1:3]:
        if not arg:
            continue
        if os.path.abspath(arg) == script_path:
            continue
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")

    # Second pass: only if no argument names an existing directory,
    # treat the first argument as a file path.
    for arg in sys.argv[1:3]:
        if not arg:
            continue
        if os.path.abspath(arg) == script_path:
            continue
        return arg

    return "/output/entry.txt"


def main():
    output_path = resolve_output_path()
    script_path = os.path.abspath(__file__)
    if os.path.abspath(output_path) == script_path:
        raise SystemExit("refusing to overwrite the script file itself")
    parent = os.path.dirname(os.path.abspath(output_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
