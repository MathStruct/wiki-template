"""Smoke-test the rendered reader routes, including nested notes and fragments."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).parent.resolve() / "public"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.html = path.read_text()
        self.feed(self.html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])


pages = {p: Page(p) for p in root.rglob("*.html")}
errors = []
for path, page in pages.items():
    if "Templates" in path.parts or "katex-error" in page.html or "tikz-error" in page.html:
        errors.append(str(path))
    if path.name == "404.html":
        continue
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        dest = next((p for p in (target, Path(str(target) + ".html"), target / "index.html") if p in pages), None)
        if dest is None:
            if not target.is_file():
                errors.append(f"{path.name}: missing {link}")
        elif url.fragment and unquote(url.fragment) not in pages[dest].ids:
            errors.append(f"{path.name}: bad anchor {link}")

assert "Functor#definition" in pages[root / "index.html"].html
assert "reading-guide" in pages[root / "Functor.html"].html
assert "https://mathstruct.org/wiki-template/Functor" in (root / "sitemap.xml").read_text()
if errors:
    raise SystemExit("\n".join(errors))

# Contract for the migrated article. Keep these checks with its coverage ledger.
functor = pages[root / "Functor.html"]
assert {"definition", "examples", "properties", "implementations", "sources"} <= functor.ids
for marker in ("tikz-light", "tikz-dark", "#exercise-340", "#exercise-343"):
    assert marker in functor.html, marker
code = pages[root / "Examples/Functors-in-code.html"].html
for language in ("Julia", "Lean", "Haskell"):
    assert f">{language}</button>" in code, language
assert code.count('class="tab-panel') == 3
assert not (root / "Templates").exists()
print(f"Checked {len(pages)} rendered pages and the Functor migration")
