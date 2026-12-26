import os

NOTE = (
    "Please excuse Maya from work: she told me, 'Wake me when you're ready,' "
    "so I kept my word; ready never came, so neither did she."
)


def write_note():
    folders = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        folders.append(chosen)
    folders.extend(["/output", "output"])
    seen = set()
    for folder in folders:
        if folder in seen:
            continue
        seen.add(folder)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(NOTE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    write_note()
