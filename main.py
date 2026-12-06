import os
import shutil

LINE = "The lid's closed on me three times tonight, but I still know who took the pepperoni \u2014 the fridge light is my witness."

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never the directory itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = LINE
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only whitespace.
    assert 1 <= len(text) <= 140, "entry must be 1-140 chars, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
