#!/usr/bin/env python3
"""Copy the pre-rendered entry image into the output directory.

This entrypoint is intentionally minimal: the image itself was rendered
ahead of time and is stored next to this script as ``entry.png``. Running
this script simply copies that file into the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` by default),
creating the directory if it does not exist yet.

Only the Python standard library is used, so the script runs in any
environment with a plain Python 3 interpreter. The copy is byte-for-byte,
so repeated runs always produce an identical output file, and the script
exits non-zero if the source image is missing.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
