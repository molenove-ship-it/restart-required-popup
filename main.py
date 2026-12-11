"""Write the one-line entry for the make.fun bounty.

Competition: Restart Required to Update: The Honest One-Line Popup
Slug: u-bryanphan-restart-required-to-update-the-honest-one-38780de7

The gate requires /output/entry.txt to be UTF-8 plain text of
1-199 characters, not only whitespace. This program validates the
entry against that gate (plus stricter one-line hygiene), writes it
to /output/entry.txt with no trailing newline, reads it back, and
asserts a byte-for-byte match. Deterministic: no network, no
randomness, no clock.
"""

import os

ENTRY = (
    "Restart required: I could have done this at 3 a.m. while you slept, "
    "but your 40 unsaved tabs said you finally trusted me, and I panicked."
)


def validate(entry: str) -> None:
    """Raise ValueError with a specific reason unless entry passes the gate.

    The line was selected for saying the quiet part out loud: the
    restart was never about the update, it was about the tabs.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    # UTF-8 encodability (rejects lone surrogates and similar).
    entry.encode("utf-8", errors="strict")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry length {len(entry)} outside 1-199 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for ch in entry:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")


def main() -> None:
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)

    # Read back and assert a byte-identical round trip.
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == payload, "written /output/entry.txt does not match ENTRY"
    assert written.decode("utf-8") == ENTRY

    # Best-effort local copy next to this script; /output is authoritative.
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "wb") as fh:
            fh.write(payload)
    except OSError:
        pass

    print(ENTRY)


if __name__ == "__main__":
    main()
