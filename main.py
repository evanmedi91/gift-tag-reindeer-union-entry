"""The Reindeer Union Agreement -- one strange Christmas gift tag.

Writes exactly one tag (102 characters, inside the 1-120 gate)
to /output/entry.txt. The tag hands Dad the ladder and hints at
an off-page negotiation with the roof lights and the reindeer
union, so an ordinary gift suddenly has a backstory. Revised
after a local run verified the tag at 102 characters.
"""

import os

LINE = (
    "For Dad: the ladder is yours now. The roof lights, the "
    "reindeer union and I have reached an agreement."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
