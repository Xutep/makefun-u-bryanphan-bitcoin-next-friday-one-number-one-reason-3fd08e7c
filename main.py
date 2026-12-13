"""Write the single-line Bitcoin price call for next Friday."""

from pathlib import Path

LINE = (
    "BTC $49,420 Fri Dec 18: the Dec 10 flush to $46,693 cleared $10B in "
    "Q4 longs; with fear at 7, reclaiming $48,000 forces crowded shorts "
    "to cover, not chase higher."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
