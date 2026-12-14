import os

DISH_AND_TRICK = "Tomato soup: drop in a Parmesan rind and simmer 20 minutes"
SECOND_BEAT = "steam fogs Uncle Lou's glasses, and he still slurps, 'Is that bacon?'"
LINE = DISH_AND_TRICK + "; " + SECOND_BEAT


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    write_entry()
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
