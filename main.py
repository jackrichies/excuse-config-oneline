"""One excuse for a very large config behind a very small greeting."""

from pathlib import Path

EXCUSE = (
    "In my defense, hello world needed enterprise readiness: "
    "399 lines of configuration and one line bravely doing the actual work."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 300
    assert "\n" not in EXCUSE
    assert "hello world" in EXCUSE and "399" in EXCUSE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
