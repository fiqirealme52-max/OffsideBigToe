"""One-line oversleeping excuse, written to the entry file."""

from pathlib import Path

EXCUSE = (
    "Sorry, VAR checked my 6:30 wake-up, found my big toe offside, "
    "disallowed the morning, and I stayed in bed till 9:47."
)


def target_path() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    # The gate allows 1 to 120 characters; this line is 116.
    assert 1 <= len(EXCUSE) <= 120
    target_path().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
