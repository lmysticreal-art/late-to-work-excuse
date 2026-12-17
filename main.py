"""Write the one-line excuse for being late to work to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late, boss: your 7:58 'quick call?' reached my kid, "
    "my wife lost the chase, and dinosaurs ran the next 22 minutes."
)

# Gate (kit RULES.txt): UTF-8 text, 1-140 characters, not only white
# space; the task asks for a single line.
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
