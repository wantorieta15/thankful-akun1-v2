import os

ENTRY = (
    "Ten thousand thank-yous tonight, and none of them waited.\n"
    "This one does.\n"
    "\n"
    "At Garut station, the 23:47 is forty minutes late.\n"
    "Pak Darto saved the bench by the lamp for you.\n"
    "\n"
    "Sit \u2014 the thermos is still warm.\n"
    "Poured at nine for someone who never came.\n"
    "This cup was poured for you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
