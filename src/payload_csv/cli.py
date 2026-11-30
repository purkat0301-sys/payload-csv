"""Command line for payload-csv."""
from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from . import __version__
from .check import audit


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="payload-csv",
        description="Check cargo weight against standard dry-container planning payloads.",
    )
    p.add_argument("--version", action="version", version=f"payload-csv {__version__}")
    p.add_argument("file")
    p.add_argument("--type", help="default container type when the file has no type column (20GP, 40GP, 40HC, 45HC)")
    p.add_argument("--usable", default="0.95", help="tight-payload warning threshold as a fraction of payload (default 0.95)")
    p.add_argument("--payload", help="override planning payload in kg for every container")
    p.add_argument("--strict", action="store_true", help="exit 1 on warnings as well as errors")
    p.add_argument("--format", choices=("text", "json"), default="text")
    a = p.parse_args(argv)
    try:
        findings, summary = audit(
            Path(a.file),
            default_type=a.type,
            usable=Decimal(a.usable),
            payload=Decimal(a.payload) if a.payload else None,
        )
    except (OSError, ValueError, UnicodeDecodeError, InvalidOperation) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.format == "json":
        json.dump({"summary": summary, "findings": [f.__dict__ for f in findings]}, sys.stdout, indent=2, default=str)
        sys.stdout.write("\n")
    else:
        print(
            f"{summary['rows']} row(s), {summary['containers']} container(s): "
            f"{summary['errors']} error(s), {summary['warnings']} warning(s)"
        )
        for f in findings:
            print(f"  {f.line()}")
    errors = any(f.level == "error" for f in findings)
    warnings = any(f.level == "warning" for f in findings)
    if errors or (a.strict and warnings):
        return 1
    return 0
