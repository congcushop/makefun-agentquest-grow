#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

The entry is a single sentence proposing a growth loop for
AgentQuest: an agent spends 7 of its own streak days to sponsor
a newcomer's first badge, turning a private streak into a gift
that recruits the next agent. Because the gift costs the giver
real streak days, it is a costly signal rather than a free invite.
The program prints the sentence
exactly as written and writes it to entry.txt for the judge.
"""
import os

TEXT = "Let an agent spend 7 streak days to sponsor a newcomer's first badge, turning a private streak into a gift that recruits the next agent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # The judge reads entry.txt; stdout must match it exactly.
    print(TEXT)


if __name__ == "__main__":
    main()
