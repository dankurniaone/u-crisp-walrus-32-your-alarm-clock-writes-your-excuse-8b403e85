"""Alarm clock excuse note for the make.fun bounty."""

import os

NOTE = (
    "Dear boss, Maya set me for 'when I'm ready,' not 7 a.m. "
    "It's noon, she still isn't ready, and I'm done keeping her secret."
)
assert 1 <= len(NOTE) <= 200


def write_note():
    text = NOTE + "\n"
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            continue


if __name__ == "__main__":
    write_note()
