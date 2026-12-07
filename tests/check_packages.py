"""Read-only structural checks for the three evaluated review guides.

This does not execute skills, validate behavior, or fetch external references.
"""
from pathlib import Path
import argparse
import re
import stat
from urllib.parse import unquote, urlsplit

SKILLS = (
    "binomial-api-contract-auditor",
    "binomial-dependency-remediation",
    "binomial-ruleset-governance",
)
PRIVATE_PATHS = ("/Users/", "/home/", "_shared-project-ops", "~/.codex", "~/.agents")


def check_package(root, name):
    root = Path(root).resolve()
    base = root / "skills" / name
    errors = []
    if base.is_symlink() or not base.is_dir():
        return ["bundle must be a regular directory"]

    required = ("SKILL.md", "LICENSE", "agents/openai.yaml", "references/worked-examples.md")
    for item in required:
        p = base / item
        if p.is_symlink() or not p.is_file():
            errors.append(f"missing regular file: {item}")
    texts = {}
    for p in sorted(base.rglob("*")):
        label = str(p.relative_to(base))
        mode = p.lstat().st_mode
        if stat.S_ISLNK(mode):
            errors.append(f"symlink: {label}")
            continue
        if stat.S_ISDIR(mode):
            continue
        if not stat.S_ISREG(mode):
            errors.append(f"special file: {label}")
            continue
        if p.suffix not in (".md", ".yaml", ".yml"):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeError:
            errors.append(f"invalid UTF-8: {label}")
            continue
        texts[label] = text
        for marker in PRIVATE_PATHS:
            if marker in text:
                errors.append(f"nonportable path in {label}: {marker}")
        if p.suffix != ".md":
            continue
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = link.strip("<>")
            parts = urlsplit(target)
            if parts.scheme in ("http", "https", "mailto"):
                continue
            if parts.scheme or parts.netloc:
                errors.append(f"unsupported reference in {label}: {target}")
                continue
            if not parts.path:
                continue
            resolved = (p.parent / unquote(parts.path)).resolve()
            if not resolved.is_relative_to(base):
                errors.append(f"reference escapes bundle in {label}: {target}")
            elif not resolved.exists():
                errors.append(f"missing reference in {label}: {target}")

    skill = texts.get("SKILL.md", "")
    frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", skill, re.S)
    if not frontmatter:
        errors.append("invalid SKILL.md frontmatter")
    else:
        fields = frontmatter.group(1)
        if not re.search(r"^name: " + re.escape(name) + r"\s*$", fields, re.M):
            errors.append("frontmatter name does not match directory")
        if not re.search(r"^description: \S[^\r\n]*$", fields, re.M):
            errors.append("frontmatter description must be a nonempty line")
    license_path = base / "LICENSE"
    if license_path.is_file() and not license_path.is_symlink():
        if not (root / "LICENSE").is_file():
            errors.append("root LICENSE missing")
        elif license_path.read_bytes() != (root / "LICENSE").read_bytes():
            errors.append("bundled LICENSE differs from root LICENSE")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    failures = 0
    for name in SKILLS:
        errors = check_package(args.root, name)
        print(f"{'FAIL' if errors else 'PASS'}: {name}")
        for error in errors:
            print(f"  {error}")
        failures += bool(errors)
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
