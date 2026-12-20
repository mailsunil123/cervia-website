# Cervia website

Marketing site for **Cervia** — software development, AI & automation, and technical consulting.
Live at [cervia.ai](https://cervia.ai).

## What's here

| Path | What it is |
|---|---|
| `public/index.html` | The complete website (single static page) |
| `public/` icons: `favicon.ico`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Spark C logo icons |
| `public/site.webmanifest` | App/home-screen icon settings |
| `design/` | Source design files (home page and logo explorations) |
| `server.js`, `package.json` | Small Express server for GoDaddy Node.js Hosting |
| `tools/build_site.py` | Rebuilds `index.html` from `design/Main.dc.html` |

## Deploying

The site is plain HTML — no build step needed to host it.

**GoDaddy Node.js Hosting:** connect this repository with Git sync (or upload a zip without `node_modules`). The platform runs `npm install`, `npm run build`, then `npm start`; `server.js` serves the `public/` folder.

**GoDaddy cPanel / any static host:** upload the contents of `public/` to `public_html`.

## Contact form

The form opens the visitor's email app with a message to support@cervia.ai.

## Rebuilding after a design change

```bash
python3 tools/build_site.py design/Main.dc.html public
```
