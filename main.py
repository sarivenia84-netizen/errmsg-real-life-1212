#!/usr/bin/env python3
"""make.fun competition entry: u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b

Writes ERR_GROUP_CHAT: You have been removed from the "Weekend Plans" discussion. Peace restored.
to entry.txt, with a read-back self-check to verify exact byte match.
"""
import os

COMPETITION_SLUG = "u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b"
ENTRY_LINE = "ERR_GROUP_CHAT: You have been removed from the \"Weekend Plans\" discussion. Peace restored."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir: str) -> str:
    """Write the entry line to entry.txt, creating directory if needed.

    Returns the path to the written file.
    Performs a read-back self-check; raises ValueError on mismatch.
    """
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    written = ENTRY_LINE + "\n"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(written)
    # Read-back self-check
    with open(entry_path, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != written:
        raise ValueError(
            f"Self-check failed: written content does not match ENTRY_LINE + \"\\n\". "
            f"Got {len(read_back)} bytes, expected {len(written)} bytes."
        )
    return entry_path


def main():
    entry_path = write_entry(OUTPUT_DIR)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()