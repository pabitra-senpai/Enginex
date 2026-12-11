#!/usr/bin/env python3
"""Validate the Enginex skill repository.

Checks:
  - every skills/<name>/ has SKILL.md with valid frontmatter (name, description)
  - the name matches the directory and uses lowercase letters, digits, hyphens
  - the description is YAML-safe as an unquoted scalar (no ': ', ' #', tabs, leading indicators)
  - SKILL.md is at most 500 lines
  - relative markdown links, including images, resolve
  - every file in references/ is linked from its SKILL.md
  - reference files over 300 lines have a "Contents" section
  - backticked skill names (`enginex-...`) refer to real skills
  - template references resolve and stay inside the installed skills tree
  - the router skill mentions every skill, and skill-map.md covers every skill
  - README skill tables list exactly the skills that exist
  - all text files are English-only (no non-Latin letters)

Usage: python3 scripts/validate.py [repo_root]
Exit code 0 means valid, 1 means errors were found.
"""
import re
import sys
import unicodedata
from pathlib import Path

MAX_SKILL_LINES = 500
TOC_THRESHOLD = 300
MAX_DESCRIPTION = 1024
MIN_DESCRIPTION = 50
MAX_NAME = 64
ROUTER = "enginex"
TEXT_SUFFIXES = {".md", ".py", ".sh", ".txt", ".json", ".yml", ".yaml", ".toml", ""}

errors = []


def err(path, message):
    errors.append(f"{path}: {message}")


def parse_frontmatter(text):
    """Return (dict, body) or (None, text) when frontmatter is missing or malformed."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block = text[4:end]
    body = text[end + 4:]
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.startswith(" "):
            continue
        if ":" not in line:
            return None, text
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data, body


def check_english_only(root):
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "dist" in path.parts:
            continue
        if path.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            err(path.relative_to(root), "file is not valid UTF-8 text")
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch in line:
                if ch.isalpha() and not unicodedata.name(ch, "").startswith("LATIN"):
                    err(path.relative_to(root),
                        f"line {lineno}: non-Latin letter {ch!r} (repository must be English only)")
                    break


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SKILL_REF_RE = re.compile(r"`(enginex[a-z0-9-]*)`")
TEMPLATE_REF_RE = re.compile(r"`((?:\.\./)*(?:enginex/)?templates/[A-Za-z0-9._-]+\.md)`")
SKILL_TABLE_RE = re.compile(r"^\|\s*`(enginex[a-z0-9-]*)`\s*\|", re.M)
YAML_LEADING = "!&*[]{}|>@`%#\"'?"


def check_frontmatter_safety(rel, field, value):
    """Reject values that break a plain YAML scalar in a strict parser."""
    if "\n" in value:
        err(rel, f"{field} must stay on one line")
        return
    if value != value.strip():
        err(rel, f"{field} has leading or trailing whitespace")
    if "\t" in value:
        err(rel, f"{field} contains a tab")
    if ": " in value:
        err(rel, f"{field} contains ': ' which breaks an unquoted YAML scalar; use ' - ' or quote it")
    if " #" in value:
        err(rel, f"{field} contains ' #' which YAML treats as a comment")
    if value[:1] in YAML_LEADING:
        err(rel, f"{field} starts with a YAML indicator character")


def check_links(root, md_path):
    text = md_path.read_text(encoding="utf-8")
    for target in LINK_RE.findall(text):
        if re.match(r"^[a-z]+://", target) or target.startswith(("#", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (md_path.parent / clean).resolve().exists():
            err(md_path.relative_to(root), f"broken link: {target}")


def check_template_refs(root, md_path, text):
    """Template references must resolve and must ship inside skills/."""
    for target in TEMPLATE_REF_RE.findall(text):
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            err(md_path.relative_to(root), f"broken template reference: {target}")
        elif "skills" not in resolved.relative_to(root).parts:
            err(md_path.relative_to(root),
                f"template reference escapes the installed skills tree: {target}")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        print(f"error: {skills_dir} not found")
        return 1

    skill_names = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    descriptions = {}
    if ROUTER not in skill_names:
        err("skills", f"router skill '{ROUTER}' is missing")

    for name in skill_names:
        skill_dir = skills_dir / name
        skill_md = skill_dir / "SKILL.md"
        rel = skill_md.relative_to(root)
        if not skill_md.is_file():
            err(skill_dir.relative_to(root), "missing SKILL.md")
            continue

        text = skill_md.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        if meta is None:
            err(rel, "missing or malformed frontmatter")
            continue

        if meta.get("name") != name:
            err(rel, f"frontmatter name {meta.get('name')!r} does not match directory {name!r}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > MAX_NAME:
            err(rel, "name must be lowercase letters, digits, hyphens, at most 64 characters")
        desc = meta.get("description", "")
        if not desc:
            err(rel, "missing description")
        elif len(desc) > MAX_DESCRIPTION:
            err(rel, f"description is {len(desc)} characters (max {MAX_DESCRIPTION})")
        elif len(desc) < MIN_DESCRIPTION:
            err(rel, "description is too short to support skill selection")
        check_frontmatter_safety(rel, "description", desc)
        check_frontmatter_safety(rel, "name", meta.get("name", ""))
        descriptions[name] = desc
        extra = set(meta) - {"name", "description", "license", "compatibility", "metadata"}
        if extra:
            err(rel, f"unexpected frontmatter keys: {sorted(extra)}")

        line_count = len(text.splitlines())
        if line_count > MAX_SKILL_LINES:
            err(rel, f"{line_count} lines (max {MAX_SKILL_LINES}); move detail into references/")

        check_links(root, skill_md)
        check_template_refs(root, skill_md, text)

        for ref in SKILL_REF_RE.findall(text):
            if ref not in skill_names:
                err(rel, f"references unknown skill `{ref}`")

        ref_dir = skill_dir / "references"
        if ref_dir.is_dir():
            ref_files = sorted(ref_dir.rglob("*.md"))
            if not ref_files:
                err(ref_dir.relative_to(root), "empty references/ directory")
            for ref_file in ref_files:
                ref_rel = ref_file.relative_to(root)
                linked = ref_file.relative_to(skill_dir).as_posix()
                if f"]({linked}" not in text:
                    err(ref_rel, "not linked from its SKILL.md")
                ref_text = ref_file.read_text(encoding="utf-8")
                if len(ref_text.splitlines()) > TOC_THRESHOLD and "## Contents" not in ref_text:
                    err(ref_rel, f"over {TOC_THRESHOLD} lines without a '## Contents' section")
                check_links(root, ref_file)
                check_template_refs(root, ref_file, ref_text)
                for ref in SKILL_REF_RE.findall(ref_text):
                    if ref not in skill_names:
                        err(ref_rel, f"references unknown skill `{ref}`")

    router_md = skills_dir / ROUTER / "SKILL.md"
    if router_md.is_file():
        router_text = router_md.read_text(encoding="utf-8")
        for name in skill_names:
            if name != ROUTER and f"`{name}`" not in router_text:
                err(router_md.relative_to(root), f"router does not mention skill `{name}`")

    skill_map = skills_dir / ROUTER / "references" / "skill-map.md"
    if skill_map.is_file():
        map_text = skill_map.read_text(encoding="utf-8")
        for name in skill_names:
            if name != ROUTER and f"`{name}`" not in map_text:
                err(skill_map.relative_to(root), f"skill-map does not cover skill `{name}`")

    readme = root / "README.md"
    if readme.is_file():
        listed = set(SKILL_TABLE_RE.findall(readme.read_text(encoding="utf-8")))
        missing = sorted(set(skill_names) - listed)
        phantom = sorted(listed - set(skill_names))
        if missing:
            err("README.md", f"skill table is missing: {', '.join(missing)}")
        if phantom:
            err("README.md", f"skill table lists unknown skills: {', '.join(phantom)}")

    for name, desc in descriptions.items():
        for other, other_desc in descriptions.items():
            if name < other and desc and desc == other_desc:
                err(f"skills/{name}/SKILL.md", f"description duplicates `{other}`, which breaks skill selection")

    for md in [p for p in root.glob("*.md")] + list((root / "examples").glob("*.md")):
        check_links(root, md)

    check_english_only(root)

    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for item in errors:
            print(f"  - {item}")
        return 1
    print(f"OK: {len(skill_names)} skills validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
