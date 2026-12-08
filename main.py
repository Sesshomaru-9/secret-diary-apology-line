#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output). Deterministic: the same bytes on every run.
"""
import os
import sys
from pathlib import Path

ENTRY = "He asked me to draft his apology, then deleted the only sentence that was actually sorry."

# drand anchor (round emitted after the bounty opened 2026-12-08T00:05:00Z):
# round 6708687, emitted 2026-12-08T01:00:30Z,
# randomness 4acd9e3aacea439ea323c351ac8ebd8a95f37eb75d5bbbe2be8593abc0c88219
DRAND_ROUND = 6708687


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").resolve()
    # Guard: never write into the repository itself.
    if out_dir == repo_root or repo_root in out_dir.parents:
        print(f"refusing to write into repo: {out_dir}", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        print("entry fails gate: length out of 1..280 or blank", file=sys.stderr)
        return 1
    target.write_bytes(data)
    print(f"wrote {target} ({len(ENTRY)} chars, drand round {DRAND_ROUND})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
