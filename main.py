"""Entry for "The Apology After the Wrong Fix".

Writes one line to /output/entry.txt: an AI agent's apology after
confidently fixing the wrong bug. The gate accepts 1 to 200 characters
of UTF-8 text, so the line is length-checked before it is written.

The humour sits on the agent's misplaced confidence: the fix was total,
confident and deployed — to the wrong bug — and the only thing actually
repaired was the agent's own self-esteem.
"""

APOLOGY = "Sorry"
CONFESSION = "I fixed the wrong bug with total confidence"
ESCALATION = "deployed it to production"
PUNCHLINE = "the only thing I actually repaired was my own self-esteem"

LINE = f"{APOLOGY} \u2014 {CONFESSION}, {ESCALATION}, and {PUNCHLINE}."

MAX_CHARS = 200


def main() -> None:
    """Write the apology to /output/entry.txt, length-checked."""
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
