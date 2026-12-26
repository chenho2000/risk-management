"""Verify the public bundle with only the Python standard library."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from collections import Counter
import re

site = Path(__file__).resolve().parents[1] / "docs"


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.classes = Counter()
        self.questions = set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if "id" in fields:
            assert fields["id"] not in self.ids, fields["id"]
            self.ids.add(fields["id"])
        if "data-n" in fields:
            self.questions.add(fields["data-n"])
        self.classes.update(fields.get("class", "").split())
        for name in ("href", "src"):
            if fields.get(name):
                self.links.append(fields[name])


pages = {path: Document(path) for path in site.rglob("*.html")}
for path, page in pages.items():
    for link in page.links:
        uri = urlsplit(link)
        if uri.scheme:
            assert uri.scheme == "https", link
            continue
        target = (path.parent / unquote(uri.path)).resolve() if uri.path else path
        assert site in target.parents and target.is_file(), (path, link)
        if uri.fragment and target in pages and target.name != "book.html":
            assert unquote(uri.fragment) in pages[target].ids, (path, link)
        if target.name == "book.html":
            assert re.fullmatch(r"page=\d+", uri.fragment), link
for path in site.rglob("*"):
    assert not path.is_symlink(), path
    assert path.name not in {"source-preview", ".env", ".DS_Store"}, path
    assert path.suffix.lower() not in {".zip", ".webp"}, path
    if path.suffix.lower() == ".pdf":
        assert path.name in {"Hull-RMFI-6e-24weeks.pdf", "Hull-RMFI-6e-solutions.pdf",
                             "Table of Contents.pdf", "What's New in the 6th Edition.pdf"}, path
    if path.suffix in {".html", ".md", ".js", ".css", ".py"}:
        assert not re.search(r"file://|/Users/|source-preview/|data:image/", path.read_text()), path
dashboard = pages[site / "index.html"]
reader = pages[site / "solutions/index.html"]
review = pages[site / "solutions/audit.html"]
assert dashboard.classes["week"] == 24
assert len(reader.questions) == 481 and reader.questions == review.questions
assert len(list((site / "materials").glob("*.pptx"))) == 30
print(f"Verified 24 weeks, 481 solutions, 30 decks and {sum(len(p.links) for p in pages.values())} references.")

# Verify the archived teaching files independently of the web links.
import csv
import hashlib

with (site / "materials/manifest.csv").open(encoding="utf-8-sig") as stream:
    entries = list(csv.reader(stream))[1:]
    assert len(entries) == 50
    for _, name, size, digest in entries:
        file = site / name
        assert file.stat().st_size == int(size), file
        assert hashlib.sha256(file.read_bytes()).hexdigest() == digest.lower(), file
print("Verified the 50 archived teaching files against their SHA-256 checksums.")
