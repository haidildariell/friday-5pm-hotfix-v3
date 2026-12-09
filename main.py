#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message entry.

Writes exactly one sharp Friday-5PM hotfix commit line to entry.txt.
Deterministic, stdlib only, no network, no side effects outside the
chosen output directory.
"""

import argparse
import os
import sys

# The entry, built from named parts so the winning v2 structure stays
# explicit: fix(scope): verb + time-stamped deploy + named damage + count.
SCOPE = "billing"
VERB = "stop invoice job mangling currency"
DEPLOY_TIME = "17:06"
DAMAGE = "1,208 Friday invoices went out as \u00a30.00"


def build_entry():
    """Compose the single commit line from its named parts."""
    return "fix(%s): %s at %s, %s" % (SCOPE, VERB, DEPLOY_TIME, DAMAGE)


ENTRY = build_entry()


def resolve_output_dir(cli_dir):
    """Pick the output directory: CLI flag wins, then env var, then /output."""
    if cli_dir:
        return cli_dir
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(line):
    """Gate: UTF-8, 1-100 chars, exactly one line, no exclamation."""
    if not line:
        raise ValueError("entry is empty")
    if len(line) > 100:
        raise ValueError("entry exceeds 100 chars: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "!" in line:
        raise ValueError("entry must not contain an exclamation mark")
    line.encode("utf-8")
    return line


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Friday 5 PM hotfix entry line."
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    line = validate(ENTRY)
    out_dir = resolve_output_dir(args.output_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("wrote %s (%d chars)" % (out_path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
