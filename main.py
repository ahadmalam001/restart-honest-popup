#!/usr/bin/env python3
"""The honest restart popup, as a one-line program.

Every operating system eventually shows the same polite lie:
"Restart required to finish installing updates." What it never
says is that it can see exactly what you were in the middle of.
This entry writes the version of that popup that tells the truth.
"""

import os
from pathlib import Path

# The line itself. It has to stay under the bounty cap of 199
# characters, so it is kept as one plain string with no wrapping.
POPUP_LINE = (
    "Restart required in 10 minutes. We know you have 40 unsaved tabs, "
    "a half-written email, and the exact thought you were about to have. "
    "We counted. Restarting anyway."
)


def output_path() -> Path:
    """Where the grader expects the entry to land.

    The make.fun harness reads /output/entry.txt. When the
    MAKEFUN_OUTPUT_DIR environment variable is set (local runs,
    dry runs), that directory wins so nothing needs root access.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # No countdown, no "remind me later" button. The real popup
    # pretends those exist; the honest one just writes the file.
    target = output_path()
    # The output directory may not exist on a fresh machine.
    target.parent.mkdir(parents=True, exist_ok=True)
    # One line, one trailing newline, nothing else. The popup
    # does not ask for permission and neither does this file.
    target.write_text(POPUP_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
