# Restart Required to Update: The Honest One-Line Popup
#
# Entry program for the make.fun bounty "Restart Required to Update: The Honest One-Line Popup"
# (u-bryanphan-restart-required-to-update-the-honest-one-38780de7).
#
# What it does: it writes one line (at most 199 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (164 characters, inside the 1-199 gate).
LINE = 'Restart required in 10 minutes. We know you have 40 unsaved tabs, a half-written email, and the exact thought you were about to have. We counted. Restarting anyway.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
