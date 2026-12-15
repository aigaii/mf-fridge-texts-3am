"""Entry for make.fun: The Fridge Texts at 3AM.

Writes one short line (1-160 characters): the text message a fridge
would send its owner at 3am, to /output/entry.txt.

Draft notes: tried a needy "u up?" angle, an expired-yogurt confession,
and a third-visit-tonight tally. The open-stare-close-open loop won:
everyone has done it, and the fridge keeping its light on gives the
dry observation a needy tail.
"""

import os

LINE = (
    "3:04am. You opened me, stared, closed me, opened me again. "
    "Nothing changed in those four seconds. But sure - one more "
    "look. I'll keep the light on for you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
