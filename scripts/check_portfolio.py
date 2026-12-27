"""Offline checks of bilingual navigation, evidence assets and downloadable PDFs."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids, self.links, self.images = set(), [], []
        self.feed(file.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, f"Duplicate id: {a['id']}"
            self.ids.add(a["id"])
        if tag in ("a", "link", "script", "img"):
            self.links.extend(a[k] for k in ("href", "src") if k in a)
        if tag == "img":
            assert a.get("alt"), "Missing image description"
            self.images.append(a["src"])

pages = {p: Page(p) for p in (ROOT/"index.html", ROOT/"ko/index.html")}
for file, page in pages.items():
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        path = (file.parent / unquote(url.path)).resolve() if url.path else file
        if path.is_dir():
            path /= "index.html"
        assert path.is_file(), f"Missing link: {file.name}: {link}"
        if url.fragment:
            target = pages.get(path) or Page(path)
            assert url.fragment in target.ids, f"Missing target: {link}"
    assert len(page.images) == 6
    assert {"evidence", "internship-case", "timeline", "skill-evidence", "content"} <= page.ids
assert pages[ROOT/"index.html"].ids == pages[ROOT/"ko/index.html"].ids
for lang in ("ko", "en"):
    for kind in ("cv", "portfolio"):
        base = ROOT/"downloads"/f"seokjun-lee-{kind}-{lang}"
        assert base.with_suffix(".pdf").read_bytes().startswith(b"%PDF-")
        assert base.with_suffix(".html").is_file()
print("Bilingual IDs, local links, six images per page and four document pairs verified.")
