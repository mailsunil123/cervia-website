# Knowledge base content

Every article is one Markdown file. The site builder turns them into pages, menus, search and the sitemap.

```
content/knowledge-base/
  topics.yaml                  topics and their sections (order = order on the site)
  _template.md                 copy this to start a new article
  system-design/
    caching.md                 → cervia.ai/knowledge-base/system-design/caching/
    ...
  ai-engineering/              create the folder when you add the first article
    what-is-rag.md             → cervia.ai/knowledge-base/ai-engineering/what-is-rag/
```

## Add an article

1. Copy `_template.md` into the topic's folder, named with lowercase words and dashes (`prompt-injection.md`). The file name becomes the web address.
2. Fill in the front matter:
   - `title`: shown as the page heading and in menus.
   - `section`: one of the topic's section ids in `topics.yaml` (e.g. `rag`).
   - `summary`: one or two sentences. Shown under the title, in lists and in search results.
   - `order`: position within its section (1, 2, 3...).
   - `updated`: date, `YYYY-MM-DD`. The newest articles appear under "Recently updated".
3. Write the body in Markdown. Each `## heading` appears in the "On this page" menu.
   Tables, code blocks and `> quotes` (shown as a highlighted tip box) all work.
4. Build and check:
   ```bash
   pip install markdown pyyaml   # once
   python3 tools/build_kb.py
   npm start                     # then open http://localhost:3000/knowledge-base/
   ```
   The builder stops with a clear message if a field is missing or a section doesn't exist.
5. Commit both the Markdown file and the generated `public/` files, push, then Pull and Publish in Airo.

## Add an AI use case (and the opportunity finder)

Use cases live in `ai-for-business/` in the `use-cases` section. That section is marked
`finder: true` in `topics.yaml`, so each article there must also carry a `finder:` block.
The AI opportunity finder uses it to decide when to suggest the use case and to work out
its rough ROI. Start from `_use-case-template.md`.

| Field | What to put |
|---|---|
| `area` | The "where does your team lose time" button it belongs to: `phone-and-email`, `invoices-and-bills`, `leads-and-sales`, `forms-and-paperwork`, `finding-information`, `marketing-content` or `reports-and-spreadsheets` |
| `good_fit` | Which businesses it suits. The AI reads this to judge the fit |
| `not_a_fit` | When not to suggest it, so the AI doesn't stretch |
| `signals` | At least 2 words or phrases a visitor might use, such as "invoices" or "chasing forms" |
| `roi.example_team_size` | Team size of the article's worked example |
| `roi.hours_saved_per_month` | Staff hours saved a month in that example |
| `roi.hourly_rate` | Cost of an hour of staff time used in the example, in dollars |
| `roi.running_cost_per_month` | AI usage, tools and upkeep a month |
| `roi.build_cost` | One-off cost to build the first version |
| `roi.scales_with_team` | `true` if the saving grows with headcount, `false` if it depends on volume |

Use the same numbers as the article's worked example. The build prints each use case's net
saving and payback so you can check them against the article, stops if any field is missing,
and writes `data/use-cases.json`, which the finder reads. Commit that file with the rest.

## Add a topic or section

Add it to `topics.yaml`. A topic appears on the site once it has at least one article; until then it's listed in the "Coming next" card on the knowledge base home page.

## Style

- Plain English, short paragraphs. Explain any jargon the first time.
- For problem-solving articles, the shape that works well: the summary states the problem, then
  `## Signs you have it`, `## The fix`, `## What to watch out for`.
- For explainers (e.g. "How retrieval-augmented generation works"), use whatever headings fit,
  and end with practical advice.
