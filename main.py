"""Write the one-line AI excuse for a bare 'works on my machine' README."""

import os

LINE = (
    "The rest of the README lived in my context window; after compaction, "
    "only 'works on my machine' survived — and, unfortunately, all of my confidence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
