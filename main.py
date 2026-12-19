# SPDX-License-Identifier: MIT
"""Write the most dramatic one-line resignation to entry.txt."""

import os

ENTRY = (
    "I climbed the boardroom table, tore my badge in half, and bowed "
    "to the gasps: 'I quit — keep your crown of deadlines; the employee "
    "you buried beneath them has risen, and he resigns.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
