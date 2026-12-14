"""Entry for the make.fun contest: The Funniest Excuse You Overslept With."""

import os

SENTENCE = "My dreams ran a software update at 3 a.m. and the progress bar is still lying to both of us."
MAX_CHARS = 120


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must fit on one line without tabs")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds the {MAX_CHARS}-character limit")
    if "progress bar" not in text:
        raise ValueError("entry must mention the progress bar")
    return text


def main():
    entry = validate(SENTENCE)
    path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
