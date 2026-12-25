"""Offline release tests. All fixtures and temporary trees stay under release/."""

from functools import partial
from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
import json
import os
from pathlib import Path
import stat
from tempfile import TemporaryDirectory
from threading import Thread
from types import SimpleNamespace
import unittest
from uuid import UUID
from zipfile import ZIP_STORED, ZipFile

if __package__:
    from . import stage
    from .validate import check_content, check_links, check_text
else:
    import stage
    from validate import check_content, check_links, check_text


def notebook(**changes):
    code = dict(cell_type="code", source=["use_azure = False"], metadata={},
                execution_count=None, outputs=[])
    code.update(changes)
    return json.dumps(dict(nbformat=4, nbformat_minor=5, metadata={}, cells=[code])).encode()


def deck(text="Synthetic title"):
    # A tiny package of XML parts exercises the scanner, not PowerPoint rendering.
    return stage.archive({
        "ppt/presentation.xml": b"<presentation/>",
        "ppt/slides/slide1.xml": b"<slide/>",
        "ppt/notesSlides/notesSlide1.xml": f"<notes><t>{text}</t></notes>".encode(),
    })


def unpack(data):
    with ZipFile(BytesIO(data)) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class StagingTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(prefix=".test-", dir=stage.ROOT / "release")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "release/out"
        self.put(stage.CORE | stage.MAINTAINER)
        (self.root / "index.html").write_bytes(b'<header><nav><a href="#hub">Playlists</a><a href="#guide">Setup</a></nav></header><script src="hub.js"></script>')
        (self.root / "README.md").write_bytes(
            (stage.PLAN_LINK + " · [Source register](SOURCES.md)").encode()
        )

    def put(self, names):
        for name in names:
            path = self.root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            if name.endswith(".ipynb"):
                path.write_bytes(notebook())
            elif name.endswith(".pptx"):
                path.write_bytes(deck())
            else:
                path.write_bytes(b"fixture\n")

    def test_preview_ignores_unlisted_files_and_reports_all_gaps(self):
        extra = {".env", ".agents/private.md", ".vscode/settings.json", "outputs/example.jsonl",
                 "markets/private.py", "live/receipt.md", "slides/draft.pptx",
                 "notebooks/01-executed.ipynb", "runbooks/private.md", "tracks/other.js"}
        self.put(extra)
        self.assertEqual(stage.stage(self.root), sorted(stage.FINAL))
        repo = unpack((self.out / "repo.zip").read_bytes())
        self.assertEqual(set(repo), stage.CORE | stage.MAINTAINER)
        self.assertIn(stage.GUIDE_LINK.encode(), repo["README.md"])
        self.assertNotIn(stage.PLAN_LINK.encode(), repo["README.md"])
        self.assertIn(b"Downloads", (self.out / "site/index.html").read_bytes())
        self.assertNotIn(b".ipynb", (self.out / "site/downloads.html").read_bytes())
        self.assertNotIn(b"Downloads", repo["index.html"])
        with self.assertRaisesRegex(ValueError, "Required files missing"):
            stage.stage(self.root, final=True)

    def test_preview_includes_only_named_available_assets(self):
        present = {"notebooks/02-security.ipynb", "slides/01-economics.pptx",
                   "markets/local.py", "live/assess.py", "runbooks/03-quality.md"}
        self.put(present)
        self.assertEqual(stage.stage(self.root), sorted(stage.FINAL - present))
        self.assertEqual(set(unpack((self.out / "site/workshops.zip").read_bytes())),
                         stage.CORE | present)
        page = (self.out / "site/downloads.html").read_text(encoding="utf-8")
        self.assertIn("02-security.ipynb", page)
        self.assertNotIn("01-economics.ipynb", page)

    def test_complete_fixture_rebuilds_and_serves_below_a_project_path(self):
        self.put(stage.FINAL)
        self.assertEqual(stage.stage(self.root, final=True), [])
        site = self.out / "site"
        repo = self.out / "repo"
        package = (self.out / "repo.zip").read_bytes()
        self.assertEqual(unpack(package), stage.sources(repo, True))
        self.assertEqual(stage.archive(stage.sources(repo, True)), package)
        members = unpack((site / "workshops.zip").read_bytes())
        self.assertEqual(set(members), stage.CORE | stage.FINAL)
        self.assertNotIn(stage.GUIDE_LINK.encode(), members["README.md"])
        self.assertIn("recovery.md", members)
        for path in stage.MAINTAINER:
            self.assertFalse((site / path).exists())
        page = (site / "downloads.html").read_text(encoding="utf-8")
        self.assertNotIn("Preview only", page)
        self.assertIn('<a href="index.html#hub">Playlists</a>', page)
        self.assertIn('<a href="index.html#guide">Setup</a>', page)
        self.assertIn('<a href="downloads.html" aria-current="page">Downloads</a>', page)
        for path in stage.NOTEBOOKS | stage.DECKS | stage.RUNBOOKS | {"workshops.zip"}:
            self.assertIn(f'href="{path}" download', page)
        handler = partial(QuietHandler, directory=str(self.out))
        with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.03})
            thread.start()
            try:
                for path in ("", "downloads.html", "hub.js", "tracks/quality.js", "recovery.md",
                             "decision.md", "workshops.zip", "notebooks/01-economics.ipynb"):
                    conn = HTTPConnection(*server.server_address, timeout=5)
                    try:
                        conn.request("GET", "/site/" + path)
                        response = conn.getresponse()
                        self.assertEqual(response.status, 200, path)
                        self.assertEqual(response.read(), (site / (path or "index.html")).read_bytes())
                    finally:
                        conn.close()
            finally:
                server.shutdown()
                thread.join()

    def test_each_release_group_is_required_even_with_recovery(self):
        self.put(stage.FINAL)
        for name in ("markets/build_notebooks.py", "live/test_assess.py", "notebooks/05-foundry.ipynb",
                     "notebooks/04-local.ipynb", "notebooks/44-evaluation-sdk.ipynb", "runbooks/03-quality.md", "slides/02-security.pptx"):
            with self.subTest(name=name):
                (self.root / name).unlink()
                with self.assertRaisesRegex(ValueError, name):
                    stage.sources(self.root, True)
                self.put({name})

    def test_rebuild_drops_stale_files_and_protects_local_changes(self):
        name = "notebooks/01-economics.ipynb"
        self.put({name})
        stage.stage(self.root)
        (self.root / name).unlink()
        stage.stage(self.root)
        self.assertFalse((self.out / "site" / name).exists())
        keep = self.out / "site/manual.txt"
        keep.write_bytes(b"preserve")
        with self.assertRaisesRegex(ValueError, "Local changes"):
            stage.stage(self.root)
        self.assertEqual(keep.read_bytes(), b"preserve")

    def test_unmanaged_output_is_protected(self):
        self.out.mkdir()
        with self.assertRaisesRegex(ValueError, "unmanaged"):
            stage.stage(self.root)

    def test_linked_inputs_are_refused(self):
        self.assertTrue(stage.linked(SimpleNamespace(
            st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)))
        self.assertTrue(stage.linked(SimpleNamespace(st_mode=stat.S_IFLNK)))
        (self.root / "live").mkdir()
        os.link(self.root / "README.md", self.root / "live/README.md")
        with self.assertRaisesRegex(ValueError, "unlinked"):
            stage.stage(self.root)

    def test_real_tree_rebuilds_from_public_sources_only(self):
        source = stage.sources(stage.ROOT, False)
        original = stage.packages(source, False)
        for name, data in source.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.assertEqual(stage.packages(stage.sources(self.root, False), False), original)

    def test_field_guide_links_in_all_packages(self):
        source = stage.sources(stage.ROOT, False)
        for omit in (set(), {'notebooks/36-collateral-desk.ipynb'}):
            tree = stage.packages({k: v for k, v in source.items() if k not in omit}, False)
            site = {k[5:]: v for k, v in tree.items() if k.startswith('site/')}
            for files in (site, unpack(tree['repo.zip']), unpack(site['workshops.zip'])):
                self.assertEqual(files['guidance.js'], source['guidance.js'])
                self.assertIn(b'src="guidance.js"', files['index.html'])
                self.assertIn('SOURCES.md', files)
                self.assertEqual(files['NAVIGATOR.md'], source['NAVIGATOR.md'])
                self.assertIn(b'src="portfolio.js"', files['index.html'])
                for path in stage.ADVANCED & files.keys():
                    if path[10:12] in ('06','07','10','11','19','27','30','34'):
                        cells = json.loads(files[path])['cells']
                        extension = next(i for i, cell in enumerate(cells) if cell['cell_type'] == 'markdown'
                                         and ''.join(cell['source']).startswith('## Extension'))
                        self.assertTrue(any(c['cell_type'] == 'code' for c in cells[extension+1:]), path)
                self.assertEqual(files['guide-data.js'], stage.guide_data(files['README.md']))
                guide = files['README.md'].split(b'## Technical field guide', 1)[1]
                for name in stage.ADVANCED:
                    self.assertEqual(b'](' + name.encode() + b')' in guide, name in files, name)

    def test_real_core_without_optional_packages(self):
        repo = stage.sources(stage.ROOT, False)
        core = {name: data for name, data in repo.items() if name not in stage.FINAL}
        for supplied in (set(), {"notebooks/02-security.ipynb"}):
            preview = stage.packages({**core, **{k: notebook() for k in supplied}}, False)
            files = unpack(preview["repo.zip"])
            self.assertNotIn(b"](markets/README.md)", files["README.md"])
            self.assertNotIn(b"](notebooks/01-economics.ipynb)", files["README.md"])
            if b"function notebooks(" in files["hub.js"]:
                self.assertIn(b"not in this preview", files["hub.js"])
            self.assertEqual(set(files) & stage.FINAL, supplied)
            rebuilt = stage.packages(files, False)
            self.assertEqual(set(rebuilt), set(preview))
            self.assertFalse([key for key in preview if rebuilt[key] != preview[key]])


class InputTests(unittest.TestCase):
    def test_archive_metadata_and_order_are_fixed(self):
        first = stage.archive({"two": b"second", "one": b"first"})
        self.assertEqual(first, stage.archive({"one": b"first", "two": b"second"}))
        with ZipFile(BytesIO(first)) as bundle:
            self.assertEqual(bundle.namelist(), ["one", "two"])
            for entry in bundle.infolist():
                self.assertEqual(entry.compress_type, ZIP_STORED)
                self.assertEqual(entry.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(entry.external_attr >> 16, 0o100644)

    def test_test_literals_are_narrowly_scoped(self):
        host = "'https://' + 'example." + "openai.azure.com/openai/v1/'"
        zero = "'id " + str(UUID(int=0)) + "'"
        check_text("live/test_assess.py", host)
        for path, value in (("live/test_assess.py", host.replace("example", "lab-internal")),
                            ("live/README.md", host), ("markets/test_notebooks.py", zero)):
            with self.assertRaisesRegex(ValueError, "private data"):
                check_text(path, value)

    def test_private_values_do_not_appear_in_errors(self):
        for value in ("Z" + ":/" + "Users/person/work", "/" + "home/person/data",
                      "api_key=" + "x" * 22, "someone" + "@example.test"):
            with self.assertRaises(ValueError) as error:
                check_text("README.md", value)
            self.assertNotIn(value, str(error.exception))

    def test_clean_notebooks_only(self):
        for change in (dict(outputs=[{"text": "saved"}]), dict(execution_count=1),
                       dict(metadata={"execution": {}}), dict(attachments={"x": "encoded"}),
                       dict(source=["Z" + ":/" + "Users/private"]), dict(source=[])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_content("notebooks/01-economics.ipynb", notebook(**change))

    def test_json_newline_is_not_a_drive_path(self):
        path = 'notebooks/43-text-similarity.ipynb'
        check_content(path, notebook(source=['for term in x:' + chr(10), '    print(term)']))
        with self.assertRaises(ValueError):
            check_content(path, notebook(metadata={'location': 'C:' + chr(92) + 'notes'}))

    def test_slide_notes_are_screened(self):
        with self.assertRaisesRegex(ValueError, "private data"):
            check_content("slides/02-security.pptx", deck("Z" + ":/" + "Users/private"))
        with self.assertRaisesRegex(ValueError, "presentation"):
            check_content("slides/02-security.pptx", b"not a presentation")

    def test_download_name_does_not_require_a_packaged_source(self):
        check_links({'capstone.js': b"a.href=url; a.download = 'brief.md'"})
        with self.assertRaises(ValueError):
            check_links({'capstone.js': b"a.href='missing.md'; a.download='brief.md'"})

    def test_absolute_escaping_and_wrong_case_links_fail(self):
        for target in ("/hub.js", "//example.test/hub.js", "../hub.js",
                       "%2e%2e/hub.js", "Hub.js", "missing.js"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                check_links({"index.html": f'<script src="{target}"></script>'.encode(),
                             "hub.js": b""})
        for name, content in (("README.md", b"[worksheet](missing.md)"),
                              ("hub.css", b"url(/missing.png)"),
                              ("hub.js", b"link(main, 'worksheet', 'missing.md')")):
            with self.assertRaises(ValueError):
                check_links({name: content})


if __name__ == "__main__":
    unittest.main()

