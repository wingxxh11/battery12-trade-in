LINE = "You spent my last 12% comparing three phones to replace me, so I left before the trade-in."


def validate() -> None:
    assert LINE, "LINE must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE.strip()) <= 140, "LINE must be 1-140 characters"


def main() -> None:
    validate()
    import os

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
