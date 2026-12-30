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

## Add a topic or section

Add it to `topics.yaml`. A topic appears on the site once it has at least one article; until then it's listed in the "Coming next" card on the knowledge base home page.

## Style

- Plain English, short paragraphs. Explain any jargon the first time.
- For problem-solving articles, the shape that works well: the summary states the problem, then
  `## Signs you have it`, `## The fix`, `## What to watch out for`.
- For explainers (e.g. "How retrieval-augmented generation works"), use whatever headings fit,
  and end with practical advice.
