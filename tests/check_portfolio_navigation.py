"""Run with python3 tests/check_portfolio_navigation.py from any directory."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("/", "/about/", "/projects/", "/benchmarks/", "/research/",
         "/research/evaluation-note/", "/contact/", "/publications/")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.current = {}, [], []

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if "id" in props:
            assert props["id"] not in self.ids, props["id"]
            self.ids[props["id"]] = props
        if tag == "a" and "href" in props:
            self.links.append(props["href"])
            if "aria-current" in props:
                self.current.append((props["href"], props["aria-current"]))


def check(route):
    page = Page()
    page.feed((ROOT / route.strip("/") / "index.html").read_text(encoding="utf8"))
    assert "#main-content" in page.links, route
    assert page.ids["main-content"].get("tabindex") == "-1", route
    current = {"/": ("#top", "page"),
               "/research/evaluation-note/": ("/research/", "location")}
    assert page.current == [current.get(route, (route, "page"))], (route, page.current)
    for href in page.links:
        link = urlsplit(urljoin(route, href))
        if link.scheme or link.netloc:
            continue
        if link.fragment and link.path == route:
            assert link.fragment in page.ids, (route, href)
        target = ROOT / link.path.lstrip("/")
        if link.path.endswith("/"):
            target /= "index.html"
        assert target.is_file(), (route, href)


if __name__ == "__main__":
    for route in PAGES:
        check(route)
    print(f"Verified skip links, current location and internal links on {len(PAGES)} pages.")
