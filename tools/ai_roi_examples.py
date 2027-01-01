# Worked ROI examples for content/knowledge-base/ai-for-business. Every figure in those articles comes from here.
# Run: python3 tools/ai_roi_examples.py
def tok(inp, out, pin=2.0, pout=10.0):  # $ per call at $/MTok
    return inp/1e6*pin + out/1e6*pout

def summary(name, benefit, running, build):
    net = benefit - running
    payback = build / net if net > 0 else float('inf')
    y1 = (12*net - build) / build
    y2 = (24*net - build) / build
    print(f"{name:12} benefit ${benefit:,.0f}  running ${running:,.0f}  net ${net:,.0f}/mo  build ${build:,.0f}  payback {payback:.1f} mo  yr1 ROI {y1:+.0%}  2yr ROI {y2:+.0%}")
    return dict(benefit=benefit, running=running, net=net, build=build, payback=payback, y1=y1, y2=y2)

print("token cost, support conversation (4 turns x 6k in / 500 out, mid model):", round(4*tok(6000,500),3))
print("token cost, invoice (4k in / 600 out, mid model):", round(tok(4000,600),4))
print("token cost, knowledge question (8k in / 600 out, mid model):", round(tok(8000,600),4))
print("token cost, lead triage (3k in / 800 out, mid model):", round(tok(3000,800),4))
print("embedding 2,000 docs x 2,000 tokens at $0.02/MTok:", round(2000*2000/1e6*0.02,2))
R = {}
# 1 support: 1,500 conversations/mo, $6 human cost each, AI resolves 40%, AI $0.10/conversation, $350 platform+upkeep, $20k build
R['support'] = summary("support", 1500*0.40*6, 1500*0.10 + 350, 20000)
# 2 invoices: 600/mo, $10 manual -> $3 with review of exceptions, AI $0.05/invoice, $250 upkeep, $15k build
R['invoices'] = summary("invoices", 600*(10-3), 600*0.05 + 250, 15000)
# 3 leads: 150 enquiries/mo, 12 min staff time saved each at $40/h; scenario: +1 pt win rate x $3,000 gross profit
time_only = 150*12/60*40
running = 10 + 150  # about $10 of AI usage (150 x ~$0.014 tokens, rounded up) + $150 tools
R['leads_time'] = summary("leads(time)", time_only, running, 10000)
R['leads_rev'] = summary("leads(+rev)", time_only + 150*0.01*3000, running, 10000)
# 4 knowledge: 25 staff, 1 h/week saved, 4.33 weeks/mo, $40/h, count 50%; 4,200 questions x $0.03, $150 hosting, $300 upkeep, $15k build
hours = 25*1*52/12
print("knowledge hours/mo:", round(hours,1), "full value $", round(hours*40))
R['knowledge'] = summary("knowledge", hours*40*0.5, 25*8*21*0.03 + 150 + 300, 15000)
# 5 content: 6 blogs x5h + 30 social x0.5h + 4 newsletters x3h = 57h, 30% saved at $50/h; $60 tools + $100 upkeep; $5k setup
h = 6*5 + 30*0.5 + 4*3
print("content hours/mo:", h, "saved:", h*0.3)
R['content'] = summary("content", h*0.3*50, 60+100, 5000)
# 6 customer onboarding: 20 new clients/mo, 4 h staff time each today, AI halves it, $40/h;
#   running: AI ~$1/client + $100 portal/e-signature + $200 hosting/upkeep; $12k build.
#   scenario: one more client kept every two months (fewer drop-offs), worth $3,000 first-year gross profit
print("onboarding AI usage per client (25 docs x 3k in/400 out + 10 messages x 2k in/300 out):",
      round(25*tok(3000,400) + 10*tok(2000,300), 2))
ob_time = 20*(4*0.5)*40
ob_run = 20*1 + 100 + 200
R['onboard_time'] = summary("onboard(time)", ob_time, ob_run, 12000)
R['onboard_keep'] = summary("onboard(+keep)", ob_time + 3000/2, ob_run, 12000)
# 7 insurance pre-authorizations: 160 requests/mo, 30 min staff time each today (AMA: 29 PAs/physician/week take 14.6 h),
#   AI halves it, $40/h; running: AI ~$0.10/request + $300 HIPAA-ready hosting/upkeep; $15k build.
#   scenario: 2 more treatment plans a month go ahead because approvals come back sooner, $800 gross profit each
print("pre-auth AI usage per request (12k in / 1.5k out, plus two follow-ups at 3k in / 500 out, mid model):",
      round(tok(12000,1500) + 2*tok(3000,500), 3))
pa_time = 160*0.5*0.5*40
pa_run = 160*0.10 + 300
R['preauth_time'] = summary("preauth(time)", pa_time, pa_run, 15000)
R['preauth_more'] = summary("preauth(+tx)", pa_time + 2*800, pa_run, 15000)
# 8 connected operations dashboard (Shopify + Fishbowl + QuickBooks): 25-person product business.
#   reporting today: 12 h/week across ops, finance and owner = 52 h/mo; dashboard saves 75% (39 h);
#   actions from the dashboard instead of switching systems save 6 h/mo -> 45 h at $40.
#   running: hosting + database $150, AI ~$30 (daily briefing + ~1,000 questions), upkeep $300 = $480; $20k build.
#   scenario: reorder alerts prevent stockouts on best sellers: $5,000 of sales a month kept, 40% gross margin
print("ops reporting hours/mo:", round(12*52/12, 1), "saved 75%:", round(12*52/12*0.75, 1))
print("ops AI usage per question (6k in / 800 out, mid model):", round(tok(6000, 800), 3))
ops_time = 45*40
ops_run = 150 + 30 + 300
R['ops_time'] = summary("ops(time)", ops_time, ops_run, 20000)
R['ops_stock'] = summary("ops(+stock)", ops_time + 5000*0.40, ops_run, 20000)
# 9 document upload and Q&A (RAG): 25-person document-heavy firm (e.g. property management), ~5,000 documents.
#   lookups: 300 a month at 10 min today -> 3 min with cited answers: 35 h saved;
#   cross-document reviews (e.g. renewal dates across a lease portfolio): 10 h a month, 70% saved: 7 h. Total 42 h at $40.
#   running: ~400 questions x ~$0.03 + OCR/parsing $30 + hosting, database and file storage $150 + upkeep $300.
#   one-off indexing: 5,000 docs x 5,000 tokens at $0.06/MTok embeddings. $18k build.
#   scenario: one missed clause caught each quarter (auto-renewal, rent increase, penalty) worth $3,000
print("rag one-off embedding cost for 5,000 docs x 5,000 tokens at $0.06/MTok: $", round(5000*5000/1e6*0.06, 2))
print("rag AI usage per question (12k in / 800 out, mid model):", round(tok(12000, 800), 3))
rag_time = (300*(10-3)/60 + 10*0.7) * 40
rag_run = round(400*0.03) + 30 + 150 + 300
R['rag_time'] = summary("rag(time)", rag_time, rag_run, 18000)
R['rag_clause'] = summary("rag(+clause)", rag_time + 3000/3, rag_run, 18000)
