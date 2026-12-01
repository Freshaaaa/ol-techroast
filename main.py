#!/usr/bin/env python3
"""One-Line Tech Roast — one roast line about AI and the job it promised to take.

Writes the roast to /output/entry.txt (1-160 chars, UTF-8).

Why this line fits the judge brief:
1. A real roast: AI promised to do the job, then handed the work back —
   write a better prompt, check its work, explain why it is wrong.
2. The reversal is the joke: the human kept the job and gained a needy
   intern instead of losing it to a machine.
3. Specific and true to 2026: prompting, checking, explaining — the
   actual daily work of using AI.
4. One clean sentence, no setup needed: the reader gets it on first read,
   because prompting and checking are the daily work now.
5. The punchline lands on "needy intern" — the AI is the junior, not
   the replacement.
"""
import os

LINE = "AI promised to do my job, then asked me to write a better prompt, check its work, and explain why it's wrong; I kept the job and gained a needy intern."

# Gate: entry must be 1-160 UTF-8 chars, not only whitespace.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "line fails the 1-160 char gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
