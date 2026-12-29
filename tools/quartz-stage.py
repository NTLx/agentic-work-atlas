"""Stage tracked public Wiki content without modifying the source tree."""
import argparse
import shutil
import subprocess
from pathlib import Path

PUBLIC_SECTIONS = {"entities", "topics", "comparisons", "sources", "outputs", "research"}

def allowed(path):
    parts = path.parts
    if any(p.startswith(".") for p in parts) or path.name == "lint-report.md":
        return False
    if path == Path("index.md"):
        return True
    if len(parts) >= 3 and parts[0] == "wiki" and parts[1] in PUBLIC_SECTIONS:
        return "research-logs" not in parts and path.suffix.lower() == ".md"
    return False

def stage(root, destination):
    root, destination = root.resolve(), destination.resolve()
    if destination == root or root in destination.parents or destination in root.parents:
        raise ValueError("Staging directory must be outside the source repository")
    destination.mkdir(parents=True, exist_ok=False)
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    for name in paths:
        if not name:
            continue
        relative = Path(name)
        if not allowed(relative):
            continue
        source = root / relative
        if source.is_symlink() or source.resolve() != source or not source.is_file():
            raise ValueError(f"Invalid public source: {relative}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    if not (destination / "index.md").is_file():
        raise ValueError("Missing public index")
    # Keep Git history accessible for created/modified date resolution without
    # copying any additional knowledge files into the published content stage.
    gitdir = subprocess.check_output(
        ["git", "rev-parse", "--absolute-git-dir"], cwd=root, text=True
    ).strip()
    (destination / ".git").write_text(f"gitdir: {gitdir}\n", encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    stage(Path(__file__).resolve().parents[1], args.destination)
