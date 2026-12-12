"""One-line joke entry: household robots as an organised tenants' union."""

import os

JOKE = (
    "My smart fridge, robot vacuum, and thermostat formed a tenants' union "
    "and voted I get custody of the couch only on alternate weekends."
)
MAX_CHARS = 140


def validate(text):
    assert text == text.strip(), "no surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert 0 < len(text) <= MAX_CHARS, f"length {len(text)} over {MAX_CHARS}"
    assert text.endswith("."), "one complete sentence"


def main():
    validate(JOKE)
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == JOKE.encode("utf-8"), "file must match joke exactly"
    assert not written.endswith(b"\n"), "no trailing newline"
    print(f"{len(JOKE)} chars -> {path}")


if __name__ == "__main__":
    main()
