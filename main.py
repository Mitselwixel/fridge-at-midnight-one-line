#!/usr/bin/env python3
"""Write the midnight-fridge one-liner to /output/entry.txt.

The whole entry is a single sentence. The joke is a conspiracy of
two liars: the fridge pretends the cheese vanished by itself, the
narrator pretends the trip downstairs was only for water, and the
fork -- the one witness neither story can explain -- lands last,
where a punchline belongs. It skips the stock fridge moves (the
sad light, the snack raid, the diet vow) in favour of mutual
pretence, which is what a midnight fridge run actually feels like:
nobody admits anything, and the evidence is still in your hand.
"""

import os

LINE = (
    "At midnight, the fridge pretends the cheese vanished on its own; "
    "I pretend I came down for water; neither of us can explain the fork."
)


def main() -> None:
    # Fail loudly rather than write an entry the gate would reject:
    # one sentence, 1 to 280 characters, not only white space, and
    # valid UTF-8 once encoded (the gate reads bytes, not str).
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"line breaks the gate: {len(LINE)} characters")
    LINE.encode("utf-8").decode("utf-8")
    # A permissive umask keeps the output readable by the grader,
    # which reads it as a different user than the one running us.
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Belt and braces: the file must be world-readable (0644) even
    # if the environment's defaults tried to make it private.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
