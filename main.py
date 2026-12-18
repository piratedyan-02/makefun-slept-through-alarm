#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest Excuse for Sleeping Through Your Alarm" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'Boss, my alarm clock unionized overnight and negotiated snooze rights for itself — I was merely collateral.'
def main():
    assert 1 <= len(TEXT) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
