import os

LINE = "The 7:41 bus drove past me; through the glass, the driver mouthed 'not today.'"


def main():
    assert 1 <= len(LINE) <= 200, "entry outside the 1-200 character gate"
    assert "\n" not in LINE and "  " not in LINE, "entry must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
