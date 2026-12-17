import os

LINE = (
    "2 AM, fourth opening: my beep was a warning, not encouragement, "
    "but he nodded at the cold noodles like I'd said yes."
)
assert 1 <= len(LINE) <= 180


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
