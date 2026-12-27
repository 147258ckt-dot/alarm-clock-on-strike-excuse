"""Write the striking alarm clock's one-sentence excuse to /output/entry.txt."""

import pathlib

EXCUSE = (
    "I went on strike because you set me for 6:00, snoozed me to 6:47 "
    "nine minutes at a time, and then told your boss I 'didn't go off.'"
)


def main() -> None:
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
