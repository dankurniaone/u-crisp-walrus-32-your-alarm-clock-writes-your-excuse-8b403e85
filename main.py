"""Alarm clock excuse note for the make.fun bounty."""

import os
from pathlib import Path

NOTE = "Dear boss, Maya set me for 'when I'm ready,' not 7 a.m. Ready never came, so neither did she."


def output_paths():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path("output/entry.txt"))
    # The same folder can show up twice when the grader sets the env var.
    seen = set()
    unique = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def main():
    if not 1 <= len(NOTE) <= 200:
        raise SystemExit("note is outside the 1 to 200 character gate")
    written = False
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(NOTE + "\n", encoding="utf-8")
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(NOTE)


if __name__ == "__main__":
    main()
