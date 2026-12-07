#!/usr/bin/env python3
"""Create a standardized full-product-review folder and markdown templates."""

from __future__ import annotations

import argparse
import os
import re
import stat
from datetime import date
from pathlib import Path
import sys


def build_templates(review_date: str, product_name: str, scope: str, folder_rel: str) -> dict[str, str]:
    title = f"Full Product Review - {review_date}"
    return {
        "00-index.md": f"""# {title}

This folder is the source of truth for the {review_date} full product review.

## Scope
- Product: {product_name}
- Scope: {scope}
- Branch: [fill]

## Artifacts
- Executive summary: `{folder_rel}/10-executive-summary.md`
- Scorecard: `{folder_rel}/20-scorecard.md`
- Findings ledger: `{folder_rel}/30-findings-ledger.md`
- Structural issues: `{folder_rel}/40-structural-issues.md`
- Priority plan: `{folder_rel}/50-priority-plan.md`

## Evidence Sources Used
- [repo paths, docs, issues, incidents, analytics, or operator notes]
""",
        "10-executive-summary.md": f"""# Executive Summary - {review_date}

Findings summary (from {folder_rel}):
Overall posture: Product ?/5, Reliability ?/5, Security/Tenant ?/5, Delivery ?/5, Cost ?/5.
Resolved: none.
Partially resolved: none.
Open P0/P1 risks: [fill].
Working well: [fill].
Structural issues to revisit: [fill].
Underlying technical issues: [fill].
Recommended sequence: [fill].
Major re-architecture: not recommended now because [fill].

## Top Strengths
- [fill]

## Open P0/P1 Risks
- [fill]

## Structural Issues To Revisit
- [fill]

## Underlying Technical Issues
- [fill]

## Near-Term Recommendation
- [fill]

## Major-Work Gate
- Trigger: [fill]
- Evidence required: [fill]
""",
        "20-scorecard.md": f"""# Current State Scorecard - {review_date}

Scoring: 1 (poor) to 5 (excellent). Use the review rubric and avoid inflated scores.

## Product (?/5)
**Working**
- [fill]

**Needs improvement**
- [fill]

## Reliability (?/5)
**Working**
- [fill]

**Needs improvement**
- [fill]

## Security/Tenant (?/5)
**Working**
- [fill]

**Needs improvement**
- [fill]

## Delivery (?/5)
**Working**
- [fill]

**Needs improvement**
- [fill]

## Cost (?/5)
**Working**
- [fill]

**Needs improvement**
- [fill]
""",
        "30-findings-ledger.md": f"""# Findings Ledger - {review_date}

Purpose: reconcile product, technical, and operational findings against current evidence and define the smallest credible next actions.

| ID | Theme | Priority | Status | Confidence | Surface | Evidence | Impact | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [fill] | [product/reliability/security/delivery/cost/architecture] | [P0-P3] | [Open/Partially Resolved/Resolved/Needs Re-check/Deferred/Obsolete] | [High/Medium/Low] | [subsystem] | [repo evidence] | [user/business/ops impact] | [smallest next step] |
""",
        "40-structural-issues.md": f"""# Structural Issues - {review_date}

Document the root causes and architecture decisions that explain the current posture.

## Preserve As-Is
- [strengths worth keeping]

## Revisit Now
- [structural issue + evidence + smallest corrective move]

## Defer Unless Trigger Fires
- [major work that is not justified yet]

## Evidence Gaps Or Open Questions
- [missing signal, missing metric, or unresolved ambiguity]
""",
        "50-priority-plan.md": f"""# 0-30-60-90 Plan - {review_date}

## 0-30 Days
- Action: [fill]
  - Outcome/KPI: [fill]
  - Dependency: [fill if needed]

## 31-60 Days
- Action: [fill]
  - Outcome/KPI: [fill]
  - Dependency: [fill if needed]

## 61-90 Days
- Action: [fill]
  - Outcome/KPI: [fill]
  - Dependency: [fill if needed]

## Major-Work Trigger
- Trigger: [fill]
- Evidence required: [fill]
""",
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", default=".", help="Repository root where docs/reviews lives.")
    parser.add_argument("--product-name", help="Human-readable product name. Defaults to the repo directory name.")
    parser.add_argument("--scope", default="repo-wide", help="Short scope label for the review.")
    parser.add_argument("--slug", default="full-product-review", help="Folder slug prefix.")
    parser.add_argument("--review-date", default=date.today().isoformat(), help="Review date in YYYY-MM-DD.")
    parser.add_argument("--output-subdir", default="docs/reviews", help="Output directory relative to repo root.")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing review folder.")
    return parser.parse_args()


def write_review_pack(args: argparse.Namespace) -> Path:
    """Write only fixed template names under a non-symlink authorized root.

    dir_fd and O_NOFOLLOW keep ancestor substitution from redirecting writes.
    This requires POSIX directory-descriptor support and fails closed otherwise.
    """
    if not hasattr(os, "O_NOFOLLOW") or os.open not in os.supports_dir_fd:
        raise OSError("Safe directory-relative writes are unavailable on this platform")
    repo_root = Path(args.repo_root).resolve(strict=True)
    subdir = Path(args.output_subdir)
    if subdir.is_absolute() or ".." in subdir.parts or not subdir.parts:
        raise ValueError("output-subdir must be a nonempty relative path without parent traversal")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", args.slug):
        raise ValueError("slug must be one simple folder component")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.review_date):
        raise ValueError("review-date must be YYYY-MM-DD")
    date.fromisoformat(args.review_date)
    folder = f"{args.slug}-{args.review_date}"
    relative = subdir / folder
    review_dir = repo_root / relative
    templates = build_templates(args.review_date, args.product_name or repo_root.name,
                                args.scope, relative.as_posix())
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    descriptors = [os.open(repo_root, flags)]
    try:
        for component in relative.parts:
            try:
                os.mkdir(component, mode=0o700, dir_fd=descriptors[-1])
            except FileExistsError:
                if component == folder and not args.force:
                    raise FileExistsError(f"Review folder already exists: {review_dir}")
            descriptors.append(os.open(component, flags, dir_fd=descriptors[-1]))
        parent = descriptors[-1]
        # Preflight all fixed paths before overwriting any approved file.
        for filename in templates:
            try:
                info = os.stat(filename, dir_fd=parent, follow_symlinks=False)
            except FileNotFoundError:
                continue
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise ValueError("Refusing non-regular, symlink or hardlinked output")
            if not args.force:
                raise FileExistsError(filename)
        for filename, content in templates.items():
            # Exclusive creation protects new outputs; replacements use a fresh
            # same-directory file so an output hardlink race cannot alter a victim.
            temporary = f".{filename}.{os.getpid()}.tmp"
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o600, dir_fd=parent)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as stream:
                    stream.write(content)
                if args.force:
                    os.replace(temporary, filename, src_dir_fd=parent, dst_dir_fd=parent)
                else:
                    os.link(temporary, filename, src_dir_fd=parent, dst_dir_fd=parent,
                            follow_symlinks=False)
                    os.unlink(temporary, dir_fd=parent)
            finally:
                try:
                    os.unlink(temporary, dir_fd=parent)
                except FileNotFoundError:
                    pass
    finally:
        for descriptor in reversed(descriptors):
            os.close(descriptor)
    return review_dir


def main() -> int:
    args = parse_args()
    try:
        review_dir = write_review_pack(args)
    except (OSError, ValueError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    print(review_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
