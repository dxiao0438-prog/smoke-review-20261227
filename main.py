"""Smoke Detector Restaurant Review entry.

Writes a single one-line review (<=180 chars) to /output/entry.txt.
"""
import os

LINE = (
    "One star: I beeped myself hoarse, got waved at with a tea towel, "
    "and the chef rebranded the charcoal chicken 'Cajun style'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
