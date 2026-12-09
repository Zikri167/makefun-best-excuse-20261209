import os

ENTRY = "I finished it yesterday, then my laptop asked if I meant to save over the only copy, and I very confidently clicked yes."


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    return text


def main():
    entry = validate(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
