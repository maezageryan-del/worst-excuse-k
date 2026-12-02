"""Entry program for make.fun bounty
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

Writes one funny one-line excuse for replying "k" to a three-paragraph
message to /output/entry.txt. Standard library only, deterministic:
the same bytes on every run.
"""

import os

ENTRY = "Your three paragraphs deserved a proper reply, so I held a tiny funeral for it instead — k is the headstone, and it just says 'here lies my emotional range'."


def main():
    # Gate: the entry must be one line of 1-280 characters, not only
    # whitespace. The file carries exactly the entry bytes, no trailing
    # newline, so the gate counts the line itself.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
