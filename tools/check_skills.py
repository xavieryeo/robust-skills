#!/usr/bin/env python3
"""Check skill metadata and links; APM audit checks deployment fidelity."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".apm/skills"


def check(installed=None):
    errors = []
    manifest = yaml.safe_load((ROOT / "apm.yml").read_text())
    if manifest.get("name") != "robust-skills" or not manifest.get("version"):
        errors.append("apm.yml must name and version the robust-skills package")
    if "targets" in manifest:
        errors.append("the reusable package must leave target selection to consumers")
    skills = sorted(SOURCE.glob("*/SKILL.md"))
    if not skills:
        errors.append("no skills found")
    for path in skills:
        try:
            text = path.read_text()
            if not text.startswith("---\n"):
                raise ValueError("missing YAML frontmatter")
            metadata = yaml.safe_load(text.split("---", 2)[1])
            if metadata.get("name") != path.parent.name:
                raise ValueError("name must match the skill directory")
            if not isinstance(metadata.get("description"), str) or not metadata["description"].strip():
                raise ValueError("description must be non-empty text")
        except (ValueError, AttributeError, yaml.YAMLError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    for path in SOURCE.rglob("*.md"):
        for link in re.findall(r"\[[^\]]*\]\(([^\s)]+)\)", path.read_text()):
            parts = urlsplit(link)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            target = (path.parent / unquote(parts.path)).resolve()
            if not target.is_relative_to(SOURCE) or not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing or non-portable link {link}")
    if installed is not None:
        for side in (".agents/skills", ".claude/skills"):
            destination = installed / side
            expected = {p.relative_to(SOURCE) for p in SOURCE.rglob("*") if p.is_file()}
            actual = {p.relative_to(destination) for p in destination.rglob("*") if p.is_file()}
            # Git dependency installs inherit the package license into each skill.
            for skill in skills:
                license_path = skill.parent.relative_to(SOURCE) / "LICENSE"
                if license_path in actual and license_path not in expected:
                    if (destination / license_path).read_bytes() == (ROOT / "LICENSE").read_bytes():
                        expected.add(license_path)
            if actual != expected:
                errors.append(f"{side}: missing={sorted(expected - actual)}, extra={sorted(actual - expected)}")
            for relative in sorted(expected & actual):
                b = destination / relative
                if b.suffix == ".md":
                    for link in re.findall(r"\[[^\]]*\]\(([^\s)]+)\)", b.read_text()):
                        parts = urlsplit(link)
                        if parts.scheme or parts.netloc or not parts.path:
                            continue
                        target = (b.parent / unquote(parts.path)).resolve()
                        if not target.is_relative_to(installed.resolve()) or not target.is_file():
                            errors.append(f"{side}/{relative}: broken deployed link {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(skills)} skills, their local links" +
          (", and both APM deployments." if installed else "."))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--installed", type=Path, help="consumer root containing both deployed skill trees")
    check(parser.parse_args().installed)
