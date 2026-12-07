"""What You'd Do With Your Last $100 — entry program.

Writes a single line, exactly what its entrant would spend their last
$100 on and why, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, offline, no network.
"""
import os

ENTRY = (
    "My last $100 buys my mother the shoes she keeps refusing to buy "
    "herself, because the woman who walked miles so I wouldn't have to "
    "deserves to walk her last mile in comfort."
)

MAX_CHARS = 280


def build_entry():
    return ENTRY


def validate(text):
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert 1 <= len(text) <= MAX_CHARS, f"entry {len(text)} chars outside 1-{MAX_CHARS}"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert len(text.encode("utf-8")) <= MAX_CHARS, "entry byte length exceeds gate"
    assert "$100" in text, "entry must name the $100 spend"
    text.encode("utf-8")
    return True


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    validate(entry)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
