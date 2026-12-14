#!/usr/bin/env python3
"""Pocket Lint Day — a tiny holiday for today.

Writes the entry line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable) and verifies it.
"""

from pathlib import Path

ENTRY = (
    "Pocket Lint Day: empty one pocket, find something you forgot "
    "you owned, name it, and keep it somewhere prouder."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the bounty rules: 1-140 chars, one line, clean edges, UTF-8."""
    if not isinstance(line, str) or not line:
        raise ValueError("entry line must be a non-empty string")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars ({len(line) - MAX_CHARS} over "
            f"the {MAX_CHARS}-char limit)"
        )
    if any(ch in line for ch in ("\n", "\r", "\t", "\0")):
        raise ValueError("entry line must be a single line without tabs or NULs")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("entry line contains a double space")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable as UTF-8


def choose_output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        # Probe writability without clobbering an existing entry yet.
        probe = primary.parent / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    validate(ENTRY)
    target = choose_output_path()
    target.write_bytes(ENTRY.encode("utf-8"))  # exactly the line, no trailing newline
    raw = target.read_bytes()
    if raw != ENTRY.encode("utf-8"):
        raise RuntimeError(
            f"verification failed for {target}: expected {len(ENTRY)} bytes "
            f"with no trailing newline, read back {len(raw)} bytes: {raw!r}"
        )
    print(f"OK: wrote and verified {len(ENTRY)}/{MAX_CHARS} chars at {target}")
    print(ENTRY)


if __name__ == "__main__":
    main()
