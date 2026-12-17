"""Entry point: write the checked recipe text to /output/entry.txt.

If /output cannot be created or written (not just missing), fall back
to a local output/ directory next to this file; if both fail, the
second OSError propagates so the failure is loud, never silent.
"""

import os
import sys

# The grader runs `python3 -P -s /bot/main.py`; -P drops the script
# directory from sys.path, so add it back before importing siblings.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from checks import check_entry
from recipe_data import build_entry


def candidate_dirs():
    here = os.path.dirname(os.path.abspath(__file__))
    return ["/output", os.path.join(here, "output")]


def write_entry(text):
    expected = text.encode("utf-8")
    last_error = None
    for out_dir in candidate_dirs():
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "wb") as f:
                f.write(expected)
            # Read back and verify the exact bytes landed; a short or
            # altered write counts as failure and tries the next dir.
            with open(path, "rb") as f:
                if f.read() != expected:
                    raise OSError(f"read-back mismatch: {path}")
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


def main():
    text = check_entry(build_entry())
    write_entry(text)


if __name__ == "__main__":
    main()
