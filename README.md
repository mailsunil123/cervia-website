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
| `public/knowledge-base/index.html` | Knowledge base: common system problems in problem → solution format |
| `tools/build_kb.py` | Builds the knowledge base page; articles live at the top of this file |
| `tools/build_site.py` | Rebuilds `index.html` from `design/Main.dc.html` |

## Deploying

The site is plain HTML — no build step needed to host it.

**GoDaddy Node.js Hosting:** connect this repository with Git sync (or upload a zip without `node_modules`). The platform runs `npm install`, `npm run build`, then `npm start`; `server.js` serves the `public/` folder.

**GoDaddy cPanel / any static host:** upload the contents of `public/` to `public_html`.

## Contact form

The form posts to `/api/contact` in `server.js`, which sends the message through GoDaddy Node.js Hosting's built-in email gateway (`src/server/email.js`). Replies go straight to the visitor (Reply-To).

**Required setting:** in the Node.js Hosting app, add the environment variable
`CONTACT_FORM_RECIPIENT_EMAIL` = `support@cervia.ai`. Without it the form shows an error and asks visitors to email support@cervia.ai directly.

Spam protection: a hidden honeypot field and a limit of 5 messages per visitor per 10 minutes.

## Rebuilding after a design change

```bash
python3 tools/build_site.py design/Main.dc.html public
```

## Knowledge base

Articles are defined in `tools/build_kb.py` (problem, signs, solution, watch-outs). To add or edit one, change the list and run:

```bash
python3 tools/build_kb.py public
```

## Contact form email delivery

The contact form sends through **Resend** when the `RESEND_API_KEY` secret is set, and otherwise through the built-in Node.js Hosting email gateway.

To switch to Resend (recommended: messages are DKIM-signed for cervia.ai and each one's delivery status shows in the Resend dashboard):

1. Create a Resend account and add the domain `cervia.ai` under **Domains**.
2. In GoDaddy DNS, add exactly the records Resend shows (a DKIM record `resend._domainkey` and records on the `send` subdomain). They don't touch the root MX/SPF records used by Microsoft 365. Then click **Verify** in Resend.
3. In Resend, create an API key with **Sending access** only.
4. In the Airo app's settings, add the secret `RESEND_API_KEY` with that key (optionally `CONTACT_FORM_FROM_EMAIL`, default `Cervia website <website@cervia.ai>`), and redeploy.
5. Send a test from the site. The app log line `email.contact_form.sent` shows `provider: 'resend'` and an id you can look up in Resend's **Emails** page.
