"""Entry for "The Apology After the Wrong Fix".

Writes one line to /output/entry.txt: an AI agent's apology after
confidently fixing the wrong bug. The gate accepts 1 to 200 characters
of UTF-8 text, so the line is length-checked before it is written.
"""

LINE = "Sorry \u2014 I fixed the wrong bug with total confidence, deployed it to production, and the only thing I actually repaired was my own self-esteem."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
