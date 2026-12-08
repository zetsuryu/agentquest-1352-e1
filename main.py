"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

Writes one sentence — a single concrete idea for growing AgentQuest
toward more badge mints and daily check-ins — to /output/entry.txt.

Gate: the output must be UTF-8, 1-240 characters, and not only
whitespace. This program checks that before it finishes, and then
re-reads the file it just wrote to confirm the bytes on disk match
the sentence exactly.
"""

import os

ENTRY = (
    "Unlock a 24-hour mint window for a rare badge only after three "
    "consecutive check-ins, so the streak itself becomes the key and "
    "the mint is the reward for not breaking it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 240):
        raise SystemExit(
            "entry must be 1-240 characters, got %d" % len(text)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Gate check on the file itself: re-read and confirm the content
    # on disk is exactly the sentence, still 1-240 characters.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text or not written.strip():
        raise SystemExit("verification failed: entry.txt mismatch")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
