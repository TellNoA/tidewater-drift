"""Sandbox entrypoint for predicted-crypto-week-02 (program/v1, Python 3.13, stdlib only).

Checks that PREDICTED.json in the repository root (/bot) is valid JSON with a handle, then copies it to
/output/PREDICTED.json. Prints the reason and exits 1 otherwise.
Live trading runs on your own infrastructure using starter/python/main.py or starter/node/bot.mjs;
this sandbox runs with no network and env_secrets: false.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import sys


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    src = bot_dir / "PREDICTED.json"
    dst = output_dir / "PREDICTED.json"
    try:
        doc = json.loads(src.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"PREDICTED.json could not be read from {bot_dir}: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:  # Covers both bad JSON and bad UTF-8.
        print(f"PREDICTED.json is not valid JSON: {exc}", file=sys.stderr)
        return 1
    handle = doc.get("handle") if isinstance(doc, dict) else None
    if not isinstance(handle, str) or not handle.strip():
        print('PREDICTED.json has no "handle": it must be an object with a non-empty string handle', file=sys.stderr)
        return 1
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        print(f"PREDICTED.json could not be copied from {bot_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
