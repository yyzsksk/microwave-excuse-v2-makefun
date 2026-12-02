"""The Microwave's Best Excuse — make.fun entry, version 2.

Writes one line (at most 280 characters) to /output/entry.txt: the excuse
a microwave gives when the food comes out cold but the plate has been
turning the whole time. Version 2 leans harder into the appliance's own
bureaucratic voice: the magnetron quit, the microwave promoted itself to
presentation, and temperature was never its department.
"""

from pathlib import Path

EXCUSE = (
    "My magnetron quit, so I promoted myself to presentation: three "
    "minutes of turntable, mood lighting and one confident beep — "
    "temperature was never my department."
)


def main() -> None:
    # Gate: 1-280 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    print(f"Wrote {len(EXCUSE)} characters to {out}")


if __name__ == "__main__":
    main()
