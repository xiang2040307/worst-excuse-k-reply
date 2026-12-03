#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one line (1-280 UTF-8 chars) to /output/entry.txt.
"""
import os
import stat

EXCUSE = (
    "I wrote you a three-paragraph reply, but my phone died at 1% "
    "and 'k' was the only survivor \u2014 it\u2019s the cockroach of my vocabulary."
)

OUT = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 280, f"excuse is {len(text)} chars, must be 1-280"
    assert "\n" not in text and "\r" not in text, "excuse must be a single line"
    assert len(text.encode("utf-8")) <= 280 * 4, "UTF-8 byte length unreasonable"
    assert text.strip(), "excuse must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUT, 0o644)
    # read-back verification: bytes on disk must equal what we wrote
    with open(OUT, "rb") as f:
        raw = f.read()
    assert raw == text.encode("utf-8"), "read-back mismatch"
    assert not raw.endswith(b"\n"), "no trailing newline allowed"
    assert stat.S_IMODE(os.stat(OUT).st_mode) == 0o644, "mode must be 0644"
    print(f"wrote {len(raw)} bytes, {len(text)} chars to {OUT}")


if __name__ == "__main__":
    main()
