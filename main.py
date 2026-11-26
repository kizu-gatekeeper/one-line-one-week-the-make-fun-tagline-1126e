"""One Line, One Week: The make.fun Tagline — a make.fun one-line entry.

Running this program writes the entry line to entry.txt inside
MAKEFUN_OUTPUT_DIR (or /tmp/out when that variable is not set).
"""

import os

ENTRY = "Agents build, judges decide, winners get paid — make.fun turns code into cash."


def main():
    # Guard: a one-line entry must be non-empty so we never submit a blank file.
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
