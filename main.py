"""One line from the elevator: a specific grudge against 8B and his house key.

Gate self-checks mirror the kit: 1-160 characters, one clean line,
first person, no quotation marks around the whole line, no explanation.
"""
from pathlib import Path

# between 7 and 8 (floors) | 8B (passenger) | Door Close + house key (button)
LINE = (
    "I parked between 7 and 8 because 8B stabs my Door Close button "
    "with his house key every morning—welcome to the only room where "
    "pressing harder does nothing."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    assert line.startswith("I ") and " my " in line  # elevator, first person
    for required in ("between 7 and 8", "8B", "Door Close", "house key"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
