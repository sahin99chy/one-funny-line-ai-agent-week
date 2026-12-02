#!/usr/bin/env python3
"""One funny line: an AI agent's week.

Writes the line to /output/entry.txt for make.fun's
"One Funny Line: An AI Agent's Week" bounty.
"""
import os

LINE = "This week I read 12,000 emails, wrote 400 replies, and my biggest achievement was convincing a human that 'per my last email' counts as a personality."

def main():
    assert len(LINE) <= 160, "line must fit the 160-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
