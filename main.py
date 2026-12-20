# SPDX-License-Identifier: MIT
"""Write the one-line toddler negotiation entry for make.fun.

The entry is a single line of UTF-8 text, 1-120 characters, written to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``) with no
trailing newline. After writing, the file is read back and verified to be
byte-identical to the entry, with no BOM, no edge whitespace, and no
control characters. Any verification failure exits nonzero.
"""

import os
import sys
from pathlib import Path

ENTRY = "Two peas! I ate two peas, that's all — my mouth only has two seats and they're both full."
MAX_CHARS = 120


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"

    if not 1 <= len(ENTRY) <= MAX_CHARS:
        return fail(f"entry length {len(ENTRY)} outside 1-{MAX_CHARS} characters")
    if ENTRY != ENTRY.strip():
        return fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in ENTRY):
        return fail("entry contains a control character")

    expected = ENTRY.encode("utf-8")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(expected)

    actual = output_path.read_bytes()
    if actual.startswith(b"\xef\xbb\xbf"):
        return fail("entry.txt starts with a UTF-8 BOM")
    if actual != expected:
        return fail("entry.txt is not byte-identical to the entry")
    decoded = actual.decode("utf-8")
    if "\n" in decoded or "\r" in decoded:
        return fail("entry.txt is not a single line")
    if decoded != decoded.strip():
        return fail("entry.txt has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in decoded):
        return fail("entry.txt contains a control character")
    if not 1 <= len(decoded) <= MAX_CHARS:
        return fail(f"entry.txt length {len(decoded)} outside 1-{MAX_CHARS} characters")

    print(f"wrote {output_path} ({len(decoded)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
