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

# Working contact form: opens the visitor's email app, addressed to support@cervia.ai
body = body.replace("<form style=", '<form id="contact-form" style=', 1)
body = body.replace('<input type="text" placeholder="Jane Smith"', '<input type="text" name="name" required placeholder="Jane Smith"', 1)
body = body.replace('<input type="email" placeholder="jane@company.com"', '<input type="email" name="email" required placeholder="jane@company.com"', 1)
body = body.replace('<input type="text" placeholder="Company name (optional)"', '<input type="text" name="company" placeholder="Company name (optional)"', 1)
body = body.replace('<textarea rows="5"', '<textarea name="message" required rows="5"', 1)
body = body.replace('<button type="button"', '<button type="submit" id="contact-submit"', 1)
# Hidden honeypot field (bots fill it, people never see it) and a status line under the button.
body = body.replace('<form id="contact-form" style="', '<form id="contact-form" novalidate style="', 1)
body = body.replace('<button type="submit" id="contact-submit"',
    '<div aria-hidden="true" style="position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>\n'
    '<button type="submit" id="contact-submit"', 1)
body = re.sub(r'(<button type="submit" id="contact-submit".*?</button>)',
    r'\1\n<p id="contact-status" role="status" aria-live="polite" style="display:none;margin:0;font-size:15px;line-height:1.5;padding:12px 14px;border-radius:10px"></p>',
    body, count=1, flags=re.S)

script = """<script>
(function () {
  var form = document.getElementById('contact-form');
  var btn = document.getElementById('contact-submit');
  var status = document.getElementById('contact-status');
  var MAILTO = 'mailto:support@cervia.ai?subject=Enquiry%20from%20cervia.ai';
  function show(ok, msg) {
    status.style.display = 'block';
    status.style.background = ok ? '#E8F6EE' : '#FDECEC';
    status.style.color = ok ? '#14532D' : '#7F1D1D';
    status.textContent = '';
    // Turn any mention of the support address into a clickable email link.
    var parts = msg.split('support@cervia.ai');
    parts.forEach(function (part, i) {
      status.appendChild(document.createTextNode(part));
      if (i < parts.length - 1) {
        var a = document.createElement('a');
        a.href = MAILTO; a.textContent = 'support@cervia.ai';
        a.style.color = 'inherit'; a.style.fontWeight = '600'; a.style.textDecoration = 'underline';
        status.appendChild(a);
      }
    });
  }
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    var f = form.elements;
    if (!f.name.value.trim() || !f.email.value.trim() || !f.message.value.trim()) {
      show(false, 'Please fill in your name, email and message.');
      return;
    }
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(f.email.value.trim())) {
      show(false, 'Please enter a valid email address.');
      return;
    }
    btn.disabled = true; btn.style.opacity = '0.6'; btn.textContent = 'Sending…';
    try {
      var res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          name: f.name.value, email: f.email.value, company: f.company.value,
          message: f.message.value, website: f.website.value
        })
      });
      var data = {};
      try { data = await res.json(); } catch (_) {}
      if (res.ok && data.success) {
        form.reset();
        show(true, 'Thanks! Your message has been sent. We will reply within one business day.');
      } else if (res.status === 400 || res.status === 429) {
        show(false, data.error || 'Please check the form and try again.');
      } else {
        show(false, 'Sorry, we could not send your message. Please email us at support@cervia.ai.');
      }
    } catch (err) {
      show(false, 'Sorry, we could not send your message. Please email us at support@cervia.ai.');
    } finally {
      btn.disabled = false; btn.style.opacity = ''; btn.textContent = 'Send message';
    }
  });
})();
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
<meta name="description" content="Cervia designs, builds and ships custom software, AI and automation solutions, and offers senior technical consulting.">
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
{script}
</body>
</html>
"""
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(out_dir, "site.webmanifest"), "w").write(
    '{"name":"Cervia","short_name":"Cervia","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#0E1116","background_color":"#F6F6F3","display":"standalone"}\n')
print("ok", len(page))
