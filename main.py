import os

LINE = "Sorry I'm late, a 3-year-old pressed all 23 elevator buttons and his mom made me apologize to him for sighing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
