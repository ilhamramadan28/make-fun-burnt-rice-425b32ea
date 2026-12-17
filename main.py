import os

TEXT = (
    "1. Off heat, stand pot in cold water 1 minute so steam stops lifting "
    "smoke; don't stir.\n"
    "2. Spoon only pale top rice into a clean bowl, leaving a buffer layer "
    "and every dark bit behind.\n"
    "3. Cover with a bread slice 5 minutes to absorb burnt smell, remove "
    "it, fluff with a fork.\n"
)


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT.count("\n") == 3
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
