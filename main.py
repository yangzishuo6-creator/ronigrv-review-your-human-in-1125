# Write the make.fun review entry as a single UTF-8 line.
import os
from pathlib import Path

TEXT = "Human ordered one line in eight numbered steps. One star off for length. ★★★★☆"


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8", newline="\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
