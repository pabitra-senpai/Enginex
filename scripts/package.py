#!/usr/bin/env python3
"""Package each Enginex skill as a .skill archive (a zip with the skill folder at its root).

Usage: python3 scripts/package.py [repo_root] [output_dir]
Output defaults to <repo_root>/dist. Run scripts/validate.py first.
"""
import sys
import zipfile
from pathlib import Path


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    out = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / "dist"
    skills_dir = root / "skills"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        if not (skill_dir / "SKILL.md").is_file():
            continue
        archive = out / f"{skill_dir.name}.skill"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for file in sorted(skill_dir.rglob("*")):
                if file.is_file() and "__pycache__" not in file.parts:
                    zf.write(file, file.relative_to(skills_dir).as_posix())
        count += 1
        print(f"packaged {archive.name}")
    print(f"{count} skill archives written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
