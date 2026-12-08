"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to entry.txt: a
streak-earned Beacon badge that turns keeping a check-in streak
into recruiting the next badge minter.
"""

import os

SENTENCE = "A seven-day check-in streak earns a Beacon badge you plant on a newcomer's profile; when they mint their first badge, your Beacon levels up, so holding a streak pulls in the next minter."


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry must be 1 to 240 characters, got %d" % len(SENTENCE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
