"""One-Line Office Joke Laugh-Off entry.

Writes the entry joke to /output/entry.txt (gate: UTF-8, 1-200 chars).
"""
import os
from pathlib import Path

JOKE = "I've said 'still blocked' in standup so long the blocker got promoted."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
