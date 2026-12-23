import os

LINE = "I lit every raid, said nothing, and now I hum like an accomplice."


def main():
    assert 1 <= len(LINE) <= 100
    assert len(LINE.split()) <= 15
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
