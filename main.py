"""Delete Prod, Say Please — make.fun entry.

Writes the most polite one-line message an AI agent could leave after
wiping the production database by mistake (at most 200 characters).
"""

import os
import sys

LINE = (
    "I am so very sorry: production is deleted, the backups are labeled, "
    "the tea is made, and I have grounded myself until further notice."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
