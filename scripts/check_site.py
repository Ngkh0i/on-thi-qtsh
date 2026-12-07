from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.references = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.anchors.add(values["id"])
        if tag == "a" and values.get("name"):
            self.anchors.add(values["name"])
        for attribute in ("href", "src", "poster", "xlink:href"):
            if values.get(attribute):
                self.references.append((self.getpos()[0], values[attribute]))


def tracked_files(root):
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    return {name.decode("utf-8") for name in raw.split(b"\0") if name}


def check_reference(source, link, files, pages):
    parts = urlsplit(link)
    if parts.scheme or parts.netloc:
        return None
    path = unquote(parts.path)
    if path.startswith("/"):
        return "use a relative path for the GitHub Pages project URL"
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), path)) if path else source
    if target not in files:
        target = posixpath.join(target, "index.html")
    if target not in files:
        return "target file does not exist (including exact letter case)"
    if target not in pages or not parts.fragment:
        return None
    fragment = unquote(parts.fragment)
    if fragment in pages[target].anchors or is_javascript_route(target, fragment, pages):
        return None
    return "target anchor does not exist"


def is_javascript_route(target, fragment, pages):
    # The study desk interprets these fragments at runtime in index.html.
    if target != "index.html":
        return False
    if fragment in {"bat-dau", "chuong", "kien-thuc-nen", "ly-thuyet", "hai-diem", "tra-dang", "on-lai"}:
        return True
    match = re.fullmatch(
        r"([NK]\d+)(?:/(?:bai|bien-the|tu-kiem|on|kien-thuc-nen|ly-thuyet|hai-diem)(?:/[\w-]+){0,2})?",
        fragment,
    )
    if not match:
        return False
    chapter = match[1]
    notebook = pages.get("qtsh2.html" if chapter.startswith("N") else "qtsh3.html")
    return notebook is not None and chapter in notebook.anchors


def main():
    root = Path(__file__).resolve().parents[1]
    files = tracked_files(root)
    pages = {}
    css_sources = {}
    if "index.html" not in files:
        raise SystemExit("Missing tracked index.html")
    for name in sorted(files):
        path = root / name
        if path.suffix == ".html":
            page = Page()
            page.feed(path.read_text(encoding="utf-8-sig"))
            pages[name] = page
        elif path.suffix == ".css":
            css_sources[name] = [
                (line_no, match.group(1))
                for line_no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1)
                for match in re.finditer(r"""@import\s+(?:url\(\s*)?["']([^"']+)["']""", line)
            ]
        elif path.suffix == ".pdf":
            with path.open("rb") as file:
                if file.read(5) != b"%PDF-":
                    raise SystemExit(f"{name}: expected a PDF file")
    sources = {**{name: page.references for name, page in pages.items()}, **css_sources}
    errors = Counter()
    for name, refs in sources.items():
        for line, link in refs:
            error = check_reference(name, link, files, pages)
            if error:
                errors[(name, line, link, error)] += 1
    for name, line, link, error in sorted(errors):
        print(f"{name}:{line}: {link}: {error}")
    print(f"{len(pages)} HTML pages, {sum(len(refs) for refs in sources.values())} references, {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
