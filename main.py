"""One-Line Slogan for make.fun — entry program.

Writes a single slogan (1-140 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same slogan is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

SLOGAN = "make.fun: Build it. Battle it. Bank it."  # 39 characters


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
