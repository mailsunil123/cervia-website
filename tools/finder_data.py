"""Data the AI opportunity finder uses, taken from the use-case articles.

Every article in a section marked `finder: true` in topics.yaml must have a `finder:` block
in its front matter. The knowledge base build stops if any field is missing or wrong, and
writes data/use-cases.json. The finder reads that file, so a new use case is picked up after
the next build and deploy, with no code changes.

    finder:
      area: phone-and-email            # one of AREAS below
      good_fit: "Who this suits, in one or two sentences."
      not_a_fit: "When not to suggest it."
      signals: ["customer emails", "same questions", "support inbox"]   # at least 2
      roi:                             # the article's worked example
        example_team_size: 25
        hours_saved_per_month: 90
        hourly_rate: 40
        running_cost_per_month: 500
        build_cost: 20000
        scales_with_team: true         # false when the saving depends on volume, not headcount
"""

AREAS = {
    "phone-and-email": "Phone & email questions",
    "invoices-and-bills": "Invoices & bills",
    "leads-and-sales": "New leads & sales",
    "forms-and-paperwork": "Forms & paperwork",
    "finding-information": "Finding information",
    "marketing-content": "Marketing content",
    "reports-and-spreadsheets": "Reports & spreadsheets",
}

TEXT = ("good_fit", "not_a_fit")
NUMBERS = ("example_team_size", "hours_saved_per_month", "hourly_rate", "running_cost_per_month", "build_cost")


def check(path, a):
    """Return a list of problems with the article's finder block (empty when it's complete)."""
    f = a.get("finder")
    if not isinstance(f, dict):
        return [f"{path}: use cases need a `finder:` block in the front matter (see content/knowledge-base/README.md)"]
    p = []
    if f.get("area") not in AREAS:
        p.append(f"{path}: finder.area must be one of {', '.join(AREAS)}")
    for k in TEXT:
        if not isinstance(f.get(k), str) or len(f[k].strip()) < 20:
            p.append(f"{path}: finder.{k} needs a sentence (20+ characters)")
    s = f.get("signals")
    if not isinstance(s, list) or len([x for x in s if isinstance(x, str) and x.strip()]) < 2:
        p.append(f"{path}: finder.signals needs a list of at least 2 phrases")
    roi = f.get("roi")
    if not isinstance(roi, dict):
        return p + [f"{path}: finder.roi is missing"]
    for k in NUMBERS:
        v = roi.get(k)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
            p.append(f"{path}: finder.roi.{k} must be a number above 0")
    if not isinstance(roi.get("scales_with_team"), bool):
        p.append(f"{path}: finder.roi.scales_with_team must be true or false")
    if not p:
        r = worked(roi)
        if r["net_per_month"] <= 0:
            p.append(f"{path}: finder.roi saves less than it costs to run (net ${r['net_per_month']:,.0f} a month)")
    return p


def worked(roi):
    """Net saving and payback at the example size, the same sums as the ROI article."""
    net = roi["hours_saved_per_month"] * roi["hourly_rate"] - roi["running_cost_per_month"]
    return {"net_per_month": round(net), "payback_months": round(roi["build_cost"] / net, 1) if net > 0 else None}


def export(topics):
    out = []
    for t in topics:
        flagged = {s["id"] for s in t["sections"] if s.get("finder")}
        for a in t["ordered"]:
            if a["section"] not in flagged:
                continue
            f = a["finder"]
            out.append({
                "id": a["id"], "title": a["title"], "summary": a["summary"], "url": a["url"],
                "area": f["area"], "area_label": AREAS[f["area"]],
                "good_fit": f["good_fit"].strip(), "not_a_fit": f["not_a_fit"].strip(),
                "signals": [x.strip() for x in f["signals"] if isinstance(x, str) and x.strip()],
                "roi": f["roi"], "worked_example": worked(f["roi"]),
            })
    return out
