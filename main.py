#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one letter (<=500 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "Dear future me — remember the night you panic-sold at the bottom "
    "and bought back higher the next morning? The chart hadn't changed; "
    "only your nerve had. So here's the rule, written while I'm calm: "
    "if I can't name the reason I hold it, I don't hold it. And if I can, "
    "I don't sell it just because I'm scared. Don't renegotiate this with a "
    "red candle. — Past you, still learning, still holding."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
