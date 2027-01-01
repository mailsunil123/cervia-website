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
| `server.js`, `package.json` | Express server for GoDaddy Node.js Hosting (serves `public/`, handles the contact form) |
| `src/server/email.js` | GoDaddy email gateway helper |
| `content/knowledge-base/` | Knowledge base articles (one Markdown file each) and `topics.yaml` |
| `public/knowledge-base/` | Generated knowledge base pages (don't edit by hand) |
| `tools/build_kb.py`, `tools/kb_assets/` | Knowledge base builder, styles and search script |
| `tools/build_site.py` | Rebuilds `index.html` from `design/Main.dc.html` |

## Deploying

The site is plain HTML — no build step needed to host it.

**GoDaddy Node.js Hosting:** connect this repository with Git sync (or upload a zip without `node_modules`). The platform runs `npm install`, `npm run build`, then `npm start`; `server.js` serves the `public/` folder.

**GoDaddy cPanel / any static host:** upload the contents of `public/` to `public_html`.

## Contact form

The form (`public/contact.js`) posts to `/api/contact` (`src/server/contact.js`), which validates the message and sends it through GoDaddy Node.js Hosting's built-in email gateway (`src/server/email.js`, GoDaddy's helper). Emails are sent from `umu71zvgjf@airoapp.ai` (the app's platform address); replies go straight to the visitor (Reply-To).

**Why not a cervia.ai sender:** the Microsoft 365 mailbox has *Reject Direct Send* enabled, so it refuses mail with a cervia.ai sender coming from GoDaddy's servers (`550 5.7.68 TenantInboundAttribution`). The gateway's default sender is on cervia.ai once the domain is attached, which is why messages were accepted by the gateway but never arrived. The form also works without JavaScript.

- Set the secret `CONTACT_FORM_RECIPIENT_EMAIL` in the Airo app (e.g. `support@cervia.ai`).
- `POST https://www.cervia.ai/api/test-email` sends a test to support@cervia.ai (3 per hour) and returns its messageId.
- `https://cervia.ai/api/contact/status` shows `{"recipientConfigured": true}` when that secret is set (it never shows the address).
- Each sent message logs `contact.sent` with the gateway's `messageId`; failures log `contact.send_failed` with the reason. Give a messageId to GoDaddy support to trace a message that didn't arrive.

**Required setting:** in the Node.js Hosting app, add the environment variable
`CONTACT_FORM_RECIPIENT_EMAIL` = `support@cervia.ai`. Without it the form shows an error and asks visitors to email support@cervia.ai directly.

Spam protection: a hidden honeypot field and a limit of 5 messages per visitor per 10 minutes.

## Rebuilding after a design change

```bash
python3 tools/build_site.py design/Main.dc.html public
```

## Knowledge base

Topics are listed in `content/knowledge-base/topics.yaml`; each article is a Markdown file in its topic's folder. The builder makes a home page (topics + search), a page per topic and a page per article, plus `search-index.json` and `public/sitemap.xml`:

```bash
pip install markdown pyyaml
python3 tools/build_kb.py
```

See [content/knowledge-base/README.md](content/knowledge-base/README.md) for how to add articles and topics.

## AI opportunity finder

Page: `/ai-opportunity-finder/` (built by `tools/build_kb.py`). API: `POST /api/opportunity` in
`src/server/opportunity.js`. It reads `data/use-cases.json`, which the knowledge base build writes
from every AI use-case article's `finder:` block (see `content/knowledge-base/README.md`).

It answers in three ways: up to 3 of our use cases with rough numbers worked out in code; a new AI idea
(no numbers, emailed to support@cervia.ai for review) when nothing fits; and, for software or technology
requests that aren't AI use cases (a test framework, an app, a cloud move), a recommended approach tied to
one of our services from `data/services.json`, which `tools/build_site.py` writes from the home page list.

Settings in Airo (Settings → environment variables / secrets):

| Name | Needed | What it does |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes, for AI suggestions | Without it the finder still works, matching the visitor's chosen areas and keywords |
| `ANTHROPIC_MODEL` | No | Defaults to `claude-haiku-5-5` |
| `FINDER_DAILY_CAP` | No | Requests a day for the whole site, default 200 |

Check a deployment: `GET /api/opportunity/status` returns `{ aiConfigured, useCases }`.

The page is live: "Ask Cervia" in the top menu links to it, and it's in the sitemap. To hide it again,
set `FINDER_LIVE = False` in `tools/build_kb.py` (adds `noindex`, drops it from the sitemap) and remove
the "Ask Cervia" links from `design/Main.dc.html` and `page()` in `tools/build_kb.py`.

## Build order

Run the knowledge base build first, then the home page, so the home page picks up the latest
guides (`data/latest-articles.json`) and the services list for the finder (`data/services.json`):

```
python3 tools/build_kb.py
python3 tools/build_site.py design/Main.dc.html public
```
