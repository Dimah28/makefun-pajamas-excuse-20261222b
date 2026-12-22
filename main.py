"""One-line excuse for wearing pajamas all day (make.fun bounty entry).

Deterministic, stdlib only, no network. Writes the entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: out/entry.txt) with no trailing
newline. The gate requires a single line of 1-200 characters.
"""

import os
import sys

ENTRY = "I'm not still in my pajamas; I'm already dressed for bed tonight, and I'm not changing twice to impress the fridge."


def main() -> int:
    # Validate the gate constraints before writing anything.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry length {len(ENTRY)} outside 1-200", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
