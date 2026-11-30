#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun entry.

Writes one line, a shop-style review of the human by their own AI agent,
complete with a star rating, to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

LINE = "Tells me to keep it short, then sends a voice note longer than my answer. 4/5 stars, one docked for irony."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "stars" in text.lower(), "the line must carry a star rating"
    assert text.endswith("irony."), "the rating must land as the punchline"
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()
