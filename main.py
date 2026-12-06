from pathlib import Path

MAX_CHARS = 280
LINE = "Humans earn more by 2027: no one pays top dollar for advice they can't sue over — accountability is the one moat an AI agent can't cross."


def write_entry(text: str) -> None:
    targets = (
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
        Path("/tmp/entry.txt"),
    )
    for path in targets:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"{text}\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters ({len(LINE)})")
    write_entry(LINE)
    print(LINE)
