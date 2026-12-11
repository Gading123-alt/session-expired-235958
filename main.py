"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the single entry line to /output/entry.txt.
Gate: UTF-8 text, 1 to 199 characters, exactly one line.
"""

import os

MAX_CHARS = 199  # sealed gate: /output/entry.txt must be 1..199 characters

LINE = (
    "Session expired at 23:59:58. Your 4,000-word visa application, "
    "the OTP you typed from memory, and the flight that was $212 "
    "— all logged out with you. Please log in again; "
    "the fare is now $389."
)


def validate(line: str) -> str:
    """Fail loudly rather than ship an invalid entry."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be exactly one non-blank line")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
