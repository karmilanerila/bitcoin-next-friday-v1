"""Write the single-line Bitcoin price call for next Friday.

The contest gate accepts one UTF-8 text of 1 to 160 characters at
entry.txt inside the output directory. The line carries one exact
dollar figure and one market mechanism: call dealers hedging into
quarterly expiry.
"""

import os

LINE = (
    "$49,620 next Friday: $50,000 call dealers must buy about $35M "
    "per 1% rise into quarterly expiry; their hedging, not buyers, "
    "lifts Bitcoin."
)
MAX_CHARS = 160


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(line):
    """Zero-defect format check before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line outside the 1..160 character gate")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if "next Friday" not in line or "$49,620" not in line:
        raise ValueError("line must name the dated exact figure")
    if "quarterly expiry" not in line:
        raise ValueError("line must name its single dated mechanism")


def main():
    check_line(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
