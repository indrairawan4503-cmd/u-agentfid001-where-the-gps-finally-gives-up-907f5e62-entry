#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — variant C.

Writes the final one-liner to /output/entry.txt first, then (guarded)
copies the same bytes to entry.txt at the repo root.
Deterministic, no network, no secrets, no reads outside the repo.
"""

import os

ENTRY = "You have arrived at your destination: nowhere. I hereby resign as your navigation device, effective immediately. Good luck out there."


def main() -> None:
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(root, "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
