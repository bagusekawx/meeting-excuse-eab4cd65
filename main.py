import os

LINE = "Sorry, I was in a meeting about reducing meetings, and it ran long."


def main():
    # Gate: one sentence, at most 20 words and 150 characters.
    assert 1 <= len(LINE) <= 150
    assert len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
