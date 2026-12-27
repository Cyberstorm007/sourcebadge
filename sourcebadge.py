# Cyberstorm007 | github.com/Cyberstorm007
"""Read-only audit of attribution comments in source files."""
import argparse
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path

PREFIX = {suffix: "#" for suffix in ".py .sh .rb .yaml .yml .ps1 .toml".split()}
PREFIX.update({suffix: "//" for suffix in ".js .ts .tsx .jsx .java .go .rs .c .h .cpp .cs .swift".split()})
PREFIX.update({".html": "<!--", ".css": "/*", ".sql": "--"})
SKIP = {".git", "node_modules", ".venv", "venv", "dist", "vendor", "build", "__pycache__"}


def audit(root, mark, exclude=()):
    root = Path(root)
    if not root.is_dir() or not mark.strip() or "\n" in mark:
        raise ValueError("provide a directory and a single-line mark")
    report = {"checked": 0, "missing": [], "unreadable": []}

    def onerror(exc):
        report["unreadable"].append(str(Path(exc.filename).relative_to(root)))

    for base, dirs, files in os.walk(root, onerror=onerror):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for filename in sorted(files):
            file = Path(base) / filename
            prefix = PREFIX.get(file.suffix.lower())
            if not prefix or file.is_symlink() or not file.is_file():
                continue
            name = file.relative_to(root).as_posix()
            if any(fnmatchcase(name, pattern) for pattern in exclude):
                continue
            report["checked"] += 1
            try:
                with file.open("rb") as stream:
                    lines = stream.read(8192).decode("utf-8-sig", errors="replace").splitlines()[:5]
            except OSError:
                report["unreadable"].append(name)
                continue
            end = {"<!--": " -->", "/*": " */"}.get(prefix, "")
            expected = f"{prefix} {mark}{end}"
            if not any(line.strip() == expected for line in lines):
                report["missing"].append(name)
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", nargs="?", default=".")
    cli.add_argument("--mark", default="Cyberstorm007 | github.com/Cyberstorm007")
    cli.add_argument("--exclude", action="append", default=[], metavar="GLOB")
    args = cli.parse_args()
    try:
        result = audit(args.directory, args.mark, args.exclude)
    except ValueError as error:
        cli.error(str(error))
    print(json.dumps(result, indent=2))
    if not result["checked"] or result["unreadable"]:
        raise SystemExit(2)
    raise SystemExit(int(bool(result["missing"])))
