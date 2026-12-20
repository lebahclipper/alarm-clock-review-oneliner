"""Write a one-line review of my alarm clock to entry.txt.

The review is deliberately specific: the 6:30 shriek, then the
snooze-button renegotiation that follows it every morning.
"""

import os
from pathlib import Path

MAX_ENTRY_CHARS = 140

ENTRY = (
    "My alarm clock negotiates like a pro: it shrieks at 6:30, "
    "then sells my own sleep back in nine-minute snooze installments."
)


def validate_entry(entry: str) -> None:
    """Enforce the bounty format: one non-empty line, at most 140 chars."""
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} chars, got {len(entry)}"
    )
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
