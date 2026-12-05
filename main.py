"""The Excuse You Blurt Out After Wiping Production -- make.fun entry.

Writes one line to entry.txt in the output directory: the excuse a
developer blurts out in the first second after deleting the production
database. Stdlib only, no network, deterministic.
"""

import os

LINE = "Okay, okay, I didn't delete the database, I just sharded it across everyone's browser caches."

OUT_DIR = os.environ.get(
    "MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else "output"
)


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the gate
    # (UTF-8 text of 1 to 140 characters, not only white space).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 140 and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
