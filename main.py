"""Write the cat's out-of-office auto-reply to the grader output folder."""

import os
from pathlib import Path

# The reply, kept in three beats: denial, inbox sabotage, condition.
BEATS = (
    "Out of office? No, my staff is.",
    "I've sat on your email, promoted the bowl to urgent,",
    "and will reply when someone opens a can.",
)


def reply_text() -> str:
    return " ".join(BEATS)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    output_path().write_text(reply_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
