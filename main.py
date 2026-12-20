#!/usr/bin/env python3
"""One-line alarm clock review for make.fun. Stdlib only, deterministic."""

import os

FALLBACK_TEXT = (
    "backup battery works: it's beeped in my sock drawer 11 days, "
    "so Dana named it Gerald and feeds him socks"
)


def entry_text():
    # Gate: exactly one line, at most 140 characters, UTF-8 on write.
    text = " ".join(FALLBACK_TEXT.split())
    if not text or "\n" in text or len(text) > 140:
        return FALLBACK_TEXT
    return text


def write_to(path, text):
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except Exception:
        pass


def main():
    text = entry_text()
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "output/entry.txt", "entry.txt"])
    for target in targets:
        write_to(target, text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
