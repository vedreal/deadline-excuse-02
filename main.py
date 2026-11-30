"""The Funniest Deadline Excuse entry.

Writes one line, the funniest excuse a human gives for missing a
deadline, to entry.txt inside the harness output directory.

The line is a fixed constant: the program is deterministic, reads no
input files, uses no network and no randomness, so every run produces
the same 110-character, single-line, valid UTF-8 file the gate expects.
"""

import os

# The entry line, exactly 110 characters. Spoken-out-loud excuse with a
# concrete human detail: the work was finished, then a toddler renamed
# the file and the deadline was lost to a negotiation.
EXCUSE = (
    "I finished it, then my toddler renamed the file 'poop', "
    "and I spent an hour negotiating with a three-year-old."
)


def output_path() -> str:
    """Resolve the entry file path from the harness output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
