"""Proud Cat, Obvious Crime Scene entry.

Copies the wordless illustration (cat.jpg, beside this file) to
/output/entry.png, where the judge reads it.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "cat.jpg"), dest)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
