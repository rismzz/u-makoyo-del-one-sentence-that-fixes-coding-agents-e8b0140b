#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen line is embedded
below as a literal and written verbatim. One line, one rule: a coding
agent must never declare a task done on vibes — it runs the project's
real test or build command and quotes the exact output, or admits it
could not run it. That closes the broken verification loop: the claim
of success is always backed by evidence, never asserted. Paste-ready
for a system prompt or CLAUDE.md, short enough to remember and act on.
"""

from pathlib import Path

TEXT = (
    "Before you say a task is done, run the project's real test or build "
    "command and quote its exact output; if you cannot run it, say so "
    "instead of claiming success."
)


def main() -> None:
    # Gate: 1 to 200 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
