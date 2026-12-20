import os

LINE = "THIS IS MOM. I FOUND THE CAPS LOCK AND I LIKE IT HERE. "
LINE += "ALSO YOUR COUSIN IS PREGNANT, DO NOT TELL ANYONE. LOVE, MOM"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
