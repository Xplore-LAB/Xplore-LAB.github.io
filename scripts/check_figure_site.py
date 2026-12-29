#!/usr/bin/env python3
"""Check the rendered gallery after Jekyll builds the site.

Run: python3 scripts/check_figure_site.py [path/to/_site]
Uses only the standard library. Run the two builders with --check to also
verify the separate reference and Matplotlib archives against their masters.
"""

import argparse
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from zipfile import ZipFile

PAGES = ("/figures/", "/pipeline/", "/palettes/", "/palettes/guide/")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = set()
        self.cards = set()
        self.sources = {}
        self.start = None
        self.card = self.code = None
        self.depth = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        ident = a.get("id")
        if ident:
            if ident in self.ids:
                raise ValueError(f"{self.path}: duplicate id {ident}")
            self.ids.add(ident)
        if "data-start" in a:
            self.start = a["data-start"]
        if tag == "details" and "fig-card" in a.get("class", "").split():
            if not (ident and a.get("data-name") and a.get("data-topic")):
                raise ValueError(f"{self.path}: incomplete reader metadata for {ident}")
            self.cards.add(ident)
            self.card = ident
        if tag == "details" and self.card:
            self.depth += 1
        if tag == "img" and ("alt" not in a or not a.get("src")):
            raise ValueError(f"{self.path}: image without src/alt")
        for attr in ("src", "href"):
            target = a.get(attr, "")
            if target.startswith(("#", "/")) and not target.startswith("//"):
                self.links.add(target)
        if tag == "a" and "download" in a and a["href"].endswith(".py") and self.card:
            self.sources[self.card] = [a["href"], ""]
        if tag == "code" and self.card in self.sources:
            self.code = self.card

    def handle_data(self, data):
        if self.code:
            self.sources[self.code][1] += data

    def handle_endtag(self, tag):
        if tag == "code":
            self.code = None
        if tag == "details" and self.card:
            self.depth -= 1
            if self.depth == 0:
                self.card = None


def check(root):
    def local(url_path):
        path = (root / unquote(url_path).lstrip("/")).resolve()
        path.relative_to(root)
        if path.is_dir():
            path /= "index.html"
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing or empty file for {url_path}")
        return path

    @lru_cache(maxsize=None)
    def page(url_path):
        return Page(local(url_path))

    urls = set()
    for route in PAGES:
        doc = page(route)
        if route in PAGES[:2] and doc.start not in doc.cards:
            raise ValueError(f"{route}: invalid opening example {doc.start}")
        for target in sorted(doc.links):
            url = urlsplit(urljoin(route, target))
            local(url.path)
            if url.fragment and unquote(url.fragment) not in page(url.path).ids:
                raise ValueError(f"{route}: missing anchor {target}")
            urls.add(url.geturl())
    examples = page("/figures/").sources
    # The six-figure generator is a group download, not a displayed snippet.
    rendered = {key: pair for key, pair in examples.items() if pair[1].strip()}
    with ZipFile(local("/downloads/figures-templates/matplotlib-examples.zip")) as bundle:
        scripts = {name for name in bundle.namelist() if name.endswith(".py")}
        if not scripts or scripts != {Path(url).name for url, _ in rendered.values()}:
            raise ValueError("The gallery and template archive list different scripts")
        for key, (url, code) in rendered.items():
            script = local(url).read_bytes()
            if bundle.read(Path(url).name) != script or script.decode().strip() != code.strip():
                raise ValueError(f"{key}: the displayed code differs from its download")
    with ZipFile(local("/downloads/figures-advanced/editable-figures.zip")) as bundle:
        for name in bundle.namelist():
            if bundle.read(name) != local(name).read_bytes():
                raise ValueError(f"Stale asset in advanced archive: {name}")
    print(f"{len(PAGES)} pages, {len(urls)} unique local links, "
          f"{len(rendered)} matching code samples and both figure archives verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("_site"))
    check(parser.parse_args().site.resolve())
