"""Stage explicitly named workshop files. No Git, network, credentials or installs."""

import argparse
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import posixpath
import re
import stat
from zipfile import ZIP_STORED, ZipFile, ZipInfo

if __package__:
    from .validate import check_content, check_links
else:
    from validate import check_content, check_links


ROOT = Path(__file__).resolve().parents[1]
TRACKS = ("economics", "security", "quality", "local")
LESSONS = tuple(f"{i:02}-{name}" for i, name in enumerate(TRACKS, 1))

# These lists are the boundary. Never walk the working tree or copy a directory.
HUB = {
    "index.html", "hub.css", "hub.js", "portfolio.js", "NAVIGATOR.md", "guidance.js", "guide-data.js", "pathways.js", "init.js", "board.js", "calibrate.js",
    "capstone.js", "panel.js", "portal.js", "scenarios.js",
    "README.md", "SOURCES.md", "decision.md", "recovery.md", "cases.json",
    *(f"tracks/{track}.js" for track in TRACKS),
}
CORE = HUB | {
    "build_board.py", "build_panel.py", "check_browser.py", "check_export.py",
    "evaluation_data.py", "test_evaluation_data.py", "test_panel.py", "verify.cjs",
    *(f"{track}.py" for track in TRACKS),
    *(f"test_{track}.py" for track in TRACKS),
}
MAINTAINER = {
    ".gitignore", ".github/workflows/ci.yml", ".github/workflows/pages.yml",
    "release/README.md", "release/check.py", "release/stage.py",
    "release/test_stage.py", "release/validate.py",
}
MARKETS = {
    "markets/__init__.py", "markets/README.md", "markets/cases.py",
    "markets/grader.py", "markets/build_notebooks.py", "markets/run_notebooks.py",
    "markets/test_cases.py", "markets/test_notebooks.py",
    *(f"markets/{track}.py" for track in TRACKS),
    *(f"markets/test_{track}.py" for track in TRACKS),
}
LIVE = {
    "live/README.md", "live/__init__.py", "live/requirements.txt",
    "live/assess.py", "live/test_assess.py",
}


def pathways():
    source = (ROOT / "pathways.js").read_text(encoding="utf-8")
    data = json.loads(source.removeprefix("const pathways = ").strip().removesuffix(";"))
    if len(data) != 39:
        raise ValueError("Incomplete notebook pathways")
    for i, (name, title, minutes) in enumerate(data, 6):
        if not re.fullmatch(rf"{i:02}-[a-z0-9-]+", name) or not title or not 0 < minutes <= 180:
            raise ValueError(f"Invalid notebook record {i}")
    return data


ADVANCED = {f"notebooks/{name}.ipynb" for name, _, _ in pathways()}
NOTEBOOKS = ADVANCED | {f"notebooks/{name}.ipynb" for name in (*LESSONS, "05-foundry")}
DECKS = {f"slides/{name}.pptx" for name in LESSONS}
RUNBOOKS = {f"runbooks/{name}.md" for name in LESSONS}
FINAL = MARKETS | LIVE | NOTEBOOKS | DECKS | RUNBOOKS

PLAN_LINK = "[Implementation and gates](IMPLEMENTATION.md)"
GUIDE_LINK = "[Release guide](release/README.md)"


def linked(info):
    """Junctions and other Windows reparse points must also be refused."""
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def read_source(root, name, entries):
    path = root
    for part in name.split("/"):
        parent, path = path, path / part
        try:
            info = path.lstat()
        except FileNotFoundError:
            return None
        if parent not in entries:
            entries[parent] = set(os.listdir(parent))
        if linked(info) or part not in entries[parent]:
            raise ValueError(f"Linked or incorrectly cased path: {name}")
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"Expected a regular, unlinked file: {name}")
    data = path.read_bytes()
    if name == "README.md":
        data = data.replace(PLAN_LINK.encode(), GUIDE_LINK.encode())
    check_content(name, data)
    return data


def guide_data(markdown):
    # Local file pages cannot fetch adjacent Markdown in all browsers.
    return b'const guideData = "' + b64encode(markdown) + b'";\n'


def sources(root, final):
    files, entries = {}, {}
    for name in sorted(CORE | MAINTAINER | FINAL):
        data = read_source(root, name, entries)
        if data is not None:
            files[name] = data
    required = CORE | MAINTAINER | (FINAL if final else set())
    missing = sorted(required - files.keys())
    if missing:
        raise ValueError("Required files missing:\n  " + "\n  ".join(missing))
    files["guide-data.js"] = guide_data(files["README.md"])
    return files


def archive(files):
    """Stable order, permissions and 1980 timestamp, with no surrounding directory."""
    output = BytesIO()
    with ZipFile(output, "w") as bundle:
        for name, data in sorted(files.items()):
            member = ZipInfo(name)
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            # Different zlib implementations can encode identical inputs differently.
            bundle.writestr(member, data, compress_type=ZIP_STORED)
    return output.getvalue()


def downloads(files, final, header):
    # All hrefs and labels below come from the fixed manifest.
    sections = []
    for name, title in zip(LESSONS, ("Economics", "Security", "Quality", "Local"), strict=True):
        links = []
        for path, label in (
            (f"notebooks/{name}.ipynb", "Notebook"),
            (f"slides/{name}.pptx", "Slides"),
            (f"runbooks/{name}.md", "Runbook"),
        ):
            if path in files:
                links.append(f'<a href="{path}" download>{title} {label.lower()}</a>')
        if links:
            sections.append(f'<section class="card"><h2>{title}</h2><div class="list">'
                            + "".join(links) + "</div></section>")
    for start, end, topic in ((6,10,"Economics"), (11,15,"Governance"), (16,20,"Local"),
                              (21,30,"Evaluation"), (31,35,"Operations"), (36,38,"Capstones"),
                              (39,44,"Foundry evaluation practice")):
        links = [f'<a href="{path}" download>{path[10:-6].replace("-", " ")}</a>'
                 for path in sorted(ADVANCED) if path in files and start <= int(path[10:12]) <= end]
        if links:
            sections.append(f'<section class="card"><h2>{topic} · Deep dive</h2><div class="list">'
                            + "".join(links) + "</div></section>")
    live = ""
    if "notebooks/05-foundry.ipynb" in files:
        live = """<h2>Optional Foundry exercise</h2>
<p>Live inference requires a configured service and separate authorization. Charges may apply.</p>
<a href="notebooks/05-foundry.ipynb" download>Download the Foundry notebook</a>"""
    preview = "" if final else '<p class="callout">Preview only. Some materials may still be in preparation.</p>'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self' file:; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
<title>Workshop downloads | Foundry Operations</title><link rel="stylesheet" href="hub.css"></head>
<body><a class="skip" href="#content">Skip to content</a>
{header}
<main id="content" tabindex="-1"><div class="tag">Financial services · Synthetic data</div>
<h1>Workshop downloads</h1>{preview}
<p>Start with the ZIP to get the source code and its companion files. Extract it,
open index.html and keep the folders together. The offline labs use Python 3.11 or later.</p>
<p><a class="action" href="workshops.zip" download>Download source and materials (ZIP)</a></p>
<p>Individual notebooks need the Python modules from the ZIP. Save each in its notebooks folder.</p>
<div class="grid">{"".join(sections)}</div>{live}
</main><footer><a href="index.html">Return to the workshop hub</a></footer></body></html>
""".encode()


def preview_links(repo):
    """Keep known future files as plain text in a partial preview only."""
    missing = FINAL - repo.keys()
    if not missing:
        return repo
    result = repo.copy()
    for name, data in repo.items():
        if not name.endswith(".md"):
            continue

        def available(match):
            label, target = match.groups()
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
            return label + " (not in this preview)" if path in missing else match[0]

        text = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", available, data.decode("utf-8"))
        result[name] = text.encode()

    # The hub builds notebook URLs at runtime. The copied link helper can render
    # a plain label for absent files while retaining all other navigation.
    hub = result["hub.js"]
    if missing & NOTEBOOKS and b"function notebooks(" in hub:
        start = b"function link(parent, title, dest, cls) {"
        if hub.count(start) != 1:
            raise ValueError("Update the partial preview for the new notebook link helper")
        present = json.dumps(sorted(NOTEBOOKS & repo.keys())).encode()
        guard = (b"\n  if (dest.startsWith('notebooks/') && !" + present
                 + b".includes(dest)) return el(parent,'span',title+' (not in this preview)');")
        # A staged preview can itself be used to build a smaller preview.
        marker = b"\n  if (dest.startsWith('notebooks/') && !"
        if marker in hub:
            prefix, tail = hub.split(marker, 1)
            suffix = b".includes(dest)) return el(parent,'span',title+' (not in this preview)');"
            hub = prefix + tail.split(suffix, 1)[1]
        result["hub.js"] = hub.replace(start, start + guard)
    return result


def packages(repo, final):
    if not final:
        repo = preview_links(repo)
        repo["guide-data.js"] = guide_data(repo["README.md"])
    student = {name: data for name, data in repo.items() if name not in MAINTAINER}
    student["README.md"] = student["README.md"].replace((GUIDE_LINK + " · ").encode(), b"")
    student["guide-data.js"] = guide_data(student["README.md"])
    # Keep the original offline hub inside both ZIPs. Only Pages gets the download menu.
    site = {name: student[name] for name in (HUB | FINAL) & student.keys()}
    if site["index.html"].count(b"</nav>") != 1:
        raise ValueError("Expected one navigation menu in index.html")
    site["index.html"] = site["index.html"].replace(
        b"</nav>", b'<a href="downloads.html">Downloads</a></nav>'
    )
    header = re.search(r"<header>.*?</header>", site["index.html"].decode(), re.S)
    if not header:
        raise ValueError("Expected the workshop header in index.html")
    # Downloads is a separate document; fragment links must reopen the hub.
    navigation = header[0].replace('href="#', 'href="index.html#').replace(
        'href="downloads.html"', 'href="downloads.html" aria-current="page"'
    )
    site["downloads.html"] = downloads(student, final, navigation)
    site["workshops.zip"] = archive(student)
    for tree in (repo, student, site):
        check_links(tree)
    return {
        **{f"repo/{name}": data for name, data in repo.items()},
        **{f"site/{name}": data for name, data in site.items()},
        "repo.zip": archive(repo),
    }


def verify_disposable(folder):
    """Refuse to replace another directory or a build with local edits."""
    if linked(folder.lstat()) or folder.resolve() != folder:
        raise ValueError("Unsafe output directory")
    found = {}
    for base, directories, names in os.walk(folder):
        for item in directories + names:
            path = Path(base, item)
            info = path.lstat()
            if (linked(info) or not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode))
                    or (stat.S_ISREG(info.st_mode) and info.st_nlink != 1)):
                raise ValueError("Unsafe entry in release/out")
            if item in names:
                found[path.relative_to(folder).as_posix()] = sha256(path.read_bytes()).hexdigest()
    if ".manifest" not in found:
        raise ValueError("Refusing to replace an unmanaged release/out")
    del found[".manifest"]
    if found != json.loads((folder / ".manifest").read_bytes()):
        raise ValueError("Local changes in release/out. Preserve them before rebuilding.")
    return found


def stage(root, final=False):
    root = root.resolve()
    repo = sources(root, final)
    output = packages(repo, final)
    target = root / "release" / "out"
    prior = {}
    if os.path.lexists(target):
        prior = verify_disposable(target)
    else:
        target.mkdir()
    # Directory renames can fail on Windows while a browser or IDE has a handle.
    # All checks run in memory first. Touch only verified generated files, receipt last.
    receipt = {name: sha256(data).hexdigest() for name, data in output.items()}
    for name in prior.keys() - output.keys():
        (target / name).unlink()
    for directory in sorted({(target / name).parent for name in output}):
        directory.mkdir(parents=True, exist_ok=True)
    for name, data in output.items():
        if prior.get(name) != receipt[name]:
            (target / name).write_bytes(data)
    (target / ".manifest").write_text(json.dumps(receipt, sort_keys=True), encoding="utf-8")
    return sorted(FINAL - repo.keys())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--final", action="store_true", help="Require all delivery files.")
    args = parser.parse_args()
    try:
        missing = stage(ROOT, args.final)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Staging failed: {exc}\n")
    print("Final" if args.final else "Preview", "staged in release/out/{repo,repo.zip,site}")
    if missing:
        print("Missing from this preview:\n  " + "\n  ".join(missing))
    return missing


if __name__ == "__main__":
    main()

