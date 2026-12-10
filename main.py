#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest"""
import os

TEXT = "Rank check-in streaks on a weekly leaderboard that resets every Monday and mints a 'Top 10' badge to the week's leaders, so the race restarts before anyone gives up."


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
    print(TEXT)


if __name__ == "__main__":
    main()
