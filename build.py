"""Builds the site with smartgen-docs, in one theme and with our own links. Fails on a missing page or a broken link."""

import json
import re
import shutil
import sys
from pathlib import Path

from jinja2 import FunctionLoader
from smartgen_docs.core import Builder

SITE = Path("site")

# Our pages start with their own heading, so the theme's second one is removed and ours gets its size.
# Long pages must not wait for an animation before they can be read.
STYLE = """<style>
:root { --api-primary: #15803D; }
:root[data-theme="dark"] { --api-primary: #4ADE80; }
.api-content > * { opacity: 1; transform: none; }
.api-content h1 { font-size: var(--api-fs-2xl); line-height: 1.2; margin: 0 0 var(--api-sp-5); }
.api-search-results { padding: var(--api-sp-2); }
.api-search-results a { display: block; padding: var(--api-sp-2) var(--api-sp-3); }
.api-content table { display: block; overflow-x: auto; }
</style>
</head>"""

# The theme switcher, and the parts of the theme that are about smartgen-docs itself. Each must be found exactly once,
# so an update of the tool cannot bring them back unseen.
REPLACEMENTS = [
    (r"</head>", STYLE),
    (r'<a href="https://github\.com/bayeziddev/smartGenDocs"( target="_blank" rel="noopener" class="api-icon-btn)', r'<a href="{{ config.repo_url }}"\1'),
    (r'<h1 class="api-title">.*?</h1>', ""),
    (r'<a href="\{\{ config\.site_url \}\}">(\{\{ config\.site_author \}\})</a> &middot; Built with SmartGen Docs &middot; <a href="https://github\.com/bayeziddev/smartGenDocs"[^>]*>GitHub</a>',
     r'<a href="{{ config.app_url }}">\1</a>. Built with <a href="https://pypi.org/project/smartgen-docs/">SmartGen Docs</a>.'),
    (r'\{% include "partials/style_switcher\.html" %\}\s*\{% include "partials/style_switcher_script\.html" %\}', '<script src="{{ url_for("static", "js/search.js") }}"></script>'),
]


def adapted(builder: Builder):
    package = builder.env.loader

    def load(name: str) -> str:
        source, _, _ = package.get_source(builder.env, name)
        if name == "base.html":
            for pattern, new in REPLACEMENTS:
                source, count = re.subn(pattern, new, source, flags=re.S)
                if count != 1:
                    sys.exit(f"The theme changed: found {count} times: {pattern}")
        return source

    return FunctionLoader(load)


def add_search(builder: Builder) -> None:
    pages = []
    for _, path in builder.page_sequence:
        text = Path("docs", path).read_text(encoding="utf-8")
        title = text.splitlines()[0].removeprefix("# ")
        pages.append({"title": title, "path": path.replace(".md", ".html"), "text": " ".join(text.lower().split())})
    (SITE / "static" / "search.json").write_text(json.dumps(pages, ensure_ascii=False), encoding="utf-8")
    scripts = SITE / "static" / "apiplay" / "js"
    scripts.mkdir(exist_ok=True)
    shutil.copy("search.js", scripts / "search.js")


def problems(builder: Builder) -> list[str]:
    found = [f"Missing page: docs/{path}" for _, path in builder.page_sequence if not Path("docs", path).exists()]
    listed = {path for _, path in builder.page_sequence}
    found += [f"Not in the menu: {p}" for p in Path("docs").rglob("*.md") if p.relative_to("docs").as_posix() not in listed]
    for page in SITE.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        if "style-switcher" in html:
            found.append(f"{page}: the theme switcher is back")
        for link in re.findall(r'(?:href|src)="([^"]*)"', re.sub(r"<script>.*?</script>", "", html, flags=re.S)):
            if re.match(r"[a-z]+:|//", link):
                continue
            path, _, anchor = link.partition("#")
            target = (page.parent / path).resolve() if path else page
            if not target.is_file():
                found.append(f"{page}: broken link {link}")
            elif anchor and f'id="{anchor}"' not in target.read_text(encoding="utf-8"):
                found.append(f"{page}: no heading for {link}")
    return found


def main() -> None:
    builder = Builder("smartgen.yml", str(SITE))
    builder.env.loader = adapted(builder)
    builder.build()
    add_search(builder)
    found = problems(builder)
    if found:
        sys.exit("\n".join(found))
    print(f"Built {len(builder.page_sequence)} pages in {SITE}/")


if __name__ == "__main__":
    main()
