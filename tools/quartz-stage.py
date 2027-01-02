"""Stage tracked public Wiki content without modifying the source tree."""
import argparse
import re
import shutil
import subprocess
from pathlib import Path

PUBLIC_SECTIONS = {"entities", "topics", "comparisons", "sources", "outputs", "research"}
WIKILINK = re.compile(r"(?<!!)\[\[([^\]\n]+)\]\]")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+).*?\1")

def allowed(path):
    parts = path.parts
    if any(p.startswith(".") for p in parts) or path.name == "lint-report.md":
        return False
    if path == Path("index.md"):
        return True
    if len(parts) >= 3 and parts[0] == "wiki" and parts[1] in PUBLIC_SECTIONS:
        return "research-logs" not in parts and path.suffix.lower() == ".md"
    return False


def rewrite_excluded_research_links(content, hidden_targets):
    """Render links to unpublished research logs as readable text in the public stage."""
    if not hidden_targets:
        return content

    output = []
    fence = None
    for line in content.splitlines(keepends=True):
        marker = FENCE.match(line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = (token[0], len(token))
            elif token[0] == fence[0] and len(token) >= fence[1]:
                fence = None
            output.append(line)
            continue
        if fence is not None:
            output.append(line)
            continue

        def as_text(match):
            target, _, label = match.group(1).partition("|")
            target = target.split("#", 1)[0].strip()
            name = Path(target).name
            stem = Path(name).stem if name.lower().endswith(".md") else name
            if stem not in hidden_targets:
                return match.group(0)
            return label.strip() if label else stem

        pieces = []
        cursor = 0
        for code in INLINE_CODE.finditer(line):
            pieces.append(WIKILINK.sub(as_text, line[cursor:code.start()]))
            pieces.append(code.group(0))
            cursor = code.end()
        pieces.append(WIKILINK.sub(as_text, line[cursor:]))
        output.append("".join(pieces))
    return "".join(output)


def stage(root, destination):
    root, destination = root.resolve(), destination.resolve()
    if destination == root or root in destination.parents or destination in root.parents:
        raise ValueError("Staging directory must be outside the source repository")
    destination.mkdir(parents=True, exist_ok=False)
    paths = [Path(name) for name in subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=root
    ).decode().split("\0") if name]
    hidden_log_stems = {
        path.stem for path in paths
        if "research-logs" in path.parts and path.suffix.lower() == ".md"
    }
    public_stems = {path.stem for path in paths if allowed(path)}
    hidden_targets = hidden_log_stems - public_stems
    for name in paths:
        relative = name
        if not allowed(relative):
            continue
        source = root / relative
        if source.is_symlink() or source.resolve() != source or not source.is_file():
            raise ValueError(f"Invalid public source: {relative}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if relative.suffix.lower() == ".md" and hidden_targets:
            content = source.read_text(encoding="utf-8")
            public_content = rewrite_excluded_research_links(content, hidden_targets)
            if public_content != content:
                target.write_text(public_content, encoding="utf-8")
    if not (destination / "index.md").is_file():
        raise ValueError("Missing public index")
    # Keep Git history accessible for created/modified date resolution without
    # copying additional knowledge files into the published content stage.
    gitdir = subprocess.check_output(
        ["git", "rev-parse", "--absolute-git-dir"], cwd=root, text=True
    ).strip()
    (destination / ".git").write_text(f"gitdir: {gitdir}\n", encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    stage(Path(__file__).resolve().parents[1], args.destination)
