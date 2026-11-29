---
name: web-capture
description: Looking at public web pages and capturing them for product demos, feature explainers and website walkthroughs - web_look (up to 5 pages on up to 3 devices, a numbered element list, the text, a preview and media), writing a capture plan into a JSON node from the look's element ids, the capture_pages recipe that makes page tiles, crops and a manifest, checking shots, and using the manifest in the edit. Read before web_look or placing a capture_pages recipe.
metadata:
  version: "3"
---

# Looking at and capturing web pages

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

For a product demo, a feature explainer or a site tour: look at the pages, plan the shots,
capture them as images, then move a camera over them in the edit. Read `canvas` first.

Not available yet: `web_look` and the `capture_pages` recipe answer NOT_READY; meanwhile read a page's text with `web_scrape` (see `research`), and use images the person gives you (screenshots via `upload_media`) or the page's own images (`web_scrape` with `formats: ["images"]`, then `node_write(fromUrl)`).

## The flow

1. **Look** with `web_look` on the devices the video needs.
2. **Read** each page's text for the story and its numbered elements for what to point at.
3. **Plan** the shots in a JSON node, naming the look's element ids.
4. **Approve**: show the person the plan (its node link) before capturing.
5. **Capture**: a `capture_pages` recipe on the plan; run it and wait.
6. **Check** the shots; fix the plan and capture again where one moved or wasn't found.

## web_look

```text
web_look({urls: ["https://example.com"], devices: ["mobile"]})
→ {lookId: "lk_…", lookRev: 1, pages: [{url: "https://example.com", device: "mobile", title: "Example Brand",
   elements: [{id: 1, kind: "heading", text: "Your EV, financed", box: [0, 120, 430, 80]}, …],
   markdown: "…", previewUrl: "https://…", media: [{kind: "image", url: "https://…"}]}]}
```

| Argument | Use |
|---|---|
| `urls` | 1 to 5 public pages |
| `devices` | Up to 3: `desktop` (default), `laptop`, `tablet`, `mobile`, or `{width, height, mobile}`. `mobile` for a full-bleed 9:16 page; `laptop` or `desktop` for a page shown inside a browser frame |
| `waitFor` | `{until: "networkidle" | "load" | "domcontentloaded", selector, ms}` for slow pages |

- Up to 80 elements a page, each with an `id`, a `kind`, its `text` and its `box`
  (`[x, y, width, height]` in page pixels).
- A look is kept 24 hours. Looking again makes a new `lookRev`, and plans written for the old
  one are refused: read the new look and check the ids again.
- Public pages only.

## The capture plan

Write it as a plain JSON node (no schema) from the look:

```text
node_write({canvas: "s_k3f9qm2t", name: "capture_plan", kind: "json", group: "Capture", content: "{…}"})
```

```json
{
  "lookId": "lk_…", "lookRev": 1,
  "pages": [{"pageId": "home", "fromLook": "https://example.com", "device": "mobile", "scale": 2}],
  "shots": [
    {"shotId": "s1", "pageId": "home", "target": "page", "kind": "overview"},
    {"shotId": "s2", "pageId": "home", "target": 1, "kind": "zoom", "padding": 24, "highlight": "box"},
    {"shotId": "s3", "pageId": "home", "target": {"from": 4, "to": 9}, "kind": "scroll"}
  ],
  "assets": {"crops": true}
}
```

- Copy `lookId` and `lookRev` from the look. Shots name the look's element ids only, never selectors.
- One shot per line of the script that points at the page: an overview to set the scene, a zoom
  on the thing being explained, a scroll between two elements.
- `scale` 2 by default; 3 when the camera will zoom in hard.
- `highlight` (box, underline, spotlight, none) is a hint drawn later in the edit.
- Use the field names above exactly: `capture_pages` reads them, and a refusal names the field to fix.

## Capture

```text
  <json name="capture" tool="capture_pages" plan={@capture_plan} />
```

Run it, wait `checkAfterSeconds`, then `run_status`. The node's JSON manifest lists each page's
tiles (images of the page from top to bottom), each shot's box and crop, and the page's media.
Read it with `node_read`.

- A shot reported **moved** (found by its text or the nearest element): look at its crop before
  using it.
- A shot **not found**: the element is gone; change the plan (another id, or a region) and run again.
- One failed page doesn't sink the others; fix or drop it.

## In the edit

Stack a page's tiles as one tall image inside a frame the size of the video (or of a browser or
phone frame inside it). For each shot, fit its box plus padding in the frame, ease in over 0.4 to
0.8 s on the first word of the line it illustrates, hold with a slight drift, then move on. A
scroll shot moves from its first box to its last. Draw the highlight as an overlay (see `editor`).
