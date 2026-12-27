"""One polite rule for the office microwave.

Writes a single short, clean, ultra-polite rule to
/output/entry.txt for the shared office microwave door.
Pure standard library, no input, fully deterministic.
"""

import os

# The sign itself: a formal plea with one recognisable truth of
# shared microwaves -- the uncovered soup that redecorates the
# ceiling -- softened with the deepest respect, so it reads as
# a taped-up notice everyone can laugh at and still follow.
RULE = (
    "Dearest colleagues, please cover your lunch. The ceiling has "
    "now tasted everyone's soup this week and, with the deepest "
    "respect, it did not order seconds."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(rule):
    """Gate check: UTF-8 text of 1..160 characters, one line."""
    if not (MIN_CHARS <= len(rule) <= MAX_CHARS):
        raise ValueError(f"rule is {len(rule)} chars, gate is 1..160")
    if not rule.strip():
        raise ValueError("rule is only white space")
    if "\n" in rule or "\r" in rule:
        raise ValueError("rule must be a single line")
    rule.encode("utf-8")  # raises if not encodable
    return rule


def main():
    rule = validate(RULE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write straight to the destination (no tempfile: the grader
    # runs as another user) and make it world-readable.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(rule)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(rule)} characters to {OUTPUT_PATH}")
    print(rule)


if __name__ == "__main__":
    main()
