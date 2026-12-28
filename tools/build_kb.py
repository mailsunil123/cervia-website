"""Build public/knowledge-base/index.html from the articles below.

Each article is written in problem -> solution mode:
  problem  : what the business / user actually experiences
  signs    : how you can tell it's happening
  solution : the standard fix
  watch    : what the fix can break (every fix has a cost)

Run:  python3 tools/build_kb.py public
"""
import html, os, sys

GROUPS = [
    ("traffic", "Handling traffic", "When more people use your product than one server can handle.", "Traffic"),
    ("data", "Storing and scaling data", "When the database becomes the bottleneck.", "Data"),
    ("background", "Moving slow work to the background", "When users wait for work that doesn't need them.", "Background work"),
    ("failure", "Surviving failure", "When something breaks, and something always does.", "Failures"),
    ("agreement", "Keeping servers in agreement", "When several machines must agree on the same truth.", "Consistency"),
]

ARTICLES = [
    # ---------------- Handling traffic ----------------
    dict(id="load-balancing", group="traffic", title="Load balancing",
         problem="Your site slows to a crawl at busy times, and if the one server running it goes down, everything goes down with it.",
         signs=["Response times climb as traffic grows", "CPU on a single server sits near 100%", "Any restart or deploy means downtime"],
         solution="Run several identical copies of your application and put a load balancer in front of them. It spreads incoming requests across the copies and uses health checks to stop sending traffic to any copy that fails, so you can also add capacity by simply adding servers.",
         watch=["If login sessions or uploads are stored on one server, users get logged out when they land on another. Keep servers stateless and store sessions in a shared store.",
                "The load balancer itself must not become the new single point of failure. Use a managed, redundant one.",
                "More servers won't help if the real bottleneck is the database behind them."]),
    dict(id="cdn", group="traffic", title="Content delivery networks (CDN)",
         problem="Pages, images and downloads load slowly for customers far from your servers, and your servers spend their time sending the same files over and over.",
         signs=["Slow page loads in some countries but not others", "Most traffic is images, scripts or video", "Bandwidth bills keep rising"],
         solution="Serve static files (images, CSS, JavaScript, video) from a CDN, a network of servers around the world that keeps copies close to your users. Your own servers only handle the requests that really need them.",
         watch=["Visitors may see an old version after you deploy. Give files versioned names (app.3f2a.js) so new releases are picked up immediately.",
                "Never cache personalised pages (accounts, carts) for everyone, or one customer may see another's data.",
                "A CDN speeds up delivery, not a slow application. Fix slow pages at the source too."]),
    dict(id="rate-limiting", group="traffic", title="Rate limiting",
         problem="One customer's script, a scraper or an attacker floods your service with requests, and everyone else's experience suffers.",
         signs=["Sudden traffic spikes from a few IPs or API keys", "Login pages hit by thousands of password attempts", "Costs jump with no matching rise in real customers"],
         solution="Limit how many requests each user, API key or IP address can make in a given time, for example 100 per minute. Requests over the limit get a clear \u201ctoo many requests\u201d answer with a time to retry, instead of slowing the whole system down.",
         watch=["Many people in one office can share an IP address. Limit by account or API key where you can.",
                "With several servers, the counters must be shared (for example in Redis), or each server enforces its own separate limit.",
                "Set limits from real usage data, so normal busy customers are never blocked."]),

    # ---------------- Storing and scaling data ----------------
    dict(id="caching", group="data", title="Caching",
         problem="The same slow database queries or API calls run again and again, making pages slow and the database overloaded.",
         signs=["A handful of queries take most of the database time", "The same data is read far more often than it changes", "Pages slow down sharply at peak times"],
         solution="First find out why it's slow: a missing index or an inefficient query is often the real fix. Then keep frequently read results in fast memory (such as Redis) for a set time, so most requests never reach the database.",
         watch=["Users can see out-of-date data. Decide how stale is acceptable, and clear the cache whenever the data changes.",
                "When a popular cached item expires, thousands of requests can hit the database at once. Refresh popular items ahead of time.",
                "A cache can hide a problem that comes back the moment the cache is empty, for example after a restart."]),
    dict(id="replication", group="data", title="Database replication",
         problem="Your database is a single point of failure: if it goes down, the business stops. Heavy reporting queries also slow down everyday use.",
         signs=["No live copy of the database exists", "Reports and dashboards slow the main app", "Recovering from a failure would mean restoring a backup"],
         solution="Keep one or more live copies (replicas) of the database that stay in sync with the main one. Send reports and read-heavy pages to the replicas, and fail over to a replica automatically if the main database fails.",
         watch=["Replicas run slightly behind. A user who saves something and immediately reloads may not see their change unless that read goes to the main database.",
                "Replicas help with reads, not writes. If writes are the bottleneck, look at queries, indexes or sharding instead.",
                "Test failover regularly. One that has never been tried usually fails when you need it."]),
    dict(id="sharding", group="data", title="Sharding",
         problem="Your data or write volume has grown beyond what even a large single database server can handle.",
         signs=["Tables with billions of rows", "Write load stays high after tuning and a bigger server", "Backups and migrations take many hours"],
         solution="Split the data across several databases by a key, for example customer ID, so each database holds only a part of it. Each shard handles a fraction of the load, and you add shards as you grow.",
         watch=["Queries that span many shards, such as reports across all customers, become slow and complicated.",
                "One very large customer can overload a single shard (a \u201chot shard\u201d).",
                "Changing the split later is hard work. Try indexing, caching, replicas and a bigger server first: sharding is a last resort."]),

    # ---------------- Background work ----------------
    dict(id="message-queues", group="background", title="Message queues",
         problem="Users stare at a loading spinner while your system sends emails, generates reports or talks to slow outside services, and busy moments cause timeouts.",
         signs=["Requests time out during traffic spikes", "Pages wait on emails, PDFs or third-party APIs", "A slow partner service slows down your whole app"],
         solution="Put the slow work on a queue and answer the user straight away. Background workers then pick up the jobs and process them at a steady pace, so spikes are absorbed by the queue instead of your users.",
         watch=["The work isn't finished when the user is told \u201cdone\u201d. Show a clear status (\u201cprocessing\u201d, \u201csent\u201d) and notify them if a job fails.",
                "If workers can't keep up, the queue just grows. Monitor queue length and add workers when needed.",
                "Jobs can fail halfway. Make each job safe to run again (see idempotency)."]),
    dict(id="delivery-semantics", group="background", title="Delivery guarantees",
         problem="Messages between parts of your system occasionally go missing, or get processed twice, causing lost orders or duplicate emails.",
         signs=["Rare missing orders or notifications", "Customers receive the same email twice", "Numbers in two systems never quite match"],
         solution="Understand the guarantee your queue gives. \u201cAt most once\u201d can lose messages; \u201cat least once\u201d never loses them but may deliver some twice. The reliable approach is at-least-once delivery combined with handlers that safely ignore duplicates, plus a \u201cdead letter\u201d queue for messages that keep failing.",
         watch=["\u201cExactly once\u201d delivery is mostly a marketing promise. In practice it means at-least-once plus duplicate handling.",
                "Only acknowledge a message after the work is really done, or a crash will lose it.",
                "Review the dead-letter queue regularly. It's where real problems quietly pile up."]),

    # ---------------- Surviving failure ----------------
    dict(id="fault-tolerance", group="failure", title="Fault tolerance",
         problem="When one part of your system or one outside service fails, the failure spreads and takes everything else down with it.",
         signs=["An outage at a payment or email provider breaks unrelated pages", "Requests hang instead of failing quickly", "Small incidents turn into full outages"],
         solution="Design for failure: set timeouts on every outside call, retry briefly with increasing delays, use \u201ccircuit breakers\u201d that stop calling a service that is clearly down, and degrade gracefully (for example, show the page without recommendations rather than an error).",
         watch=["Retries against an already overloaded service make the outage worse. Limit them and add random delays.",
                "Fallbacks that are never tested often don't work. Practise by deliberately switching services off in a test environment.",
                "Good monitoring and alerts matter as much as the code: you can't fix what you can't see."]),
    dict(id="idempotency", group="failure", title="Idempotency (preventing double actions)",
         problem="A customer is charged twice, or an order is created twice, because they double-clicked, refreshed, or the system retried after a timeout.",
         signs=["Duplicate payments or orders in your records", "Refund requests for \u201cdouble charges\u201d", "Retries after timeouts create extra records"],
         solution="Make important actions safe to repeat. Each request carries a unique key (an \u201cidempotency key\u201d); the server remembers which keys it has already handled and returns the original result instead of doing the work again. Database unique constraints add a second safety net.",
         watch=["The key must be created once per action, on the client, not regenerated on each retry.",
                "Decide how long to remember keys, and make sure they're stored safely even if the server crashes mid-way.",
                "Apply it everywhere money or stock changes, not just on the obvious payment button."]),

    # ---------------- Keeping servers in agreement ----------------
    dict(id="cap-theorem", group="agreement", title="The CAP trade-off",
         problem="When servers lose contact with each other, your system must choose: keep answering (possibly with out-of-date data) or refuse until they agree.",
         signs=["Systems spread across data centres or regions", "Unclear behaviour when the network between servers fails", "Debates about whether data can ever be \u201cslightly wrong\u201d"],
         solution="Accept that network splits will happen, then decide per feature what matters more. Payments and stock levels should usually stay correct even if that means briefly refusing requests; likes, views and recommendations can stay available and catch up later.",
         watch=["It isn't one choice for the whole system. Different features can make different choices.",
                "Most of the time there is no network split. The everyday trade-off is between speed and freshness.",
                "Write the decision down, so everyone knows what the system does when things go wrong."]),
    dict(id="consistency-models", group="agreement", title="Consistency models",
         problem="Users see old data, or different users see different data, which leads to confusion, support tickets and lost trust.",
         signs=["\u201cI saved it but it's not there\u201d support tickets", "Two screens show different numbers for the same thing", "Data that \u201cfixes itself\u201d after a few seconds"],
         solution="Choose the right level of consistency for each feature. Strong consistency means everyone always sees the latest data (slower, but essential for balances). \u201cRead your own writes\u201d means each user always sees their own changes. Eventual consistency means everyone catches up within moments (fast, fine for feeds and counters).",
         watch=["Stronger consistency costs speed and availability. Use it where it truly matters.",
                "Most \u201cmy change disappeared\u201d bugs are fixed by reading a user's own data from the main database right after they change it.",
                "Caches and replicas each add their own delay. Count them all when deciding what users will see."]),
    dict(id="leader-election", group="agreement", title="Leader election",
         problem="Two servers both believe they're in charge (\u201csplit brain\u201d), so scheduled jobs run twice, or both accept conflicting changes.",
         signs=["Scheduled jobs occasionally run twice", "Conflicting writes after a network glitch", "Failover that leaves two \u201cprimary\u201d servers"],
         solution="Use a proven coordination service (such as etcd, ZooKeeper or Consul, or a managed database lock) to choose exactly one leader. A leader only stays in charge while a majority of nodes agree, and every action carries a \u201cterm\u201d number so commands from an old leader are rejected.",
         watch=["Don't build your own election logic. It's one of the hardest problems in computing; use battle-tested tools.",
                "Test with a network split, not just by stopping a server: a cut-off old leader that keeps running is the dangerous case.",
                "Keep the leader's job small, so a change of leader is quick and harmless."]),
]

def e(s):
    return html.escape(s, quote=True)

def card(a):
    signs = "".join(f"<li>{e(s)}</li>" for s in a["signs"])
    watch = "".join(f"<li>{e(s)}</li>" for s in a["watch"])
    search = e(" ".join([a["title"], a["problem"], a["solution"], " ".join(a["signs"]), " ".join(a["watch"])]).lower())
    return f"""
<article class="kb-card" id="{a['id']}" data-group="{a['group']}" data-search="{search}">
  <h3><a href="#{a['id']}">{e(a['title'])}</a></h3>
  <div class="kb-problem"><span class="kb-label kb-label-problem">The problem</span><p>{e(a['problem'])}</p></div>
  <div class="kb-solution"><span class="kb-label kb-label-solution">The solution</span><p>{e(a['solution'])}</p></div>
  <div class="kb-signs"><span class="kb-label">Signs you have it</span><ul>{signs}</ul></div>
  <div class="kb-watch"><span class="kb-label kb-label-watch">Watch out for</span><ul>{watch}</ul></div>
</article>"""

LOGO = '<svg width="38" height="38" viewBox="0 0 48 48" aria-hidden="true"><path d="M35.3 12.7 A16 16 0 1 0 35.3 35.3" stroke="#0E1116" stroke-width="5.5" fill="none" stroke-linecap="round"></path><path d="M39 17 L40.8 22.2 L46 24 L40.8 25.8 L39 31 L37.2 25.8 L32 24 L37.2 22.2 Z" fill="#2B4DE0"></path></svg>'

def build():
    chips = '<button type="button" class="kb-chip is-active" data-filter="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button type="button" class="kb-chip" data-filter="{g}" aria-pressed="false">{e(t)}</button>' for g, _t, _s, t in GROUPS)
    sections = []
    for g, t, sub, _short in GROUPS:
        cards = "".join(card(a) for a in ARTICLES if a["group"] == g)
        sections.append(f'<section class="kb-group" data-group="{g}" aria-labelledby="g-{g}"><div class="kb-group-head"><h2 id="g-{g}">{e(t)}</h2><p>{e(sub)}</p></div><div class="kb-grid">{cards}</div></section>')
    toc = "".join(f'<li><a href="#{a["id"]}">{e(a["title"])}</a></li>' for a in ARTICLES)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Knowledge base — Common system problems and how to fix them | Cervia</title>
<meta name="description" content="Plain-English answers to the problems growing software systems run into — slow pages, outages, double charges and out-of-date data — with the fix and the trade-offs of each.">
<meta property="og:title" content="Cervia knowledge base: common system problems and how to fix them">
<meta property="og:description" content="Slow pages, outages, double charges, stale data — the problem, the fix, and what to watch out for.">
<meta property="og:image" content="https://cervia.ai/icon-512.png">
<meta name="theme-color" content="#0E1116">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>
html{{scroll-behavior:smooth}}@media (prefers-reduced-motion: reduce){{html{{scroll-behavior:auto}}}}
body{{margin:0;background:#F6F6F3;font-family:Inter,sans-serif;color:#0E1116}}
a{{color:#0E1116;text-decoration:none}}a:hover{{color:#2B4DE0}}
h1,h2,h3{{font-family:'Space Grotesk',sans-serif;margin:0}}p{{margin:0}}
.wrap{{max-width:1200px;margin:0 auto;padding:0 32px}}
header{{position:sticky;top:0;z-index:50;background:#F6F6F3;border-bottom:1px solid #E2E2DC}}
header nav{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;padding:20px 0}}
.brand{{display:flex;align-items:center;gap:8px;font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:26px;letter-spacing:-.8px}}
.links{{display:flex;flex-wrap:wrap;align-items:center;gap:28px;font-size:15px;font-weight:500}}
.links .cta{{background:#0E1116;color:#fff;padding:12px 20px;border-radius:10px}}.links .cta:hover{{color:#fff;opacity:.9}}
.links .current{{color:#2B4DE0}}
.hero{{padding:72px 0 40px;display:flex;flex-direction:column;gap:20px;max-width:820px}}
.eyebrow{{font-size:14px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;color:#2B4DE0}}
.hero h1{{font-size:56px;line-height:1.05;letter-spacing:-1.8px;font-weight:600}}
.hero p{{font-size:19px;line-height:1.6;color:#4A4F57}}
.principle{{margin-top:8px;background:#fff;border:1px solid #E2E2DC;border-left:0;border-radius:14px;padding:18px 22px;font-size:16px;line-height:1.6;color:#33373D}}
.principle strong{{color:#0E1116}}
.tools{{position:sticky;top:85px;z-index:40;background:#F6F6F3;padding:16px 0;border-bottom:1px solid #E2E2DC;display:flex;flex-wrap:wrap;gap:12px;align-items:center}}
.tools label{{position:absolute;left:-9999px}}
#kb-search{{flex:1 1 260px;min-width:0;box-sizing:border-box;padding:13px 16px;border:1px solid #C9C9C1;border-radius:10px;font:inherit;font-size:15px;background:#fff}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.kb-chip{{font:inherit;font-size:14px;font-weight:500;padding:10px 14px;border-radius:999px;border:1px solid #C9C9C1;background:#fff;color:#0E1116;cursor:pointer;min-height:44px}}
.kb-chip.is-active{{background:#0E1116;color:#fff;border-color:#0E1116}}
.layout{{display:flex;flex-wrap:wrap;gap:48px;padding:40px 0 80px}}
.toc{{flex:0 0 230px;align-self:flex-start;position:sticky;top:170px}}
.toc p{{font-size:13px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#5D626B;margin-bottom:12px}}
.toc ol{{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:9px;font-size:14.5px;color:#4A4F57}}
.content{{flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:56px}}
.kb-group-head{{display:flex;flex-direction:column;gap:6px;margin-bottom:20px}}
.kb-group-head h2{{font-size:32px;letter-spacing:-.8px;font-weight:600}}
.kb-group-head p{{color:#4A4F57;font-size:16px}}
.kb-grid{{display:flex;flex-direction:column;gap:20px}}
.kb-card{{scroll-margin-top:180px;background:#fff;border:1px solid #E2E2DC;border-radius:18px;padding:28px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 28px}}
.kb-card h3{{grid-column:1/-1;font-size:24px;letter-spacing:-.4px;font-weight:600}}
.kb-problem,.kb-solution{{grid-column:1/-1}}
.kb-card p,.kb-card li{{font-size:15.5px;line-height:1.6;color:#33373D}}
.kb-card ul{{margin:6px 0 0;padding-left:20px;display:flex;flex-direction:column;gap:6px}}
.kb-label{{display:inline-block;font-size:12px;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:#5D626B;margin-bottom:6px}}
.kb-label-problem{{color:#A4322B}}.kb-label-solution{{color:#1E7A46}}.kb-label-watch{{color:#8A5A00}}
.kb-problem p{{font-size:17px;color:#0E1116;font-weight:500}}
.kb-solution{{background:#F2F8F4;border-radius:12px;padding:16px 18px}}
.kb-watch{{background:#FBF6EA;border-radius:12px;padding:16px 18px}}
.kb-signs{{background:#F6F6F3;border-radius:12px;padding:16px 18px}}
.empty{{display:none;padding:40px;text-align:center;color:#4A4F57;background:#fff;border:1px dashed #C9C9C1;border-radius:18px}}
.cta-band{{background:#0E1116;color:#F6F6F3}}
.cta-band .wrap{{padding:72px 32px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}}
.cta-band h2{{font-size:36px;letter-spacing:-1px;font-weight:600;max-width:640px}}
.cta-band p{{color:#B5BAC3;font-size:17px;margin-top:10px;max-width:640px;line-height:1.6}}
.cta-band a.btn{{background:#2B4DE0;color:#fff;padding:16px 26px;border-radius:12px;font-weight:600}}
footer .wrap{{padding:32px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;font-size:14px;color:#5D626B}}
footer a{{color:#5D626B}}
.foot-links{{display:flex;flex-wrap:wrap;gap:12px 24px}}
@media (max-width: 760px){{
  .wrap{{padding:0 20px}}
  .links a:not(.cta){{display:none}}
  .hero{{padding:48px 0 28px}}.hero h1{{font-size:38px;letter-spacing:-1px}}
  .tools{{position:static;flex-wrap:nowrap;flex-direction:column;align-items:stretch}}
  .chips{{display:flex;flex-wrap:nowrap;gap:8px;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}}
  .kb-chip{{flex:0 0 auto}}
  #kb-search{{flex:0 0 auto}}
  .kb-card{{scroll-margin-top:100px}}
  .toc{{display:none}}
  .kb-card{{grid-template-columns:minmax(0,1fr);padding:22px}}
  .cta-band .wrap{{padding:56px 20px}}
}}
</style>
</head>
<body>
<header><div class="wrap"><nav aria-label="Main">
<a href="/" class="brand" aria-label="Cervia home">{LOGO}Cervia</a>
<div class="links">
<a href="/#services">Services</a><a href="/#ai">AI &amp; automation</a><a href="/#process">How we work</a><a href="/knowledge-base/" class="current" aria-current="page">Knowledge base</a>
<a href="/#contact" class="cta">Contact us</a>
</div></nav></div></header>

<main>
<div class="wrap">
<div class="hero">
<p class="eyebrow">Knowledge base</p>
<h1>Common system problems, and how to fix them.</h1>
<p>As software grows, the same problems show up again and again: slow pages, outages, double charges, data that doesn't match. Here's each one in plain English: what it looks like, the usual fix, and what that fix can break.</p>
<p class="principle"><strong>Our rule of thumb:</strong> diagnose before you fix. Every solution here adds new moving parts, so we always start by finding out <em>why</em> something is slow or failing, and reach for the simplest fix that solves it.</p>
</div>

<div class="tools" role="search">
<label for="kb-search">Search the knowledge base</label>
<input id="kb-search" type="search" placeholder="Search problems, e.g. “double charge”, “slow pages”…" autocomplete="off">
<div class="chips">{chips}</div>
</div>

<div class="layout">
<nav class="toc" aria-label="All topics"><p>All topics</p><ol>{toc}</ol></nav>
<div class="content">
{''.join(sections)}
<p class="empty" id="kb-empty" role="status">No topics match your search. Try another word, or <a href="/#contact" style="color:#2B4DE0;font-weight:600">ask us directly</a>.</p>
</div>
</div>
</div>

<section class="cta-band"><div class="wrap">
<div><h2>Facing one of these problems right now?</h2><p>We help teams find the real cause and fix it properly, without adding new problems along the way. Tell us what's happening and we'll reply within one business day.</p></div>
<a class="btn" href="/#contact">Contact us</a>
</div></section>
</main>

<footer><div class="wrap">
<p>© 2026 Cervia. All rights reserved.</p>
<div class="foot-links"><a href="/#services">Services</a><a href="/#process">Process</a><a href="/knowledge-base/">Knowledge base</a><a href="/#contact">Contact us</a><a href="mailto:support@cervia.ai?subject=Enquiry%20from%20cervia.ai">support@cervia.ai</a></div>
</div></footer>

<script>
(function () {{
  var input = document.getElementById('kb-search');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.kb-chip'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.kb-card'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('.kb-group'));
  var empty = document.getElementById('kb-empty');
  var filter = 'all';
  function apply() {{
    var q = input.value.trim().toLowerCase();
    var words = q ? q.split(/\\s+/) : [];
    var shown = 0;
    cards.forEach(function (c) {{
      var okGroup = filter === 'all' || c.dataset.group === filter;
      var hay = c.dataset.search;
      var okText = words.every(function (w) {{ return hay.indexOf(w) !== -1; }});
      var on = okGroup && okText;
      c.style.display = on ? '' : 'none';
      if (on) shown++;
    }});
    groups.forEach(function (g) {{
      var any = g.querySelector('.kb-card:not([style*="none"])');
      g.style.display = any ? '' : 'none';
    }});
    empty.style.display = shown ? 'none' : 'block';
  }}
  input.addEventListener('input', apply);
  chips.forEach(function (ch) {{
    ch.addEventListener('click', function () {{
      filter = ch.dataset.filter;
      chips.forEach(function (o) {{ var on = o === ch; o.classList.toggle('is-active', on); o.setAttribute('aria-pressed', on ? 'true' : 'false'); }});
      apply();
    }});
  }});
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else "public", "knowledge-base")
    os.makedirs(out, exist_ok=True)
    page = build()
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
    print("ok", len(ARTICLES), "articles,", len(page), "bytes")
