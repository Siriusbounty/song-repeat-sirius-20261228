"""Entry for the make.fun one-liner: the song on repeat in your headphones.

Writes a single UTF-8 line (152 characters, cap 200) to entry.txt in the
output directory. Standard library only, no network, deterministic.
"""

import os

LINE = (
    "'Skinny Love' by Bon Iver — I restart it eleven seconds before the "
    "first chorus, because that's the last second where the apology "
    "still sounds possible."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
