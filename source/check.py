"""Local consistency checks. This does not contact Vercel or any recipients."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re

root = Path(__file__).resolve().parents[1]
config = json.loads((root / "vercel.json").read_text(encoding="utf-8"))
site = root / config["outputDirectory"]
assert site == root / "public"
assert config["framework"] is None
assert config["trailingSlash"] is True

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.refs, self.ids, self.controls, self.h1 = [], [], [], 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()
        assert self.h1 == 1 and len(set(self.ids)) == len(self.ids), path
        assert set(self.controls) <= set(self.ids), path

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if "id" in a:
            self.ids.append(a["id"])
        if "aria-controls" in a:
            self.controls.append(a["aria-controls"])
        for key in ("href", "src", "action"):
            if key in a:
                self.refs.append(a[key])

def check_target(ref, path):
    u = urlsplit(ref)
    if u.scheme or u.netloc:
        assert u.scheme in ("https", "mailto", "sms", "tel"), ref
        return 0
    assert not u.path or u.path.startswith("/"), (path, ref)
    dest = site / u.path.lstrip("/") if u.path else path
    if dest.is_dir():
        dest /= "index.html"
    assert dest.is_file(), (path, ref)
    if u.fragment:
        assert u.fragment in pages[dest].ids, (path, ref)
    return 1

pages = {f: Page(f) for f in site.rglob("*.html")}
assert (site / "index.html") in pages
assert (site / "404.html") in pages
count = sum(check_target(ref, f) for f, p in pages.items() for ref in p.refs)
for ref in re.findall(r"""url\(['"]?([^'")]+)""", (site / "style.css").read_text(encoding="utf-8")):
    check_target(ref, site / "style.css")
index, _ = json.JSONDecoder().raw_decode((site / "data.js").read_text(encoding="utf-8").split("=", 1)[1])
for ref, title, desc in index:
    check_target(ref, site / "index.html")
old = set()
for rule in config["redirects"]:
    assert rule["source"] not in old
    assert not (site / rule["source"].strip("/")).exists()
    old.add(rule["source"])
    check_target(rule["destination"], site / "index.html")
print(f"Passed {len(pages)-1} pages plus 404, {count} internal page references, {len(index)} search entries and {len(old)} redirect targets.")
