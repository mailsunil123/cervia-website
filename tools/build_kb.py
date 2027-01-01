"""Build the Cervia knowledge base from Markdown files.

Content:  content/knowledge-base/topics.yaml           topics and their sections
          content/knowledge-base/<topic>/<article>.md  one file per article
Assets:   tools/kb_assets/kb.css, kb.js, finder.js     copied into the output
Output:   public/knowledge-base/index.html                     home (topics + search)
          public/knowledge-base/<topic>/index.html             topic page
          public/knowledge-base/<topic>/<article>/index.html   article page
          public/knowledge-base/search-index.json              search data
          public/sitemap.xml                                   all public pages
          data/use-cases.json                                  use cases for the AI opportunity finder
          public/ai-opportunity-finder/index.html              the finder page

Run:  python3 tools/build_kb.py            (needs: pip install markdown pyyaml)
"""
import datetime as dt
import html
import json
import math
import os
import re
import shutil
import sys

import markdown
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finder_data  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content", "knowledge-base")
ASSETS = os.path.join(ROOT, "tools", "kb_assets")
PUBLIC = os.path.join(ROOT, "public")
OUT = os.path.join(PUBLIC, "knowledge-base")
SITE = "https://cervia.ai"
BASE = "/knowledge-base/"

e = lambda s: html.escape(str(s), quote=True)


def asset(name):
    """URL of a file in tools/kb_assets with a version tag from its content. The host tells browsers
    to keep CSS and JS for a month; the tag changes whenever the file does, so visitors get the new copy."""
    import hashlib
    digest = hashlib.sha256(open(os.path.join(ASSETS, name), "rb").read()).hexdigest()[:10]
    return f"{BASE}{name}?v={digest}"


# ---------------------------------------------------------------- content
def load():
    topics = yaml.safe_load(open(os.path.join(CONTENT, "topics.yaml"), encoding="utf-8"))
    problems = []
    for t in topics:
        t["articles"] = []
        t["section_ids"] = [s["id"] for s in t.get("sections", [])]
        folder = os.path.join(CONTENT, t["id"])
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md") or name.startswith("_"):
                continue
            path = os.path.join(folder, name)
            raw = open(path, encoding="utf-8").read()
            m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
            if not m:
                problems.append(f"{path}: missing front matter (--- ... ---)")
                continue
            meta = yaml.safe_load(m.group(1)) or {}
            a = {"id": name[:-3], "topic": t["id"], "body_md": m.group(2).strip(), **meta}
            for key in ("title", "section", "summary"):
                if not a.get(key):
                    problems.append(f"{path}: front matter needs `{key}`")
            if a.get("section") not in t["section_ids"]:
                problems.append(f"{path}: section `{a.get('section')}` is not one of {t['section_ids']} (topics.yaml)")
            sec = next((s for s in t.get("sections", []) if s["id"] == a.get("section")), {})
            if sec.get("finder"):
                problems += finder_data.check(path, a)
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a["id"]):
                problems.append(f"{path}: file name must be lowercase-words-with-dashes")
            a["order"] = a.get("order", 999)
            upd = a.get("updated")
            a["updated"] = upd if isinstance(upd, dt.date) else (dt.date.fromisoformat(str(upd)) if upd else dt.date.today())
            t["articles"].append(a)
    if problems:
        sys.exit("Knowledge base problems:\n  - " + "\n  - ".join(problems))

    shown = [t for t in topics if t["articles"]]
    for t in shown:
        t["sections"] = [s for s in t["sections"] if any(a["section"] == s["id"] for a in t["articles"])]
        for s in t["sections"]:
            s["articles"] = sorted((a for a in t["articles"] if a["section"] == s["id"]), key=lambda a: (a["order"], a["title"]))
        # reading order: by section, then order
        t["ordered"] = [a for s in t["sections"] for a in s["articles"]]
        for a in t["ordered"]:
            a["section_title"] = next(s["title"] for s in t["sections"] if s["id"] == a["section"])
            a["topic_title"] = t["title"]
            a["url"] = f"{BASE}{t['id']}/{a['id']}/"
            render(a)
    return shown


def render(a):
    md = markdown.Markdown(extensions=["extra", "sane_lists", "toc"],
                           extension_configs={"toc": {"toc_depth": "2-2"}})
    a["body_html"] = md.convert(a["body_md"])
    # wide tables scroll sideways on phones instead of squashing
    a["body_html"] = a["body_html"].replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # key/value tables written with an empty header row (| | |) get no header
    a["body_html"] = re.sub(r"<thead>\s*<tr>(?:\s*<th[^>]*>\s*</th>)+\s*</tr>\s*</thead>", "", a["body_html"])
    a["toc"] = [(tok["id"], tok["name"]) for tok in md.toc_tokens]
    text = re.sub(r"<[^>]+>", " ", a["body_html"])
    text = html.unescape(re.sub(r"\s+", " ", text)).strip()
    a["text"] = text
    a["minutes"] = max(1, math.ceil(len(text.split()) / 220))


# ---------------------------------------------------------------- layout
LOGO = ('<svg width="34" height="34" viewBox="0 0 48 48" aria-hidden="true"><path d="M35.3 12.7 A16 16 0 1 0 35.3 35.3" '
        'stroke="#0E1116" stroke-width="5.5" fill="none" stroke-linecap="round"></path><path d="M39 17 L40.8 22.2 L46 24 '
        'L40.8 25.8 L39 31 L37.2 25.8 L32 24 L37.2 22.2 Z" fill="#2B4DE0"></path></svg>')
ARROW = '<svg class="arrow" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


CTA = """<section class="cta-band"><div class="wrap">
<div><h2>Working through one of these right now?</h2><p>We help teams find the real cause and fix it properly. Tell us what's happening and we'll reply within one business day.</p></div>
<a class="btn" href="/#contact">Contact us</a>
</div></section>
"""


def page(title, description, canonical, body, *, search_bar=True, extra_head="", cta=True, current="kb"):
    bar = f"""
<div class="kb-bar"><div class="wrap kb-bar-inner">
<a href="{BASE}" class="kb-bar-home">Knowledge base</a>
{search_box("bar")}
</div></div>""" if search_bar else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{SITE}{canonical}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:image" content="{SITE}/icon-512.png">
<meta name="theme-color" content="#0E1116">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset('kb.css')}">
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap"><nav aria-label="Main">
<a href="/" class="brand" aria-label="Cervia home">{LOGO}Cervia</a>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="site-menu" aria-label="Menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>Menu</button>
<div class="links" id="site-menu">
<a href="/#services">Services</a><a href="/#ai">AI &amp; automation</a><a href="/#process">How we work</a><a href="/#why">Why Cervia</a><a href="{BASE}"{' class="current"' if current == "kb" else ""}>Knowledge base</a>
<a href="/ai-opportunity-finder/" class="ask{' current' if current == 'finder' else ''}"{' aria-current="page"' if current == 'finder' else ''}><svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z" fill="currentColor"></path></svg>Ask Cervia</a>
<a href="/#contact" class="cta">Contact us</a>
</div></nav></div></header>
{bar}
<main id="main">
{body}
</main>
{CTA if cta else ""}
<footer><div class="wrap">

<p>© {dt.date.today().year} Cervia AI LLC. All rights reserved.</p>
<div class="foot-links"><a href="/#services">Services</a><a href="/#process">Process</a><a href="{BASE}">Knowledge base</a><a href="/#contact">Contact us</a><a href="mailto:support@cervia.ai?subject=Enquiry%20from%20cervia.ai">support@cervia.ai</a><a href="/privacy/">Privacy</a></div>
</div></footer>
<script src="{asset('kb.js')}" defer></script>
</body>
</html>
"""


def search_box(kind):
    big = kind == "hero"
    return f"""<div class="kb-search{' kb-search-big' if big else ''}" role="search">
<label for="kb-q-{kind}" class="sr">Search the knowledge base</label>
<svg class="kb-search-icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="m20 20-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
<input id="kb-q-{kind}" type="search" data-kb-search placeholder="{'Search articles, e.g. “caching”, “double charge”…' if big else 'Search the knowledge base'}" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="kb-r-{kind}" aria-autocomplete="list">
<kbd class="kb-key" aria-hidden="true">/</kbd>
<div class="kb-results" id="kb-r-{kind}" role="listbox" hidden></div>
</div>"""


def crumbs(items):
    parts = []
    for i, (label, url) in enumerate(items):
        last = i == len(items) - 1
        parts.append(f'<li><span aria-current="page">{e(label)}</span></li>' if last or not url else f'<li><a href="{url}">{e(label)}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def topic_nav(topics, current_topic=None, current_article=None):
    """Side menu: every topic; the current topic opens to show its sections and articles."""
    items = []
    for t in topics:
        is_cur = current_topic and t["id"] == current_topic["id"]
        head = f'<a href="{BASE}{t["id"]}/" class="nav-topic{" is-current" if is_cur and not current_article else ""}"' + \
               (' aria-current="page"' if is_cur and not current_article else "") + \
               f'>{e(t["title"])}<span class="count">{len(t["ordered"])}</span></a>'
        inner = ""
        if is_cur:
            secs = []
            for s in t["sections"]:
                links = "".join(
                    f'<li><a href="{a["url"]}"' + (' class="is-current" aria-current="page"' if current_article and a["id"] == current_article["id"] else "") +
                    f'>{e(a["title"])}</a></li>' for a in s["articles"])
                secs.append(f'<li class="nav-section"><span>{e(s["title"])}</span><ul>{links}</ul></li>')
            inner = f'<ul class="nav-sections">{"".join(secs)}</ul>'
        items.append(f'<li class="{"open" if is_cur else ""}">{head}{inner}</li>')
    label = f"Browse {current_topic['title']}" if current_topic else "Browse topics"
    return f"""<aside class="side">
<details class="side-details" open><summary>{e(label)}</summary>
<nav aria-label="Knowledge base topics"><p class="side-title">Topics</p><ul class="nav">{''.join(items)}</ul></nav>
</details>
</aside>"""


def fmt_date(d):
    return f"{d.day} {d.strftime('%b %Y')}"


# ---------------------------------------------------------------- pages
def home(topics):
    upcoming = [t for t in yaml.safe_load(open(os.path.join(CONTENT, "topics.yaml"), encoding="utf-8"))
                if t["id"] not in {x["id"] for x in topics}]
    cards = []
    for t in topics:
        secs = "".join(f"<li>{e(s['title'])}</li>" for s in t["sections"][:5])
        n = len(t["ordered"])
        cards.append(f"""<a class="topic-card" href="{BASE}{t['id']}/">
<h2>{e(t['title'])}</h2>
<p>{e(t['summary'])}</p>
<ul>{secs}</ul>
<span class="topic-meta">{n} article{'s' if n != 1 else ''} {ARROW}</span>
</a>""")
    if upcoming:
        names = "".join(f"<li>{e(t['title'])}</li>" for t in upcoming)
        cards.append(f"""<div class="topic-card topic-soon">
<h2>Coming next</h2>
<p>New topics we're writing now. Want a guide on something specific? <a href="/#contact">Tell us</a>.</p>
<ul>{names}</ul>
</div>""")
    latest = sorted((a for t in topics for a in t["ordered"]), key=lambda a: (a["updated"], a["title"]), reverse=True)[:6]
    rows = "".join(article_row(a, show_topic=True) for a in latest)
    total = sum(len(t["ordered"]) for t in topics)
    old_ids = {a["id"]: a["url"] for t in topics for a in t["ordered"]}
    body = f"""
<div class="wrap">
<section class="home-hero">
<p class="eyebrow">Knowledge base</p>
<h1>Practical guides to software, AI, architecture and leadership.</h1>
<p class="lead">Plain-English explanations of the problems growing products run into: what they look like, the usual fix, and what that fix can break. {total} articles across {len(topics)} topic{'s' if len(topics) != 1 else ''}, with more added regularly.</p>
{search_box("hero")}
</section>
<section aria-labelledby="topics-h"><h2 id="topics-h" class="block-title">Browse by topic</h2>
<div class="topic-grid">{''.join(cards)}</div></section>
<section aria-labelledby="latest-h" class="latest"><h2 id="latest-h" class="block-title">Recently updated</h2>
<ul class="article-list">{rows}</ul></section>
</div>
<script>/* old single-page links like /knowledge-base/#caching */(function(){{var m={json.dumps(old_ids)};var h=location.hash.slice(1);if(m[h])location.replace(m[h]);}})();</script>"""
    return page("Knowledge base: software, AI and architecture guides | Cervia",
                "Plain-English guides to the problems growing software runs into, by topic: system design, AI engineering and more.",
                BASE, body, search_bar=False)


def article_row(a, show_topic=False):
    where = f"{e(a['topic_title'])} · {e(a['section_title'])}" if show_topic else ""
    return f"""<li><a class="article-row" href="{a['url']}">
<span class="row-text">{f'<span class="row-where">{where}</span>' if where else ''}<span class="row-title">{e(a['title'])}</span><span class="row-summary">{e(a['summary'])}</span></span>{ARROW}</a></li>"""


def topic_page(topics, t):
    sections = "".join(f"""<section class="topic-section" id="{s['id']}" aria-labelledby="s-{s['id']}">
<div class="section-head"><h2 id="s-{s['id']}">{e(s['title'])}</h2><p>{e(s.get('summary', ''))}</p></div>
<ul class="article-list">{''.join(article_row(a) for a in s['articles'])}</ul></section>""" for s in t["sections"])
    jump = "".join(f'<a href="#{s["id"]}">{e(s["title"])}</a>' for s in t["sections"])
    body = f"""
<div class="wrap">
{crumbs([("Knowledge base", BASE), (t['title'], None)])}
<div class="layout">
{topic_nav(topics, t)}
<div class="main-col">
<header class="page-head"><p class="eyebrow">Topic</p><h1>{e(t['title'])}</h1><p class="lead">{e(t['summary'])}</p>
<div class="jump" aria-label="Sections">{jump}</div></header>
{sections}
</div>
</div>
</div>"""
    return page(f"{t['title']} | Cervia knowledge base", t["summary"], f"{BASE}{t['id']}/", body)


def article_page(topics, t, a):
    i = t["ordered"].index(a)
    prev_a = t["ordered"][i - 1] if i > 0 else None
    next_a = t["ordered"][i + 1] if i < len(t["ordered"]) - 1 else None
    pn = ""
    if prev_a or next_a:
        pn = '<nav class="prev-next" aria-label="More in this topic">' + \
             (f'<a class="pn prev" href="{prev_a["url"]}"><span>Previous</span>{e(prev_a["title"])}</a>' if prev_a else "<span></span>") + \
             (f'<a class="pn next" href="{next_a["url"]}"><span>Next</span>{e(next_a["title"])}</a>' if next_a else "<span></span>") + "</nav>"
    toc = ""
    if len(a["toc"]) >= 2:
        toc = '<aside class="toc"><p class="side-title">On this page</p><ul>' + \
              "".join(f'<li><a href="#{i_}">{e(n)}</a></li>' for i_, n in a["toc"]) + "</ul></aside>"
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "TechArticle", "headline": a["title"], "description": a["summary"],
        "dateModified": a["updated"].isoformat(), "author": {"@type": "Organization", "name": "Cervia"},
        "publisher": {"@type": "Organization", "name": "Cervia", "url": SITE}, "url": SITE + a["url"],
    })
    body = f"""
<div class="wrap">
{crumbs([("Knowledge base", BASE), (t['title'], f"{BASE}{t['id']}/"), (a['section_title'], f"{BASE}{t['id']}/#{a['section']}"), (a['title'], None)])}
<div class="layout has-toc">
{topic_nav(topics, t, a)}
<article class="main-col article">
<header class="page-head"><p class="eyebrow">{e(a['section_title'])}</p><h1>{e(a['title'])}</h1>
<p class="lead">{e(a['summary'])}</p>
<p class="meta">Updated <time datetime="{a['updated'].isoformat()}">{fmt_date(a['updated'])}</time> · {a['minutes']} min read</p></header>
<div class="prose">{a['body_html']}</div>
{pn}
</article>
{toc}
</div>
</div>"""
    return page(f"{a['title']} | {t['title']} | Cervia knowledge base", a["summary"], a["url"], body,
                extra_head=f'<script type="application/ld+json">{ld}</script>')


# ---------------------------------------------------------------- build
def build():
    topics = load()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for name in ("kb.css", "kb.js", "finder.js"):
        shutil.copy(os.path.join(ASSETS, name), os.path.join(OUT, name))

    def write(rel, content):
        path = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(content)

    # Images (e.g. architecture diagrams) live in content/knowledge-base/<topic>/images/
    # and are served at /knowledge-base/<topic>/images/<file>.
    for t in topics:
        src = os.path.join(CONTENT, t["id"], "images")
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(OUT, t["id"], "images"))

    write("index.html", home(topics))
    urls = ["/", BASE]
    index = []
    for t in topics:
        write(f"{t['id']}/index.html", topic_page(topics, t))
        urls.append(f"{BASE}{t['id']}/")
        for a in t["ordered"]:
            write(f"{t['id']}/{a['id']}/index.html", article_page(topics, t, a))
            urls.append(a["url"])
            index.append({"title": a["title"], "summary": a["summary"], "topic": t["title"],
                          "section": a["section_title"], "url": a["url"], "text": a["text"][:4000]})
    # Three recent guides from different topics, for the home page (tools/build_site.py reads this).
    picked, seen_topics = [], set()
    for a in sorted((a for t in topics for a in t["ordered"]), key=lambda a: (a["updated"], a["title"]), reverse=True):
        if a["topic"] not in seen_topics and a["section"] != "use-cases":
            seen_topics.add(a["topic"])
            picked.append({"title": a["title"], "summary": a["summary"], "url": a["url"],
                           "topic": next(t["title"] for t in topics if t["id"] == a["topic"])})
        if len(picked) == 3:
            break
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    open(os.path.join(ROOT, "data", "latest-articles.json"), "w", encoding="utf-8").write(
        json.dumps({"total": sum(len(t["ordered"]) for t in topics), "articles": picked}, ensure_ascii=False, indent=2) + "\n")

    uses = finder_data.export(topics)
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    open(os.path.join(ROOT, "data", "use-cases.json"), "w", encoding="utf-8").write(json.dumps(uses, ensure_ascii=False, indent=2) + "\n")
    for u in uses:
        w = u["worked_example"]
        print(f"  finder: {u['title']:<40} net ${w['net_per_month']:>6,}/mo  payback {w['payback_months']} mo")
    write("search-index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))

    # Privacy policy (content/privacy.md) -> public/privacy/index.html
    raw = open(os.path.join(ROOT, "content", "privacy.md"), encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    meta = yaml.safe_load(m.group(1))
    pmd = markdown.Markdown(extensions=["extra", "sane_lists"])
    pbody = pmd.convert(m.group(2).strip()).replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    upd = meta["updated"] if isinstance(meta["updated"], dt.date) else dt.date.fromisoformat(str(meta["updated"]))
    privacy = page("Privacy policy | Cervia", "How Cervia AI LLC collects, uses and protects information on cervia.ai.", "/privacy/", f"""
<div class="wrap"><div class="legal">
<header class="page-head"><p class="eyebrow">Legal</p><h1>{e(meta['title'])}</h1>
<p class="meta">Last updated <time datetime="{upd.isoformat()}">{fmt_date(upd)}</time></p></header>
<div class="prose">{pbody}</div>
</div></div>""", search_bar=False, cta=False, current="")
    os.makedirs(os.path.join(PUBLIC, "privacy"), exist_ok=True)
    open(os.path.join(PUBLIC, "privacy", "index.html"), "w", encoding="utf-8").write(privacy)
    urls.append("/privacy/")

    # AI opportunity finder page -> public/ai-opportunity-finder/index.html
    write_finder_page(uses)
    if FINDER_LIVE:
        urls.append("/ai-opportunity-finder/")

    today = dt.date.today().isoformat()
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
              "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(sitemap)
    n = sum(len(t["ordered"]) for t in topics)
    print(f"ok: {len(topics)} topic(s), {n} articles, {len(urls)} pages in sitemap")


# ---------------------------------------------------------------- AI opportunity finder page
# False: the page works at its address but asks search engines not to list it and isn't in the
# sitemap or linked from the site. Set True once ANTHROPIC_API_KEY is set in Airo.
FINDER_LIVE = True
FINDER_EXAMPLES = [
    ("Dental practice, 8 staff", "We’re a dental practice in Arcadia with 8 staff. The front desk spends hours on the phone, chasing new-patient forms and insurance pre-authorizations."),
    ("Accounting firm, 12 staff", "Accounting firm with 12 staff. We onboard about 20 new clients a month and key in a lot of invoices and receipts."),
    ("Online store, 5 staff", "Online home-goods store, 5 staff, about 1,500 customer emails a month, mostly about orders and returns."),
]


def write_finder_page(uses):
    areas = []
    for key, label in finder_data.AREAS.items():
        if any(u["area"] == key for u in uses):
            areas.append(f'<button type="button" class="f-chip area" aria-pressed="false" data-area="{e(key)}">{e(label)}</button>')
    examples = "".join(f'<button type="button" class="f-chip ex" data-text="{e(t)}">{e(l)}</button>' for l, t in FINDER_EXAMPLES)
    body = f"""
<div class="wrap"><div class="finder">
<div>
<p class="eyebrow">AI opportunity finder</p>
<h1>Where could AI save your business money?</h1>
<p class="lede">Describe your business in a sentence or two. In a few seconds you’ll see the places AI is most likely to pay off for you, with a rough idea of the return.</p>
</div>
<form id="f-form" class="f-card" novalidate>
<div>
<label for="f-text">Tell us about your business</label>
<textarea id="f-text" rows="4" maxlength="500" aria-describedby="f-error f-count" placeholder="e.g. We’re a dental practice with 8 staff. The front desk spends hours on the phone and chasing new-patient forms."></textarea>
<div id="f-count" class="f-count" aria-live="off"></div>
</div>
<div class="f-row"><span class="f-hint">Try an example:</span>{examples}</div>
<fieldset><legend>Where does your team lose the most time? <span style="font-weight:400;color:var(--muted)">(optional, pick any)</span></legend>
<div class="f-row" style="margin-top:10px">{''.join(areas)}</div></fieldset>
<div class="hp" aria-hidden="true"><label for="f-hp">Leave empty</label><input id="f-hp" tabindex="-1" autocomplete="off"></div>
<div class="f-foot">
<p class="f-note">AI-generated suggestions to start a conversation, not financial advice. Please don’t include names or patient or customer details. We don’t store what you type. <a href="/privacy/">Privacy</a></p>
<button id="f-go" class="f-go" type="submit">Find my opportunities {ARROW}</button>
</div>
<p id="f-error" class="f-error" role="alert" aria-live="polite"></p>
</form>
<div id="f-loading" class="f-loading f-card" hidden role="status"><strong>Looking at your business…</strong>
<div class="f-grid"><div class="sk"></div><div class="sk"></div><div class="sk"></div></div></div>
<section id="f-results" class="f-results" hidden aria-live="polite">
<div class="f-head"><div><p class="eyebrow" style="color:var(--muted)">Your opportunities</p><h2 id="f-title" tabindex="-1"></h2></div>
<button id="f-again" class="f-again" type="button">Start over</button></div>
<div id="f-grid" class="f-grid"></div>
<p id="f-assumed" class="f-small"></p>
<p id="f-est" class="f-small">Estimates are ranges based on typical small-business results, scaled to the team size you gave. A pilot on your own work is the only way to know for sure.</p>
<div class="f-cta"><div><h2>Want a proper estimate for your business?</h2>
<p>In a free 30-minute call we’ll look at your real numbers and tell you honestly whether it’s worth doing. We’re based in Duarte, in Los Angeles County.</p></div>
<a href="/#contact">Book a free call</a></div>
</section>
</div></div>
<script src="{asset('finder.js')}" defer></script>"""
    robots = "" if FINDER_LIVE else '<meta name="robots" content="noindex">'
    html_out = page("AI opportunity finder | Cervia", "Describe your business and see where AI could save you time and money, with a rough idea of the return.",
                    "/ai-opportunity-finder/", body, search_bar=False, cta=False, current="finder", extra_head=robots)
    os.makedirs(os.path.join(PUBLIC, "ai-opportunity-finder"), exist_ok=True)
    open(os.path.join(PUBLIC, "ai-opportunity-finder", "index.html"), "w", encoding="utf-8").write(html_out)


if __name__ == "__main__":
    build()
