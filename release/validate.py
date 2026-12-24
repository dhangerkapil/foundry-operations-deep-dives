"""Offline checks for release inputs and project-relative destinations."""

from html.parser import HTMLParser
from io import BytesIO
import json
import re
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile


# Screen the contents of named files as well as their paths. Never print matching values.
PRIVATE = re.compile(
    r"\b[a-z]:[\\/]|file:[/\\]|(?<![\w/])/(?:users|home|root|private|tmp|mnt|workspace)/(?=[\w.-])"
    r"|(?:^|[\s'\"(])\\\\[\w.-]+\\|\.agents[/\\]coord\b|\bagentbus\b"
    r"|\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b"
    r"|\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b|\.onmicrosoft\.com\b"
    r"|\b[\w-]+\.(?:services\.ai|openai|cognitiveservices|models\.ai)\.azure\.com\b"
    r"|\b(?:gh[pousr]_|github_pat_|sk-)[\w-]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|\bbearer\s+[\w.=-]{16,}|[?&]sig=[\w%+/=-]{8,}"
    r"|(?:api[_-]?key|client[_-]?secret|accountkey|password)['\"]?\s*[:=]\s*['\"]?[\w+/=-]{8,}",
    re.IGNORECASE | re.MULTILINE,
)


def check_text(name, text):
    # Only the exact mocked transport expression, never a wildcard host exemption.
    if name == "live/test_assess.py":
        text = text.replace("'https://' + 'example." + "openai.azure.com/openai/v1/'", "")
    if "\x00" in text or PRIVATE.search(text):
        raise ValueError(f"Check for private data or binary content in {name}")


def notebook(name, text):
    doc = json.loads(text)
    if not (isinstance(doc, dict) and doc.get("nbformat") == 4
            and isinstance(doc.get("cells"), list) and isinstance(doc.get("metadata"), dict)
            and "widgets" not in doc["metadata"]):
        raise ValueError(f"Invalid or executed notebook: {name}")
    code = False
    for cell in doc["cells"]:
        if not isinstance(cell, dict) or cell.get("cell_type") not in ("code", "markdown", "raw"):
            raise ValueError(f"Invalid cell in {name}")
        src = cell.get("source")
        if not isinstance(src, (list, str)) or not all(isinstance(line, str) for line in src):
            raise ValueError(f"Invalid cell source in {name}")
        check_text(name, "".join(src))
        if ("attachments" in cell or not isinstance(cell.get("metadata"), dict)
                or "execution" in cell["metadata"]
                or cell.get("outputs", []) != [] or cell.get("execution_count") is not None):
            raise ValueError(f"Clear notebook execution state and attachments: {name}")
        if cell["cell_type"] == "code":
            if "outputs" not in cell or "execution_count" not in cell:
                raise ValueError(f"Invalid code cell in {name}")
            code |= bool("".join(src).strip())
    if not code:
        raise ValueError(f"No runnable cells in {name}")


def presentation(name, data):
    """Inspect PowerPoint text, speaker notes, properties and relationship targets."""
    try:
        with ZipFile(BytesIO(data)) as deck:
            members = deck.namelist()
            if "ppt/presentation.xml" not in members or "ppt/slides/slide1.xml" not in members:
                raise ValueError(f"Incomplete presentation: {name}")
            for part in members:
                if part.startswith("ppt/embeddings/") or part.lower().endswith(".bin"):
                    raise ValueError(f"Embedded object in {name}")
                if not part.endswith((".xml", ".rels")):
                    continue
                xml = ElementTree.fromstring(deck.read(part))
                if part.endswith(".rels"):
                    for rel in xml:
                        target = rel.get("Target", "")
                        check_text(name, unquote(target))
                        if rel.get("TargetMode") == "External" and not target.startswith("https://"):
                            raise ValueError(f"Non-HTTPS external link in {name}")
                elif part.startswith("docProps/"):
                    check_text(name, "\n".join(xml.itertext()))
                else:
                    check_text(name, "".join(t.text or "" for t in xml.iterfind(".//{*}t")))
    except (BadZipFile, ElementTree.ParseError, RuntimeError) as exc:
        raise ValueError(f"Unreadable presentation: {name}") from exc


def check_content(name, data):
    if name.endswith(".pptx"):
        presentation(name, data)
        return
    text = data.decode("utf-8-sig")
    if not text.strip() and not name.endswith("/__init__.py"):
        raise ValueError(f"Empty input: {name}")
    if name.endswith(".ipynb"):
        # JSON-escaped line breaks after `if n:` are not Windows drive paths.
        check_text(name, re.sub(r"(?<!\\)\\[nr]", "\n", text))
        notebook(name, text)
    else:
        check_text(name, text)


PREFIX = "https://pages.invalid/project/edition/"


def check_target(files, source, target, *, external=False):
    """Resolve as a browser would at a nested Pages URL, on a case-sensitive server."""
    dest = unquote(target.strip())
    url = urlsplit(dest)
    if external and url.scheme == "https" and url.hostname and not url.username:
        return
    resolved = urljoin(PREFIX + source, dest)
    path = urlsplit(resolved).path.removeprefix(urlsplit(PREFIX).path)
    if (not dest or url.scheme or url.netloc or dest.startswith("/") or "\\" in dest
            or not resolved.startswith(PREFIX) or path not in files):
        raise ValueError(f"Invalid or missing relative link in {source}: {target}")


class References(HTMLParser):
    def __init__(self, files, name):
        super().__init__()
        self.files = files
        self.name = name

    def handle_starttag(self, tag, attrs):
        if tag == "base":
            raise ValueError(f"Do not override the project URL in {self.name}")
        for key, value in attrs:
            if key in ("href", "src", "poster", "action"):
                check_target(self.files, self.name, value or "", external=tag == "a")


def check_links(files):
    for name, data in files.items():
        if name.endswith(".html"):
            parser = References(files, name)
            parser.feed(data.decode("utf-8"))
            parser.close()
        elif name.endswith(".md"):
            for path in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)", data.decode("utf-8")):
                check_target(files, name, path, external=True)
        elif name.endswith(".js"):
            # The browser resolves literal worksheet paths against the hub document.
            literal = r"""['"]([^'"\s]+?\.(?:md|html|json|ipynb|pptx|zip))['"]"""
            script = data.decode("utf-8")
            for match in re.finditer(literal, script, re.I):
                # An anchor's download attribute names the saved file, not a source URL.
                if re.search(r"\.download\s*=\s*$", script[:match.start()]):
                    continue
                check_target(files, "index.html", match[1])
        elif name.endswith(".css"):
            for path in re.findall(r"""url\(['"]?([^'")]+)""", data.decode("utf-8"), re.I):
                check_target(files, name, path)
