"""Builds the site with smartgen-docs, in one theme and with our own links. Fails on a missing page or a broken link."""

import re
import sys
from pathlib import Path

from jinja2 import FunctionLoader
from smartgen_docs.core import Builder

SITE = Path("site")

# The dark modes need lighter colours, so the palette in smartgen.yml is not enough.
COLORS = """<style>
:root, :root[data-theme="sepia"] { --color-primary: #0B5C5E; --color-primary-light: #DDEFEE; --color-primary-hover: #083F41; --color-accent: #B93812; --bg-active: #DDEFEE; --border-active: #0B5C5E; --text-active: #0B5C5E; }
:root[data-theme="dark"], :root[data-theme="contrast"] { --color-primary: #7FD6CF; --color-primary-light: #123B3C; --color-primary-hover: #A8E8E2; --color-accent: #F2A541; --bg-active: #123B3C; --border-active: #7FD6CF; --text-active: #A8E8E2; }
.markdown-body table { display: block; overflow-x: auto; }
</style>
</head>"""

# Parts of the theme that are about smartgen-docs itself. Each must be found, so an update of the tool cannot bring them back unseen.
REPLACEMENTS = [
    (r"</head>", COLORS),
    (r'\s*<span class="badge">v2</span>', ""),
    (r'<a href="\{\{ config\.site_url \}\}" target="_blank" rel="noopener">Visit Smartgen</a>', '<a href="{{ config.app_url }}">Open PostGhuri</a>'),
    (r'<a href="https://github\.com/bayeziddev/smartGenDocs"( target="_blank" rel="noopener" class="icon-btn)', r'<a href="{{ config.repo_url }}"\1'),
    (r'<a href="\{\{ url_for\(\'page\', \'community/sponsor\.html\'\) \}\}" class="sponsor-btn">.*?</a>', ""),
    (r'<a href="\{\{ config\.site_url \}\}">(\{\{ config\.site_author \}\})</a> &middot; Built with SmartGen Docs &middot;\s*<a href="https://github\.com/bayeziddev/smartGenDocs"[^>]*>GitHub</a> &middot;.*?</a>',
     r'<a href="{{ config.app_url }}">\1</a>. Built with <a href="https://pypi.org/project/smartgen-docs/">SmartGen Docs</a>.'),
    (r'\{% include "partials/style_switcher\.html" %\}\s*\{% include "partials/style_switcher_script\.html" %\}', ""),
]


def adapted(builder: Builder):
    package = builder.env.loader

    def load(name: str) -> str:
        source, _, _ = package.get_source(builder.env, name)
        if name == "base_premium.html":
            for pattern, new in REPLACEMENTS:
                source, count = re.subn(pattern, new, source, flags=re.S)
                if count != 1:
                    sys.exit(f"The theme changed: found {count} times: {pattern}")
        return source

    return FunctionLoader(load)


def problems(builder: Builder) -> list[str]:
    found = [f"Missing page: docs/{path}" for _, path in builder.page_sequence if not Path("docs", path).exists()]
    listed = {path for _, path in builder.page_sequence}
    found += [f"Not in the menu: {p}" for p in Path("docs").rglob("*.md") if p.relative_to("docs").as_posix() not in listed]
    for page in SITE.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        for link in re.findall(r'(?:href|src)="([^"]*)"', html.split("<script>\n        // ===")[0]):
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
    found = problems(builder)
    if found:
        sys.exit("\n".join(found))
    print(f"Built {len(builder.page_sequence)} pages in {SITE}/")


if __name__ == "__main__":
    main()
