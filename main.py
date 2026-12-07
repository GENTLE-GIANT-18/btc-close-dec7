"""Bitcoin Closing Price on 7 December entry runner.

The price call itself is stored in entry.txt next to this script: one
exact BTC price plus one sentence of reasoning. This program publishes
that text, unchanged, to /output/entry.txt for the house judge.
"""

import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
DESTINATION = Path("/output/entry.txt")


def fetch_call() -> str:
    """Load the price call from the file beside this script."""
    return SOURCE.read_text(encoding="utf-8")


def deliver(call: str) -> int:
    """Publish the call to the judge's output path; return its length."""
    if not call.strip():
        raise ValueError("entry.txt is empty; no price call to publish")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(call, encoding="utf-8")
    return len(call)


def main() -> int:
    call = fetch_call()
    size = deliver(call)
    print(f"price call published: {size} characters to {DESTINATION}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
