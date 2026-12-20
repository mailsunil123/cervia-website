# Cervia website

Marketing site for **Cervia** — software development, AI & automation, and technical consulting.
Live at [cervia.ai](https://cervia.ai).

## What's here

| Path | What it is |
|---|---|
| `index.html` | The complete website (single static page) |
| `favicon.ico`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Spark C logo icons |
| `site.webmanifest` | App/home-screen icon settings |
| `design/` | Source design files (home page and logo explorations) |
| `tools/build_site.py` | Rebuilds `index.html` from `design/Main.dc.html` |

## Deploying

The site is plain HTML — no build step needed to host it.

**GoDaddy cPanel:** upload every file in the repository root (not `design/` or `tools/`) to `public_html`.

## Contact form

The form opens the visitor's email app with a message to support@cervia.ai.

## Rebuilding after a design change

```bash
python3 tools/build_site.py design/Main.dc.html .
```
