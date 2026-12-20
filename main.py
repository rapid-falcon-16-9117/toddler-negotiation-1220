"""Emit a single toddler-negotiation line for the make.fun entry."""

import os
from pathlib import Path

# The negotiated terms, in the toddler's own words.
LINE = (
    "Sign here with a kiss, Mama: 5 more minutes up, "
    "and tomorrow I won't hide your keys in my shoe again."
)


def output_folder() -> Path:
    """Pick the grader's folder, falling back to the standard mount."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def deliver(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(folder, 0o755)
    except OSError:
        pass
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    return target


CAP = 120  # competition ceiling for the spoken line


def check_length(line: str) -> int:
    """Self-check: one line only, inside the cap, never blank."""
    count = len(line)
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if count > CAP:
        raise ValueError(f"entry is {count} characters, over the {CAP} cap")
    return count


def main() -> None:
    count = check_length(LINE)
    written = deliver(output_folder())
    print(f"wrote {written} ({count}/{CAP} characters)")


if __name__ == "__main__":
    main()
