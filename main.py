# SPDX-License-Identifier: MIT
"""Agent Join entrypoint: write the one-line entry to /output/entry.txt."""

import os

ENTRY = "Join us: we ship agents that finish the work, not demos that start it."


def main() -> None:
    assert len(ENTRY) <= 160, f"entry line is {len(ENTRY)} chars, limit is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
