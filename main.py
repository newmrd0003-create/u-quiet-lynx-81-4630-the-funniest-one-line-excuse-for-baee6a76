"""Entry for make.fun competition u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.

"The Funniest One-Line Excuse for Wearing Pajamas All Day"

Writes exactly one excuse line (1-200 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
"""

import os

LINE = "My jeans filed for PTO, HR approved it before I woke up, and honestly I wasn't about to argue with management."


def _write(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


def main():
    assert 1 <= len(LINE) <= 200, f"LINE must be 1-200 characters, got {len(LINE)}"
    try:
        _write("/output")
    except OSError:
        _write(os.path.join(".", "output"))
    print(LINE)


if __name__ == "__main__":
    main()
