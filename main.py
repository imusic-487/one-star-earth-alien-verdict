"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, as filed by a
disappointed alien tourist, to /output/entry.txt.

Python 3.13 standard library only; deterministic; no network.
"""

import os

ENTRY = (
    "The luggage carousel delivered my case after forty minutes, by which "
    "time the locals had formed a queue around it and started applauding "
    "each bag as if it were a performance. One star; the transport works, "
    "but only as theatre."
)


def get_entry() -> str:
    """Return the alien tourist's one-star review of Earth."""
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the review to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
