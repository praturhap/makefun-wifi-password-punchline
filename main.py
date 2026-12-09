"""Writes one Wi-Fi password one-liner to /output/entry.txt."""
from pathlib import Path

JOKE = "I made the Wi-Fi password impossible to guess. Turns out that includes me."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
