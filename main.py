#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- make.fun entry.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt (gate: 1-160 UTF-8 characters, not only whitespace).
Deterministic: the same line every run.
"""
import os

# REVISION PASS v2b: "2 a.m." -> "2am" -- the abbreviation's dots read
# as extra sentence breaks and cost 2 bytes; tie-break favours smaller.
LINE = "Your fully autonomous agent burned $47 in tokens, opened 12 tabs, then woke you at 2am to ask what its job was — and CC'd your boss."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
