# PostGhuri Docs

The developer documentation of [PostGhuri](https://postghuri.connectwithbayezid.it.com), published at
https://docs.connectwithbayezid.it.com. Built with [smartgen-docs](https://pypi.org/project/smartgen-docs/), in one theme.

```
pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory site
```

| Path | Does |
|---|---|
| `docs/` | The pages, in Markdown |
| `smartgen.yml` | Name, address and menu. A new page must be added here |
| `build.py` | Builds the site in the API Playground theme, removes the theme switcher, adds the search, and stops on missing pages and broken links. Always build with this, not with `smartgen-docs` directly |
| `search.js` | The search box |
| `.github/workflows/site.yml` | Checks every pull request and publishes `main` to GitHub Pages |

## Publishing, once

1. In this repository: Settings, Pages, Source: **GitHub Actions**.
2. In Cloudflare DNS for `connectwithbayezid.it.com`: a `CNAME` record named `docs` that points to `bayeziddev.github.io`, set to **DNS only**.
3. In Settings, Pages: custom domain `docs.connectwithbayezid.it.com`, then turn on **Enforce HTTPS** when GitHub allows it.

## Rules

- This repository is public. No keys, tokens, Page IDs or customer data.
- Write only what works, and say plainly what does not work yet.
- When PostGhuri changes, change these pages in the same week.
