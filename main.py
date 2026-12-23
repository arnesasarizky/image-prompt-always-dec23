import os

LINE_ONE = (
    "[subject] documentary photo, 6:40am, low sun from left, "
    "eye-level 35mm, one long shadow across it, dust in light"
)
LINE_TWO = "one long shadow across it"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE_ONE + "\n" + LINE_TWO
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
