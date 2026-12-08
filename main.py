"""GPS joke entry for make.fun.

Writes a single original one-line GPS joke to /output/entry.txt:
a GPS unit speaking to a driver who is completely lost, in the
calm, chirpy navigation voice, cheerfully confident about a
wrong turn a moment after a missed exit. The text is fixed,
so every run produces the same output. Standard library only,
no network access, no input files, no randomness.
"""

from pathlib import Path

JOKE = (
    "You missed the exit, but do not worry: the satellite and I "
    "agree this farm track is definitely a road now."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_joke(text: str) -> str:
    """Reject anything the competition gate would reject, before writing."""
    if not 1 <= len(text) <= 200:
        raise ValueError("joke must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if text != text.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> None:
    text = validate_joke(JOKE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    written = OUTPUT_PATH.read_bytes()
    if written != text.encode("utf-8"):
        raise ValueError("written output does not match the joke")


if __name__ == "__main__":
    main()
