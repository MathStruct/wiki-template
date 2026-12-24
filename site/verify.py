"""Smoke-test the rendered reader routes, including nested notes and fragments."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

root = Path(__file__).parent.resolve() / "public"
base = "/wiki-template/"  # the path in baseUrl; links within the site begin with it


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
        place = unquote(url.path)
        if place.startswith("/") and not (place + "/").startswith(base):
            continue  # another site of the domain
        target = (root / place[len(base):] if place.startswith("/") else path.parent / place).resolve() if place else path
        dest = next((p for p in (target, Path(str(target) + ".html"), target / "index.html") if p in pages), None)
        if dest is None:
            if not target.is_file():
                errors.append(f"{path.name}: missing {link}")
        elif url.fragment and unquote(url.fragment) not in pages[dest].ids:
            errors.append(f"{path.name}: bad anchor {link}")

# Use actual filenames, including spaces, rather than the slugs in the addresses.
vault = root.parent.parent / "wiki"
prefix = "https://github.com/MathStruct/wiki-template/blob/main/wiki/"
for note in vault.rglob("*.md"):
    rel = note.relative_to(vault)
    if rel.parts[0] in ("Templates", ".obsidian", ".trash", "private"):
        continue
    source = prefix + quote(rel.as_posix())
    if rel.name == "index.md":
        continue  # the front page has no line of its own about the note
    matches = [page for page in pages.values() if source in page.links]
    if len(matches) != 1:
        errors.append(f"{note}: expected a unique source link")
        continue
    if rel.parts[0] == "Planned":
        continue
    meta, body = note.read_text().split("---", 2)[1:]
    if "kind: concept" in meta or "kind: result" in meta:
        first = "Definition" if "kind: concept" in meta else "Statement"
        assert body.strip().startswith("## " + first + "\n"), note
        if first == "Definition":
            assert body.index("## Properties") < body.index("## Intuition"), note
        assert "#intuition" in matches[0].links, note

assert "Functor#definition" in pages[root / "index.html"].html
assert 'class="shortcuts"' in pages[root / "Functor.html"].html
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
