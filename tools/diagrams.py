"""Architecture diagrams for the knowledge base, drawn as SVG.

Each diagram is a grid of boxes (column, row) joined by arrows. Diagrams flow top to
bottom and are at most three boxes wide, so they stay readable in the article column.
Kinds: "actor" (people), "system" (existing software), "ai" (AI step),
"rule" (checks and guardrails), "human" (human review), "store" (data).

Run:  python3 tools/diagrams.py   -> writes content/knowledge-base/ai-for-business/images/*.svg
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "knowledge-base", "ai-for-business", "images")

COL_W, ROW_H = 250, 124          # grid spacing
BOX_W, BOX_H = 196, 72
PAD_X, PAD_TOP, PAD_BOTTOM = 28, 64, 56
FONT = "Inter, 'Segoe UI', system-ui, -apple-system, sans-serif"

STYLE = {
    "actor":  dict(fill="#FFFFFF", stroke="#0E1116", text="#0E1116", tag="PEOPLE"),
    "system": dict(fill="#F3F3EF", stroke="#9A9A92", text="#0E1116", tag="YOUR SYSTEMS"),
    "store":  dict(fill="#F3F3EF", stroke="#9A9A92", text="#0E1116", tag="DATA"),
    "ai":     dict(fill="#EEF1FD", stroke="#2B4DE0", text="#1A2F99", tag="AI"),
    "rule":   dict(fill="#ECF7F0", stroke="#2E8B57", text="#1E5C3A", tag="CHECKS"),
    "human":  dict(fill="#FDF4E3", stroke="#D9A400", text="#7A5A00", tag="HUMAN REVIEW"),
}

e = lambda s: html.escape(s, quote=True)
WIDTH = [0]  # set per diagram: a label that would run off the right edge goes on the left of its arrow


def pos(n):
    return PAD_X + n["col"] * COL_W, PAD_TOP + n["row"] * ROW_H


def box(n):
    x, y = pos(n)
    st = STYLE[n["kind"]]
    out = [f'<rect x="{x}" y="{y}" width="{BOX_W}" height="{BOX_H}" rx="12" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.6"/>',
           f'<text x="{x + 14}" y="{y + 18}" font-size="9.5" font-weight="700" letter-spacing="1" fill="{st["stroke"]}">{st["tag"]}</text>',
           f'<text x="{x + 14}" y="{y + 38}" font-size="15" font-weight="600" fill="{st["text"]}">{e(n["label"])}</text>']
    if n.get("sub"):
        out.append(f'<text x="{x + 14}" y="{y + 58}" font-size="12" fill="#5D626B">{e(n["sub"])}</text>')
    return "".join(out)


def edge(a, b, label="", dashed=False):
    """Sideways within a row, downwards between rows, up the right-hand side for loops."""
    ax, ay = pos(a)
    bx, by_ = pos(b)
    lab, anchor_attr = None, "start"
    if a["row"] == b["row"]:
        y = ay + BOX_H / 2
        path = f"M{ax + BOX_W},{y} L{bx - 2},{y}" if a["col"] < b["col"] else f"M{ax},{y} L{bx + BOX_W + 2},{y}"
    elif a["row"] < b["row"]:
        x1, y1 = ax + BOX_W / 2, ay + BOX_H
        x2, y2 = bx + BOX_W / 2, by_
        if a["col"] == b["col"]:
            path = f"M{x1},{y1} L{x2},{y2 - 2}"
            if x1 + 9 + 6.6 * len(label) > WIDTH[0] - 6:
                lab, anchor_attr = (x1 - 9, (y1 + y2) / 2 + 4), "end"
            else:
                lab = (x1 + 9, (y1 + y2) / 2 + 4)
        else:
            mid = y2 - (ROW_H - BOX_H) / 2
            path = f"M{x1},{y1} L{x1},{mid} L{x2},{mid} L{x2},{y2 - 2}"
            lab, anchor_attr = ((x1 + x2) / 2, mid - 7), "middle"
    else:
        xr = max(ax, bx) + BOX_W + 16
        y1, y2 = ay + BOX_H / 2, by_ + BOX_H / 2
        path = f"M{ax + BOX_W},{y1} L{xr},{y1} L{xr},{y2} L{bx + BOX_W + 2},{y2}"
    dash = ' stroke-dasharray="5 5"' if dashed else ""
    out = f'<path d="{path}" fill="none" stroke="#5D626B" stroke-width="1.6"{dash} marker-end="url(#arrow)"/>'
    if label and lab:
        out += (f'<text x="{lab[0]}" y="{lab[1]}" font-size="12" fill="#5D626B" text-anchor="{anchor_attr}" paint-order="stroke" '
                f'stroke="#FFFFFF" stroke-width="4">{e(label)}</text>')
    return out


def diagram(name, title, nodes, edges, note=""):
    by = {n["id"]: n for n in nodes}
    cols = max(n["col"] for n in nodes) + 1
    rows = max(n["row"] for n in nodes) + 1
    w = PAD_X * 2 + (cols - 1) * COL_W + BOX_W + 8
    WIDTH[0] = w
    h = PAD_TOP + (rows - 1) * ROW_H + BOX_H + PAD_BOTTOM + (22 if note else 0)
    kinds = []
    for n in nodes:
        if n["kind"] not in kinds:
            kinds.append(n["kind"])
    legend, lx = [], PAD_X
    ly = h - (52 if note else 30)
    for k in kinds:
        st = STYLE[k]
        name_ = st["tag"].title().replace("Ai", "AI")
        legend.append(f'<rect x="{lx}" y="{ly}" width="14" height="14" rx="4" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.4"/>'
                      f'<text x="{lx + 20}" y="{ly + 11.5}" font-size="12" fill="#5D626B">{name_}</text>')
        lx += 38 + 7.2 * len(name_)
    note_svg = f'<text x="{PAD_X}" y="{h - 16}" font-size="12.5" font-style="italic" fill="#5D626B">{e(note)}</text>' if note else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}" role="img" aria-labelledby="t">
<title id="t">{e(title)}</title>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5D626B"/></marker></defs>
<rect width="{w}" height="{h}" fill="#FFFFFF"/>
<text x="{PAD_X}" y="36" font-size="18" font-weight="700" fill="#0E1116">{e(title)}</text>
{''.join(edge(by[a], by[b], lab, d) for a, b, lab, d in edges)}
{''.join(box(n) for n in nodes)}
{''.join(legend)}
{note_svg}
</svg>
"""
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, f"{name}.svg"), "w", encoding="utf-8").write(svg)
    print("wrote", name, f"{w}x{h}")


def N(id, label, kind, col, row, sub=""):
    return dict(id=id, label=label, kind=kind, col=col, row=row, sub=sub)


def E(a, b, label="", dashed=False):
    return (a, b, label, dashed)


# 1. Customer support assistant
diagram("customer-support-assistant", "Customer support assistant", [
    N("cust", "Customer", "actor", 1, 0, "Website chat or email"),
    N("api", "Assistant service", "rule", 1, 1, "Rate limits, hides personal data"),
    N("docs", "Your help content", "system", 2, 1, "Help centre, Drive, PDFs"),
    N("ai", "AI model", "ai", 1, 2, "Answers only from sources"),
    N("kb", "Search index", "store", 2, 2, "Help articles, FAQs, policies"),
    N("reply", "Answer + sources", "actor", 0, 3, "Back to the customer"),
    N("logs", "Logs and quality review", "rule", 1, 3, "Unanswered questions"),
    N("handoff", "Hand-off to a person", "human", 2, 3, "Ticket with summary"),
], [
    E("cust", "api", "question"), E("api", "ai"), E("docs", "kb", "nightly sync"),
    E("kb", "ai"), E("ai", "reply", "confident"), E("ai", "logs", "", True),
    E("ai", "handoff", "unsure or upset"),
], "Answers cite the help article they came from.")

# 2. Invoice and document processing
diagram("invoice-processing", "Invoice and document processing", [
    N("in", "Invoices arrive", "actor", 0, 0, "Email inbox or upload"),
    N("read", "Read the document", "system", 1, 0, "PDF text or OCR"),
    N("ai", "AI extraction", "ai", 2, 0, "Supplier, totals, lines, codes"),
    N("review", "Review queue", "human", 1, 1, "Low confidence or failed check"),
    N("rules", "Validation checks", "rule", 2, 1, "Totals, duplicates, PO match"),
    N("audit", "Audit log", "store", 1, 2, "Who changed what, when"),
    N("acct", "Accounting system", "system", 2, 2, "Draft bill, e.g. QuickBooks"),
], [
    E("in", "read"), E("read", "ai"), E("ai", "rules", "fields + confidence"),
    E("rules", "review"), E("rules", "acct", "all checks pass"),
    E("review", "acct", "approved"), E("acct", "audit", "", True),
], "Nothing is paid automatically: bills arrive as drafts.")

# 3. Lead response and qualification
diagram("lead-response", "Lead response and qualification", [
    N("lead", "New enquiry", "actor", 0, 0, "Web form, email or chat"),
    N("hook", "Intake", "system", 1, 0, "Webhook from the form"),
    N("ai", "AI triage", "ai", 2, 0, "Lead, support or spam? Need?"),
    N("spam", "Spam / support", "rule", 1, 1, "Filtered or routed"),
    N("crm", "CRM record", "system", 2, 1, "Contact, notes, score"),
    N("approve", "Approve replies", "human", 2, 2, "At first, or for big deals"),
    N("reply", "Reply in a minute", "actor", 1, 3, "Tailored, with booking link"),
    N("alert", "Alert to sales", "actor", 2, 3, "Hot leads, with summary"),
], [
    E("lead", "hook"), E("hook", "ai"), E("ai", "spam", "not a lead"),
    E("ai", "crm", "fields + score"), E("crm", "approve", "draft reply"),
    E("approve", "reply", "approved"), E("approve", "alert"),
], "Once the drafts are trusted, routine replies can go out automatically.")

# 4. Internal knowledge assistant
diagram("internal-knowledge-assistant", "Internal knowledge assistant", [
    N("src", "Company documents", "system", 0, 0, "SharePoint, Drive, wiki"),
    N("sync", "Sync and split", "rule", 1, 0, "Keeps each file's permissions"),
    N("index", "Search index", "store", 2, 0, "Keyword + meaning search"),
    N("user", "Employee", "actor", 0, 1, "In Teams, Slack or the web"),
    N("svc", "Assistant service", "rule", 1, 1, "Signs in, checks access"),
    N("ai", "AI model", "ai", 2, 1, "Answers with citations"),
    N("fb", "Feedback", "human", 1, 2, "Thumbs up/down, gaps"),
    N("answer", "Answer + links", "actor", 2, 2, "To the source documents"),
], [
    E("src", "sync"), E("sync", "index"), E("index", "ai", "only what they may see"),
    E("user", "svc", "question"), E("svc", "ai"),
    E("ai", "answer"), E("answer", "fb", "", True),
], "Never shows a document the person couldn't open themselves.")

# 5. Marketing content production
diagram("marketing-content", "Marketing content production", [
    N("brief", "Brief and topic plan", "actor", 0, 0, "Goal, audience, keywords"),
    N("draft", "AI drafting", "ai", 1, 0, "Templates per format"),
    N("know", "Brand kit", "store", 2, 0, "Voice guide, facts, best posts"),
    N("check", "Checks", "rule", 1, 1, "Facts, claims, tone, length"),
    N("edit", "Editor", "human", 1, 2, "Adds expertise, approves"),
    N("pub", "Publish", "system", 1, 3, "Website, newsletter, social"),
    N("perf", "Results", "store", 2, 3, "What performed well"),
], [
    E("brief", "draft"), E("know", "draft"), E("draft", "check"),
    E("check", "edit"), E("edit", "pub", "approved"), E("pub", "perf", "", True),
    E("perf", "know", "", True),
], "A person approves everything. Results feed future drafts.")

# 6. Customer onboarding
diagram("customer-onboarding", "Customer onboarding", [
    N("cust", "New customer", "actor", 0, 0, "Accepts proposal or signs up"),
    N("portal", "Onboarding portal", "system", 1, 0, "Form, uploads, e-signature"),
    N("ai", "AI document check", "ai", 2, 0, "Reads, extracts, finds gaps"),
    N("chase", "Follow-up assistant", "ai", 1, 1, "Reminds about what's missing"),
    N("verify", "Verification checks", "rule", 2, 1, "ID, sanctions, credit if needed"),
    N("approve", "Staff approval", "human", 2, 2, "Reviews the summary"),
    N("setup", "Set up accounts", "system", 1, 3, "CRM, billing, project tools"),
    N("welcome", "Welcome + kick-off", "actor", 2, 3, "First steps and a booked call"),
], [
    E("cust", "portal"), E("portal", "ai"), E("ai", "chase", "something missing"),
    E("ai", "verify", "all there"), E("verify", "approve", "results"),
    E("approve", "setup", "approved"), E("approve", "welcome"),
], "Reminders continue until everything is in; a person approves every new customer.")

# 7. Insurance pre-authorizations
diagram("insurance-pre-authorizations", "Insurance pre-authorizations", [
    N("plan", "Treatment planned", "actor", 0, 0, "Clinician decides the care"),
    N("pms", "Practice system", "system", 1, 0, "Chart, codes, notes, x-rays"),
    N("rules", "Requirement check", "rule", 2, 0, "Does this insurer need it?"),
    N("staff", "Staff review", "human", 1, 1, "Checks and submits"),
    N("ai", "AI request builder", "ai", 2, 1, "Drafts request, picks files"),
    N("payer", "Insurer portal or API", "system", 0, 2, "Decides coverage"),
    N("track", "Status tracker", "ai", 1, 2, "Follows up, drafts appeals"),
    N("patient", "Patient told", "actor", 1, 3, "What's covered, visit booked"),
], [
    E("plan", "pms"), E("pms", "rules"), E("rules", "ai", "approval needed"),
    E("ai", "staff", "draft + gaps"), E("staff", "payer", "submitted"),
    E("payer", "track", "decision"), E("track", "patient", "approved"),
], "Denials and requests for more information go back to staff with a draft reply.")

# 8. Connected operations dashboard
diagram("connected-operations-dashboard", "Connected operations dashboard", [
    N("shop", "Shopify", "system", 0, 0, "Orders, products, customers"),
    N("fish", "Fishbowl", "system", 1, 0, "Stock, purchase orders"),
    N("qbo", "QuickBooks", "system", 2, 0, "Invoices, bills, payments"),
    N("sync", "Sync and matching", "rule", 1, 1, "Changes only, joins records"),
    N("db", "Reporting database", "store", 0, 2, "One joined copy, with history"),
    N("rules", "Business rules", "rule", 1, 2, "KPIs, reorder points, alerts"),
    N("ai", "AI assistant", "ai", 2, 2, "Briefings and answers"),
    N("dash", "Dashboard", "actor", 1, 3, "Each role sees its own view"),
    N("act", "Action service", "human", 1, 4, "Permissions, approval, API call"),
    N("log", "Audit log", "store", 2, 4, "Who did what, and the result"),
], [
    E("shop", "sync"), E("fish", "sync"), E("qbo", "sync"), E("sync", "db"),
    E("db", "rules"), E("rules", "ai"), E("rules", "dash"),
    E("ai", "dash"), E("dash", "act", "confirmed action"), E("act", "log", "", True),
], "The action service calls Shopify, Fishbowl or QuickBooks, then the next sync shows the change.")

# 9. Document upload and Q&A (RAG)
diagram("document-upload-and-qa", "Document upload and Q&A (RAG)", [
    N("up", "Upload documents", "actor", 0, 0, "PDF, Word, Excel, scans"),
    N("parse", "Parse and OCR", "rule", 1, 0, "Text with page numbers"),
    N("embed", "Split and embed", "ai", 2, 0, "Passages become vectors"),
    N("index", "Search index", "store", 2, 1, "Vectors and keywords"),
    N("ask", "Ask a question", "actor", 0, 2, "Within a collection"),
    N("search", "Hybrid search + rerank", "rule", 1, 2, "Best passages only"),
    N("ai", "AI answer", "ai", 1, 3, "Only from those passages"),
    N("ans", "Answer + citations", "actor", 2, 3, "Click to open the page"),
], [
    E("up", "parse"), E("parse", "embed"), E("embed", "index"),
    E("ask", "search"), E("index", "search"), E("search", "ai"), E("ai", "ans"),
], "Questions across many documents run document by document and come back as a table.")
