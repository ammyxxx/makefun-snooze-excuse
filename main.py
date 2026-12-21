# Bargaining with the alarm for five more minutes.
# Draft: the bed will not let go was too familiar.
import os
from pathlib import Path

LINE = "Please, five more minutes — I'm finally winning an argument with a dream pigeon, and he owes me money."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
