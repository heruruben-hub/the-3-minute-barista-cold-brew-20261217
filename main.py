"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "100g coarse coffee (sea-salt) + 500g cold water in jar; "
    "stir 10s, cover, steep 16h room-temp. "
    "Paper-filter; never squeeze grounds—bitter fines. "
    "Dilute 1 part to 2 parts water/ice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
