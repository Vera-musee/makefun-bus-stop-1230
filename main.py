import os

LINE = (
    "Sorry, I checked my mirror, saw you perfectly, and panicked: "
    "nobody had pulled the cord, the schedule said keep rolling, and "
    "my warm engine had already promised the next stop we would be early."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the entry unchanged, or raise if it breaks the bounty rules."""
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry length {len(line)} out of range"
    return line


def write_entry(output_dir: str) -> str:
    line = validate(LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
