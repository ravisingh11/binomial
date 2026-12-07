#!/usr/bin/env python3
"""Create a standard app-store readiness review pack."""

from __future__ import annotations

import argparse
import os
import re
import uuid
from datetime import date
from pathlib import Path


FILES = {
    "00-index.md": "# App Store Readiness Review\n\n",
    "10-executive-summary.md": "# Executive Summary\n\n## Recommendation\n\nTBD.\n\n",
    "20-verification-log.md": "# Verification Log\n\n",
    "30-findings-ledger.md": "# Findings Ledger\n\n| ID | Severity | Finding | Evidence | Recommended Owner |\n| --- | --- | --- | --- | --- |\n",
    "40-app-store-checklist.md": "# App Store Submission Checklist\n\n",
    "50-bug-hunt-results.md": "# Bug Hunt Results\n\n",
    "60-architecture-release-risk.md": "# Architecture And Release Risk Review\n\n",
    "70-ui-usability-review.md": "# UI And Usability Review\n\n",
    "80-prioritized-fix-plan.md": "# Prioritized Fix Plan\n\n",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an app-store readiness review pack.")
    parser.add_argument("--root", default=".", help="Repository root. Defaults to current directory.")
    parser.add_argument("--date", default=date.today().isoformat(), help="Review date, YYYY-MM-DD.")
    parser.add_argument("--name", default="app-store-readiness", help="Folder prefix.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing starter files.")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", args.name):
        parser.error("--name must be a single lowercase slug (letters, digits, hyphens)")
    try:
        if date.fromisoformat(args.date).isoformat() != args.date:
            raise ValueError()
    except ValueError:
        parser.error("--date must be a valid YYYY-MM-DD date")
    root = Path(args.root).resolve()
    for component in (root / "docs", root / "docs/reviews"):
        if component.is_symlink():
            parser.error("Review directories cannot be symlinks")
    out_dir = root / "docs" / "reviews" / f"{args.name}-{args.date}"
    if out_dir.is_symlink() or not out_dir.resolve().is_relative_to(root / "docs/reviews"):
        parser.error("Review path escapes the intended directory")
    out_dir.mkdir(parents=True, exist_ok=True)

    # This helper expects a trusted local output directory. Pin that directory
    # for file operations; force replaces directory entries, never their referents.
    directory = os.open(out_dir, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for filename, content in FILES.items():
            path = out_dir / filename
            if path.exists() and not args.force:
                continue
            if path.is_symlink():
                parser.error("Review files cannot be symlinks")
            if not args.force:
                flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
                with os.fdopen(os.open(filename, flags, 0o600, dir_fd=directory), "w", encoding="utf-8") as output:
                    output.write(content)
                continue
            temporary = ".review-pack-" + uuid.uuid4().hex
            try:
                flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
                with os.fdopen(os.open(temporary, flags, 0o600, dir_fd=directory), "w", encoding="utf-8") as output:
                    output.write(content)
                # Atomic replacement leaves any other hardlink's inode and data intact.
                os.replace(temporary, filename, src_dir_fd=directory, dst_dir_fd=directory)
            finally:
                try:
                    os.unlink(temporary, dir_fd=directory)
                except FileNotFoundError:
                    pass
    finally:
        os.close(directory)

    print(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
