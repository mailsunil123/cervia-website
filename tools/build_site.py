"""Turn the Cervia design page (Main.dc.html) into a standalone index.html."""
import re, sys, html, os

src_path, out_dir = sys.argv[1], sys.argv[2]
src = open(src_path, encoding="utf-8").read()

ACCENT = "#2B4DE0"
data = {
    "services": [
        {"num": "01", "title": "Custom software development", "body": "Web platforms, internal tools and APIs built around how your business actually works — clean, tested and maintainable."},
        {"num": "02", "title": "Web & mobile apps", "body": "Fast, polished applications for browsers, iOS and Android, from MVP to full product launch."},
        {"num": "03", "title": "Cloud & DevOps", "body": "Scalable cloud architecture, CI/CD pipelines and infrastructure that keeps your systems secure and running."},
        {"num": "04", "title": "Data engineering", "body": "Pipelines, integrations and dashboards that turn scattered data into decisions you can trust."},
        {"num": "05", "title": "Technical consulting", "body": "Architecture reviews, technology strategy and fractional CTO support for teams that need senior guidance."},
        {"num": "06", "title": "Digital marketing", "body": "SEO, content, paid campaigns and analytics that bring in the right customers, with AI-assisted content and clear reporting on what works."},
    ],
    "aiItems": [
        {"title": "AI-powered features", "body": "Chat, search, summarization and smart assistants built into your products."},
        {"title": "Workflow automation", "body": "Remove repetitive manual work across email, documents, CRMs and internal tools."},
        {"title": "AI agents", "body": "Assistants that take action across your systems, with the right guardrails."},
        {"title": "AI strategy & audits", "body": "Find where AI creates value, estimate the impact and plan a safe rollout."},
    ],
    "steps": [
        {"num": "01 — Discover", "title": "Understand", "body": "We learn your goals, users and constraints, then agree on scope and success measures."},
        {"num": "02 — Design", "title": "Plan", "body": "We shape the architecture and experience, and give you a clear roadmap and estimate."},
        {"num": "03 — Build", "title": "Deliver", "body": "We work in short cycles with regular demos, so you see progress and can steer early."},
        {"num": "04 — Support", "title": "Grow", "body": "After launch we monitor, maintain and improve, or hand over smoothly to your team."},
    ],
    "reasons": [
        {"title": "Senior by default", "body": "Experienced engineers on every project, from the first call to the final release."},
        {"title": "Transparent pricing", "body": "Clear estimates and regular updates, so budget and timeline never come as a surprise."},
        {"title": "Built to last", "body": "Documented, tested code that your team can own, extend and maintain."},
        {"title": "Business first", "body": "We recommend the simplest solution that solves the problem — even when that means less work for us."},
    ],
}

def expand(m):
    lst, var, body = m.group(1), m.group(2), m.group(3)
    out = []
    for item in data[lst]:
        def sub(h):
            return html.escape(item[h.group(1)], quote=False)
        out.append(re.sub(r"\{\{\s*" + re.escape(var) + r"\.(\w+)\s*\}\}", sub, body))
    return "".join(out)

body = src.split("<x-dc>", 1)[1].split("</x-dc>", 1)[0]
helmet = re.search(r"<helmet>(.*?)</helmet>", body, re.S).group(1)
body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
body = re.sub(r'<sc-for list="\{\{(\w+)\}\}" as="(\w+)"[^>]*>(.*?)</sc-for>', expand, body, flags=re.S)
body = body.replace("{{accent}}", ACCENT)
assert "{{" not in body and "sc-for" not in body, "unconverted template left"

# Contact form: rebuilt markup (replaces the design's static form). Script lives in /contact.js.
INPUT = "padding: 14px; border: 1px solid #C9C9C1; border-radius: 10px; font-size: 15px; background: #FBFBF9; font-family: inherit"
LABEL = "display: flex; flex-direction: column; gap: 8px; font-size: 14px; font-weight: 600"
FORM = f'''<form id="contact-form" action="/api/contact" method="post" novalidate style="flex: 1 1 520px; min-width: 0; background: #FFFFFF; border: 1px solid #E2E2DC; border-radius: 20px; padding: 32px; display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; flex-wrap: wrap; gap: 18px">
<label style="flex: 1 1 200px; {LABEL}">Name<input type="text" name="name" required maxlength="100" autocomplete="name" placeholder="Jane Smith" style="{INPUT}"></label>
<label style="flex: 1 1 200px; {LABEL}">Email<input type="email" name="email" required maxlength="254" autocomplete="email" placeholder="jane@company.com" style="{INPUT}"></label>
</div>
<label style="{LABEL}">Company<input type="text" name="company" maxlength="120" autocomplete="organization" placeholder="Company name (optional)" style="{INPUT}"></label>
<label style="{LABEL}">How can we help?<textarea name="message" required maxlength="5000" rows="5" placeholder="A few lines about your project, timeline and budget" style="{INPUT}; resize: vertical"></textarea></label>
<div aria-hidden="true" style="position: absolute; left: -10000px; width: 1px; height: 1px; overflow: hidden"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit" id="contact-submit" style="align-self: flex-start; background: {ACCENT}; color: #FFFFFF; border: none; padding: 16px 28px; border-radius: 12px; font-weight: 600; font-size: 16px; cursor: pointer; font-family: Inter, sans-serif">Send message</button>
<p id="contact-status" role="status" aria-live="polite" hidden style="margin: 0; font-size: 15px; line-height: 1.5; padding: 12px 14px; border-radius: 10px"></p>
</form>'''
body, n = re.subn(r"<form\b.*?</form>", lambda m: FORM, body, count=1, flags=re.S)
assert n == 1, "contact form not found in design"

script = """<script>
// Email links: open the visitor's email app AND copy the address, for people who use webmail.
(function () {
  var toast = document.createElement('div');
  toast.setAttribute('role', 'status');
  toast.setAttribute('aria-live', 'polite');
  toast.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#0E1116;color:#fff;padding:12px 18px;border-radius:10px;font:500 14px Inter,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25);z-index:100;display:none;max-width:90vw;text-align:center';
  document.body.appendChild(toast);
  var timer;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="mailto:support@cervia.ai"]');
    if (!a || !navigator.clipboard) return;
    navigator.clipboard.writeText('support@cervia.ai').then(function () {
      toast.textContent = 'Email address copied: support@cervia.ai';
      toast.style.display = 'block';
      clearTimeout(timer);
      timer = setTimeout(function () { toast.style.display = 'none'; }, 3500);
    }).catch(function () {});
  });
})();
</script>"""

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cervia — Software development, AI &amp; consulting</title>
<meta name="description" content="Cervia designs, builds and ships custom software, AI and automation solutions, with 20 years of software design and delivery experience. Based in Duarte, Los Angeles County, California.">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"Cervia","legalName":"Cervia AI LLC","url":"https://cervia.ai/","email":"support@cervia.ai","logo":"https://cervia.ai/icon-512.png","description":"Software development, AI and automation, and technical consulting.","address":{{"@type":"PostalAddress","addressLocality":"Duarte","addressRegion":"CA","addressCountry":"US"}},"areaServed":"US"}}</script>
<meta property="og:title" content="Cervia — Software development, AI &amp; consulting">
<meta property="og:description" content="We design, build and ship software that moves your business forward.">
<meta property="og:image" content="https://cervia.ai/icon-512.png">
<meta name="theme-color" content="#0E1116">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
{helmet.strip()}
<style>html{{scroll-behavior:smooth}}@media (prefers-reduced-motion: reduce){{html{{scroll-behavior:auto}}}}
@media (max-width: 640px){{h1{{font-size:44px !important;letter-spacing:-1.2px !important}} h2{{font-size:34px !important}} #ai{{padding:28px !important}} header nav > div > a:not(:last-child){{display:none}}}}
input,textarea{{box-sizing:border-box;width:100%}}</style>
</head>
<body>
{body.strip()}
<script src="/contact.js" defer></script>
{script}
</body>
</html>
"""
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(out_dir, "site.webmanifest"), "w").write(
    '{"name":"Cervia","short_name":"Cervia","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#0E1116","background_color":"#F6F6F3","display":"standalone"}\n')
# Services for the AI opportunity finder (src/server/opportunity.js reads data/services.json)
import json as _json
_services = [{"title": x["title"], "body": x["body"]} for x in data["services"]] + [
    {"title": "AI & automation", "body": "AI assistants, document processing and workflow automation for small and medium businesses."}]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(_root, "data"), exist_ok=True)
open(os.path.join(_root, "data", "services.json"), "w", encoding="utf-8").write(_json.dumps(_services, ensure_ascii=False, indent=2) + "\n")
print("ok", len(page))
