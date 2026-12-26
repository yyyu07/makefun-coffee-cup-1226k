"""What an Empty Coffee Cup Would Text You at 3 PM.

Prints exactly one line: a witty text from an empty desk mug
begging its human for a refill.
"""

LINE = (
    "3:04 PM — it's me, your mug. Empty since standup, I'm now just "
    "holding cold air, a coffee ring, and abandonment issues. Refill? ☕"
)

assert "\n" not in LINE
assert len(LINE) <= 160


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
