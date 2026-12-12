import os

LINE = (
    "★☆☆☆☆ Boiled at 2:07 in an unwashed mug, third packet since Monday, "
    "essay due at nine still titled 'Untitled' — I'm the only thing in "
    "this room ready in three minutes."
)


def main():
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError("entry line outside the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
