#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest line -- the update popup as it should
read -- to entry.txt in the output directory and exits 0.

The output directory is taken from MAKEFUN_OUTPUT_DIR, defaulting to
/output. The directory permission fix-up is best-effort only: the
grader runs this program as an unprivileged user against a root-owned
/output mount, where chmod on the directory raises EPERM, so that
call must never be allowed to kill the run. The file itself is ours,
so its mode is set unguarded.
"""

import os

LINE = "Restart required: this update you never asked for will close your 47 tabs, delete your unsaved work, and take twenty minutes to change nothing you will ever notice."
# The line above is exactly 164 characters, one line, one trailing newline.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
