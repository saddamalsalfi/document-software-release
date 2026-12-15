"""Build or verify the portable skill ZIP or the standalone GitHub source ZIP."""

import argparse
import io
import sys
from pathlib import Path
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "document-software-release"
SOURCE = ROOT / "skills" / NAME
OUTPUT = ROOT / "dist" / (NAME + ".zip")
# Deliberate publication boundary. Review additions before distributing them.
FILES = (
    "LICENSE",
    "SKILL.md",
    "agents/openai.yaml",
    "assets/icon.svg",
    "references/project-documentation.md",
    "references/releases-and-upgrades.md",
)

# Only reviewed repository files belong in the GitHub handoff (not .git, .venv or dist).
REPO_FILES = (
    "server.py", "requirements.txt", "Dockerfile", ".dockerignore", "mcp.json", "glama.json",
    ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".claude-plugin/icon.png",
    "rules/document-software-release.mdc",
    ".github/workflows/check.yml", "tests/smoke_mcp.py", "tools/package_skill.py",
    ".gitattributes", ".gitignore", "LICENSE", "README.md", "README.ar.md",
)


def repo_payload(skill):
    data = {}
    for name in REPO_FILES:
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError("linked source: " + name)
        data[name] = path.read_bytes()
    data.update({"skills/" + name: content for name, content in skill.items()})
    return data


def payload():
    found = {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*") if p.is_file()}
    if found != set(FILES):
        raise ValueError("review skill file list: " + ", ".join(sorted(found ^ set(FILES))))
    data = {}
    for name in FILES:
        path = SOURCE / name
        if path.resolve() != path:
            raise ValueError("linked source: " + name)
        data[f"{NAME}/{name}"] = path.read_bytes()
    if data[f"{NAME}/LICENSE"] != (ROOT / "LICENSE").read_bytes():
        raise ValueError("skill and repository license files differ")
    return data


def verify(archive, expected):
    with ZipFile(archive) as z:
        names = z.namelist()
        if len(set(names)) != len(names):
            raise ValueError("duplicate ZIP entry")
        for name, content in expected.items():
            if name not in names:
                raise ValueError("missing " + name)
            if z.getinfo(name).file_size != len(content) or z.read(name) != content:
                raise ValueError("content differs: " + name)
        extra = set(names) - expected.keys()
        if extra:
            raise ValueError("unexpected entry: " + sorted(extra)[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", action="store_true", help="use the full GitHub source layout")
    parser.add_argument("--check", type=Path, metavar="ZIP", help="compare files, paths and contents; write nothing")
    args = parser.parse_args()
    expected = payload()
    output = OUTPUT
    if args.source:
        expected = repo_payload(expected)
        output = OUTPUT.with_name(NAME + "-source.zip")
    if args.check is None:
        buf = io.BytesIO()
        with ZipFile(buf, "w") as z:
            for name, content in expected.items():
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, content, compress_type=ZIP_DEFLATED)
        verify(buf, expected)
        output.parent.mkdir(exist_ok=True)
        output.write_bytes(buf.getvalue())
        print(f"Built dist/{output.name}")
    verify(args.check if args.check is not None else output, expected)
    kind = "repository" if args.source else "skill"
    print(f"OK: {len(expected)} {kind} files match source")


if __name__ == "__main__":
    try:
        main()
    except (OSError, BadZipFile, ValueError) as exc:
        sys.exit(f"FAIL: {exc}")
