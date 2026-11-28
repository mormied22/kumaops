"""Build an allowlisted source ZIP and checksums; never include local configs or logs."""

import argparse
import hashlib
from pathlib import Path
import tomllib
import zipfile


def source_files(root):
    names = [
        "pyproject.toml",
        "requirements.txt",
        "requirements-dev.txt",
        "README.md",
        "LICENSE",
        "MANIFEST.in",
        ".env.example",
        ".env.discord-test.example",
        ".gitignore",
        ".gitattributes",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "SUPPORT.md",
        "CODE_OF_CONDUCT.md",
        "ROADMAP.md",
        "examples/config.yaml",
        "examples/http.yaml",
        "examples/minimal.yaml",
    ]
    files = [root / name for name in names]
    for directory in ("src/kumaops", "tests", "docs", ".github", "tools"):
        files.extend(
            p
            for p in (root / directory).rglob("*")
            if p.is_file() and p.suffix in {".py", ".md", ".yaml", ".yml", ".cjs", ".svg"}
        )
    for path in files:
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Refusing linked or out-of-tree release content")
    return sorted(set(files))


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=root / "dist")
    args = parser.parse_args()
    output = args.output_dir
    version = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    wheel = output / f"kumaops-{version}-py3-none-any.whl"
    sdist = output / f"kumaops-{version}.tar.gz"
    archive = output / f"kumaops-{version}-source.zip"
    checksums = output / "SHA256SUMS.txt"
    expected = {wheel, sdist, archive, checksums}
    if not output.is_dir() or not all(p.is_file() for p in (wheel, sdist)):
        parser.error("Build this version's wheel and source distribution in --output-dir first")
    if set(output.iterdir()) - expected:
        parser.error("Use a release directory containing only artifacts for this version")
    files = source_files(root)
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as stream:
        for path in files:
            stream.write(path, Path("kumaops") / path.relative_to(root))
    with zipfile.ZipFile(archive) as stream:
        if stream.testzip() is not None or len(stream.namelist()) != len(files):
            raise ValueError("Archive integrity check failed")
    checksums.write_text(
        "".join(
            hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n"
            for p in sorted((wheel, sdist, archive))
        ),
        encoding="utf-8",
    )
    print(f"Packaged {len(files)} source files; wrote {checksums}")


if __name__ == "__main__":
    main()
