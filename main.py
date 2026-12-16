import os

ENTRY = (
    "In my defence, you named it final_FINAL_v9 and hit print "
    "five minutes before the deadline. I didn't jam \u2014 I joined "
    "your planning process."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
