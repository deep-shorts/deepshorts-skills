---
name: research
description: Web research for information videos, with sources - web_search (web, images, news; location, recency, domains, reading each hit) and web_scrape (a page as Markdown, links or images, an answer to a question, data into a JSON Schema, long pages in parts), when to use your own search instead, choosing primary sources for Indian finance, education and product facts, and keeping findings on the canvas as a research node with a source for every claim so the person can check them at the script. Read before any web_search or web_scrape, and before writing a script that makes factual claims.
metadata:
  version: "2"
---

# Research with sources

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

For information content, accuracy is the product. Research before the script, keep every
claim's source with it, and show the person the sources at the script checkpoint. Say plainly
what you couldn't verify.

## Whose search

| You have | Use |
|---|---|
| Your own web search, a browser, a research tool or MCP | **Yours.** It costs the person no credits |
| None, or yours failed or ran out | `web_search`, `web_scrape` (credits; with several orgs, `org` says whose) |
| You are DeepShorts' in-app agent | `web_search`, `web_scrape` |

Either way the findings go in the same research node with their sources (below), and a found
image comes in by `node_write(fromUrl)` (a link that answers 403 or 404 is refused: try another
source, or download it and use `upload_media`). If `web_search` or `web_scrape` fails twice, carry on with
your own; with none, tell the person what you couldn't check.

Our research tools answer you; they place nothing on the canvas. What you keep, you write as a
node (below). A found image or video goes on the canvas with `node_write(fromUrl)` (see `canvas`).

## web_search

```text
web_search({query: "RBI repo rate November 2026", sources: ["news"], location: "India", recency: "week"})
→ {news: [{title: "RBI holds repo rate at…", url: "https://…", date: "2026-11-05", snippet: "…"}]}
```

| Argument | Use |
|---|---|
| `query` | Required. Write it as a person searching would; add the year for anything that changes |
| `sources` | `web` (default), `images`, `news`; several at once |
| `limit` | Results per source, 1 to 20 (default 5). Ask for what you'll read |
| `location` | Where the searcher is: `"India"` for Indian prices, rules and products |
| `recency` | `day`, `week`, `month`, `year`: for rates, prices, news, launches |
| `domains`, `excludeDomains` | Only, or never, these hostnames (`["rbi.org.in", "sebi.gov.in"]`) |
| `read` | Also read each hit as Markdown (costs a little more per result); use it for 3 to 5 hits you'll actually read |

Image results carry `imageUrl`, `width` and `height`: pick one that fits the frame, then
`node_write({canvas, name: "ev_ref", group: "References", fromUrl: "<imageUrl>"})`. Use images
only where the person may (their own, press kits, freely licensed).

## web_scrape

```text
web_scrape({url: "https://example.in/ev-loans", query: "What is the lowest EV loan rate listed, and from which bank?"})
→ {url: "https://example.in/ev-loans", title: "EV loans", answer: "8.7% a year, from SBI Green Car Loan."}
```

| Argument | Use |
|---|---|
| `url` | Required: one page |
| `formats` | `markdown` (default), `links`, `images`, `summary` |
| `onlyMainContent` | Default true: drops menus and footers |
| `query` | A question answered from the page |
| `schema` | A JSON Schema the page's data is extracted into (a price table, a spec sheet); costs more than Markdown |
| `waitForMs` | Up to 30000 for a slow page that draws itself |
| `mobile` | Load it as a phone |
| `offset` | The next part of a long page: when the answer has `more: {offset, totalChars}`, call again with that `offset` |

Read the page before trusting a `query` answer on anything that matters: check the number is
there, current and about the right thing.

## Good sources

| Topic | Prefer |
|---|---|
| Interest rates, inflation, banking rules | RBI (rbi.org.in), the bank's own rate page |
| Markets, mutual funds, trading rules | SEBI, NSE, BSE, AMFI, the fund house's factsheet |
| Taxes | Income Tax Department, CBIC, the Finance Ministry's notifications |
| Car and bike prices | The maker's own price page for the city (on-road prices vary by state) |
| Exams, admissions, courses | The exam body or university's own notice |
| A product's features | The company's site, docs and changelog |
| History, geography, science | Encyclopaedias and institutions; more than one source for any figure |

Prefer primary and recent sources; note the date of each figure; when sources disagree, say so
and give both. Never invent a fact, a quote, a figure or a URL.

## Keep the findings on the canvas

Write one research node the script is built from, with a source for every claim:

```text
node_write({canvas: "s_k3f9qm2t", name: "research", kind: "text", group: "Research", content: "…"})
```

The shape (the figures and links here are placeholders, not facts):

```markdown
# Kia EV9: what it really costs (checked 2026-11-07)

- Ex-showroom price ₹1.30 crore (GT-Line AWD). Source: https://… (Kia India, Delhi price list, 2026-11-01)
- On-road in Delhi about ₹1.38 crore with insurance and registration. Source: https://… (2026-11-05)
- SBI Green Car Loan from 8.7% a year. Source: https://… (SBI rates page, 2026-11-06)
- Not verified: the claim in the video that EV road tax is zero in every state (it varies; Delhi waives it).
```

- One line per claim, the source URL and its date beside it.
- A section "Not verified" for what you couldn't check.
- When the script is written from it, pass `context: ["@n_g8a2r5hq"]` (the research node's id) on the script's `node_write`.
- For structured findings (a price table several scenes use), a JSON node is fine; keep a
  `source` and `date` on each entry.

At the script checkpoint, give the person the research node's link with the script's.

## Longer research

A long, self-contained job (ten sources, a fact-check of a transcript) can go to an agent node
with the `research` Agent skill, so it runs beside your other work and writes its report on the
canvas (see `agents`).
