"""Check or install the local Cosmos Pilot skill without overwriting another copy."""
import argparse
import json
import os
from pathlib import Path
import shutil
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "cosmos-pilot"


def validate(skill: Path) -> None:
    """Read the two path lists in the bundled manifest's block-list format."""
    required = {"SKILL.md", "manifest.yaml", "references/workflow-contract.json", "test-prompts.json"}
    lists = {"always_load": set(), "required_paths": set()}
    section = None
    for line in (skill / "manifest.yaml").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            section = line.split(":", 1)[0]
        elif section in lists and line.strip().startswith("- "):
            lists[section].add(line.strip()[2:].strip())
    for name, entries in lists.items():
        if not entries:
            raise ValueError(f"Invalid or missing manifest list: {name}")
        required.update(entries)
    for item in sorted(required):
        resource = (skill / item).resolve()
        if not resource.is_relative_to(skill.resolve()) or not resource.is_file():
            raise ValueError(f"Missing or invalid resource: {item}")
        if resource.suffix == ".json":
            json.loads(resource.read_text(encoding="utf-8"))
    if any(path.is_symlink() for path in skill.rglob("*")):
        raise ValueError("Unexpected symlink in the skill directory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills"
    parser.add_argument("--target", type=Path, default=default, help="Parent skills directory")
    parser.add_argument("--check", action="store_true", help="Check the bundled files only")
    args = parser.parse_args()
    try:
        validate(SOURCE)
        if args.check:
            print("Skill resources verified.")
            return
        root = args.target.expanduser().resolve()
        dest = root / SOURCE.name
        if dest.is_symlink() or dest.exists():
            raise FileExistsError(f"Already exists: {dest}. Back up that copy or choose another --target.")
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            staged = Path(tmp) / SOURCE.name
            shutil.copytree(SOURCE, staged, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            validate(staged)
            staged.rename(dest)
        print(f"Installed {dest}")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
